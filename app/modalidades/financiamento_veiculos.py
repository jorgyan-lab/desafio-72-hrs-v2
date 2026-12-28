"""Modalidade #6 (Obrigatória GECRE · CHG-59): Financiamento de Veículos/Bens.

Regras implementadas (100% centavos + Decimal, zero float):
- Valor do bem entre R$ 5.000,00 e R$ 500.000,00;
- Entrada mínima de 20% do valor do bem (LTV máximo de 80%);
- Prazo de 6 a 60 meses, tabela Price a 1,45% a.m. com alienação fiduciária;
- Integração obrigatória ao Painel de Dívidas (Res. BCB nº 601, Art. 5º);
- Trava prudencial em `/contratar` (`HTTP 422 RISCO_COMPROMETIMENTO_EXCEDIDO`) quando `BLOQUEADO_RISCO`.
"""
from datetime import date
from decimal import Decimal
from typing import Annotated
from fastapi import APIRouter, Request
from pydantic import Field, StrictBool, model_validator
from app import models as m
from app.database import one, many, stamp
from app.http import response
from app.models import cents, reais, MAX_MONEY
from app.operations import dto, require

CODIGO = 'FINANCIAMENTO_VEICULOS_BENS'
NOME = 'Financiamento de Veículos/Bens'
DEV_RESPONSAVEL = 'GECRE obrigatório (CHG-59)'


class VeiculosSimulateInput(m.Input):
    valor_bem: m.Money
    valor_entrada: m.Money
    quantidade_parcelas: Annotated[int, Field(strict=True, ge=6, le=60)]


class VeiculosContractInput(m.Input):
    id_conta_destino: m.StrictId
    valor_bem: m.Money
    valor_entrada: m.Money
    quantidade_parcelas: Annotated[int, Field(strict=True, ge=6, le=60)]
    ciente_condicoes: StrictBool

    @model_validator(mode='after')
    def acknowledged(self):
        if not self.ciente_condicoes:
            raise ValueError('Confirme a ciência das condições antes de contratar.')
        return self


