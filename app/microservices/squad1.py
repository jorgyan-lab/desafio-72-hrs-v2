"""Squad 1 — Consentimentos de Ofertas (Res. 602/603) e Autorizações Externas (Porta 8001)."""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, Request

from app import models as m
from app.database import many, one, stamp
from app.microservices.common import (
    DemoClock,
    DistributedTrace,
    SquadHTTP,
    client_ip,
    install_squad_middleware,
    ms_response,
    register_error_handlers,
    validate_client_header,
)
from app.microservices.schemas import SQUAD1_SCHEMA, SquadDatabase
from app.operations import (
    EXTERNAL_TERMS,
    OFFER_BY_CODE,
    OFFER_CATALOG,
    authorization_hash,
    five_years_later,
    require,
    twenty_four_hours_later,
)


def create_app(
    db_path: str | Path = 'runtime/microservices/squad1_consentimento.db',
    *,
    port: int = 8001,
    squad5_url: str | None = None,
    gateway_url: str | None = None,
    trace_collector: DistributedTrace | None = None,
) -> FastAPI:
    db = SquadDatabase(
        db_path,
        SQUAD1_SCHEMA,
        drop_triggers=('trg_autorizacoes_no_delete', 'trg_consentimentos_ofertas_no_delete'),
        reset_tables=('consentimentos_ofertas', 'autorizacoes_servicos_externos'),
    )
    clock = DemoClock()
    http = SquadHTTP({'squad5': squad5_url or os.getenv('SQUAD5_URL', 'http://127.0.0.1:8005')})

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        await http.open()
        app.state.http_client = http.client
        try:
            yield
        finally:
            await http.close()

    app = FastAPI(
        title='Squad 1 · Consentimentos & Autorizações (Res. 602/603)',
        version='2.0.0',
        lifespan=lifespan,
        max_body_size=1_048_576,
    )
    app.state.database = db
    app.state.clock = clock
    install_squad_middleware(
        app,
        squad_label='Squad 1 · Consentimentos',
        port=port,
        db_name=Path(db_path).name,
        trace_collector=trace_collector,
        gateway_url=gateway_url,
    )
    register_error_handlers(app)

    def _offer_state(conn, cid: int):
        rows = many(conn, 'SELECT * FROM consentimentos_ofertas WHERE id_cliente=? ORDER BY id_consentimento DESC', (cid,))
        latest = {}
        for row in rows:
            if row['tipo_oferta'] not in latest:
                latest[row['tipo_oferta']] = row
        return rows, latest

    def _pix_status(conn, cid: int) -> dict:
        row = one(conn, "SELECT acao,carencia_ate FROM consentimentos_ofertas WHERE id_cliente=? AND tipo_oferta='CREDITO_NO_PIX' ORDER BY id_consentimento DESC LIMIT 1", (cid,))
        authorized = bool(row and row['acao'] == 'AUTORIZADA')
        carencia_ate = row['carencia_ate'] if authorized else None
        now = clock.snapshot()
        in_grace = bool(authorized and carencia_ate and now['agora_simulado'] < carencia_ate)
        return {
            'autorizado': authorized,
            'em_carencia': in_grace,
            'liberado': bool(authorized and not in_grace),
            'carencia_ate': carencia_ate,
            'data_referencia': now['data_referencia'],
            'agora_simulado': now['agora_simulado'],
        }

    def _has_auth(conn, cid: int, servico: str) -> bool:
        latest = one(conn, 'SELECT acao FROM autorizacoes_servicos_externos WHERE id_cliente=? AND servico_externo=? ORDER BY id_autorizacao DESC LIMIT 1', (cid, servico))
        return bool(latest and latest['acao'] == 'CONCEDIDA')

    def _build_prefs(cid: int) -> dict:
        with db.connect() as conn:
            rows, latest = _offer_state(conn, cid)
            pix_state = _pix_status(conn, cid)
        itens = []
        for code, name, norm, term, purpose in OFFER_CATALOG:
            row = latest.get(code)
            status = row['acao'] if row else 'NAO_CONFIGURADA'
            itens.append({
                'tipo_oferta': code,
                'nome': name,
                'norma_referencia': norm,
                'versao_termo': term,
                'finalidade': purpose,
                'status_atual': status,
                'autorizada': status == 'AUTORIZADA',
                'atualizado_em': row['ocorrido_em'] if row else None,
                'carencia_ate': row['carencia_ate'] if row and status == 'AUTORIZADA' else None,
                'em_carencia': pix_state['em_carencia'] if code == 'CREDITO_NO_PIX' else False,
                'evidencia_id': row['evidencia_id'] if row else None,
            })
        historico = [{**row, 'nome': OFFER_BY_CODE[row['tipo_oferta']]['nome']} for row in rows]
        return {
            'data_referencia': pix_state['data_referencia'],
            'vigencia_resolucoes': {'bcb_602': '2027-03-31', 'bcb_603': '2027-07-01', 'em_vigor': True},
            'pendente_configuracao_inicial': len(rows) == 0,
            'credito_no_pix_autorizado': pix_state['autorizado'],
            'credito_no_pix_em_carencia': pix_state['em_carencia'],
            'credito_no_pix_liberado': pix_state['liberado'],
            'carencia_ate': pix_state['carencia_ate'],
            'caminho_alteracao': 'Menu → Preferências de Ofertas',
            'itens': itens,
            'historico': historico,
        }

    async def _ensure_client(request: Request, cid: int) -> None:
        await http.call(request, 'squad5', 'GET', f'/internal/v1/clientes/{cid}/existe', client_id=cid, technical=True)

    @app.get('/saude')
    def saude():
        return {'id': 'squad1', 'squad': 'Squad 1 · Consentimentos', 'porta': port, 'banco_sqlite': Path(db_path).name, 'tabelas': db.tables(), 'status': 'ok'}

    @app.post('/internal/demo/reset')
    def internal_reset(request: Request):
        db.reset()
        clock.reset()
        return ms_response(request, {'reiniciado': True, 'relogio': clock.snapshot()})

    @app.post('/internal/demo/relogio/avancar')
    def internal_advance_clock(request: Request, body: m.AdvanceClockInput):
        return ms_response(request, clock.advance(body.horas))

    @app.get('/api/v1/clientes/{id_cliente}/preferencias-ofertas')
    async def get_offer_preferences(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        await _ensure_client(request, id_cliente)
        return ms_response(request, _build_prefs(id_cliente))

    @app.post('/api/v1/clientes/{id_cliente}/preferencias-ofertas')
    async def save_offer_preferences(request: Request, id_cliente: m.Id, body: m.OfferPreferencesInput):
        validate_client_header(request, id_cliente)
        await _ensure_client(request, id_cliente)
        ip = client_ip(request)[:64]
        ua = (request.headers.get('User-Agent', '') or 'desconhecido')[:180]
        canal = 'APP_BANESTES'
        metodo = 'SESSAO_APP_DEMO'
        recorded = []
        with db.transaction() as conn:
            _, latest = _offer_state(conn, id_cliente)
            for item in body.escolhas:
                code = item.tipo_oferta
                meta = OFFER_BY_CODE.get(code)
                require(meta, 422, 'TIPO_OFERTA_INVALIDO', 'Modalidade de oferta inválida.')
                prev = latest.get(code)
                prev_action = prev['acao'] if prev else None
                if prev_action is None:
                    acao = 'AUTORIZADA' if item.autorizada else 'RECUSADA'
                elif prev_action == 'AUTORIZADA' and not item.autorizada:
                    acao = 'REVOGADA'
                elif prev_action != 'AUTORIZADA' and item.autorizada:
                    acao = 'AUTORIZADA'
                else:
                    continue
                evidencia_id = str(uuid4())
                ocorrido_em = stamp()
                retencao_ate = five_years_later(ocorrido_em)
                carencia_ate = twenty_four_hours_later(clock.snapshot()['agora_simulado']) if code == 'CREDITO_NO_PIX' and acao == 'AUTORIZADA' else None
                digest = authorization_hash({
                    'evidencia_id': evidencia_id, 'correlation_id': request.state.correlation, 'id_cliente': id_cliente,
                    'tipo_oferta': code, 'norma_referencia': meta['norma_referencia'], 'acao': acao,
                    'carencia_ate': carencia_ate, 'versao_termo': meta['versao_termo'], 'finalidade': meta['finalidade'],
                    'canal': canal, 'metodo_autenticacao': metodo, 'ip_origem': ip, 'user_agent': ua,
                    'ocorrido_em': ocorrido_em, 'retencao_ate': retencao_ate,
                })
                cur = conn.execute(
                    """INSERT INTO consentimentos_ofertas
                       (evidencia_id,correlation_id,id_cliente,tipo_oferta,norma_referencia,acao,carencia_ate,versao_termo,finalidade,canal,metodo_autenticacao,ip_origem,user_agent,ocorrido_em,retencao_ate,hash_sha256)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (evidencia_id, request.state.correlation, id_cliente, code, meta['norma_referencia'], acao, carencia_ate, meta['versao_termo'], meta['finalidade'], canal, metodo, ip, ua, ocorrido_em, retencao_ate, digest),
                )
                saved = one(conn, 'SELECT * FROM consentimentos_ofertas WHERE id_consentimento=?', (cur.lastrowid,))
                recorded.append({**saved, 'nome': meta['nome']})
        state_data = _build_prefs(id_cliente)
        state_data['eventos_registrados'] = recorded
        return ms_response(request, state_data, 200)

    @app.get('/api/v1/clientes/{id_cliente}/autorizacoes-externas')
    async def list_authorizations(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        await _ensure_client(request, id_cliente)
        with db.connect() as conn:
            rows = many(conn, 'SELECT * FROM autorizacoes_servicos_externos WHERE id_cliente=? ORDER BY id_autorizacao DESC', (id_cliente,))
        latest_by_service = {}
        for row in rows:
            if row['servico_externo'] not in latest_by_service:
                latest_by_service[row['servico_externo']] = row
        ativas = []
        for servico, row in latest_by_service.items():
            if row['acao'] == 'CONCEDIDA':
                term = EXTERNAL_TERMS[servico]
                ativas.append({**row, 'entidade': term['entidade'], 'titulo': term['titulo']})
        historico = [{**row, 'entidade': EXTERNAL_TERMS[row['servico_externo']]['entidade'], 'titulo': EXTERNAL_TERMS[row['servico_externo']]['titulo']} for row in rows]
        catalogo = [
            {'servico_externo': k, 'entidade': v['entidade'], 'titulo': v['titulo'], 'versao_termo': v['versao_termo'], 'finalidade': v['finalidade'], 'ativa': k in latest_by_service and latest_by_service[k]['acao'] == 'CONCEDIDA'}
            for k, v in EXTERNAL_TERMS.items()
        ]
        return ms_response(request, {'ativas': ativas, 'historico': historico, 'catalogo': catalogo})

    async def _record_auth(request: Request, id_cliente: int, servico: str, acao: str):
        validate_client_header(request, id_cliente)
        await _ensure_client(request, id_cliente)
        term = EXTERNAL_TERMS.get(servico)
        require(term, 422, 'SERVICO_EXTERNO_INVALIDO', 'Serviço externo inválido.')
        evidencia_id = str(uuid4())
        ocorrido_em = stamp()
        retencao_ate = five_years_later(ocorrido_em)
        ip = client_ip(request)[:64]
        ua = (request.headers.get('User-Agent', '') or 'desconhecido')[:180]
        canal = 'APP_BANESTES'
        metodo = 'SESSAO_APP_DEMO'
        digest = authorization_hash({
            'evidencia_id': evidencia_id, 'correlation_id': request.state.correlation, 'id_cliente': id_cliente,
            'servico_externo': servico, 'acao': acao, 'versao_termo': term['versao_termo'],
            'finalidade': term['finalidade'], 'canal': canal, 'metodo_autenticacao': metodo,
            'ip_origem': ip, 'user_agent': ua, 'ocorrido_em': ocorrido_em, 'retencao_ate': retencao_ate,
        })
        with db.transaction() as conn:
            active = _has_auth(conn, id_cliente, servico)
            if acao == 'CONCEDIDA':
                require(not active, 409, 'AUTORIZACAO_JA_ATIVA', 'Este serviço externo já está autorizado para o cliente.')
            else:
                require(active, 409, 'AUTORIZACAO_INATIVA', 'Não há autorização ativa deste serviço para revogar.')
            cur = conn.execute(
                """INSERT INTO autorizacoes_servicos_externos
                   (evidencia_id,correlation_id,id_cliente,servico_externo,acao,versao_termo,finalidade,canal,metodo_autenticacao,ip_origem,user_agent,ocorrido_em,retencao_ate,hash_sha256)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (evidencia_id, request.state.correlation, id_cliente, servico, acao, term['versao_termo'], term['finalidade'], canal, metodo, ip, ua, ocorrido_em, retencao_ate, digest),
            )
            saved = one(conn, 'SELECT * FROM autorizacoes_servicos_externos WHERE id_autorizacao=?', (cur.lastrowid,))
        return {**saved, 'entidade': term['entidade'], 'titulo': term['titulo']}

    @app.post('/api/v1/clientes/{id_cliente}/autorizacoes-externas', status_code=201)
    async def grant_authorization(request: Request, id_cliente: m.Id, body: m.ExternalAuthorizationInput):
        return ms_response(request, await _record_auth(request, id_cliente, body.servico_externo, 'CONCEDIDA'), 201)

    @app.post('/api/v1/clientes/{id_cliente}/autorizacoes-externas/{servico_externo}/revogar')
    async def revoke_authorization(request: Request, id_cliente: m.Id, servico_externo: str):
        return ms_response(request, await _record_auth(request, id_cliente, servico_externo, 'REVOGADA'), 200)

    @app.get('/internal/v1/clientes/{id_cliente}/pix-credito-status')
    def internal_pix_status(request: Request, id_cliente: m.Id):
        with db.connect() as conn:
            return ms_response(request, _pix_status(conn, id_cliente))

    @app.get('/internal/v1/clientes/{id_cliente}/autorizacoes/{servico_externo}/exigir')
    def internal_require_auth(request: Request, id_cliente: m.Id, servico_externo: str):
        term = EXTERNAL_TERMS.get(servico_externo)
        require(term, 422, 'SERVICO_EXTERNO_INVALIDO', 'Serviço externo inválido.')
        with db.connect() as conn:
            require(_has_auth(conn, id_cliente, servico_externo), 403, 'AUTORIZACAO_EXTERNA_NECESSARIA', f"É necessária sua autorização prévia para consultar {term['titulo']}.")
        return ms_response(request, {'autorizado': True, 'servico_externo': servico_externo})

    @app.get('/internal/v1/clientes/{id_cliente}/fontes-painel')
    def internal_painel_sources(request: Request, id_cliente: m.Id):
        with db.connect() as conn:
            return ms_response(request, {
                'open_finance_autorizado': _has_auth(conn, id_cliente, 'OPEN_FINANCE'),
                'scr_autorizado': _has_auth(conn, id_cliente, 'SCR'),
            })

    return app
