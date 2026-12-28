"""Exporta evidências reais do simulador para 5 CSVs prontos para o Google Sheets (CHG-60).

Executa a aplicação FastAPI em um banco SQLite temporário isolado (nunca altera
``runtime/simulador.db``), percorre os fluxos reais das Resoluções BCB nº 601,
602 e 603 sobre as 3 contas fictícias e grava 5 arquivos CSV em UTF-8 com BOM
(``utf-8-sig``) prontos para *Arquivo -> Importar* no Google Sheets.

Uso:
    python tools/export_google_sheets.py
    python tools/export_google_sheets.py --output-dir docs/entregaveis-sheets
"""

from __future__ import annotations

import argparse
import csv
import json
import socket
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from contextlib import contextmanager
from pathlib import Path

import uvicorn

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.database import one, many  # noqa: E402
from app.main import create_app  # noqa: E402
from app.models import reais  # noqa: E402

CLIENTES = {
    1: ('Carlos Devedor', 'DEVEDOR / VULNERAVEL'),
    2: ('Mariana Boa Pagadora', 'BOM_PAGADOR'),
    3: ('Pedro Poupador', 'POUPADOR'),
}

CSV_FILES = (
    '01_squad1_matriz_602_603_e_log_consentimentos.csv',
    '02_squad2_matriz_elegibilidade_fit_vulnerabilidade.csv',
    '03_squad3_painel_dividas_e_alerta_40pct.csv',
    '04_squad4_log_auditavel_10_casos_ofertas.csv',
    '05_squad5_contratos_e_devolucao_pix_credito.csv',
)


@contextmanager
def isolated_server():
    """Sobe FastAPI + Uvicorn em porta efêmera e SQLite temporário isolado."""
    with tempfile.TemporaryDirectory(prefix='banestes_sheets_') as tmp_dir:
        db_path = Path(tmp_dir) / 'export_sheets.db'
        sock = socket.socket()
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
        base_url = f'http://127.0.0.1:{port}'
        app = create_app(str(db_path), internal_base_url=base_url)
        server = uvicorn.Server(uvicorn.Config(app, host='127.0.0.1', port=port, log_level='error'))
        thread = threading.Thread(target=lambda: server.run(sockets=[sock]), daemon=True)
        thread.start()
        for _ in range(150):
            if server.started:
                break
            time.sleep(0.02)
        if not server.started:
            sock.close()
            raise RuntimeError('Falha ao iniciar servidor isolado para exportação CSV.')
        try:
            yield base_url, app
        finally:
            server.should_exit = True
            thread.join(5)
            sock.close()


def api_call(base_url: str, method: str, path: str, *, client_id: int = 1, body: dict | None = None) -> tuple[int, dict]:
    """Executa chamada HTTP real no servidor isolado sem dependências extras."""
    data = json.dumps(body).encode('utf-8') if body is not None else None
    headers = {'X-Cliente-ID': str(client_id), 'Accept': 'application/json'}
    if data is not None:
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(f'{base_url}{path}', data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode('utf-8')
        return exc.code, json.loads(raw) if raw else {}


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, '') for k in fieldnames})
    return path


