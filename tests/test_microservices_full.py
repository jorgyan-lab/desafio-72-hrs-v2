"""Testes BDD e E2E Chromium do Simulador Completo em 6 Microsserviços FastAPI + 5 SQLites (CHG-69)."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from uuid import uuid4

import httpx2 as httpx
import pytest
from playwright.sync_api import expect, sync_playwright

from app.microservices.cluster import BanestesMicroservicesCluster


@pytest.fixture()
def full_cluster(tmp_path):
    cluster = BanestesMicroservicesCluster(tmp_path / 'microservices', base_port=None)
    nodes = cluster.start()
    try:
        yield cluster, nodes
    finally:
        cluster.stop()


def test_ca178_cluster_health_five_isolated_sqlites_and_openapi(full_cluster):
    """CA178-01: 6 FastAPIs saudáveis, 5 SQLites fisicamente separados (posse exclusiva) e OpenAPI unificado."""
    cluster, nodes = full_cluster
    gw = nodes['gateway'].url

    with httpx.Client(base_url=gw, timeout=10.0, trust_env=False) as client:
        r = client.get('/api/v1/saude')
        assert r.status_code == 200
        data = r.json()['dados']
        assert data['status'] == 'ok'
        assert data['modo'] == 'MICROSSERVICOS'
        assert len(data['servicos']) == 6
        assert all(s['status'] == 'ok' for s in data['servicos'])

        expected_dbs = {
            'squad1': ('squad1_consentimento.db', {'autorizacoes_servicos_externos', 'consentimentos_ofertas'}),
            'squad2': ('squad2_suitability.db', {'avaliacoes_suitability'}),
            'squad3': ('squad3_painel.db', {'obrigacoes_open_finance', 'carteira_scr', 'datalake_bronze_raw', 'datalake_silver_dividas', 'semantic_painel_dividas', 'evidencias_painel_dividas'}),
            'squad4': ('squad4_ofertas.db', {'evidencias_ofertas_disparadas', 'notificacoes_ofertas'}),
            'squad5': ('squad5_core_contratos.db', {'enderecos', 'tipos_contas', 'agencias', 'clientes', 'contas', 'chaves_pix', 'transacoes', 'cartoes_credito', 'emprestimos', 'parcelas_emprestimo', 'dados_profissionais', 'saldos_fgts', 'modalidades_emprestimo', 'restituicoes_ir', 'operacoes_pix_credito'}),
        }
        seen_paths = set()
        for key, (filename, expected_tables) in expected_dbs.items():
            db_path = nodes[key].db_path
            assert db_path is not None and db_path.exists()
            assert db_path.name == filename
            seen_paths.add(db_path.resolve())
            with sqlite3.connect(db_path) as conn:
                actual_tables = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")}
            assert actual_tables == expected_tables
        assert len(seen_paths) == 5

        oa = client.get('/openapi.json')
        assert oa.status_code == 200
        schema = oa.json()
        assert schema['openapi'] == '3.0.3'
        assert len(schema['paths']) >= 44


def test_ca179_cross_port_orchestration_distributed_trace_24h_grace_and_reset(full_cluster):
    """CA179-01: orquestração HTTP real entre portas, trace distribuído, carência 24h, devolução Pix-Crédito e reset."""
    _, nodes = full_cluster
    gw = nodes['gateway'].url

    with httpx.Client(base_url=gw, timeout=10.0, trust_env=False) as client:
        # 1) Carlos (id=1) autoriza CREDITO_PESSOAL no Squad 1 (:s1)
        r_pref = client.post(
            '/api/v1/clientes/1/preferencias-ofertas',
            headers={'X-Cliente-ID': '1'},
            json={'escolhas': [{'tipo_oferta': 'CREDITO_PESSOAL', 'autorizada': True}]},
        )
        assert r_pref.status_code == 200
        assert r_pref.json()['meta']['porta'] == nodes['squad1'].port
        assert r_pref.json()['meta']['banco_sqlite'] == 'squad1_consentimento.db'

        # 2) Disparo de CREDITO_PESSOAL para Carlos: Gateway -> Squad 4 -> Squad 1 + Squad 3 + Squad 2
        interacao_id = str(uuid4())
        r_offer = client.post(
            '/api/v1/ofertas/disparar',
            headers={'X-Cliente-ID': '1', 'X-Interacao-ID': interacao_id},
            json={'id_cliente': 1, 'tipo_oferta': 'CREDITO_PESSOAL', 'valor_dinheiro_novo': '5000.00', 'canal': 'APP_BANESTES'},
        )
        assert r_offer.status_code == 403
        body_offer = r_offer.json()
        assert body_offer['dados']['decisao'] == 'SUPRIMIR'
        assert body_offer['dados']['codigo_motivo'] == 'VEDACAO_DINHEIRO_NOVO_VULNERAVEL'
        assert body_offer['meta']['porta'] == nodes['squad4'].port
        assert body_offer['meta']['banco_sqlite'] == 'squad4_ofertas.db'

        # Verifica trace distribuído contendo os 4 Squads em portas distintas!
        r_trace = client.get(f'/api/v1/observabilidade/interacoes/{interacao_id}/chamadas')
        assert r_trace.status_code == 200
        events = r_trace.json()['dados']['itens']
        ports_hit = {e['porta'] for e in events}
        assert {nodes['squad1'].port, nodes['squad2'].port, nodes['squad3'].port, nodes['squad4'].port}.issubset(ports_hit)

        # 3) Exceção de Renegociação sem dinheiro novo para Carlos -> 200 PERMITIR + sino + auditoria
        r_reneg = client.post(
            '/api/v1/ofertas/disparar',
            headers={'X-Cliente-ID': '1'},
            json={'id_cliente': 1, 'tipo_oferta': 'RENEGOCIACAO_SEM_DINHEIRO_NOVO', 'valor_dinheiro_novo': '0.00', 'canal': 'APP_BANESTES'},
        )
        assert r_reneg.status_code == 200
        assert r_reneg.json()['dados']['decisao'] == 'PERMITIR'
        assert r_reneg.json()['dados']['notificacao_entregue'] is True

        r_audit = client.get('/api/v1/ofertas/auditoria')
        assert r_audit.status_code == 200
        assert r_audit.json()['dados']['total'] == 2
        assert r_audit.json()['dados']['itens'][0]['nome_completo'] == 'Carlos Devedor'

        # 4) Mariana (id=2): Open Finance + SCR (Squad 1 -> Squad 3) + Financiamento Veículos (Squad 5 -> Squad 3)
        assert client.post('/api/v1/clientes/2/autorizacoes-externas', headers={'X-Cliente-ID': '2'}, json={'servico_externo': 'OPEN_FINANCE'}).status_code == 201
        assert client.post('/api/v1/clientes/2/autorizacoes-externas', headers={'X-Cliente-ID': '2'}, json={'servico_externo': 'SCR'}).status_code == 201
        r_painel = client.get('/api/v1/capacidades/painel-dividas/2', headers={'X-Cliente-ID': '2'})
        assert r_painel.status_code == 200
        assert r_painel.json()['dados']['arquitetura_dados']['duplicatas_removidas'] >= 1
        assert r_painel.json()['meta']['porta'] == nodes['squad3'].port

        # Mariana contrata Financiamento de Veículos/Bens (Squad 5 -> Squad 3)
        r_veic_ok = client.post(
            '/api/v1/clientes/2/financiamento-veiculos/contratar',
            headers={'X-Cliente-ID': '2'},
            json={'id_conta_destino': 3, 'valor_bem': '30000.00', 'valor_entrada': '6000.00', 'quantidade_parcelas': 48, 'ciente_condicoes': True},
        )
        assert r_veic_ok.status_code == 201
        assert r_veic_ok.json()['meta']['porta'] == nodes['squad5'].port

        # Carlos é bloqueado no Financiamento de Veículos/Bens (Squad 5 -> Squad 3 -> 422)
        r_veic_blk = client.post(
            '/api/v1/clientes/1/financiamento-veiculos/contratar',
            headers={'X-Cliente-ID': '1'},
            json={'id_conta_destino': 1, 'valor_bem': '30000.00', 'valor_entrada': '6000.00', 'quantidade_parcelas': 48, 'ciente_condicoes': True},
        )
        assert r_veic_blk.status_code == 422
        assert r_veic_blk.json()['erro']['codigo'] == 'RISCO_COMPROMETIMENTO_EXCEDIDO'

        # 5) Res. 603: Carência de 24h no Crédito no Pix sincronizada entre Squad 1, Squad 5 e Gateway + Devolução SPI
        assert client.post(
            '/api/v1/clientes/2/preferencias-ofertas',
            headers={'X-Cliente-ID': '2'},
            json={'escolhas': [{'tipo_oferta': 'CREDITO_NO_PIX', 'autorizada': True}]},
        ).status_code == 200

        r_pix_blk = client.post(
            '/api/v1/pix/transferencias',
            headers={'X-Cliente-ID': '2'},
            json={'id_conta_origem': 3, 'chave_pix_destino': 'pedro.demo@example.invalid', 'id_conta_destino_confirmada': 4, 'valor': '100.00', 'confirmo_destinatario': True, 'forma_pagamento': 'CARTAO_CREDITO'},
        )
        assert r_pix_blk.status_code == 403
        assert r_pix_blk.json()['erro']['codigo'] == 'CARENCIA_24H_ATIVA'

        # Avança relógio +24h sincronizado nos 5 squads
        r_clk = client.post('/api/v1/demo/relogio/avancar', json={'horas': 24})
        assert r_clk.status_code == 200
        assert r_clk.json()['dados']['data_referencia'] == '2027-07-02'

        r_pix_ok = client.post(
            '/api/v1/pix/transferencias',
            headers={'X-Cliente-ID': '2'},
            json={'id_conta_origem': 3, 'chave_pix_destino': 'pedro.demo@example.invalid', 'id_conta_destino_confirmada': 4, 'valor': '100.00', 'confirmo_destinatario': True, 'forma_pagamento': 'CARTAO_CREDITO'},
        )
        assert r_pix_ok.status_code == 201
        e2e = r_pix_ok.json()['dados']['codigo_e2e_pix']

        r_ref = client.post('/api/v1/pix/devolucoes', headers={'X-Cliente-ID': '2'}, json={'codigo_e2e_pix': e2e, 'motivo': 'DEVOLUCAO_VOLUNTARIA'})
        assert r_ref.status_code == 200
        assert r_ref.json()['dados']['cartao']['limite_disponivel'] == '4000.00'

        # 6) Reset global sincronizado limpa todos os 5 bancos SQLite e restaura relógio
        r_reset = client.post('/api/v1/demo/reset', json={'confirmar': True})
        assert r_reset.status_code == 200
        assert r_reset.json()['dados']['relogio']['data_referencia'] == '2027-07-01'
        assert client.get('/api/v1/ofertas/auditoria').json()['dados']['total'] == 0
        assert client.get('/api/v1/clientes/2/preferencias-ofertas', headers={'X-Cliente-ID': '2'}).json()['dados']['pendente_configuracao_inicial'] is True


def test_ca180_full_ui_chromium_on_6_port_cluster_and_colab_notebook(full_cluster):
    """CA180-01: UI completa (Mobile + Agência Web + Fluxo + Raio-X + Cluster modal) no Chromium + notebook Colab."""
    _, nodes = full_cluster
    gw = nodes['gateway'].url

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1440, 'height': 900})
        page.goto(gw, wait_until='networkidle')

        # 1) Entra com Carlos no Mobile e dispara Renegociação (sem dinheiro novo)
        page.wait_for_function('state.clients.length === 3')
        page.get_by_role('button', name='Entrar', exact=True).click()
        page.locator('.home-top').wait_for()
        expect(page.locator('#offer-consent-modal')).to_be_visible()
        page.locator('#offer-consent-modal [data-action="dismiss-offer-modal"]').click()
        page.locator('#offer-consent-modal').wait_for(state='detached')

        page.locator('[data-dispatch-offer="RENEGOCIACAO_SEM_DINHEIRO_NOVO"]').click()
        # Verifica badges Squad · :porta no Fluxo em tempo real!
        squad_tags = page.locator('#flow-blocks .flow-squad-tag:not([hidden])')
        expect(squad_tags).to_have_count(4)
        all_tags_text = ' | '.join(squad_tags.all_inner_texts())
        assert f"Squad 4 · Ofertas 602 · :{nodes['squad4'].port}" in all_tags_text
        assert f"Squad 1 · Consentimentos · :{nodes['squad1'].port}" in all_tags_text
        assert f"Squad 3 · Painel 601 · :{nodes['squad3'].port}" in all_tags_text
        assert f"Squad 2 · Suitability · :{nodes['squad2'].port}" in all_tags_text
        expect(page.locator('#correlation')).to_contain_text('squad4_ofertas.db')

        # 2) Abre Opções -> Cluster (6 FastAPIs) e valida lista dos 6 serviços + 5 bancos
        page.locator('.tools summary').click()
        page.locator('[data-tool="cluster-status"]').click()
        expect(page.locator('#tool-dialog')).to_be_visible()
        dialog_txt = page.locator('#dialog-content').inner_text()
        for expected in ('Front / Gateway BFF', 'squad1_consentimento.db', 'squad2_suitability.db', 'squad3_painel.db', 'squad4_ofertas.db', 'squad5_core_contratos.db'):
            assert expected in dialog_txt
        page.locator('#close-dialog').click()

        # 3) Alterna para Agência Web, seleciona Mariana e abre popup JSON do Fluxo
        page.locator('#mode-web').click()
        expect(page.locator('#web-simulator')).to_be_visible()
        page.locator('[data-web-client="2"]').click()
        expect(page.locator('#web-simulator')).to_contain_text('Mariana Boa Pagadora')
        expect(page.locator('#flow-blocks .flow-block')).to_have_count(6)
        page.locator('#flow-blocks .flow-block').first.click()
        expect(page.locator('#inspector-dialog')).to_be_visible()
        popup_txt = page.locator('#inspector-content').inner_text()
        assert '"squad"' in popup_txt and '"porta"' in popup_txt and '"banco_sqlite"' in popup_txt
        browser.close()

    # 4) Valida notebook Colab gerado
    nb_path = Path('colab/simulador_banestes_microsservicos.ipynb')
    assert nb_path.exists()
    nb = json.loads(nb_path.read_text(encoding='utf-8'))
    joined = '\n'.join(''.join(c.get('source', [])) for c in nb['cells'])
    assert "BRANCH = 'feat/microsservicos-squads'" in joined
    assert 'BanestesMicroservicesCluster' in joined
    assert 'output.serve_kernel_port_as_window(8000)' in joined
    assert 'iniciar_tunel_cloudflare(porta=8000' in joined
