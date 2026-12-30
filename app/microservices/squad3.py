"""Squad 3 — Painel de Dívidas, Open Finance, SCR e Pipeline Medallion (Res. 601 · Porta 8003)."""

from __future__ import annotations

import json
import os
from contextlib import asynccontextmanager
from decimal import Decimal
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
from app.microservices.schemas import SQUAD3_SCHEMA, SquadDatabase, seed_squad3
from app.models import MAX_MONEY, cents, reais
from app.operations import authorization_hash, dto, five_years_later, require


def create_app(
    db_path: str | Path = 'runtime/microservices/squad3_painel.db',
    *,
    port: int = 8003,
    squad1_url: str | None = None,
    squad3_url: str | None = None,
    squad5_url: str | None = None,
    gateway_url: str | None = None,
    trace_collector: DistributedTrace | None = None,
) -> FastAPI:
    db = SquadDatabase(
        db_path,
        SQUAD3_SCHEMA,
        seed_fn=seed_squad3,
        drop_triggers=('trg_evidencias_painel_no_delete',),
        reset_tables=('evidencias_painel_dividas', 'semantic_painel_dividas', 'datalake_silver_dividas', 'datalake_bronze_raw', 'carteira_scr', 'obrigacoes_open_finance'),
    )
    clock = DemoClock()
    http = SquadHTTP({
        'squad1': squad1_url or os.getenv('SQUAD1_URL', 'http://127.0.0.1:8001'),
        'squad3': squad3_url or os.getenv('SQUAD3_URL', f'http://127.0.0.1:{port}'),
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
        title='Squad 3 · Painel de Dívidas & Medallion (Res. 601)',
        version='2.0.0',
        lifespan=lifespan,
        max_body_size=1_048_576,
    )
    app.state.database = db
    app.state.clock = clock
    install_squad_middleware(
        app,
        squad_label='Squad 3 · Painel 601',
        port=port,
        db_name=Path(db_path).name,
        trace_collector=trace_collector,
        gateway_url=gateway_url,
    )
    register_error_handlers(app)

    def _record_evidence(conn, cid: int, corr: str, consumidor: str, acao: str, resumo: dict, alertas: list) -> dict:
        ev_id = str(uuid4())
        ocorrido_em = stamp()
        retencao_ate = five_years_later(ocorrido_em)
        resumo_json = json.dumps(resumo, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
        alertas_json = json.dumps(alertas, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
        digest = authorization_hash({
            'evidencia_id': ev_id, 'correlation_id': corr, 'id_cliente': cid,
            'consumidor': consumidor, 'acao': acao, 'resumo_json': resumo_json,
            'alertas_json': alertas_json, 'ocorrido_em': ocorrido_em, 'retencao_ate': retencao_ate,
        })
        conn.execute(
            """INSERT INTO evidencias_painel_dividas
               (evidencia_id,correlation_id,id_cliente,consumidor,acao,resumo_json,alertas_json,ocorrido_em,retencao_ate,hash_sha256)
               VALUES(?,?,?,?,?,?,?,?,?,?)""",
            (ev_id, corr, cid, consumidor, acao, resumo_json, alertas_json, ocorrido_em, retencao_ate, digest),
        )
        return {
            'evidencia_id': ev_id, 'correlation_id': corr, 'ocorrido_em': ocorrido_em,
            'retencao_ate': retencao_ate, 'politica_retencao': 'BCB_5_ANOS_IMUTAVEL', 'hash_sha256': digest,
        }

    def _build_painel(cid: int, corr: str, consumidor: str, core_ctx: dict, of_payload=None, scr_payload=None, modalidade=None, instituicao=None) -> dict:
        salario_cents = int(core_ctx.get('salario_mensal_cents', 0))
        core_items = core_ctx.get('core_items', [])
        with db.transaction() as conn:
            bronze_entries = [
                (
                    'CORE_BANESTES',
                    {
                        'fonte': 'CORE_BANESTES',
                        'itens': [
                            {
                                **c,
                                'saldo_devedor_nominal': reais(c['saldo_devedor_nominal']),
                                'valor_vincendo': reais(c['valor_vincendo']),
                                'valor_vencido': reais(c['valor_vencido']),
                                'parcela_mensal': reais(c['parcela_mensal']),
                            }
                            for c in core_items
                        ],
                    },
                    len(core_items),
                )
            ]
            if of_payload is not None:
                bronze_entries.append(('OPEN_FINANCE', of_payload, len(of_payload.get('itens', []))))
            if scr_payload is not None:
                bronze_entries.append(('SCR_BACEN', scr_payload, len(scr_payload.get('itens', []))))
            for fonte, payload_obj, qty in bronze_entries:
                conn.execute(
                    'INSERT INTO datalake_bronze_raw(correlation_id,id_cliente,fonte,payload_json,quantidade_registros) VALUES(?,?,?,?,?)',
                    (corr, cid, fonte, json.dumps(payload_obj, ensure_ascii=False, separators=(',', ':')), qty),
                )
            bronze_total = sum(qty for _, _, qty in bronze_entries)

            merged = {}
            duplicatas_removidas = 0
            for item in core_items:
                merged[item['chave_contrato_canonica']] = {**item, 'origem_principal': 'CORE_BANESTES', 'fontes': ['CORE_BANESTES'], 'duplicata_removida': 0}
            for item in (of_payload or {}).get('itens', []):
                key = item['chave_contrato_canonica']
                merged[key] = {
                    'chave_contrato_canonica': key, 'instituicao': item['instituicao'], 'tipo_obrigacao': item['tipo_obrigacao'],
                    'codigo_modalidade': item['codigo_modalidade'], 'origem_principal': 'OPEN_FINANCE', 'fontes': ['OPEN_FINANCE'],
                    'duplicata_removida': 0, 'criterio_apuracao': 'OPEN_FINANCE_DATA_APRESENTACAO',
                    'data_base': item['data_posicao'], 'saldo_devedor_nominal': cents(item['saldo_devedor_nominal']),
                    'valor_vincendo': cents(item['valor_vincendo']), 'valor_vencido': cents(item['valor_vencido']),
                    'dias_atraso': 0, 'parcela_mensal': cents(item['parcela_mensal']), 'parcelas_vincendas': item['parcelas_vincendas'],
                }
            for item in (scr_payload or {}).get('itens', []):
                key = item['chave_contrato_canonica']
                if key in merged:
                    duplicatas_removidas += 1
                    merged[key]['duplicata_removida'] = 1
                    if 'SCR_BACEN' not in merged[key]['fontes']:
                        merged[key]['fontes'].append('SCR_BACEN')
                    merged[key]['dias_atraso'] = max(merged[key]['dias_atraso'], int(item.get('dias_atraso', 0)))
                else:
                    merged[key] = {
                        'chave_contrato_canonica': key, 'instituicao': item['instituicao'], 'tipo_obrigacao': item['tipo_obrigacao'],
                        'codigo_modalidade': item['codigo_modalidade'], 'origem_principal': 'SCR_BACEN', 'fontes': ['SCR_BACEN'],
                        'duplicata_removida': 0, 'criterio_apuracao': 'ULTIMO_DIA_MES_ANTERIOR',
                        'data_base': item['data_base'], 'saldo_devedor_nominal': cents(item['saldo_devedor_nominal']),
                        'valor_vincendo': cents(item['valor_vincendo']), 'valor_vencido': cents(item['valor_vencido']),
                        'dias_atraso': int(item.get('dias_atraso', 0)), 'parcela_mensal': cents(item['parcela_mensal']),
                        'parcelas_vincendas': item['parcelas_vincendas'],
                    }

            silver_rows = []
            for rec in merged.values():
                fontes_txt = '+'.join(rec['fontes'])
                cur = conn.execute(
                    """INSERT INTO datalake_silver_dividas
                       (correlation_id,id_cliente,chave_contrato_canonica,instituicao,tipo_obrigacao,codigo_modalidade,origem_principal,fontes_encontradas,duplicata_removida,criterio_apuracao,data_base,saldo_devedor_nominal,valor_vincendo,valor_vencido,dias_atraso,parcela_mensal,parcelas_vincendas)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (corr, cid, rec['chave_contrato_canonica'], rec['instituicao'], rec['tipo_obrigacao'], rec['codigo_modalidade'], rec['origem_principal'], fontes_txt, rec['duplicata_removida'], rec['criterio_apuracao'], rec['data_base'], rec['saldo_devedor_nominal'], rec['valor_vincendo'], rec['valor_vencido'], rec['dias_atraso'], rec['parcela_mensal'], rec['parcelas_vincendas']),
                )
                silver_rows.append(one(conn, 'SELECT * FROM datalake_silver_dividas WHERE id_silver=?', (cur.lastrowid,)))

            divida_total = sum(r['saldo_devedor_nominal'] for r in silver_rows)
            total_vincendo = sum(r['valor_vincendo'] for r in silver_rows)
            total_vencido = sum(r['valor_vencido'] for r in silver_rows)
            parcela_total = sum(r['parcela_mensal'] for r in silver_rows)
            maior_atraso = max((r['dias_atraso'] for r in silver_rows), default=0)
            comprometimento_bps = int((Decimal(parcela_total) * Decimal(10000) / Decimal(salario_cents)).quantize(Decimal('1'))) if salario_cents > 0 else 0
            capacidade_residual = salario_cents - parcela_total
            alerta_40 = 1 if comprometimento_bps >= 4000 else 0
            possui_atraso = 1 if (total_vencido > 0 or maior_atraso > 0) else 0
            if comprometimento_bps >= 4000 or comprometimento_bps > 3500 or (salario_cents > 0 and capacidade_residual < 60_000) or maior_atraso > 30:
                flag_vuln = 'ALTA'
            elif comprometimento_bps > 3000 or possui_atraso:
                flag_vuln = 'MODERADA'
            else:
                flag_vuln = 'BAIXA'
            fontes_consultadas = [f for f, _, _ in bronze_entries]
            cur = conn.execute(
                """INSERT INTO semantic_painel_dividas
                   (correlation_id,id_cliente,consumidor,fontes_consultadas,salario_mensal,divida_total_consolidada,total_vincendo,total_vencido,parcela_mensal_consolidada,comprometimento_renda_bps,capacidade_mensal_residual,alerta_40_pct,possui_atraso,maior_atraso_dias,flag_vulnerabilidade,duplicatas_removidas)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (corr, cid, consumidor, ','.join(fontes_consultadas), salario_cents, divida_total, total_vincendo, total_vencido, parcela_total, comprometimento_bps, capacidade_residual, alerta_40, possui_atraso, maior_atraso, flag_vuln, duplicatas_removidas),
            )
            gold = one(conn, 'SELECT * FROM semantic_painel_dividas WHERE id_semantic=?', (cur.lastrowid,))
            alertas = []
            if alerta_40:
                alertas.append({'codigo': 'COMPROMETIMENTO_40_PCT', 'artigo': 'Res. BCB 601, Art. 7º, IV', 'severidade': 'ALTA', 'mensagem': f"Comprometimento da capacidade mensal ({format(Decimal(comprometimento_bps) / 100, '.2f')}%) atingiu ou superou 40%."})
            if possui_atraso:
                alertas.append({'codigo': 'OBRIGACOES_VENCIDAS', 'artigo': 'Res. BCB 601, Art. 7º, III', 'severidade': 'ALTA' if maior_atraso > 30 else 'MODERADA', 'mensagem': f"Existem valores vencidos em aberto (R$ {reais(total_vencido)}; maior atraso {maior_atraso} dias)."})
            if flag_vuln == 'ALTA':
                alertas.append({'codigo': 'ENDIVIDAMENTO_DESPROPORCIONAL', 'artigo': 'Res. BCB 601, Art. 7º, II e III', 'severidade': 'ALTA', 'mensagem': 'Indício de endividamento elevado; novas ofertas/contratações sujeitas a proteção contra superendividamento.'})
            resumo_gold = {
                'salario_mensal': reais(gold['salario_mensal']),
                'divida_total_consolidada': reais(gold['divida_total_consolidada']),
                'total_vincendo': reais(gold['total_vincendo']),
                'total_vencido': reais(gold['total_vencido']),
                'parcela_mensal_consolidada': reais(gold['parcela_mensal_consolidada']),
                'comprometimento_renda_pct': format(Decimal(gold['comprometimento_renda_bps']) / 100, '.2f'),
                'capacidade_mensal_residual': reais(gold['capacidade_mensal_residual']),
                'alerta_40_pct': bool(gold['alerta_40_pct']),
                'possui_atraso': bool(gold['possui_atraso']),
                'maior_atraso_dias': gold['maior_atraso_dias'],
                'flag_vulnerabilidade': gold['flag_vulnerabilidade'],
            }
            auditoria = _record_evidence(conn, cid, corr, consumidor, 'CONSULTA_PAINEL', resumo_gold, alertas)

        all_obrigacoes = [dto(r) for r in silver_rows]
        inst_filter = instituicao.strip().upper() if instituicao else None
        mod_filter = modalidade.strip().upper() if modalidade else None
        filtered = [
            o for o in all_obrigacoes
            if (not inst_filter or o['instituicao'].upper() == inst_filter)
            and (not mod_filter or o['codigo_modalidade'].upper() == mod_filter or o['tipo_obrigacao'].upper() == mod_filter)
        ]
        return {
            'consumidor': consumidor,
            'fontes': {
                'core_banestes': True,
                'open_finance_autorizado': of_payload is not None,
                'scr_autorizado': scr_payload is not None,
                'consultadas': fontes_consultadas,
            },
            'resumo_gold': resumo_gold,
            'alertas_risco': alertas,
            'obrigacoes': filtered,
            'filtros_disponiveis': {
                'instituicoes': sorted({o['instituicao'] for o in all_obrigacoes}),
                'modalidades': sorted({o['codigo_modalidade'] for o in all_obrigacoes}),
            },
            'arquitetura_dados': {
                'camada_bronze': 'datalake_bronze_raw',
                'bronze_registros_ingeridos': bronze_total,
                'camada_silver': 'datalake_silver_dividas',
                'silver_contratos_unicos': len(all_obrigacoes),
                'duplicatas_removidas': duplicatas_removidas,
                'camada_gold': 'semantic_painel_dividas',
            },
            'auditoria': auditoria,
        }

    async def _fetch_external_sources(request: Request, cid: int):
        sources = await http.call(request, 'squad1', 'GET', f'/internal/v1/clientes/{cid}/fontes-painel', client_id=cid, technical=True)
        of_payload = await http.call(request, 'squad3', 'GET', f'/external/open-finance/v1/obrigacoes/{cid}', client_id=cid) if sources['open_finance_autorizado'] else None
        scr_payload = await http.call(request, 'squad3', 'GET', f'/external/scr/v1/carteira/{cid}', client_id=cid) if sources['scr_autorizado'] else None
        return of_payload, scr_payload

    @app.get('/saude')
    def saude():
        return {'id': 'squad3', 'squad': 'Squad 3 · Painel 601', 'porta': port, 'banco_sqlite': Path(db_path).name, 'tabelas': db.tables(), 'status': 'ok'}

    @app.post('/internal/demo/reset')
    def internal_reset(request: Request):
        db.reset()
        clock.reset()
        return ms_response(request, {'reiniciado': True, 'relogio': clock.snapshot()})

    @app.post('/internal/demo/relogio/avancar')
    def internal_advance_clock(request: Request, body: m.AdvanceClockInput):
        return ms_response(request, clock.advance(body.horas))

    @app.get('/external/open-finance/v1/obrigacoes/{id_cliente}')
    async def external_open_finance(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        await http.call(request, 'squad5', 'GET', f'/internal/v1/clientes/{id_cliente}/existe', client_id=id_cliente, technical=True)
        with db.connect() as conn:
            rows = many(conn, 'SELECT * FROM obrigacoes_open_finance WHERE id_cliente=? AND ativo=1 ORDER BY id_obrigacao_of', (id_cliente,))
        return ms_response(request, {'fonte': 'OPEN_FINANCE', 'criterio_apuracao': 'OPEN_FINANCE_DATA_APRESENTACAO', 'data_posicao': '2027-07-01', 'itens': [dto(r) for r in rows]})

    @app.get('/external/scr/v1/carteira/{id_cliente}')
    async def external_scr(request: Request, id_cliente: m.Id):
        validate_client_header(request, id_cliente)
        await http.call(request, 'squad5', 'GET', f'/internal/v1/clientes/{id_cliente}/existe', client_id=id_cliente, technical=True)
        with db.connect() as conn:
            rows = many(conn, 'SELECT * FROM carteira_scr WHERE id_cliente=? AND ativo=1 ORDER BY id_registro_scr', (id_cliente,))
        return ms_response(request, {'fonte': 'SCR_BACEN', 'criterio_apuracao': 'ULTIMO_DIA_MES_ANTERIOR', 'data_base': '2027-06-30', 'itens': [dto(r) for r in rows]})

    @app.get('/api/v1/capacidades/painel-dividas/{id_cliente}')
    async def painel_dividas(
        request: Request,
        id_cliente: m.Id,
        consumidor: Annotated[str, Query(min_length=2, max_length=40)] = 'APP_PF_BANESTES',
        modalidade: Annotated[str | None, Query(max_length=40)] = None,
        instituicao: Annotated[str | None, Query(max_length=40)] = None,
    ):
        validate_client_header(request, id_cliente)
        core_ctx = await http.call(request, 'squad5', 'GET', f'/internal/v1/clientes/{id_cliente}/contexto-painel', client_id=id_cliente, technical=True)
        of_payload, scr_payload = await _fetch_external_sources(request, id_cliente)
        return ms_response(request, _build_painel(id_cliente, request.state.correlation, consumidor, core_ctx, of_payload, scr_payload, modalidade, instituicao), 200)

    @app.get('/api/v1/capacidades/painel-dividas/{id_cliente}/evolucao')
    async def painel_dividas_evolucao(
        request: Request,
        id_cliente: m.Id,
        consumidor: Annotated[str, Query(min_length=2, max_length=40)] = 'APP_PF_BANESTES',
    ):
        validate_client_header(request, id_cliente)
        await http.call(request, 'squad5', 'GET', f'/internal/v1/clientes/{id_cliente}/existe', client_id=id_cliente, technical=True)
        with db.connect() as conn:
            latest = one(conn, 'SELECT * FROM semantic_painel_dividas WHERE id_cliente=? ORDER BY id_semantic DESC LIMIT 1', (id_cliente,))
        if latest is None:
            core_ctx = await http.call(request, 'squad5', 'GET', f'/internal/v1/clientes/{id_cliente}/contexto-painel', client_id=id_cliente, technical=True)
            of_payload, scr_payload = await _fetch_external_sources(request, id_cliente)
            _build_painel(id_cliente, request.state.correlation, consumidor, core_ctx, of_payload, scr_payload)
            with db.connect() as conn:
                latest = one(conn, 'SELECT * FROM semantic_painel_dividas WHERE id_cliente=? ORDER BY id_semantic DESC LIMIT 1', (id_cliente,))
        competencias = ['2027-02', '2027-03', '2027-04', '2027-05', '2027-06', '2027-07']
        factors = [Decimal('0.76'), Decimal('0.82'), Decimal('0.88'), Decimal('0.93'), Decimal('0.97'), Decimal('1.00')] if latest['flag_vulnerabilidade'] == 'ALTA' else [Decimal('1.15'), Decimal('1.12'), Decimal('1.09'), Decimal('1.06'), Decimal('1.03'), Decimal('1.00')]
        salario = latest['salario_mensal']
        meses = []
        for comp, factor in zip(competencias, factors):
            div_m = int((Decimal(latest['divida_total_consolidada']) * factor).quantize(Decimal('1')))
            parc_m = int((Decimal(latest['parcela_mensal_consolidada']) * factor).quantize(Decimal('1')))
            pct_bps = int((Decimal(parc_m) * Decimal(10000) / Decimal(salario)).quantize(Decimal('1'))) if salario > 0 else 0
            meses.append({'competencia': comp, 'divida_total': reais(div_m), 'parcela_mensal': reais(parc_m), 'comprometimento_pct': format(Decimal(pct_bps) / 100, '.2f')})
        with db.transaction() as conn:
            auditoria = _record_evidence(conn, id_cliente, request.state.correlation, consumidor, 'EVOLUCAO_PAINEL', {'competencias': len(meses), 'ultimo_comprometimento_pct': meses[-1]['comprometimento_pct']}, [])
        return ms_response(request, {'consumidor': consumidor, 'limite_alerta_pct': '40.00', 'meses': meses, 'auditoria': auditoria}, 200)

    @app.post('/api/v1/capacidades/painel-dividas/{id_cliente}/simular')
    async def painel_dividas_simular(request: Request, id_cliente: m.Id, body: m.PainelSimulationInput):
        validate_client_header(request, id_cliente)
        valor_cents = cents(body.valor_solicitado)
        require(0 < valor_cents <= MAX_MONEY, 422, 'VALOR_INVALIDO', 'Informe um valor positivo dentro do limite permitido.')
        n = body.quantidade_parcelas
        core_ctx = await http.call(request, 'squad5', 'GET', f'/internal/v1/clientes/{id_cliente}/contexto-painel', client_id=id_cliente, technical=True)
        with db.connect() as conn:
            latest = one(conn, 'SELECT * FROM semantic_painel_dividas WHERE id_cliente=? ORDER BY id_semantic DESC LIMIT 1', (id_cliente,))
        if latest is None:
            of_payload, scr_payload = await _fetch_external_sources(request, id_cliente)
            _build_painel(id_cliente, request.state.correlation, body.consumidor, core_ctx, of_payload, scr_payload)
            with db.connect() as conn:
                latest = one(conn, 'SELECT * FROM semantic_painel_dividas WHERE id_cliente=? ORDER BY id_semantic DESC LIMIT 1', (id_cliente,))

        vinculo = core_ctx.get('tipo_vinculo')
        poupanca_total = int(core_ctx.get('poupanca_total_cents', 0))
        mod_names = core_ctx.get('modalidades_nomes', {})
        rates = {
            'CONSIGNADO': Decimal('0.0135') if vinculo == 'CLT_PUBLICO' else Decimal('0.0155'),
            'EMPRESTIMO_CLT': Decimal('0.0165') if vinculo == 'CLT_PUBLICO' else Decimal('0.0195'),
            'SAQUE_FGTS': Decimal('0.0179'),
            'ANTECIPACAO_CREDITO': Decimal('0.0190'),
            'CREDITO_IMOBILIARIO': Decimal('0.0085'),
            'FINANCIAMENTO_VEICULOS_BENS': Decimal('0.0145'),
            'CREDITO_PESSOAL': Decimal('0.0390'),
        }
        rate = rates[body.codigo_modalidade]
        factor = (Decimal(1) + rate) ** n
        pmt_cents = int((Decimal(valor_cents) * rate * factor / (factor - Decimal(1))).quantize(Decimal('1'))) if rate > 0 else int((Decimal(valor_cents) / Decimal(n)).quantize(Decimal('1')))
        total_pagar = pmt_cents * n
        total_juros = max(0, total_pagar - valor_cents)
        cet_anual = format((((Decimal(1) + rate) ** 12) - Decimal(1)) * Decimal(100), '.2f')
        salario = latest['salario_mensal']
        parcela_atual = latest['parcela_mensal_consolidada']
        impacto_mensal = 0 if body.codigo_modalidade == 'SAQUE_FGTS' else pmt_cents
        parcela_proj = parcela_atual + impacto_mensal
        peso_nova_bps = int((Decimal(impacto_mensal) * Decimal(10000) / Decimal(salario)).quantize(Decimal('1'))) if salario > 0 else 0
        comp_atual_bps = latest['comprometimento_renda_bps']
        comp_proj_bps = int((Decimal(parcela_proj) * Decimal(10000) / Decimal(salario)).quantize(Decimal('1'))) if salario > 0 else 0
        capacidade_residual = salario - parcela_proj
        alerta_40 = comp_proj_bps >= 4000
        max_40 = max(0, int((Decimal(salario) * Decimal('0.3999')).quantize(Decimal('1'))) - parcela_atual) if salario > 0 else 0
        max_min_ex = max(0, salario - 60_000 - parcela_atual) if salario > 0 else 0
        parcela_max_segura = min(max_40, max_min_ex)

        alertas = []
        if body.codigo_modalidade == 'EMPRESTIMO_CLT' and vinculo not in ('CLT_PRIVADO', 'CLT_PUBLICO'):
            alertas.append({'codigo': 'SUITABILITY', 'artigo': 'Res. BCB 601, Art. 7º, I', 'severidade': 'MODERADA', 'mensagem': 'Modalidade Empréstimo CLT inadequada ao seu vínculo profissional atual.'})
        elif body.codigo_modalidade == 'CONSIGNADO' and vinculo not in ('CLT_PUBLICO', 'SERVIDOR_ESTATUTARIO', 'APOSENTADO_INSS'):
            alertas.append({'codigo': 'SUITABILITY', 'artigo': 'Res. BCB 601, Art. 7º, I', 'severidade': 'MODERADA', 'mensagem': 'Modalidade Consignado inadequada ao seu vínculo profissional atual.'})
        elif body.codigo_modalidade == 'CREDITO_PESSOAL' and poupanca_total >= 1_000_000:
            alertas.append({'codigo': 'SUITABILITY', 'artigo': 'Res. BCB 601, Art. 7º, I', 'severidade': 'MODERADA', 'mensagem': 'Você possui reserva em poupança relevante; o Crédito Pessoal tem juros mais altos que alternativas com garantia ou uso parcial da reserva.'})
        if salario > 0 and capacidade_residual < 60_000:
            alertas.append({'codigo': 'AFFORDABILITY', 'artigo': 'Res. BCB 601, Art. 7º, II', 'severidade': 'ALTA', 'mensagem': f'A renda mensal livre após parcelas (R$ {reais(capacidade_residual)}) fica abaixo do mínimo existencial de R$ 600,00.'})
        if latest['possui_atraso'] or latest['flag_vulnerabilidade'] == 'ALTA':
            alertas.append({'codigo': 'ENDIVIDAMENTO_DESPROPORCIONAL', 'artigo': 'Res. BCB 601, Art. 7º, III', 'severidade': 'ALTA', 'mensagem': 'Há indícios de endividamento elevado ou parcelas em atraso na consolidação atual.'})
        if alerta_40:
            alertas.append({'codigo': 'COMPROMETIMENTO_40_PCT', 'artigo': 'Res. BCB 601, Art. 7º, IV', 'severidade': 'ALTA', 'mensagem': f"O comprometimento mensal projetado ({format(Decimal(comp_proj_bps) / 100, '.2f')}%) atinge ou supera o alerta de 40%."})

        if alerta_40 or (salario > 0 and capacidade_residual < 60_000) or latest['flag_vulnerabilidade'] == 'ALTA' or latest['maior_atraso_dias'] > 30:
            recomendacao = 'BLOQUEADO_RISCO'
        elif alertas:
            recomendacao = 'ALERTA_SUITABILITY'
        else:
            recomendacao = 'APROVAVEL'

        future_months = ['2027-08', '2027-09', '2027-10', '2027-11', '2027-12', '2028-01']
        evolucao_futura = []
        for idx, comp in enumerate(future_months, start=1):
            div_sem = max(0, latest['divida_total_consolidada'] - parcela_atual * idx)
            rem_new = max(0, total_pagar - pmt_cents * min(idx, n))
            div_com = div_sem + rem_new
            parc_m = parcela_atual + (impacto_mensal if idx <= n else 0)
            comp_m_bps = int((Decimal(parc_m) * Decimal(10000) / Decimal(salario)).quantize(Decimal('1'))) if salario > 0 else 0
            evolucao_futura.append({
                'competencia': comp,
                'divida_sem_operacao': reais(div_sem),
                'divida_com_operacao': reais(div_com),
                'comprometimento_sem_operacao_pct': format(Decimal(comp_atual_bps) / 100, '.2f'),
                'comprometimento_com_operacao_pct': format(Decimal(comp_m_bps) / 100, '.2f'),
            })

        resumo = {
            'codigo_modalidade': body.codigo_modalidade,
            'nome_modalidade': mod_names.get(body.codigo_modalidade, body.codigo_modalidade),
            'condicao_diferenciada': vinculo == 'CLT_PUBLICO' and body.codigo_modalidade in ('CONSIGNADO', 'EMPRESTIMO_CLT'),
            'valor_solicitado': reais(valor_cents),
            'quantidade_parcelas': n,
            'taxa_juros_mensal': format(rate, '.4f'),
            'cet_anual_estimado_pct': cet_anual,
            'valor_parcela': reais(pmt_cents),
            'total_juros': reais(total_juros),
            'valor_total_pagar': reais(total_pagar),
            'desconto_direto_fgts': body.codigo_modalidade == 'SAQUE_FGTS',
            'percentual_nova_parcela_pct': format(Decimal(peso_nova_bps) / 100, '.2f'),
            'comprometimento_atual_pct': format(Decimal(comp_atual_bps) / 100, '.2f'),
            'comprometimento_projetado_pct': format(Decimal(comp_proj_bps) / 100, '.2f'),
            'capacidade_mensal_residual': reais(capacidade_residual),
            'parcela_maxima_segura': reais(parcela_max_segura),
            'alerta_40_pct_projetado': alerta_40,
            'recomendacao': recomendacao,
        }
        with db.transaction() as conn:
            auditoria = _record_evidence(conn, id_cliente, request.state.correlation, body.consumidor, 'SIMULACAO_CREDITO', resumo, alertas)
        return ms_response(
            request,
            {
                'consumidor': body.consumidor,
                'simulacao': resumo,
                'alertas_risco': alertas,
                'limite_alerta_pct': '40.00',
                'evolucao_futura': evolucao_futura,
                'ciencia_formal_obrigatoria': True,
                'auditoria': auditoria,
            },
            200,
        )

    return app
