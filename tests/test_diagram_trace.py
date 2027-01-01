"""Critérios CHG-69: captura real de SQL no Trace e catálogo de topologia (endpoints ↔ 25 tabelas)."""
from uuid import uuid4
from app.database import ALL_TABLES


def test_ca178_01_sql_trace_captures_reads_and_writes_sanitized(demo):
    # 1. Login: POST /sessao/entrar + subchamadas /clientes/1 e /preferencias-ofertas
    interacao_login = str(uuid4())
    r = demo.client.post(
        '/api/v1/sessao/entrar',
        json={'id_cliente': 1},
        headers={'X-Interacao-ID': interacao_login},
    )
    assert r.status_code == 200
    tr = demo.client.get(
        f'/api/v1/observabilidade/interacoes/{interacao_login}/chamadas',
        headers={'X-Cliente-ID': '1'},
    ).json()['dados']['itens']
    assert len(tr) == 3
    by_path = {item['endpoint']: item for item in tr}
    assert any(t['tabela'] == 'clientes' and t['leituras'] >= 1 for t in by_path['/api/v1/clientes/1']['tabelas_tocadas'])
    assert any(t['tabela'] == 'consentimentos_ofertas' for t in by_path['/api/v1/clientes/1/preferencias-ofertas']['tabelas_tocadas'])
    assert any(t['tabela'] == 'contas' for t in by_path['/api/v1/sessao/entrar']['tabelas_tocadas'])

    # 2. Pix com saldo: valida SELECT + INSERT/UPDATE em contas e transacoes, com literais sanitizados
    interacao_pix = str(uuid4())
    lookup = demo.client.post(
        '/api/v1/pix/consultas',
        json={'chave_pix': 'mariana.demo@example.invalid'},
        headers={'X-Cliente-ID': '1', 'X-Interacao-ID': interacao_pix},
    )
    assert lookup.status_code == 200
    dest_account = lookup.json()['dados']['id_conta_destino']
    tx = demo.client.post(
        '/api/v1/pix/transferencias',
        json={
            'id_conta_origem': 1,
            'chave_pix_destino': 'mariana.demo@example.invalid',
            'id_conta_destino_confirmada': dest_account,
            'valor': '25.00',
            'confirmo_destinatario': True,
            'forma_pagamento': 'SALDO_CONTA',
        },
        headers={'X-Cliente-ID': '1', 'X-Interacao-ID': interacao_pix},
    )
    assert tx.status_code == 201
    tr_pix = demo.client.get(
        f'/api/v1/observabilidade/interacoes/{interacao_pix}/chamadas',
        headers={'X-Cliente-ID': '1'},
    ).json()['dados']['itens']
    transfer_ev = next(item for item in tr_pix if item['endpoint'] == '/api/v1/pix/transferencias')
    tables_map = {t['tabela']: t for t in transfer_ev['tabelas_tocadas']}
    assert 'contas' in tables_map and tables_map['contas']['escritas'] >= 1
    assert 'transacoes' in tables_map and tables_map['transacoes']['escritas'] >= 1
    ops = transfer_ev['operacoes_banco']
    assert any(op['operacao'] == 'UPDATE' for op in ops)
    assert any(op['operacao'] == 'INSERT' for op in ops)
    # Literais string devem estar sanitizados ('?') sem expor e-mail ou descrição crua
    for op in ops:
        assert 'mariana.demo@example.invalid' not in op['sql_resumido']


def test_ca179_01_topology_endpoint_lists_all_routes_and_25_tables(demo):
    interacao = str(uuid4())
    r = demo.client.get(
        '/api/v1/observabilidade/topologia',
        headers={'X-Interacao-ID': interacao},
    )
    assert r.status_code == 200
    dados = r.json()['dados']
    assert dados['versao'] == 'TOPOLOGIA_V1'
    assert dados['totais']['tabelas_banco'] == 24
    assert dados['totais']['endpoints_internos'] >= 35
    assert dados['totais']['endpoints_externos'] == 6
    listed_tables = {t for group in dados['camadas_banco'] for t in group['tabelas']}
    assert listed_tables == ALL_TABLES
    assert 'tipos_contas' not in listed_tables
    # Rota técnica não polui o trace de negócio
    tr = demo.client.get(f'/api/v1/observabilidade/interacoes/{interacao}/chamadas')
    assert tr.status_code == 404


def test_ca184_01_no_tipos_contas_and_default_conta_corrente(demo):
    with demo.database.connect() as db:
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        assert 'tipos_contas' not in tables and len(tables) == 24
        cols = {r[1] for r in db.execute('PRAGMA table_info(contas)')}
        assert 'id_tipo_conta' not in cols
    for client_id, expected_balance in [(1, '1000.00'), (2, '2000.00'), (3, '50000.00')]:
        items = demo.client.get(
            f'/api/v1/clientes/{client_id}/contas',
            headers={'X-Cliente-ID': str(client_id)},
        ).json()['dados']['itens']
        assert len(items) == 1
        assert items[0]['tipo_conta'] == 'CORRENTE'
        assert items[0]['saldo_atual'] == expected_balance