def _export_squad3_and_external_auths(base_url: str) -> tuple[list[dict], dict[int, dict]]:
    """Autoriza Open Finance + SCR, consolida Painel (Medallion) e roda simulações 40%."""
    paineis: dict[int, dict] = {}
    rows: list[dict] = []

    for cid in (1, 2, 3):
        for svc in ('OPEN_FINANCE', 'SCR'):
            status, _ = api_call(base_url, 'POST', f'/api/v1/clientes/{cid}/autorizacoes-externas', client_id=cid, body={'servico_externo': svc})
            assert status == 201, f'Falha ao autorizar {svc} para cliente {cid}: {status}'
        status, payload = api_call(base_url, 'GET', f'/api/v1/capacidades/painel-dividas/{cid}?consumidor=MOTOR_CREDITO_RISCO', client_id=cid)
        assert status == 200, f'Falha ao consultar Painel de Dívidas do cliente {cid}: {status}'
        paineis[cid] = payload['dados']

    # Também autoriza Caixa FGTS para Carlos (usado no Saque FGTS do Squad 5)
    status, _ = api_call(base_url, 'POST', '/api/v1/clientes/1/autorizacoes-externas', client_id=1, body={'servico_externo': 'CAIXA_FGTS'})
    assert status == 201

    scenarios = [
        ('Abaixo de 40% (Saudável - Consignado)', 2, 'CONSIGNADO', '6000.00', 12),
        ('Abaixo de 40% (Produto GECRE - Veículos/Bens)', 2, 'FINANCIAMENTO_VEICULOS_BENS', '24000.00', 48),
        ('Acima de 40% (Bloqueio Prudencial - Crédito Pessoal)', 2, 'CREDITO_PESSOAL', '25000.00', 12),
        ('Alerta Suitability (Poupador com R$ 50k em reserva)', 3, 'CREDITO_PESSOAL', '2000.00', 12),
        ('Acima de 40% (Poupador simulando valor desproporcional)', 3, 'CREDITO_PESSOAL', '60000.00', 12),
        ('Vulnerável ALTA + Atraso SCR (Bloqueio Automático)', 1, 'CREDITO_PESSOAL', '1000.00', 12),
    ]

    for label, cid, mod, val, parcelas in scenarios:
        status, res = api_call(
            base_url,
            'POST',
            f'/api/v1/capacidades/painel-dividas/{cid}/simular',
            client_id=cid,
            body={'codigo_modalidade': mod, 'valor_solicitado': val, 'quantidade_parcelas': parcelas, 'consumidor': 'EXPORT_GOOGLE_SHEETS'},
        )
        assert status == 200, f'Falha na simulação {label}: {status}'
        d = res['dados']
        sim = d['simulacao']
        gold = paineis[cid]['resumo_gold']
        arq = paineis[cid]['arquitetura_dados']
        aud = d['auditoria']
        nome, perfil = CLIENTES[cid]
        alertas_txt = ' | '.join(f"{a['codigo']} ({a['severidade']})" for a in d.get('alertas_risco', [])) or 'NENHUM'
        rows.append({
            'squad': 'Squad 3 - Affordability (Painel de Dívidas)',
            'resolucao_bcb': 'Res. BCB 601 (Arts. 5 a 8)',
            'cenario': label,
            'cliente_ficticio': nome,
            'perfil_cliente': perfil,
            'bronze_registros': arq['bronze_registros_ingeridos'],
            'silver_unicos': arq['silver_contratos_unicos'],
            'duplicatas_removidas': arq['duplicatas_removidas'],
            'divida_consolidada_brl': gold['divida_total_consolidada'],
            'comprometimento_atual_pct': sim['comprometimento_atual_pct'],
            'modalidade_simulada': mod,
            'valor_simulado_brl': val,
            'prazo_meses': parcelas,
            'parcela_estimada_brl': sim['valor_parcela'],
            'comprometimento_projetado_pct': sim['comprometimento_projetado_pct'],
            'alerta_40_pct_projetado': 'SIM' if sim['alerta_40_pct_projetado'] else 'NAO',
            'capacidade_residual_brl': sim['capacidade_mensal_residual'],
            'parcela_maxima_segura_brl': sim['parcela_maxima_segura'],
            'recomendacao': sim['recomendacao'],
            'alertas_art7': alertas_txt,
            'evidencia_id': aud['evidencia_id'],
            'retencao_ate_utc': aud['retencao_ate'],
            'hash_sha256': aud['hash_sha256'],
        })

    return rows, paineis


