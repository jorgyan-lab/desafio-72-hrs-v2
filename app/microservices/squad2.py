"""Squad 2 — Suitability & Enquadramento de Ofertas (Res. 602 · Porta 8002)."""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, Request

from app import models as m
from app.database import stamp
from app.microservices.common import (
    DemoClock,
    DistributedTrace,
    SquadHTTP,
    install_squad_middleware,
    ms_response,
    register_error_handlers,
    validate_client_header,
)
from app.microservices.schemas import SQUAD2_SCHEMA, SquadDatabase
from app.models import cents
from app.operations import authorization_hash, five_years_later


def create_app(
    db_path: str | Path = 'runtime/microservices/squad2_suitability.db',
    *,
    port: int = 8002,
    squad5_url: str | None = None,
    gateway_url: str | None = None,
    trace_collector: DistributedTrace | None = None,
) -> FastAPI:
    db = SquadDatabase(
        db_path,
        SQUAD2_SCHEMA,
        drop_triggers=('trg_suitability_no_delete',),
        reset_tables=('avaliacoes_suitability',),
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
        title='Squad 2 · Suitability & Vulnerabilidade (Res. 602)',
        version='2.0.0',
        lifespan=lifespan,
        max_body_size=1_048_576,
    )
    app.state.database = db
    app.state.clock = clock
    install_squad_middleware(
        app,
        squad_label='Squad 2 · Suitability',
        port=port,
        db_name=Path(db_path).name,
        trace_collector=trace_collector,
        gateway_url=gateway_url,
    )
    register_error_handlers(app)

    @app.get('/saude')
    def saude():
        return {'id': 'squad2', 'squad': 'Squad 2 · Suitability', 'porta': port, 'banco_sqlite': Path(db_path).name, 'tabelas': db.tables(), 'status': 'ok'}

    @app.post('/internal/demo/reset')
    def internal_reset(request: Request):
        db.reset()
        clock.reset()
        return ms_response(request, {'reiniciado': True, 'relogio': clock.snapshot()})

    @app.post('/internal/demo/relogio/avancar')
    def internal_advance_clock(request: Request, body: m.AdvanceClockInput):
        return ms_response(request, clock.advance(body.horas))

    @app.post('/api/v1/capacidades/suitability/{id_cliente}/avaliar')
    async def evaluate_suitability(request: Request, id_cliente: m.Id, body: m.SuitabilityInput):
        validate_client_header(request, id_cliente)
        ctx = await http.call(request, 'squad5', 'GET', f'/internal/v1/clientes/{id_cliente}/contexto-suitability', client_id=id_cliente, technical=True)
        vinculo = ctx.get('tipo_vinculo')
        poupanca_total = int(ctx.get('poupanca_total_cents', 0))
        fgts_ok = bool(ctx.get('fgts_elegivel'))
        dinheiro_novo_cents = cents(body.valor_dinheiro_novo)
        vulneravel = body.flag_vulnerabilidade == 'ALTA' or body.possui_atraso
        code = body.tipo_oferta

        if code == 'RENEGOCIACAO_SEM_DINHEIRO_NOVO':
            if dinheiro_novo_cents > 0:
                result = {
                    'id_cliente': id_cliente, 'tipo_oferta': code, 'fit_produto': 'SEM_FIT', 'vulneravel': vulneravel,
                    'permitido_vulneravel': False, 'excecao_renegociacao': False,
                    'codigo_motivo': 'VEDACAO_DINHEIRO_NOVO_VULNERAVEL',
                    'motivo': 'Renegociação para alívio de dívida não pode incluir dinheiro novo (Res. BCB nº 602).',
                }
            else:
                result = {
                    'id_cliente': id_cliente, 'tipo_oferta': code, 'fit_produto': 'ALTO_FIT', 'vulneravel': vulneravel,
                    'permitido_vulneravel': True, 'excecao_renegociacao': vulneravel,
                    'codigo_motivo': 'EXCECAO_RENEGOCIACAO_VULNERAVEL' if vulneravel else 'OFERTA_PERMITIDA',
                    'motivo': 'Exceção permitida pela Res. BCB nº 602: renegociação sem dinheiro novo focada em reduzir juros e parcela.' if vulneravel else 'Proposta de reorganização de parcelas sem dinheiro novo.',
                }
        elif vulneravel:
            result = {
                'id_cliente': id_cliente, 'tipo_oferta': code, 'fit_produto': 'SEM_FIT', 'vulneravel': True,
                'permitido_vulneravel': False, 'excecao_renegociacao': False,
                'codigo_motivo': 'VEDACAO_DINHEIRO_NOVO_VULNERAVEL',
                'motivo': 'Oferta de dinheiro novo vedada pela Res. BCB nº 602 para cliente vulnerável ou com atraso ativo. Redirecionar para Renegociação sem dinheiro novo ou Painel de Dívidas.',
            }
        else:
            fit = 'ALTO_FIT'
            codigo_motivo = 'OFERTA_PERMITIDA'
            motivo = 'Produto adequado ao perfil financeiro e profissional do cliente.'
            if code == 'CONSIGNADO' and vinculo not in ('CLT_PUBLICO', 'SERVIDOR_ESTATUTARIO', 'APOSENTADO_INSS'):
                fit = 'SEM_FIT'
                codigo_motivo = 'SEM_FIT_PRODUTO'
                motivo = 'Consignado sem aderência ao vínculo profissional atual.'
            elif code == 'EMPRESTIMO_CLT' and vinculo not in ('CLT_PRIVADO', 'CLT_PUBLICO'):
                fit = 'SEM_FIT'
                codigo_motivo = 'SEM_FIT_PRODUTO'
                motivo = 'Empréstimo CLT disponível apenas para vínculo CLT.'
            elif code == 'SAQUE_FGTS' and not fgts_ok:
                fit = 'SEM_FIT'
                codigo_motivo = 'SEM_FIT_PRODUTO'
                motivo = 'Cliente sem conta FGTS elegível ao Saque-Aniversário.'
            elif code == 'CREDITO_PESSOAL' and poupanca_total >= 1_000_000:
                fit = 'MEDIO_FIT'
                codigo_motivo = 'OFERTA_PERMITIDA_COM_ALERTA'
                motivo = 'Cliente possui reserva em poupança relevante; exibir alerta educativo sobre juros do Crédito Pessoal (Res. 601/602).'
            elif body.flag_vulnerabilidade == 'MODERADA' and code == 'CREDITO_PESSOAL':
                fit = 'MEDIO_FIT'
                codigo_motivo = 'OFERTA_PERMITIDA_COM_ALERTA'
                motivo = 'Comprometimento moderado: recomendar linhas com garantia ou menor custo antes de Crédito Pessoal.'
            result = {
                'id_cliente': id_cliente, 'tipo_oferta': code, 'fit_produto': fit, 'vulneravel': False,
                'permitido_vulneravel': True, 'excecao_renegociacao': False,
                'codigo_motivo': codigo_motivo, 'motivo': motivo,
            }

        ev_id = str(uuid4())
        now_iso = stamp()
        ret_ate = five_years_later(now_iso)
        digest = authorization_hash({
            'evidencia_id': ev_id, 'correlation_id': request.state.correlation, 'id_cliente': id_cliente,
            'tipo_oferta': code, 'fit_produto': result['fit_produto'], 'codigo_motivo': result['codigo_motivo'],
            'avaliado_em': now_iso, 'retencao_ate': ret_ate,
        })
        with db.transaction() as conn:
            conn.execute(
                """INSERT INTO avaliacoes_suitability
                   (evidencia_id,correlation_id,id_cliente,tipo_oferta,valor_dinheiro_novo,flag_vulnerabilidade,fit_produto,vulneravel,permitido_vulneravel,excecao_renegociacao,codigo_motivo,motivo,avaliado_em,retencao_ate,hash_sha256)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    ev_id, request.state.correlation, id_cliente, code, body.valor_dinheiro_novo,
                    body.flag_vulnerabilidade, result['fit_produto'], 1 if result['vulneravel'] else 0,
                    1 if result['permitido_vulneravel'] else 0, 1 if result['excecao_renegociacao'] else 0,
                    result['codigo_motivo'], result['motivo'], now_iso, ret_ate, digest,
                ),
            )
        return ms_response(request, result)

    return app