def _add_months(year, month, delta):
    total = (year * 12 + (month - 1)) + delta
    return date(total // 12, (total % 12) + 1, 1).isoformat()


def calculate_veiculos(valor_bem_str, valor_entrada_str, parcelas):
    """Valida entrada mínima (20% / LTV 80%) e monta o cronograma Price em centavos."""
    bem_cents = cents(valor_bem_str)
    entrada_cents = cents(valor_entrada_str)
    require(
        500_000 <= bem_cents <= 50_000_000,
        422,
        'VALOR_BEM_INVALIDO',
        'Informe o valor do veículo/bem entre R$ 5.000,00 e R$ 500.000,00.',
    )
    require(
        entrada_cents < bem_cents,
        422,
        'VALOR_FINANCIADO_INVALIDO',
        'O valor da entrada deve ser menor que o valor do bem.',
    )
    min_entrada = int((Decimal(bem_cents) * Decimal('0.20')).quantize(Decimal('1')))
    require(
        entrada_cents >= min_entrada,
        422,
        'ENTRADA_MINIMA_INSUFICIENTE',
        f'Entrada mínima de 20% obrigatória (LTV máximo de 80%). Para este bem, informe entrada de pelo menos R$ {reais(min_entrada)}.',
    )
    financiado_cents = bem_cents - entrada_cents
    rate = Decimal('0.0145')
    factor = (Decimal(1) + rate) ** parcelas
    pmt_cents = int((Decimal(financiado_cents) * rate * factor / (factor - Decimal(1))).quantize(Decimal('1')))

    # Monta cronograma mensal Price com amortização + juros em centavos inteiros
    saldo = financiado_cents
    cronograma_cents = []
    for k in range(1, parcelas + 1):
        juros_k = int((Decimal(saldo) * rate).quantize(Decimal('1')))
        if k == parcelas:
            principal_k = saldo
            total_k = principal_k + juros_k
        else:
            principal_k = max(0, min(saldo, pmt_cents - juros_k))
            total_k = principal_k + juros_k
        saldo = max(0, saldo - principal_k)
        cronograma_cents.append({
            'numero_parcela': k,
            'data_vencimento': _add_months(2027, 7, k),
            'valor_principal': principal_k,
            'valor_juros': juros_k,
            'valor_total': total_k,
        })

    total_pagar = sum(p['valor_total'] for p in cronograma_cents)
    total_juros = max(0, total_pagar - financiado_cents)
    pct_entrada = format((Decimal(entrada_cents) * Decimal(100) / Decimal(bem_cents)), '.2f')
    ltv_pct = format((Decimal(financiado_cents) * Decimal(100) / Decimal(bem_cents)), '.2f')
    cet_anual = format((((Decimal(1) + rate) ** 12) - Decimal(1)) * Decimal(100), '.2f')

    return {
        'valor_financiado_cents': financiado_cents,
        'pmt_cents': pmt_cents,
        'cronograma_cents': cronograma_cents,
        'resumo': {
            'codigo_modalidade': CODIGO,
            'nome_modalidade': NOME,
            'valor_bem': reais(bem_cents),
            'valor_entrada': reais(entrada_cents),
            'percentual_entrada_pct': pct_entrada,
            'valor_financiado': reais(financiado_cents),
            'ltv_pct': ltv_pct,
            'quantidade_parcelas': parcelas,
            'taxa_juros_mensal': '0.0145',
            'cet_anual_estimado_pct': cet_anual,
            'valor_parcela': reais(pmt_cents),
            'total_juros': reais(total_juros),
            'valor_total_pagar': reais(total_pagar),
            'garantia': 'Alienação fiduciária do bem',
        },
    }


def contract_veiculos(operations, client_id, body, calc, painel_sim):
    """Efetiva o financiamento em transação atômica (emprestimos + parcelas + conta + extrato)."""
    financiado_cents = calc['valor_financiado_cents']
    pmt_cents = calc['pmt_cents']
    now_iso = stamp()
    with operations.db.transaction() as db:
        dest = operations.account(db, body.id_conta_destino, client_id, active=True)
        require(dest['saldo_atual'] + financiado_cents <= MAX_MONEY, 422, 'LIMITE_MONETARIO', 'O saldo da conta ultrapassaria o limite do modelo.')
        cursor = db.execute(
            """INSERT INTO emprestimos
               (id_cliente,id_conta_destino,codigo_modalidade,valor_solicitado,valor_liberado,taxa_juros_mensal,quantidade_parcelas,valor_parcela,status_emprestimo,contratado_em)
               VALUES(?,?,'FINANCIAMENTO_VEICULOS_BENS',?,?,145,?,?,'APROVADO',?)""",
            (client_id, dest['id_conta'], financiado_cents, financiado_cents, body.quantidade_parcelas, pmt_cents, now_iso),
        )
        loan_id = cursor.lastrowid
        for p in calc['cronograma_cents']:
            db.execute(
                """INSERT INTO parcelas_emprestimo
                   (id_emprestimo,numero_parcela,data_vencimento,valor_principal,valor_juros,valor_total,valor_pago,pago_em,status_parcela)
                   VALUES(?,?,?,?,?,?,0,NULL,'PENDENTE')""",
                (loan_id, p['numero_parcela'], p['data_vencimento'], p['valor_principal'], p['valor_juros'], p['valor_total']),
            )
        new_balance = dest['saldo_atual'] + financiado_cents
        db.execute('UPDATE contas SET saldo_atual=? WHERE id_conta=?', (new_balance, dest['id_conta']))
        operations.db.ledger(
            db, dest['id_conta'], 'EMPRESTIMO_CREDITO', 'CREDITO', financiado_cents, new_balance,
            occurred=now_iso, description='Financiamento de Veículos/Bens liberado',
        )
        loan_row = one(db, 'SELECT * FROM emprestimos WHERE id_emprestimo=?', (loan_id,))
        parcel_rows = many(db, 'SELECT * FROM parcelas_emprestimo WHERE id_emprestimo=? ORDER BY numero_parcela', (loan_id,))
    return {
        'emprestimo': dto(loan_row),
        'parcelas': [dto(p) for p in parcel_rows],
        'simulacao_veiculos': calc['resumo'],
        'saldo_conta_atual': reais(new_balance),
        'alertas_risco': painel_sim.get('alertas_risco', []),
    }


def build_router(operations, transport, client_fn, changed_fn):
    """Registra /financiamento-veiculos/simular e /contratar no FastAPI."""
    router = APIRouter(tags=['Empréstimos'])

    @router.post('/api/v1/clientes/{id_cliente}/financiamento-veiculos/simular', response_model=m.Envelope)
    async def simulate(request: Request, id_cliente: m.Id, body: VeiculosSimulateInput):
        client_fn(request, id_cliente)
        calc = calculate_veiculos(body.valor_bem, body.valor_entrada, body.quantidade_parcelas)
        # Obrigatório pela Res. BCB nº 601 (Art. 5º): simula impacto no Painel de Dívidas Consolidadas
        painel_sim = await transport.call(
            request,
            'POST',
            f'/api/v1/capacidades/painel-dividas/{id_cliente}/simular',
            {
                'codigo_modalidade': CODIGO,
                'valor_solicitado': calc['resumo']['valor_financiado'],
                'quantidade_parcelas': body.quantidade_parcelas,
                'consumidor': 'MOTOR_CREDITO_VEICULOS',
            },
        )
        sim_painel = painel_sim['simulacao']
        high_alert = any(a.get('severidade') == 'ALTA' for a in painel_sim.get('alertas_risco', []))
        blocked = sim_painel['recomendacao'] == 'BLOQUEADO_RISCO' or high_alert
        motivo_bloqueio = (
            f"Contratação bloqueada por risco/inadimplência (comprometimento projetado {sim_painel['comprometimento_projetado_pct']}% · parcela máxima segura: R$ {sim_painel['parcela_maxima_segura']})."
            if blocked else None
        )
        return response(request, {
            'simulacao_veiculos': calc['resumo'],
            'painel_dividas': painel_sim,
            'alertas_risco': painel_sim.get('alertas_risco', []),
            'pode_contratar': not blocked,
            'motivo_bloqueio': motivo_bloqueio,
            'ciencia_formal_obrigatoria': True,
        })

    @router.post('/api/v1/clientes/{id_cliente}/financiamento-veiculos/contratar', response_model=m.Envelope, status_code=201)
    async def contract(request: Request, id_cliente: m.Id, body: VeiculosContractInput):
        client_fn(request, id_cliente)
        operations.validate_active_account(id_cliente, body.id_conta_destino)
        calc = calculate_veiculos(body.valor_bem, body.valor_entrada, body.quantidade_parcelas)
        painel_sim = await transport.call(
            request,
            'POST',
            f'/api/v1/capacidades/painel-dividas/{id_cliente}/simular',
            {
                'codigo_modalidade': CODIGO,
                'valor_solicitado': calc['resumo']['valor_financiado'],
                'quantidade_parcelas': body.quantidade_parcelas,
                'consumidor': 'MOTOR_CREDITO_VEICULOS',
            },
        )
        sim_painel = painel_sim['simulacao']
        high_alert = any(a.get('severidade') == 'ALTA' for a in painel_sim.get('alertas_risco', []))
        require(
            sim_painel['recomendacao'] != 'BLOQUEADO_RISCO' and not high_alert,
            422,
            'RISCO_COMPROMETIMENTO_EXCEDIDO',
            f"Financiamento recusado por política de prevenção ao superendividamento (comprometimento projetado {sim_painel['comprometimento_projetado_pct']}% · parcela máxima segura: R$ {sim_painel['parcela_maxima_segura']}).",
        )
        return changed_fn(request, contract_veiculos(operations, id_cliente, body, calc, painel_sim), 201)

    return router