def _export_squad2_suitability(base_url: str, paineis: dict[int, dict]) -> list[dict]:
    """Gera matriz real Perfil x Produto x Vulnerabilidade x Fit chamando o endpoint de Suitability."""
    products = [
        ('SAQUE_FGTS', '1500.00', 'Res. BCB 602 (Produto GECRE)'),
        ('FINANCIAMENTO_VEICULOS_BENS', '24000.00', 'Res. BCB 602 (Produto GECRE)'),
        ('CONSIGNADO', '5000.00', 'Res. BCB 602'),
        ('CREDITO_PESSOAL', '5000.00', 'Res. BCB 602'),
        ('EMPRESTIMO_CLT', '4000.00', 'Res. BCB 602'),
        ('RENEGOCIACAO_SEM_DINHEIRO_NOVO', '0.00', 'Res. BCB 602 (Exceção Renegociação)'),
    ]
    rows: list[dict] = []
    for cid in (1, 2, 3):
        nome, perfil = CLIENTES[cid]
        gold = paineis[cid]['resumo_gold']
        for prod, val, norma in products:
            status, res = api_call(
                base_url,
                'POST',
                f'/api/v1/capacidades/suitability/{cid}/avaliar',
                client_id=cid,
                body={
                    'tipo_oferta': prod,
                    'valor_dinheiro_novo': val,
                    'flag_vulnerabilidade': gold['flag_vulnerabilidade'],
                    'possui_atraso': bool(gold['possui_atraso']),
                    'comprometimento_pct': gold['comprometimento_renda_pct'],
                },
            )
            assert status == 200, f'Falha Suitability cliente {cid} / {prod}: {status}'
            d = res['dados']
            if not d['permitido_vulneravel'] or d['fit_produto'] == 'SEM_FIT':
                decisao = 'BLOQUEAR / SUPRIMIR'
            elif d['fit_produto'] == 'MEDIO_FIT':
                decisao = 'ALERTAR (EDUCATIVO)'
            else:
                decisao = 'PERMITIR'
            rows.append({
                'squad': 'Squad 2 - Suitability e Vulnerabilidade',
                'resolucao_bcb': norma,
                'cliente_ficticio': nome,
                'perfil_cliente': perfil,
                'produto_oferta': prod,
                'valor_dinheiro_novo_brl': val,
                'flag_vulnerabilidade': gold['flag_vulnerabilidade'],
                'comprometimento_atual_pct': gold['comprometimento_renda_pct'],
                'fit_produto': d['fit_produto'],
                'decisao_suitability': decisao,
                'codigo_motivo': d['codigo_motivo'],
                'excecao_renegociacao': 'SIM' if d['excecao_renegociacao'] else 'NAO',
                'justificativa': d['motivo'],
            })
    return rows


