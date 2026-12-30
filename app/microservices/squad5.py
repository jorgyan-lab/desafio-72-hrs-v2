"""Squad 5 — Core Bancário, Contas, Pix/Pix-Crédito (Res. 603), Modalidades e Contratos (Porta 8005)."""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated
from uuid import uuid4

from fastapi import FastAPI, Query, Request

from app import models as m
from app.database import many, one, stamp
from app.microservices.common import (
    DemoClock,
    DistributedTrace,
    SquadHTTP,
    install_squad_middleware,
    ms_response,
    register_error_handlers,
    validate_client_header,
)
from app.microservices.schemas import SQUAD5_SCHEMA, SquadDatabase, seed_squad5
from app.modalidades.financiamento_veiculos import (
    CODIGO as VEIC_CODIGO,
    VeiculosContractInput,
    VeiculosSimulateInput,
    calculate_veiculos,
    contract_veiculos,
)
from app.modalidades.saque_fgts import (
    CODIGO as FGTS_CODIGO,
    calculate_saque_fgts,
    contract_saque_fgts,
    simulate_saque_fgts,
)
from app.models import MAX_MONEY, cents, reais
from app.operations import (
    BusinessError,
    Operations,
    authorization_hash,
    dto,
    five_years_later,
    require,
)


def create_app(
    db_path: str | Path = 'runtime/microservices/squad5_core_contratos.db',
    *,
    port: int = 8005,
    squad1_url: str | None = None,
    squad3_url: str | None = None,
    squad5_url: str | None = None,
    gateway_url: str | None = None,
    trace_collector: DistributedTrace | None = None,
) -> FastAPI:
    db = SquadDatabase(
        db_path,
        SQUAD5_SCHEMA,
        seed_fn=seed_squad5,
        reset_tables=(
            'operacoes_pix_credito', 'parcelas_emprestimo', 'emprestimos', 'cartoes_credito',
            'transacoes', 'chaves_pix', 'contas', 'restituicoes_ir', 'saldos_fgts',
            'dados_profissionais', 'clientes', 'agencias', 'tipos_contas', 'enderecos', 'modalidades_emprestimo',
        ),
    )
    operations = Operations(db)
    clock = DemoClock()
    http = SquadHTTP({
        'squad1': squad1_url or os.getenv('SQUAD1_URL', 'http://127.0.0.1:8001'),
        'squad3': squad3_url or os.getenv('SQUAD3_URL', 'http://127.0.0.1:8003'),
        'squad5': squad5_url or os.getenv('SQUAD5_URL', f'http://127.0.0.1:{port}'),
    })

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        await http.open()
        app.state.http_client = http.client
        try:
            yield
        finally:
            await http.close()

    app = FastAPI(
        title='Squad 5 · Core Bancário, Pix-Crédito & Contratos (Res. 603)',
        version='2.0.0',
        lifespan=lifespan,
        max_body_size=1_048_576,
    )
    app.state.database = db
    app.state.operations = operations
    app.state.clock = clock
    install_squad_middleware(
        app,
        squad_label='Squad 5 · Core & Contratos',
        port=port,
        db_name=Path(db_path).name,
        trace_collector=trace_collector,
        gateway_url=gateway_url,
    )
    register_error_handlers(app)

    @app.get('/saude')
    def saude():
        return {'id': 'squad5', 'squad': 'Squad 5 · Core & Contratos', 'porta': port, 'banco_sqlite': Path(db_path).name, 'tabelas': db.tables(), 'status': 'ok'}

    @app.post('/internal/demo/reset')
    def internal_reset(request: Request):
        db.reset()
        operations.reset_demo_clock()
        clock.reset()
        return ms_response(request, {'reiniciado': True, 'relogio': clock.snapshot()})

    @app.post('/internal/demo/relogio/avancar')
    def internal_advance_clock(request: Request, body: m.AdvanceClockInput):
        operations.advance_demo_clock(body.horas)
        return ms_response(request, clock.advance(body.horas))

    # --- Rotas internas consumidas pelos Squads 1, 2, 3 e 4 via HTTP real ---
    @app.get('/internal/v1/clientes/{id_cliente}/existe')
    def internal_client_exists(request: Request, id_cliente: m.Id):
        with db.connect() as conn:
            person = operations.client(conn, id_cliente)
        return ms_response(request, {'id_cliente': person['id_cliente'], 'nome_completo': person['nome_completo'], 'status_cadastro': person['status_cadastro']})

    @app.get('/internal/v1/clientes/{id_cliente}/contexto-suitability')
    def internal_suitability_context(request: Request, id_cliente: m.Id):
        with db.connect() as conn:
            operations.client(conn, id_cliente)
            prof = one(conn, 'SELECT * FROM dados_profissionais WHERE id_cliente=?', (id_cliente,))
            fgts_row = one(conn, 'SELECT * FROM saldos_fgts WHERE id_cliente=?', (id_cliente,))
            savings_row = one(conn, "SELECT COALESCE(SUM(c.saldo_atual),0) AS total FROM contas c JOIN tipos_contas t USING(id_tipo_conta) WHERE c.id_cliente=? AND c.status_conta='ATIVA' AND t.codigo='POUPANCA'", (id_cliente,))
        return ms_response(request, {
            'id_cliente': id_cliente,
            'tipo_vinculo': prof['tipo_vinculo'] if prof else None,
            'poupanca_total_cents': savings_row['total'] if savings_row else 0,
            'fgts_elegivel': bool(fgts_row and fgts_row['saque_aniversario_ativo'] and fgts_row['saldo_disponivel'] > 0),
        })

    @app.get('/internal/v1/clientes/{id_cliente}/contexto-painel')
    def internal_painel_context(request: Request, id_cliente: m.Id):
        with db.connect() as conn:
            operations.client(conn, id_cliente)
            prof = one(conn, 'SELECT * FROM dados_profissionais WHERE id_cliente=?', (id_cliente,))
            savings_row = one(conn, "SELECT COALESCE(SUM(c.saldo_atual),0) AS total FROM contas c JOIN tipos_contas t USING(id_tipo_conta) WHERE c.id_cliente=? AND c.status_conta='ATIVA' AND t.codigo='POUPANCA'", (id_cliente,))
            mod_rows = many(conn, 'SELECT codigo, nome FROM modalidades_emprestimo WHERE ativa=1')
            loans = many(conn, "SELECT * FROM emprestimos WHERE id_cliente=? AND status_emprestimo IN ('SOLICITADO','APROVADO','INADIMPLENTE') ORDER BY id_emprestimo", (id_cliente,))
            core_items = []
            for loan in loans:
                parcels = many(conn, "SELECT * FROM parcelas_emprestimo WHERE id_emprestimo=? AND status_parcela IN ('PENDENTE','ATRASADA') ORDER BY numero_parcela", (loan['id_emprestimo'],))
                vincendo = sum(p['valor_total'] - p['valor_pago'] for p in parcels if p['status_parcela'] == 'PENDENTE')
                vencido = sum(p['valor_total'] - p['valor_pago'] for p in parcels if p['status_parcela'] == 'ATRASADA')
                parcelas_vincendas = sum(1 for p in parcels if p['status_parcela'] == 'PENDENTE')
                if vincendo + vencido <= 0:
                    continue
                core_items.append({
                    'chave_contrato_canonica': f"BANESTES-EMP-{loan['id_emprestimo']}",
                    'instituicao': 'BANESTES',
                    'tipo_obrigacao': 'OPERACAO_CREDITO',
                    'codigo_modalidade': loan.get('codigo_modalidade') or 'CREDITO_PESSOAL',
                    'saldo_devedor_nominal': vincendo + vencido,
                    'valor_vincendo': vincendo,
                    'valor_vencido': vencido,
                    'dias_atraso': 10 if vencido > 0 else 0,
                    'parcela_mensal': loan['valor_parcela'],
                    'parcelas_vincendas': parcelas_vincendas,
                    'data_base': '2027-06-30',
                    'criterio_apuracao': 'ULTIMO_DIA_MES_ANTERIOR',
                })
        return ms_response(request, {
            'id_cliente': id_cliente,
            'salario_mensal_cents': prof['salario_mensal'] if prof else 0,
            'tipo_vinculo': prof['tipo_vinculo'] if prof else None,
            'poupanca_total_cents': savings_row['total'] if savings_row else 0,
            'modalidades_nomes': {r['codigo']: r['nome'] for r in mod_rows},
            'core_items': core_items,
        })

    # --- Rotas públicas do Core, Pix, Cartões, Modalidades e Externas simuladas ---
    @app.get('/api/v1/clientes')
    def clients(request: Request):
        return ms_response(request, operations.clients())

    @app.get('/api/v1/clientes/{id_cliente}')
    def client_details(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        return ms_response(request, operations.client_details(id_cliente))

    @app.get('/api/v1/clientes/{id_cliente}/dados-profissionais')
    def professional_data(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        return ms_response(request, operations.professional_data(id_cliente))

    @app.get('/api/v1/clientes/{id_cliente}/contas')
    def accounts(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        return ms_response(request, operations.accounts(id_cliente))

    @app.post('/api/v1/sessao/entrar')
    async def enter(request: Request, body: m.Enter):
        request.state.client = body.id_cliente
        person = await http.call(request, 'squad5', 'GET', f'/api/v1/clientes/{body.id_cliente}', client_id=body.id_cliente)
        require(person['status_cadastro'] == 'ATIVO', 409, 'CLIENTE_INATIVO', 'O cadastro não está ativo.')
        prefs = await http.call(request, 'squad1', 'GET', f'/api/v1/clientes/{body.id_cliente}/preferencias-ofertas', client_id=body.id_cliente)
        selected = operations.default_account(body.id_cliente, body.id_conta)
        return ms_response(request, {
            'cliente': person,
            'contas': [selected] if selected else [],
            'conta_selecionada': selected,
            'id_conta_selecionada': selected['id_conta'] if selected else None,
            'preferencias_ofertas_pendentes': prefs['pendente_configuracao_inicial'],
            'credito_no_pix_autorizado': prefs['credito_no_pix_autorizado'],
        })

    @app.get('/api/v1/contas/{id_conta}')
    def account_details(request: Request, id_conta: m.Id):
        return ms_response(request, operations.account_details(id_conta, validate_client_header(request)))

    @app.get('/api/v1/contas/{id_conta}/extrato')
    def statement(request: Request, id_conta: m.Id, limite: Annotated[int, Query(ge=1, le=100)] = 50):
        return ms_response(request, operations.statement(id_conta, validate_client_header(request), limite))

    @app.get('/api/v1/contas/{id_conta}/chaves-pix')
    def keys(request: Request, id_conta: m.Id):
        return ms_response(request, operations.keys(id_conta, validate_client_header(request)))

    @app.post('/api/v1/pix/consultas')
    async def lookup(request: Request, body: m.PixLookup):
        who = validate_client_header(request)
        pix_state = await http.call(request, 'squad1', 'GET', f'/internal/v1/clientes/{who}/pix-credito-status', client_id=who, technical=True)
        with db.connect() as conn:
            record = one(conn, 'SELECT p.*,c.id_cliente,c.status_conta,l.nome_completo,l.status_cadastro FROM chaves_pix p JOIN contas c USING(id_conta) JOIN clientes l USING(id_cliente) WHERE p.valor_chave=? AND p.ativa=1', (body.chave_pix,))
            require(record, 404, 'CHAVE_AUSENTE', 'Chave fictícia inexistente ou inativa.')
            require(record['id_cliente'] != who, 422, 'MESMO_TITULAR', 'Não é permitido enviar Pix para o próprio titular.')
            require(record['status_conta'] == 'ATIVA' and record['status_cadastro'] == 'ATIVO', 409, 'DESTINO_INATIVO', 'O destino não está ativo.')
            card = one(conn, "SELECT * FROM cartoes_credito WHERE id_cliente=? AND status_cartao='ATIVO' ORDER BY id_cartao LIMIT 1", (who,)) if pix_state['autorizado'] else None
        return ms_response(request, {
            'id_chave_pix': record['id_chave_pix'],
            'id_conta_destino': record['id_conta'],
            'destinatario': {'id_cliente': record['id_cliente'], 'nome_completo': record['nome_completo']},
            'ativa': True,
            'data_referencia': pix_state['data_referencia'],
            'credito_no_pix_autorizado': pix_state['autorizado'],
            'credito_no_pix_em_carencia': pix_state['em_carencia'],
            'credito_no_pix_liberado': pix_state['liberado'],
            'carencia_ate': pix_state['carencia_ate'],
            'cartao_credito_disponivel': dto(card) if card else None,
        })

    @app.post('/api/v1/pix/transferencias', status_code=201)
    async def pix(request: Request, body: m.PixTransfer):
        who = validate_client_header(request)
        identified = await http.call(request, 'squad5', 'POST', '/api/v1/pix/consultas', {'chave_pix': body.chave_pix_destino}, client_id=who)
        pix_state = await http.call(request, 'squad1', 'GET', f'/internal/v1/clientes/{who}/pix-credito-status', client_id=who, technical=True) if body.forma_pagamento == 'CARTAO_CREDITO' else None

        value = cents(body.valor)
        require(0 < value <= MAX_MONEY, 422, 'VALOR_INVALIDO', 'Informe valor positivo, dentro do limite permitido.')
        require(identified['id_conta_destino'] == body.id_conta_destino_confirmada, 409, 'DESTINO_ALTERADO', 'Confira novamente o destinatário.')
        require(identified['destinatario']['id_cliente'] != who, 422, 'MESMO_TITULAR', 'Não é permitido enviar Pix para o próprio titular.')
        require(body.id_conta_origem != body.id_conta_destino_confirmada, 422, 'MESMA_CONTA', 'Escolha uma conta de destino diferente.')
        with db.transaction() as conn:
            key = one(conn, 'SELECT * FROM chaves_pix WHERE id_chave_pix=? AND ativa=1', (identified['id_chave_pix'],))
            require(key and key['id_conta'] == body.id_conta_destino_confirmada and key['valor_chave'] == body.chave_pix_destino, 409, 'DESTINO_ALTERADO', 'Confira novamente o destinatário.')
            source = operations.account(conn, body.id_conta_origem, who, True)
            destination = operations.account(conn, key['id_conta'], identified['destinatario']['id_cliente'], True)
            require(destination['id_cliente'] != who, 422, 'MESMO_TITULAR', 'Não é permitido enviar Pix para o próprio titular.')
            require(destination['saldo_atual'] + value <= MAX_MONEY, 422, 'LIMITE_MONETARIO', 'O saldo de destino ultrapassaria o limite do modelo.')
            e2e = str(uuid4())
            destination_balance = destination['saldo_atual'] + value
            own_key = one(conn, 'SELECT valor_chave FROM chaves_pix WHERE id_conta=? AND ativa=1 ORDER BY id_chave_pix LIMIT 1', (source['id_conta'],))
            if body.forma_pagamento == 'CARTAO_CREDITO':
                require(pix_state['autorizado'], 403, 'CREDITO_NO_PIX_NAO_AUTORIZADO', 'Autorize ofertas de crédito no Pix (Res. BCB nº 603) em Preferências de Ofertas para usar o cartão no Pix.')
                if pix_state['em_carencia']:
                    release_br = '/'.join(reversed(pix_state['carencia_ate'][:10].split('-')))
                    raise BusinessError(403, 'CARENCIA_24H_ATIVA', f'Carência obrigatória de 24 horas ativa (Res. BCB nº 603). O cartão de crédito no Pix será liberado em {release_br}.')
                if body.id_cartao is not None:
                    card = one(conn, 'SELECT * FROM cartoes_credito WHERE id_cartao=?', (body.id_cartao,))
                    require(card, 404, 'CARTAO_AUSENTE', 'Cartão de crédito não encontrado.')
                    require(card['id_cliente'] == who, 403, 'TITULAR_DIVERGENTE', 'O cartão não pertence ao cliente selecionado.')
                else:
                    card = one(conn, "SELECT * FROM cartoes_credito WHERE id_cliente=? AND status_cartao='ATIVO' ORDER BY id_cartao LIMIT 1", (who,))
                    require(card, 404, 'CARTAO_AUSENTE', 'Nenhum cartão de crédito ativo encontrado para este cliente.')
                require(card['status_cartao'] == 'ATIVO', 409, 'CARTAO_INATIVO', 'O cartão de crédito não está ativo.')
                require(card['limite_disponivel'] >= value, 422, 'LIMITE_CARTAO_INSUFICIENTE', 'Limite disponível no cartão insuficiente; nenhum Pix foi feito.')
                new_limit = card['limite_disponivel'] - value
                conn.execute('UPDATE cartoes_credito SET limite_disponivel=? WHERE id_cartao=?', (new_limit, card['id_cartao']))
                conn.execute('UPDATE contas SET saldo_atual=? WHERE id_conta=?', (destination_balance, destination['id_conta']))
                credit = db.ledger(conn, destination['id_conta'], 'PIX_RECEBIDO', 'CREDITO', value, destination_balance, e2e, own_key['valor_chave'] if own_key else None)
                now_iso = stamp()
                ev_id = str(uuid4())
                ret_ate = five_years_later(now_iso)
                digest = authorization_hash({'evidencia_id': ev_id, 'codigo_e2e_pix': e2e, 'id_cliente_pagador': who, 'id_cartao': card['id_cartao'], 'valor_original': value, 'criado_em': now_iso, 'retencao_ate': ret_ate})
                conn.execute(
                    """INSERT INTO operacoes_pix_credito
                       (codigo_e2e_pix,id_cliente_pagador,id_conta_origem,id_cartao,id_cliente_recebedor,id_conta_destino,valor_original,valor_devolvido,status_credito,criado_em,evidencia_id,retencao_ate,hash_sha256)
                       VALUES(?,?,?,?,?,?,?,0,'ATIVO',?,?,?,?)""",
                    (e2e, who, source['id_conta'], card['id_cartao'], destination['id_cliente'], destination['id_conta'], value, now_iso, ev_id, ret_ate, digest),
                )
                op_row = one(conn, 'SELECT * FROM operacoes_pix_credito WHERE codigo_e2e_pix=?', (e2e,))
                updated_card = one(conn, 'SELECT * FROM cartoes_credito WHERE id_cartao=?', (card['id_cartao'],))
                return ms_response(request, {'codigo_e2e_pix': e2e, 'forma_pagamento': 'CARTAO_CREDITO', 'debito': None, 'credito': dto(credit), 'saldo_origem': reais(source['saldo_atual']), 'cartao': dto(updated_card), 'operacao_pix_credito': dto(op_row)}, 201)
            require(source['saldo_atual'] >= value, 422, 'SALDO_INSUFICIENTE', 'Saldo insuficiente; nenhum Pix foi feito.')
            source_balance = source['saldo_atual'] - value
            conn.execute('UPDATE contas SET saldo_atual=? WHERE id_conta=?', (source_balance, source['id_conta']))
            conn.execute('UPDATE contas SET saldo_atual=? WHERE id_conta=?', (destination_balance, destination['id_conta']))
            debit = db.ledger(conn, source['id_conta'], 'PIX_ENVIADO', 'DEBITO', value, source_balance, e2e, body.chave_pix_destino)
            credit = db.ledger(conn, destination['id_conta'], 'PIX_RECEBIDO', 'CREDITO', value, destination_balance, e2e, own_key['valor_chave'] if own_key else None)
        return ms_response(request, {'codigo_e2e_pix': e2e, 'forma_pagamento': 'SALDO_CONTA', 'debito': dto(debit), 'credito': dto(credit), 'saldo_origem': reais(source_balance)}, 201)

    @app.get('/api/v1/clientes/{id_cliente}/pix-credito')
    def list_pix_credit(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        return ms_response(request, operations.list_pix_credit_operations(id_cliente))

    @app.post('/api/v1/pix/devolucoes')
    async def refund_pix_credit(request: Request, body: m.PixCreditRefundInput):
        who = validate_client_header(request)
        check = operations.validate_pix_credit_refund(who, body)
        spi = await http.call(request, 'squad5', 'POST', '/external/spi/v1/pix/devolucoes', {'codigo_e2e_pix': body.codigo_e2e_pix, 'valor': check['valor_devolucao'], 'motivo': body.motivo}, client_id=who)
        return ms_response(request, operations.execute_pix_credit_refund(who, body, spi), 200)

    @app.get('/api/v1/clientes/{id_cliente}/cartoes')
    def cards(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        return ms_response(request, operations.products(id_cliente, 'cartoes'))

    @app.get('/api/v1/clientes/{id_cliente}/fgts')
    async def fgts(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        await http.call(request, 'squad1', 'GET', f'/internal/v1/clientes/{id_cliente}/autorizacoes/CAIXA_FGTS/exigir', client_id=id_cliente, technical=True)
        return ms_response(request, await http.call(request, 'squad5', 'GET', f'/external/caixa/v1/fgts/{id_cliente}', client_id=id_cliente))

    @app.get('/external/caixa/v1/fgts/{id_cliente}')
    def external_caixa_fgts(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        return ms_response(request, operations.fgts(id_cliente))

    @app.post('/external/caixa/v1/fgts/{id_cliente}/bloquear')
    def external_caixa_fgts_block(request: Request, id_cliente: m.Id, body: m.CaixaFgtsBlockInput):
        validate_client_header(request, id_cliente)
        return ms_response(request, operations.block_caixa_fgts(id_cliente, body.valor_bloqueio), 200)

    @app.get('/api/v1/clientes/{id_cliente}/restituicao-ir')
    async def tax_refund(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        await http.call(request, 'squad1', 'GET', f'/internal/v1/clientes/{id_cliente}/autorizacoes/RECEITA_IRPF/exigir', client_id=id_cliente, technical=True)
        return ms_response(request, await http.call(request, 'squad5', 'GET', f'/external/receita/v1/irpf/{id_cliente}', client_id=id_cliente))

    @app.get('/external/receita/v1/irpf/{id_cliente}')
    def external_receita_irpf(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        return ms_response(request, operations.tax_refund(id_cliente))

    @app.post('/external/spi/v1/pix/devolucoes')
    def external_spi_refund(request: Request, body: m.SpiPixRefundInput):
        validate_client_header(request)
        return ms_response(request, operations.external_spi_refund(body))

    @app.get('/api/v1/modalidades-emprestimo')
    def list_loan_modalities(request: Request):
        validate_client_header(request)
        return ms_response(request, operations.catalog_loan_modalities())

    @app.get('/api/v1/clientes/{id_cliente}/modalidades-emprestimo/{codigo}/elegibilidade')
    async def loan_modality_eligibility(request: Request, id_cliente: m.Id, codigo: str):
        validate_client_header(request, id_cliente)
        operations.get_modality(codigo)
        if codigo == 'SAQUE_FGTS':
            await http.call(request, 'squad1', 'GET', f'/internal/v1/clientes/{id_cliente}/autorizacoes/CAIXA_FGTS/exigir', client_id=id_cliente, technical=True)
            fgts_data = await http.call(request, 'squad5', 'GET', f'/api/v1/clientes/{id_cliente}/fgts', client_id=id_cliente)
            return ms_response(request, operations.loan_modality_eligibility(codigo, fgts_data=fgts_data))
        if codigo == 'ANTECIPACAO_CREDITO':
            await http.call(request, 'squad1', 'GET', f'/internal/v1/clientes/{id_cliente}/autorizacoes/RECEITA_IRPF/exigir', client_id=id_cliente, technical=True)
            try:
                prof = await http.call(request, 'squad5', 'GET', f'/api/v1/clientes/{id_cliente}/dados-profissionais', client_id=id_cliente)
            except BusinessError as exc:
                if exc.code == 'DADOS_PROFISSIONAIS_AUSENTES':
                    prof = None
                else:
                    raise
            ir_data = await http.call(request, 'squad5', 'GET', f'/api/v1/clientes/{id_cliente}/restituicao-ir', client_id=id_cliente)
            return ms_response(request, operations.loan_modality_eligibility(codigo, prof=prof, ir_data=ir_data))
        try:
            prof = await http.call(request, 'squad5', 'GET', f'/api/v1/clientes/{id_cliente}/dados-profissionais', client_id=id_cliente)
        except BusinessError as exc:
            if exc.code == 'DADOS_PROFISSIONAIS_AUSENTES':
                prof = None
            else:
                raise
        return ms_response(request, operations.loan_modality_eligibility(codigo, prof=prof))

    @app.get('/api/v1/clientes/{id_cliente}/emprestimos')
    def loans(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        return ms_response(request, operations.products(id_cliente, 'emprestimos'))

    @app.get('/api/v1/emprestimos/{id_emprestimo}/parcelas')
    def installments(request: Request, id_emprestimo: m.Id):
        return ms_response(request, operations.installments(id_emprestimo, validate_client_header(request)))

    @app.post('/api/v1/clientes/{id_cliente}/saque-fgts/simular')
    async def fgts_simulate(request: Request, id_cliente: m.Id, body: m.SaqueFgtsSimulateInput):
        validate_client_header(request, id_cliente)
        await http.call(request, 'squad1', 'GET', f'/internal/v1/clientes/{id_cliente}/autorizacoes/CAIXA_FGTS/exigir', client_id=id_cliente, technical=True)
        fgts_data = await http.call(request, 'squad5', 'GET', f'/api/v1/clientes/{id_cliente}/fgts', client_id=id_cliente)
        calculate_saque_fgts(body.valor_solicitado, body.quantidade_parcelas, fgts_data)
        painel_sim = await http.call(
            request,
            'squad3',
            'POST',
            f'/api/v1/capacidades/painel-dividas/{id_cliente}/simular',
            {'codigo_modalidade': FGTS_CODIGO, 'valor_solicitado': body.valor_solicitado, 'quantidade_parcelas': body.quantidade_parcelas, 'consumidor': 'MOTOR_CREDITO_FGTS'},
            client_id=id_cliente,
        )
        return ms_response(request, simulate_saque_fgts(body, fgts_data, painel_sim))

    @app.post('/api/v1/clientes/{id_cliente}/saque-fgts/contratar', status_code=201)
    async def fgts_contract(request: Request, id_cliente: m.Id, body: m.SaqueFgtsContractInput):
        validate_client_header(request, id_cliente)
        await http.call(request, 'squad1', 'GET', f'/internal/v1/clientes/{id_cliente}/autorizacoes/CAIXA_FGTS/exigir', client_id=id_cliente, technical=True)
        operations.validate_active_account(id_cliente, body.id_conta_destino)
        fgts_data = await http.call(request, 'squad5', 'GET', f'/api/v1/clientes/{id_cliente}/fgts', client_id=id_cliente)
        calc = calculate_saque_fgts(body.valor_solicitado, body.quantidade_parcelas, fgts_data)
        painel_sim = await http.call(
            request,
            'squad3',
            'POST',
            f'/api/v1/capacidades/painel-dividas/{id_cliente}/simular',
            {'codigo_modalidade': FGTS_CODIGO, 'valor_solicitado': body.valor_solicitado, 'quantidade_parcelas': body.quantidade_parcelas, 'consumidor': 'MOTOR_CREDITO_FGTS'},
            client_id=id_cliente,
        )
        bloqueio = await http.call(
            request,
            'squad5',
            'POST',
            f'/external/caixa/v1/fgts/{id_cliente}/bloquear',
            {'valor_bloqueio': calc['resumo']['valor_total_bloqueio_fgts']},
            client_id=id_cliente,
        )
        return ms_response(request, contract_saque_fgts(operations, id_cliente, body, calc, bloqueio, painel_sim), 201)

    @app.post('/api/v1/clientes/{id_cliente}/financiamento-veiculos/simular')
    async def veiculos_simulate(request: Request, id_cliente: m.Id, body: VeiculosSimulateInput):
        validate_client_header(request, id_cliente)
        calc = calculate_veiculos(body.valor_bem, body.valor_entrada, body.quantidade_parcelas)
        painel_sim = await http.call(
            request,
            'squad3',
            'POST',
            f'/api/v1/capacidades/painel-dividas/{id_cliente}/simular',
            {'codigo_modalidade': VEIC_CODIGO, 'valor_solicitado': calc['resumo']['valor_financiado'], 'quantidade_parcelas': body.quantidade_parcelas, 'consumidor': 'MOTOR_CREDITO_VEICULOS'},
            client_id=id_cliente,
        )
        sim_painel = painel_sim['simulacao']
        high_alert = any(a.get('severidade') == 'ALTA' for a in painel_sim.get('alertas_risco', []))
        blocked = sim_painel['recomendacao'] == 'BLOQUEADO_RISCO' or high_alert
        motivo_bloqueio = (
            f"Contratação bloqueada por risco/inadimplência (comprometimento projetado {sim_painel['comprometimento_projetado_pct']}% · parcela máxima segura: R$ {sim_painel['parcela_maxima_segura']})."
            if blocked else None
        )
        return ms_response(request, {
            'simulacao_veiculos': calc['resumo'],
            'painel_dividas': painel_sim,
            'alertas_risco': painel_sim.get('alertas_risco', []),
            'pode_contratar': not blocked,
            'motivo_bloqueio': motivo_bloqueio,
            'ciencia_formal_obrigatoria': True,
        })

    @app.post('/api/v1/clientes/{id_cliente}/financiamento-veiculos/contratar', status_code=201)
    async def veiculos_contract(request: Request, id_cliente: m.Id, body: VeiculosContractInput):
        validate_client_header(request, id_cliente)
        operations.validate_active_account(id_cliente, body.id_conta_destino)
        calc = calculate_veiculos(body.valor_bem, body.valor_entrada, body.quantidade_parcelas)
        painel_sim = await http.call(
            request,
            'squad3',
            'POST',
            f'/api/v1/capacidades/painel-dividas/{id_cliente}/simular',
            {'codigo_modalidade': VEIC_CODIGO, 'valor_solicitado': calc['resumo']['valor_financiado'], 'quantidade_parcelas': body.quantidade_parcelas, 'consumidor': 'MOTOR_CREDITO_VEICULOS'},
            client_id=id_cliente,
        )
        sim_painel = painel_sim['simulacao']
        high_alert = any(a.get('severidade') == 'ALTA' for a in painel_sim.get('alertas_risco', []))
        require(
            sim_painel['recomendacao'] != 'BLOQUEADO_RISCO' and not high_alert,
            422,
            'RISCO_COMPROMETIMENTO_EXCEDIDO',
            f"Financiamento recusado por política de prevenção ao superendividamento (comprometimento projetado {sim_painel['comprometimento_projetado_pct']}% · parcela máxima segura: R$ {sim_painel['parcela_maxima_segura']}).",
        )
        return ms_response(request, contract_veiculos(operations, id_cliente, body, calc, painel_sim), 201)

    return app
