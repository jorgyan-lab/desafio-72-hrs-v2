"""Squad 4 — Orquestrador de Ofertas Ativas (Res. 602), Sino e Log Imutável de 5 Anos (Porta 8004)."""

from __future__ import annotations

import json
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
from app.microservices.schemas import SQUAD4_SCHEMA, SquadDatabase
from app.models import cents, reais
from app.operations import authorization_hash, five_years_later


def create_app(
    db_path: str | Path = 'runtime/microservices/squad4_ofertas.db',
    *,
    port: int = 8004,
    squad1_url: str | None = None,
    squad2_url: str | None = None,
    squad3_url: str | None = None,
    squad5_url: str | None = None,
    gateway_url: str | None = None,
    trace_collector: DistributedTrace | None = None,
) -> FastAPI:
    db = SquadDatabase(
        db_path,
        SQUAD4_SCHEMA,
        drop_triggers=('trg_evidencias_ofertas_no_delete',),
        reset_tables=('notificacoes_ofertas', 'evidencias_ofertas_disparadas'),
    )
    clock = DemoClock()
    http = SquadHTTP({
        'squad1': squad1_url or os.getenv('SQUAD1_URL', 'http://127.0.0.1:8001'),
        'squad2': squad2_url or os.getenv('SQUAD2_URL', 'http://127.0.0.1:8002'),
        'squad3': squad3_url or os.getenv('SQUAD3_URL', 'http://127.0.0.1:8003'),
        'squad5': squad5_url or os.getenv('SQUAD5_URL', 'http://127.0.0.1:8005'),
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
        title='Squad 4 · Orquestrador de Ofertas & Log 5 Anos (Res. 602)',
        version='2.0.0',
        lifespan=lifespan,
        max_body_size=1_048_576,
    )
    app.state.database = db
    app.state.clock = clock
    install_squad_middleware(
        app,
        squad_label='Squad 4 · Ofertas 602',
        port=port,
        db_name=Path(db_path).name,
        trace_collector=trace_collector,
        gateway_url=gateway_url,
    )
    register_error_handlers(app)

    @app.get('/saude')
    def saude():
        return {'id': 'squad4', 'squad': 'Squad 4 · Ofertas 602', 'porta': port, 'banco_sqlite': Path(db_path).name, 'tabelas': db.tables(), 'status': 'ok'}

    @app.post('/internal/demo/reset')
    def internal_reset(request: Request):
        db.reset()
        clock.reset()
        return ms_response(request, {'reiniciado': True, 'relogio': clock.snapshot()})

    @app.post('/internal/demo/relogio/avancar')
    def internal_advance_clock(request: Request, body: m.AdvanceClockInput):
        return ms_response(request, clock.advance(body.horas))

    @app.post('/api/v1/ofertas/disparar')
    async def dispatch_offer(request: Request, body: m.OfferDispatchInput):
        request.state.client = body.id_cliente
        prefs = await http.call(request, 'squad1', 'GET', f'/api/v1/clientes/{body.id_cliente}/preferencias-ofertas', client_id=body.id_cliente)
        painel = await http.call(request, 'squad3', 'GET', f'/api/v1/capacidades/painel-dividas/{body.id_cliente}?consumidor=ORQUESTRADOR_OFERTAS_602', client_id=body.id_cliente)
        gold = painel['resumo_gold']
        suitability = await http.call(
            request,
            'squad2',
            'POST',
            f'/api/v1/capacidades/suitability/{body.id_cliente}/avaliar',
            {
                'tipo_oferta': body.tipo_oferta,
                'valor_dinheiro_novo': body.valor_dinheiro_novo,
                'flag_vulnerabilidade': gold['flag_vulnerabilidade'],
                'possui_atraso': gold['possui_atraso'],
                'comprometimento_pct': gold['comprometimento_renda_pct'],
            },
            client_id=body.id_cliente,
        )

        code = body.tipo_oferta
        flag_vuln = gold['flag_vulnerabilidade']
        comp_pct = gold['comprometimento_renda_pct']
        dinheiro_novo_cents = cents(body.valor_dinheiro_novo)
        pref_map = {item['tipo_oferta']: item for item in prefs.get('itens', [])}
        offer_pref = pref_map.get(code)
        opt_in_ok = True if code == 'RENEGOCIACAO_SEM_DINHEIRO_NOVO' else bool(offer_pref and offer_pref['autorizada'])
        fit = suitability['fit_produto']

        if not opt_in_ok:
            decisao = 'SUPRIMIR'
            codigo_motivo = 'OPT_OUT_OU_NAO_AUTORIZADO'
            motivo = 'Oferta suprimida (Res. BCB nº 602): cliente não autorizou ou revogou o recebimento desta modalidade em Preferências de Ofertas.'
        elif not suitability['permitido_vulneravel']:
            decisao = 'SUPRIMIR'
            codigo_motivo = suitability['codigo_motivo']
            motivo = suitability['motivo']
        elif fit == 'SEM_FIT':
            decisao = 'SUPRIMIR'
            codigo_motivo = suitability['codigo_motivo']
            motivo = suitability['motivo']
        elif fit == 'MEDIO_FIT':
            decisao = 'ALERTAR'
            codigo_motivo = suitability['codigo_motivo']
            motivo = suitability['motivo']
        else:
            decisao = 'PERMITIR'
            codigo_motivo = suitability['codigo_motivo']
            motivo = suitability['motivo']

        trilha = [
            {'squad': 'Squad 1 · Consentimento', 'status': 'PASSOU' if opt_in_ok else 'BLOQUEADO', 'detalhe': 'Exceção de renegociação sem dinheiro novo (Res. 602)' if code == 'RENEGOCIACAO_SEM_DINHEIRO_NOVO' else ('Autorizado em Preferências de Ofertas' if opt_in_ok else 'Opt-out ou ainda não autorizado')},
            {'squad': 'Squad 3 · Affordability (Painel de Dívidas)', 'status': 'ALERTA' if flag_vuln != 'BAIXA' else 'PASSOU', 'detalhe': f"Comprometimento {comp_pct}% · Vulnerabilidade {flag_vuln} · Atraso {'sim' if gold['possui_atraso'] else 'não'}"},
            {'squad': 'Squad 2 · Suitability', 'status': 'BLOQUEADO' if (not suitability['permitido_vulneravel'] or fit == 'SEM_FIT') else ('ALERTA' if fit == 'MEDIO_FIT' else 'PASSOU'), 'detalhe': f"{fit} · {suitability['motivo']}"},
        ]

        titles = {
            'CONSIGNADO': 'Oferta de Empréstimo Consignado',
            'EMPRESTIMO_CLT': 'Oferta de Empréstimo CLT',
            'CREDITO_PESSOAL': 'Oferta de Crédito Pessoal',
            'ANTECIPACAO_CREDITO': 'Oferta de Antecipação de Crédito',
            'CREDITO_IMOBILIARIO': 'Oferta de Crédito Imobiliário',
            'FINANCIAMENTO_VEICULOS_BENS': 'Oferta de Financiamento de Veículos/Bens',
            'SAQUE_FGTS': 'Oferta de Saque FGTS',
            'RENEGOCIACAO_SEM_DINHEIRO_NOVO': 'Proposta de Renegociação (sem dinheiro novo)',
        }
        client_messages = {
            'RENEGOCIACAO_SEM_DINHEIRO_NOVO': 'Unifique suas parcelas atuais com juros menores e alívio mensal, sem contratar dinheiro novo.',
            'CREDITO_PESSOAL': 'Crédito Pessoal disponível. Atenção: compare taxas e avalie se usar parte da sua reserva é mais vantajoso.' if decisao == 'ALERTAR' else 'Você tem oferta de Crédito Pessoal disponível para simulação no app.',
        }
        titulo = titles.get(code, code)
        mensagem_cliente = client_messages.get(code, f'{titulo} disponível para simulação transparente no Painel de Dívidas.')

        evidencia_id = str(uuid4())
        ocorrido_em = stamp()
        retencao_ate = five_years_later(ocorrido_em)
        trilha_json = json.dumps(trilha, ensure_ascii=False, separators=(',', ':'))
        digest = authorization_hash({
            'evidencia_id': evidencia_id, 'correlation_id': request.state.correlation, 'id_cliente': body.id_cliente,
            'tipo_oferta': code, 'valor_dinheiro_novo': dinheiro_novo_cents, 'canal': body.canal,
            'decisao': decisao, 'codigo_motivo': codigo_motivo, 'flag_vulnerabilidade': flag_vuln,
            'fit_produto': fit, 'comprometimento_pct': comp_pct, 'ocorrido_em': ocorrido_em, 'retencao_ate': retencao_ate,
        })
        notificacao = None
        with db.transaction() as conn:
            conn.execute(
                """INSERT INTO evidencias_ofertas_disparadas
                   (evidencia_id,correlation_id,id_cliente,tipo_oferta,valor_dinheiro_novo,canal,decisao,codigo_motivo,motivo,flag_vulnerabilidade,fit_produto,comprometimento_pct,trilha_decisao_json,ocorrido_em,retencao_ate,hash_sha256)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (evidencia_id, request.state.correlation, body.id_cliente, code, dinheiro_novo_cents, body.canal, decisao, codigo_motivo, motivo, flag_vuln, fit, comp_pct, trilha_json, ocorrido_em, retencao_ate, digest),
            )
            if decisao in ('PERMITIR', 'ALERTAR'):
                cur = conn.execute(
                    """INSERT INTO notificacoes_ofertas
                       (id_cliente,evidencia_id,tipo_oferta,titulo,mensagem,decisao,lida,criada_em)
                       VALUES(?,?,?,?,?,?,0,?)""",
                    (body.id_cliente, evidencia_id, code, titulo, mensagem_cliente, decisao, ocorrido_em),
                )
                notificacao = one(conn, 'SELECT * FROM notificacoes_ofertas WHERE id_notificacao=?', (cur.lastrowid,))
                notificacao['lida'] = bool(notificacao['lida'])

        auditoria = {
            'evidencia_id': evidencia_id, 'correlation_id': request.state.correlation, 'ocorrido_em': ocorrido_em,
            'retencao_ate': retencao_ate, 'politica_retencao': 'BCB_5_ANOS_IMUTAVEL', 'hash_sha256': digest,
        }
        payload = {
            'id_cliente': body.id_cliente, 'tipo_oferta': code, 'valor_dinheiro_novo': reais(dinheiro_novo_cents),
            'canal': body.canal, 'decisao': decisao, 'codigo_motivo': codigo_motivo, 'motivo': motivo,
            'notificacao_entregue': notificacao is not None, 'notificacao': notificacao,
            'flag_vulnerabilidade': flag_vuln, 'fit_produto': fit, 'comprometimento_pct': comp_pct,
            'trilha_orquestracao': trilha, 'auditoria': auditoria,
        }
        status_code = 403 if decisao == 'SUPRIMIR' else 200
        err = {'codigo': codigo_motivo, 'mensagem': motivo} if decisao == 'SUPRIMIR' else None
        return ms_response(request, data=payload, status=status_code, error=err)

    @app.get('/api/v1/clientes/{id_cliente}/notificacoes-ofertas')
    async def offer_notifications(request: Request, id_cliente: m.Id, marcar_lidas: Annotated[bool, Query()] = False):
        validate_client_header(request, id_cliente)
        await http.call(request, 'squad5', 'GET', f'/internal/v1/clientes/{id_cliente}/existe', client_id=id_cliente, technical=True)
        with db.transaction() as conn:
            rows = many(conn, 'SELECT * FROM notificacoes_ofertas WHERE id_cliente=? ORDER BY id_notificacao DESC', (id_cliente,))
            unread_before = sum(1 for r in rows if not r['lida'])
            if marcar_lidas and unread_before > 0:
                conn.execute('UPDATE notificacoes_ofertas SET lida=1 WHERE id_cliente=? AND lida=0', (id_cliente,))
        itens = [{**r, 'lida': True if marcar_lidas else bool(r['lida'])} for r in rows]
        return ms_response(request, {'id_cliente': id_cliente, 'nao_lidas': 0 if marcar_lidas else unread_before, 'total': len(itens), 'itens': itens})

    @app.get('/api/v1/ofertas/auditoria')
    async def offer_audit_log(request: Request, limite: Annotated[int, Query(ge=1, le=200)] = 50):
        clients_data = await http.call(request, 'squad5', 'GET', '/api/v1/clientes', technical=True)
        names = {c['id_cliente']: c['nome_completo'] for c in clients_data.get('itens', [])}
        with db.connect() as conn:
            rows = many(conn, 'SELECT * FROM evidencias_ofertas_disparadas ORDER BY id_evidencia_oferta DESC LIMIT ?', (limite,))
        itens = []
        for r in rows:
            item = {
                **r,
                'nome_completo': names.get(r['id_cliente'], f"Cliente {r['id_cliente']}"),
                'valor_dinheiro_novo': reais(r['valor_dinheiro_novo']),
                'trilha_orquestracao': json.loads(r.pop('trilha_decisao_json')),
            }
            itens.append(item)
        return ms_response(request, {'politica_retencao': 'BCB_5_ANOS_IMUTAVEL', 'total': len(itens), 'itens': itens})

    return app