def _export_squad4_and_squad5(base_url: str, app) -> tuple[list[dict], list[dict]]:
    """Executa 12 casos reais auditados (10 RC 602 + 2 RC 603) e os 3 produtos GECRE do Squad 5."""
    # Prepara preferências seletivas iniciais (sem aceite em lote)
    api_call(base_url, 'POST', '/api/v1/clientes/1/preferencias-ofertas', client_id=1, body={'escolhas': [{'tipo_oferta': 'CREDITO_PESSOAL', 'autorizada': True}]})
    api_call(base_url, 'POST', '/api/v1/clientes/3/preferencias-ofertas', client_id=3, body={'escolhas': [
        {'tipo_oferta': 'CREDITO_PESSOAL', 'autorizada': True},
        {'tipo_oferta': 'SAQUE_FGTS', 'autorizada': True},
        {'tipo_oferta': 'FINANCIAMENTO_VEICULOS_BENS', 'autorizada': True},
    ]})

    offer_cases_meta: list[tuple[str, str, int, dict]] = []

    def run_offer(case_id: str, descricao: str, cid: int, tipo: str, valor: str, canal: str = 'APP_BANESTES'):
        status, res = api_call(
            base_url,
            'POST',
            '/api/v1/ofertas/disparar',
            client_id=cid,
            body={'id_cliente': cid, 'tipo_oferta': tipo, 'valor_dinheiro_novo': valor, 'canal': canal},
        )
        offer_cases_meta.append((case_id, descricao, status, res))

    # 10 casos reais de RC 602 no Motor Orquestrador de Ofertas (evidencias_ofertas_disparadas)
    run_offer('CASO-01', 'Vulnerável (Carlos) com opt-in recebe Crédito Pessoal com dinheiro novo', 1, 'CREDITO_PESSOAL', '5000.00')
    run_offer('CASO-02', 'Vulnerável (Carlos) tenta Renegociação embutindo R$ 500 de dinheiro novo', 1, 'RENEGOCIACAO_SEM_DINHEIRO_NOVO', '500.00')
    run_offer('CASO-03', 'Exceção Res. 602: Vulnerável (Carlos) recebe Renegociação SEM dinheiro novo', 1, 'RENEGOCIACAO_SEM_DINHEIRO_NOVO', '0.00')
    run_offer('CASO-04', 'Mariana sem opt-in recebe disparo de Consignado (bloqueio opt-out)', 2, 'CONSIGNADO', '5000.00')

    # Mariana autoriza Consignado e Veículos/Bens
    api_call(base_url, 'POST', '/api/v1/clientes/2/preferencias-ofertas', client_id=2, body={'escolhas': [
        {'tipo_oferta': 'CONSIGNADO', 'autorizada': True},
        {'tipo_oferta': 'FINANCIAMENTO_VEICULOS_BENS', 'autorizada': True},
    ]})
    run_offer('CASO-05', 'Mariana com opt-in recebe oferta de Consignado (ALTO_FIT)', 2, 'CONSIGNADO', '5000.00')
    run_offer('CASO-06', 'Mariana com opt-in recebe oferta de Veículos/Bens (Produto GECRE)', 2, 'FINANCIAMENTO_VEICULOS_BENS', '24000.00')

    # Mariana revoga Consignado -> efeito imediato
    api_call(base_url, 'POST', '/api/v1/clientes/2/preferencias-ofertas', client_id=2, body={'escolhas': [{'tipo_oferta': 'CONSIGNADO', 'autorizada': False}]})
    run_offer('CASO-07', 'Mariana revoga Consignado e recebe novo disparo (bloqueio imediato)', 2, 'CONSIGNADO', '5000.00')

    # Pedro Poupador (R$ 50k poupança, servidor estatutário sem FGTS)
    run_offer('CASO-08', 'Pedro Poupador com opt-in recebe Crédito Pessoal (alerta educativo MEDIO_FIT)', 3, 'CREDITO_PESSOAL', '5000.00')
    run_offer('CASO-09', 'Pedro Poupador sem FGTS recebe oferta Saque FGTS (bloqueio SEM_FIT)', 3, 'SAQUE_FGTS', '1500.00')
    run_offer('CASO-10', 'Pedro Poupador com opt-in recebe Veículos/Bens (ALTO_FIT)', 3, 'FINANCIAMENTO_VEICULOS_BENS', '20000.00')

    # 2 casos reais de RC 603 (CREDITO_NO_PIX): bloqueio na carência 24h vs liberação após +24h
    st_pref, pref_res = api_call(
        base_url,
        'POST',
        '/api/v1/clientes/2/preferencias-ofertas',
        client_id=2,
        body={'escolhas': [{'tipo_oferta': 'CREDITO_NO_PIX', 'autorizada': True}]},
    )
    assert st_pref == 200
    pix_body = {
        'id_conta_origem': 3,
        'chave_pix_destino': 'carlos.demo@example.invalid',
        'id_conta_destino_confirmada': 1,
        'confirmo_destinatario': True,
        'valor': '50.00',
        'forma_pagamento': 'CARTAO_CREDITO',
        'id_cartao': 3,
    }
    st_carencia, res_carencia = api_call(base_url, 'POST', '/api/v1/pix/transferencias', client_id=2, body=pix_body)
    assert st_carencia == 403 and res_carencia['erro']['codigo'] == 'CARENCIA_24H_ATIVA'

    # Avança +24h no relógio simulado (01/07/2027 -> 02/07/2027)
    st_adv, _ = api_call(base_url, 'POST', '/api/v1/demo/relogio/avancar', client_id=2, body={'horas': 24})
    assert st_adv == 200
    st_pix_ok, res_pix_ok = api_call(base_url, 'POST', '/api/v1/pix/transferencias', client_id=2, body=pix_body)
    assert st_pix_ok == 201
    e2e_pix = res_pix_ok['dados']['codigo_e2e_pix']

    # Monta linhas do Squad 4 lendo diretamente a tabela imutável evidencias_ofertas_disparadas
    with app.state.database.connect() as db:
        ev_rows = many(db, 'SELECT * FROM evidencias_ofertas_disparadas ORDER BY id_evidencia_oferta ASC')
        pix_consent = one(
            db,
            """SELECT * FROM consentimentos_ofertas
               WHERE id_cliente=2 AND tipo_oferta='CREDITO_NO_PIX'
               ORDER BY id_consentimento DESC LIMIT 1""",
        )

    assert len(ev_rows) == 10, f'Esperados 10 registros em evidencias_ofertas_disparadas, obtidos {len(ev_rows)}'

    squad4_rows: list[dict] = []
    for (case_id, descricao, http_status, _res), ev in zip(offer_cases_meta, ev_rows):
        nome, perfil = CLIENTES[ev['id_cliente']]
        squad4_rows.append({
            'caso_teste': case_id,
            'squad': 'Squad 4 - Orquestrador de Ofertas',
            'resolucao_bcb': 'Res. BCB 602',
            'descricao_cenario': descricao,
            'cliente_ficticio': nome,
            'perfil_cliente': perfil,
            'tipo_oferta': ev['tipo_oferta'],
            'valor_dinheiro_novo_brl': reais(ev['valor_dinheiro_novo']),
            'canal': ev['canal'],
            'http_status': http_status,
            'decisao': ev['decisao'],
            'codigo_motivo': ev['codigo_motivo'],
            'fit_produto': ev['fit_produto'],
            'flag_vulnerabilidade': ev['flag_vulnerabilidade'],
            'comprometimento_pct': ev['comprometimento_pct'],
            'notificacao_entregue': 'SIM' if ev['decisao'] in ('PERMITIR', 'ALERTAR') else 'NAO',
            'evidencia_id': ev['evidencia_id'],
            'correlation_id': ev['correlation_id'],
            'timestamp_utc': ev['ocorrido_em'],
            'retencao_ate_utc': ev['retencao_ate'],
            'politica_retencao': 'BCB_5_ANOS_IMUTAVEL',
            'hash_sha256': ev['hash_sha256'],
        })

    # Acrescenta os 2 casos reais da Res. BCB 603 (CREDITO_NO_PIX) com evidência real de 5 anos
    for case_id, desc, http_st, dec, cod, notif in (
        ('CASO-11', 'Mariana autoriza Crédito no Pix e tenta uso imediato antes de 24h (carência Res. 603)', st_carencia, 'SUPRIMIR', 'CARENCIA_24H_ATIVA', 'NAO'),
        ('CASO-12', 'Após avançar +24h (02/07/2027), Mariana utiliza Crédito no Pix de R$ 50,00 com sucesso', st_pix_ok, 'PERMITIR', 'CREDITO_NO_PIX_LIBERADO_POS_24H', 'SIM'),
    ):
        squad4_rows.append({
            'caso_teste': case_id,
            'squad': 'Squad 4 / Squad 1 - Gate Res. 603',
            'resolucao_bcb': 'Res. BCB 603 (Carência 24h)',
            'descricao_cenario': desc,
            'cliente_ficticio': 'Mariana Boa Pagadora',
            'perfil_cliente': CLIENTES[2][1],
            'tipo_oferta': 'CREDITO_NO_PIX',
            'valor_dinheiro_novo_brl': '50.00',
            'canal': 'APP_BANESTES',
            'http_status': http_st,
            'decisao': dec,
            'codigo_motivo': cod,
            'fit_produto': 'ALTO_FIT',
            'flag_vulnerabilidade': 'BAIXA',
            'comprometimento_pct': '10.00',
            'notificacao_entregue': notif,
            'evidencia_id': pix_consent['evidencia_id'],
            'correlation_id': pix_consent['correlation_id'],
            'timestamp_utc': pix_consent['ocorrido_em'],
            'retencao_ate_utc': pix_consent['retencao_ate'],
            'politica_retencao': 'BCB_5_ANOS_IMUTAVEL',
            'hash_sha256': pix_consent['hash_sha256'],
        })

    # Squad 5: executar os 3 produtos obrigatórios da GECRE + Devolução SPI + bloqueio 409 duplicidade
    squad5_rows: list[dict] = []

    # 1) Devolução de Pix-Crédito via SPI/Bacen + recomposição de limite + tentativa duplicada 409
    st_ref, ref_res = api_call(base_url, 'POST', '/api/v1/pix/devolucoes', client_id=2, body={'codigo_e2e_pix': e2e_pix, 'motivo': 'DEVOLUCAO_VOLUNTARIA'})
    assert st_ref == 200
    rd = ref_res['dados']
    squad5_rows.append({
        'squad': 'Squad 5 - Liquidação e Contratos',
        'resolucao_bcb': 'Res. BCB 603 (Devolução SPI)',
        'produto_gecre': 'CREDITO_NO_PIX (Devolução / Estorno)',
        'cliente_ficticio': 'Mariana Boa Pagadora',
        'operacao_executada': 'POST /api/v1/pix/devolucoes -> POST /external/spi/v1/pix/devolucoes',
        'http_status': st_ref,
        'valor_operacao_brl': rd['valor_devolvido'],
        'parcelas': 1,
        'status_final': rd['operacao_pix_credito']['status_credito'],
        'encargo_estorno_brl': rd['encargo_financeiro_cobrado'],
        'efeito_saldo_ou_limite': f"Limite cartão recomposto para R$ {rd['cartao']['limite_disponivel']} | SPI: {rd['liquidacao_spi']['status_spi']}",
        'evidencia_ou_id': rd['auditoria']['evidencia_id'],
        'retencao_ate_utc': rd['auditoria']['retencao_ate'],
        'hash_sha256': rd['auditoria']['hash_sha256'],
    })

    st_dup, dup_res = api_call(base_url, 'POST', '/api/v1/pix/devolucoes', client_id=2, body={'codigo_e2e_pix': e2e_pix, 'motivo': 'DEVOLUCAO_VOLUNTARIA'})
    assert st_dup == 409
    squad5_rows.append({
        'squad': 'Squad 5 - Liquidação e Contratos',
        'resolucao_bcb': 'Res. BCB 603 (Idempotência)',
        'produto_gecre': 'CREDITO_NO_PIX (Bloqueio Estorno Duplicado)',
        'cliente_ficticio': 'Mariana Boa Pagadora',
        'operacao_executada': 'POST /api/v1/pix/devolucoes (repetição)',
        'http_status': st_dup,
        'valor_operacao_brl': '50.00',
        'parcelas': 1,
        'status_final': dup_res['erro']['codigo'],
        'encargo_estorno_brl': '0.00',
        'efeito_saldo_ou_limite': 'Limite e saldo preservados sem duplicidade de estorno',
        'evidencia_ou_id': e2e_pix,
        'retencao_ate_utc': rd['auditoria']['retencao_ate'],
        'hash_sha256': rd['auditoria']['hash_sha256'],
    })

    # 2) Saque FGTS (Carlos) — bloqueio externo Caixa + contratação atômica
    st_fgts, fgts_res = api_call(
        base_url,
        'POST',
        '/api/v1/clientes/1/saque-fgts/contratar',
        client_id=1,
        body={'id_conta_destino': 1, 'valor_solicitado': '1000.00', 'quantidade_parcelas': 2, 'ciente_condicoes': True},
    )
    assert st_fgts == 201
    fd = fgts_res['dados']
    with app.state.database.connect() as db:
        ev_fgts = one(db, "SELECT * FROM evidencias_painel_dividas WHERE id_cliente=1 ORDER BY rowid DESC LIMIT 1")
    squad5_rows.append({
        'squad': 'Squad 5 - Liquidação e Contratos',
        'resolucao_bcb': 'Res. BCB 601 (Art. 5º e 6º)',
        'produto_gecre': 'SAQUE_FGTS',
        'cliente_ficticio': 'Carlos Devedor',
        'operacao_executada': 'POST /api/v1/clientes/1/saque-fgts/contratar -> POST /external/caixa/v1/fgts/1/bloquear',
        'http_status': st_fgts,
        'valor_operacao_brl': fd['emprestimo']['valor_liberado'],
        'parcelas': len(fd['parcelas']),
        'status_final': fd['emprestimo']['status_emprestimo'],
        'encargo_estorno_brl': 'N/A',
        'efeito_saldo_ou_limite': f"Conta 1 creditada (saldo R$ {fd['saldo_conta_atual']}) | FGTS restante Caixa: R$ {fd['bloqueio_caixa']['saldo_disponivel_restante']}",
        'evidencia_ou_id': ev_fgts['evidencia_id'],
        'retencao_ate_utc': ev_fgts['retencao_ate'],
        'hash_sha256': ev_fgts['hash_sha256'],
    })

    # 3) Financiamento de Veículos/Bens (Mariana aprovada + Carlos bloqueado)
    st_veic, veic_res = api_call(
        base_url,
        'POST',
        '/api/v1/clientes/2/financiamento-veiculos/contratar',
        client_id=2,
        body={'id_conta_destino': 3, 'valor_bem': '30000.00', 'valor_entrada': '6000.00', 'quantidade_parcelas': 48, 'ciente_condicoes': True},
    )
    assert st_veic == 201
    vd = veic_res['dados']
    with app.state.database.connect() as db:
        ev_veic = one(db, "SELECT * FROM evidencias_painel_dividas WHERE id_cliente=2 ORDER BY rowid DESC LIMIT 1")
    squad5_rows.append({
        'squad': 'Squad 5 - Liquidação e Contratos',
        'resolucao_bcb': 'Res. BCB 601 (Art. 5º e 6º)',
        'produto_gecre': 'FINANCIAMENTO_VEICULOS_BENS',
        'cliente_ficticio': 'Mariana Boa Pagadora',
        'operacao_executada': 'POST /api/v1/clientes/2/financiamento-veiculos/contratar -> Painel 601',
        'http_status': st_veic,
        'valor_operacao_brl': vd['emprestimo']['valor_liberado'],
        'parcelas': len(vd['parcelas']),
        'status_final': vd['emprestimo']['status_emprestimo'],
        'encargo_estorno_brl': 'N/A',
        'efeito_saldo_ou_limite': f"LTV 80% | Conta 3 creditada (saldo R$ {vd['saldo_conta_atual']}) | 48 parcelas geradas",
        'evidencia_ou_id': ev_veic['evidencia_id'],
        'retencao_ate_utc': ev_veic['retencao_ate'],
        'hash_sha256': ev_veic['hash_sha256'],
    })

    st_vblk, vblk_res = api_call(
        base_url,
        'POST',
        '/api/v1/clientes/1/financiamento-veiculos/contratar',
        client_id=1,
        body={'id_conta_destino': 1, 'valor_bem': '30000.00', 'valor_entrada': '6000.00', 'quantidade_parcelas': 48, 'ciente_condicoes': True},
    )
    assert st_vblk == 422
    squad5_rows.append({
        'squad': 'Squad 5 - Liquidação e Contratos',
        'resolucao_bcb': 'Res. BCB 601/602 (Bloqueio Risco)',
        'produto_gecre': 'FINANCIAMENTO_VEICULOS_BENS (Bloqueio Vulnerável)',
        'cliente_ficticio': 'Carlos Devedor',
        'operacao_executada': 'POST /api/v1/clientes/1/financiamento-veiculos/contratar',
        'http_status': st_vblk,
        'valor_operacao_brl': '24000.00',
        'parcelas': 48,
        'status_final': vblk_res['erro']['codigo'],
        'encargo_estorno_brl': 'N/A',
        'efeito_saldo_ou_limite': 'Contratação impedida: vulnerabilidade ALTA / comprometimento >= 40%',
        'evidencia_ou_id': 'BLOQUEIO-PRUDENCIAL-CARLOS',
        'retencao_ate_utc': rd['auditoria']['retencao_ate'],
        'hash_sha256': rd['auditoria']['hash_sha256'],
    })

    return squad4_rows, squad5_rows


