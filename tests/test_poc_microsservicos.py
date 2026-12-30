"""Testes automatizados da PoC isolada de Microsserviços (CHG-68): 6 FastAPIs + 5 SQLites próprios."""

from __future__ import annotations

import json
from pathlib import Path

import httpx2 as httpx
import pytest

from poc_microsservicos.runner import MicroservicesCluster

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope='module')
def poc_cluster(tmp_path_factory):
    db_dir = tmp_path_factory.mktemp('poc_dbs')
    cluster = MicroservicesCluster(db_dir=db_dir, base_port=None)
    cluster.start()
    try:
        yield cluster
    finally:
        cluster.stop()


def test_ca175_six_fastapi_services_and_five_separate_sqlite_dbs(poc_cluster):
    """CA175-01: 6 FastAPIs saudáveis em portas distintas e 5 arquivos .db isolados em disco."""
    gw = poc_cluster.services['gateway']
    ports = {svc.port for svc in poc_cluster.services.values()}
    assert len(ports) == 6

    expected_dbs = {
        'squad1_consentimento.db',
        'squad2_suitability.db',
        'squad3_painel.db',
        'squad4_ofertas.db',
        'squad5_contratos.db',
    }
    for name in expected_dbs:
        assert (poc_cluster.db_dir / name).exists()

    with httpx.Client(base_url=gw.url, trust_env=False, timeout=10) as client:
        r = client.get('/api/gateway/status')
        assert r.status_code == 200
        servicos = r.json()['servicos']
        assert len(servicos) == 6
        assert all(s['status'] == 'ok' for s in servicos)
        assert {s['banco'] for s in servicos if s['banco']} == expected_dbs


def test_ca176_real_http_orchestration_across_ports_and_dbs(poc_cluster):
    """CA176-01: Orquestração HTTP real Gateway -> Squad 4 -> Squad 1 + 3 + 2 e Gateway -> Squad 5 -> Squad 3."""
    gw = poc_cluster.services['gateway']
    with httpx.Client(base_url=gw.url, trust_env=False, timeout=10) as client:
        # 1) Grava opt-in de CREDITO_PESSOAL para Carlos no Squad 1 (:8001)
        c1 = client.post('/api/gateway/consentimento', json={'id_cliente': 1, 'tipo_oferta': 'CREDITO_PESSOAL', 'autorizada': True})
        assert c1.status_code == 200
        assert c1.json()['resultado']['banco'] == 'squad1_consentimento.db'
        assert len(c1.json()['resultado']['auditoria']['hash_sha256']) == 64

        # 2) Dispara CREDITO_PESSOAL para Carlos via Squad 4 (:8004 -> :8001 + :8003 + :8002) -> 403 SUPRIMIR
        sup = client.post('/api/gateway/oferta', json={'id_cliente': 1, 'tipo_oferta': 'CREDITO_PESSOAL', 'valor_dinheiro_novo': '5000.00', 'canal': 'APP_BANESTES'})
        assert sup.status_code == 403
        sd = sup.json()
        assert sd['resultado']['decisao'] == 'SUPRIMIR'
        assert sd['resultado']['codigo_motivo'] == 'VEDACAO_DINHEIRO_NOVO_VULNERAVEL'
        assert sd['resultado']['banco'] == 'squad4_ofertas.db'
        # 4 saltos reais: Gateway->S4, S4->S1, S4->S3, S4->S2
        assert len(sd['saltos_http']) == 4
        assert {h['banco_destino'] for h in sd['saltos_http']} == {
            'squad4_ofertas.db',
            'squad1_consentimento.db',
            'squad3_painel.db',
            'squad2_suitability.db',
        }

        # 3) Exceção Res. 602: Renegociação sem dinheiro novo para Carlos -> 200 PERMITIR
        ok_reneg = client.post('/api/gateway/oferta', json={'id_cliente': 1, 'tipo_oferta': 'RENEGOCIACAO_SEM_DINHEIRO_NOVO', 'valor_dinheiro_novo': '0.00', 'canal': 'AGENCIA'})
        assert ok_reneg.status_code == 200
        assert ok_reneg.json()['resultado']['decisao'] == 'PERMITIR'

        # 4) Squad 5 (:8005 -> :8003): Mariana contrata Veículos/Bens (201); Carlos é bloqueado (422)
        m_ct = client.post('/api/gateway/contrato', json={'id_cliente': 2, 'modalidade': 'FINANCIAMENTO_VEICULOS_BENS', 'valor_solicitado': '24000.00', 'quantidade_parcelas': 48, 'ciente_condicoes': True})
        assert m_ct.status_code == 201
        assert m_ct.json()['resultado']['banco'] == 'squad5_contratos.db'
        assert len(m_ct.json()['saltos_http']) == 2
        assert m_ct.json()['saltos_http'][1]['banco_destino'] == 'squad3_painel.db'

        c_blk = client.post('/api/gateway/contrato', json={'id_cliente': 1, 'modalidade': 'FINANCIAMENTO_VEICULOS_BENS', 'valor_solicitado': '24000.00', 'quantidade_parcelas': 48, 'ciente_condicoes': True})
        assert c_blk.status_code == 422
        assert c_blk.json()['resultado']['erro'] == 'RISCO_COMPROMETIMENTO_EXCEDIDO'


def test_ca177_front_inline_and_colab_notebook_valid(poc_cluster):
    """CA177-01: Front servido em / com no-store e notebook Colab válido."""
    gw = poc_cluster.services['gateway']
    with httpx.Client(base_url=gw.url, trust_env=False, timeout=10) as client:
        r = client.get('/')
        assert r.status_code == 200
        assert 'no-store' in r.headers.get('cache-control', '')
        assert 'PoC Microsserviços' in r.text

    nb_path = ROOT / 'colab' / 'poc_microsservicos_squads.ipynb'
    assert nb_path.exists()
    nb = json.loads(nb_path.read_text(encoding='utf-8'))
    assert nb['nbformat'] == 4 and len(nb['cells']) >= 5
    full_src = '\n'.join(''.join(c.get('source', [])) for c in nb['cells'])
    assert 'MicroservicesCluster' in full_src
    assert 'serve_kernel_port_as_window(8000)' in full_src
    assert 'iniciar_tunel_cloudflare(porta=8000)' in full_src