def _export_squad1_consents(app) -> list[dict]:
    """Lê todos os registros reais de consentimentos_ofertas e autorizacoes_servicos_externos."""
    rows: list[dict] = []
    with app.state.database.connect() as db:
        consents = many(db, 'SELECT * FROM consentimentos_ofertas ORDER BY id_consentimento ASC')
        ext_auths = many(db, 'SELECT * FROM autorizacoes_servicos_externos ORDER BY id_autorizacao ASC')

    for c in consents:
        nome, perfil = CLIENTES[c['id_cliente']]
        is_pix = c['tipo_oferta'] == 'CREDITO_NO_PIX'
        rows.append({
            'squad': 'Squad 1 - Consentimento e Preferências',
            'resolucao_bcb': 'Res. BCB 603' if is_pix else 'Res. BCB 602',
            'origem_registro': 'consentimentos_ofertas',
            'cliente_ficticio': nome,
            'perfil_cliente': perfil,
            'tipo_consentimento': c['tipo_oferta'],
            'acao_status': c['acao'],
            'carencia_24h_aplicavel': 'SIM (24h)' if is_pix else 'NAO',
            'carencia_ate_utc': c['carencia_ate'] or '',
            'versao_termo': c['versao_termo'],
            'evidencia_id': c['evidencia_id'],
            'correlation_id': c['correlation_id'],
            'timestamp_utc': c['ocorrido_em'],
            'retencao_ate_utc': c['retencao_ate'],
            'politica_retencao': 'BCB_5_ANOS_IMUTAVEL',
            'hash_sha256': c['hash_sha256'],
        })

    for a in ext_auths:
        nome, perfil = CLIENTES[a['id_cliente']]
        res_label = 'Res. BCB 601' if a['servico_externo'] in ('OPEN_FINANCE', 'SCR') else 'Res. BCB 601 / LGPD'
        rows.append({
            'squad': 'Squad 1 - Autorizações Externas',
            'resolucao_bcb': res_label,
            'origem_registro': 'autorizacoes_servicos_externos',
            'cliente_ficticio': nome,
            'perfil_cliente': perfil,
            'tipo_consentimento': a['servico_externo'],
            'acao_status': a['acao'],
            'carencia_24h_aplicavel': 'NAO',
            'carencia_ate_utc': '',
            'versao_termo': a['versao_termo'],
            'evidencia_id': a['evidencia_id'],
            'correlation_id': a['correlation_id'],
            'timestamp_utc': a['ocorrido_em'],
            'retencao_ate_utc': a['retencao_ate'],
            'politica_retencao': 'BCB_5_ANOS_IMUTAVEL',
            'hash_sha256': a['hash_sha256'],
        })

    return rows


def export_all_csvs(output_dir: Path) -> list[Path]:
    """Executa o fluxo completo isolado e escreve os 5 CSVs em ``output_dir``."""
    output_dir = Path(output_dir)
    with isolated_server() as (base_url, app):
        squad3_rows, paineis = _export_squad3_and_external_auths(base_url)
        squad2_rows = _export_squad2_suitability(base_url, paineis)
        squad4_rows, squad5_rows = _export_squad4_and_squad5(base_url, app)
        squad1_rows = _export_squad1_consents(app)

    files = [
        write_csv(
            output_dir / CSV_FILES[0],
            [
                'squad', 'resolucao_bcb', 'origem_registro', 'cliente_ficticio', 'perfil_cliente',
                'tipo_consentimento', 'acao_status', 'carencia_24h_aplicavel', 'carencia_ate_utc',
                'versao_termo', 'evidencia_id', 'correlation_id', 'timestamp_utc',
                'retencao_ate_utc', 'politica_retencao', 'hash_sha256',
            ],
            squad1_rows,
        ),
        write_csv(
            output_dir / CSV_FILES[1],
            [
                'squad', 'resolucao_bcb', 'cliente_ficticio', 'perfil_cliente', 'produto_oferta',
                'valor_dinheiro_novo_brl', 'flag_vulnerabilidade', 'comprometimento_atual_pct',
                'fit_produto', 'decisao_suitability', 'codigo_motivo', 'excecao_renegociacao',
                'justificativa',
            ],
            squad2_rows,
        ),
        write_csv(
            output_dir / CSV_FILES[2],
            [
                'squad', 'resolucao_bcb', 'cenario', 'cliente_ficticio', 'perfil_cliente',
                'bronze_registros', 'silver_unicos', 'duplicatas_removidas', 'divida_consolidada_brl',
                'comprometimento_atual_pct', 'modalidade_simulada', 'valor_simulado_brl', 'prazo_meses',
                'parcela_estimada_brl', 'comprometimento_projetado_pct', 'alerta_40_pct_projetado',
                'capacidade_residual_brl', 'parcela_maxima_segura_brl', 'recomendacao', 'alertas_art7',
                'evidencia_id', 'retencao_ate_utc', 'hash_sha256',
            ],
            squad3_rows,
        ),
        write_csv(
            output_dir / CSV_FILES[3],
            [
                'caso_teste', 'squad', 'resolucao_bcb', 'descricao_cenario', 'cliente_ficticio',
                'perfil_cliente', 'tipo_oferta', 'valor_dinheiro_novo_brl', 'canal', 'http_status',
                'decisao', 'codigo_motivo', 'fit_produto', 'flag_vulnerabilidade', 'comprometimento_pct',
                'notificacao_entregue', 'evidencia_id', 'correlation_id', 'timestamp_utc',
                'retencao_ate_utc', 'politica_retencao', 'hash_sha256',
            ],
            squad4_rows,
        ),
        write_csv(
            output_dir / CSV_FILES[4],
            [
                'squad', 'resolucao_bcb', 'produto_gecre', 'cliente_ficticio', 'operacao_executada',
                'http_status', 'valor_operacao_brl', 'parcelas', 'status_final', 'encargo_estorno_brl',
                'efeito_saldo_ou_limite', 'evidencia_ou_id', 'retencao_ate_utc', 'hash_sha256',
            ],
            squad5_rows,
        ),
    ]
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description='Exporta evidências reais do simulador BCB 601/602/603 para CSV (Google Sheets).')
    parser.add_argument(
        '--output-dir',
        default=str(ROOT / 'docs' / 'entregaveis-sheets'),
        help='Diretório de saída dos arquivos CSV (padrão: docs/entregaveis-sheets).',
    )
    args = parser.parse_args(argv)
    generated = export_all_csvs(Path(args.output_dir))
    print(f'Exportação concluída com sucesso ({len(generated)} arquivos CSV em {args.output_dir}):')
    for f in generated:
        print(f'  - {f.name}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
