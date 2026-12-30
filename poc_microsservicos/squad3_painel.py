"""Squad 3 — Microsserviço do Painel de Dívidas / Affordability 601 (Porta 8003 · squad3_painel.db)."""

from __future__ import annotations

import os
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Annotated
from uuid import uuid4

from fastapi import FastAPI, Header, HTTPException, Query
from pydantic import BaseModel, ConfigDict, Field

from poc_microsservicos.common import CLIENTES_DEMO, correlation_id, open_sqlite, to_cents, to_reais, utc_now

SEED_OBRIGACOES = [
    # Carlos (id=1): renda 4000 -> parcela consolidada 2000 (50%, ALTA + atraso)
    (1, 'BANESTES-CP-001', 'BANESTES', 'CORE', 'CREDITO_PESSOAL', 300_000, 10_000, 45),
    (1, 'SICOOB-FIN-001', 'SICOOB', 'OPEN_FINANCE+SCR_DEDUP', 'FINANCIAMENTO_VEICULOS_BENS', 1_200_000, 95_000, 0),
    (1, 'SICOOB-CC-002', 'SICOOB', 'OPEN_FINANCE', 'CARTAO_CREDITO', 180_000, 45_000, 0),
    (1, 'SICOOB-CE-003', 'SICOOB', 'OPEN_FINANCE', 'CHEQUE_ESPECIAL', 80_000, 25_000, 0),
    (1, 'FINANCEIRA-CP-004', 'FINANCEIRA_ALPHA', 'SCR', 'CREDITO_PESSOAL', 150_000, 25_000, 45),
    # Mariana (id=2): renda 6000 -> parcela 600 (10%, BAIXA)
    (2, 'SICOOB-CC-201', 'SICOOB', 'OPEN_FINANCE+SCR_DEDUP', 'CARTAO_CREDITO', 120_000, 40_000, 0),
    (2, 'PARCEIRO-202', 'BANCO_PARCEIRO', 'SCR', 'FINANCIAMENTO_VEICULOS_BENS', 240_000, 20_000, 0),
    # Pedro (id=3): renda 8000 -> parcela 320 (4%, BAIXA)
    (3, 'SICOOB-CC-301', 'SICOOB', 'OPEN_FINANCE+SCR_DEDUP', 'CARTAO_CREDITO', 32_000, 32_000, 0),
]


class SimulacaoInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    modalidade: Annotated[str, Field(min_length=2, max_length=40)]
    valor_solicitado: Annotated[str, Field(pattern=r'^(0|[1-9][0-9]{0,9})\.[0-9]{2}$')]
    quantidade_parcelas: Annotated[int, Field(strict=True, ge=1, le=120)]
    consumidor: Annotated[str, Field(min_length=2, max_length=40)] = 'SQUAD5_CONTRATOS'


def _init_db(db_path: Path) -> None:
    with open_sqlite(db_path) as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS obrigacoes_divida (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cliente INTEGER NOT NULL,
                chave_canonica TEXT NOT NULL UNIQUE,
                instituicao TEXT NOT NULL,
                fonte_medallion TEXT NOT NULL,
                modalidade TEXT NOT NULL,
                saldo_devedor INTEGER NOT NULL,
                parcela_mensal INTEGER NOT NULL,
                dias_atraso INTEGER NOT NULL DEFAULT 0
            );
            CREATE TABLE IF NOT EXISTS simulacoes_painel (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                simulacao_id TEXT NOT NULL UNIQUE,
                correlation_id TEXT NOT NULL,
                id_cliente INTEGER NOT NULL,
                consumidor TEXT NOT NULL,
                modalidade TEXT NOT NULL,
                valor_solicitado INTEGER NOT NULL,
                parcela_estimada INTEGER NOT NULL,
                comprometimento_projetado_pct TEXT NOT NULL,
                recomendacao TEXT NOT NULL,
                simulado_em TEXT NOT NULL
            );
        """)
        existing = db.execute('SELECT COUNT(*) FROM obrigacoes_divida').fetchone()[0]
        if existing == 0:
            db.executemany(
                """INSERT INTO obrigacoes_divida
                   (id_cliente, chave_canonica, instituicao, fonte_medallion, modalidade, saldo_devedor, parcela_mensal, dias_atraso)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                SEED_OBRIGACOES,
            )


def _compute_gold(db, id_cliente: int) -> dict:
    cli = CLIENTES_DEMO[id_cliente]
    salario = to_cents(cli['salario_mensal'])
    rows = [dict(r) for r in db.execute('SELECT * FROM obrigacoes_divida WHERE id_cliente=? ORDER BY id', (id_cliente,)).fetchall()]
    divida_total = sum(r['saldo_devedor'] for r in rows)
    parcela_total = sum(r['parcela_mensal'] for r in rows)
    max_atraso = max((r['dias_atraso'] for r in rows), default=0)
    possui_atraso = max_atraso > 0
    comp_pct = (Decimal(parcela_total) * Decimal(100) / Decimal(salario)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    residual = max(0, salario - parcela_total)
    if comp_pct >= Decimal('40.00') or possui_atraso or residual < 60_000:
        vuln = 'ALTA'
    elif comp_pct > Decimal('30.00'):
        vuln = 'MODERADA'
    else:
        vuln = 'BAIXA'
    return {
        'salario_mensal': to_reais(salario),
        'divida_total_consolidada': to_reais(divida_total),
        'parcela_mensal_consolidada': to_reais(parcela_total),
        'capacidade_mensal_residual': to_reais(residual),
        'comprometimento_renda_pct': format(comp_pct, '.2f'),
        'alerta_40_pct': comp_pct >= Decimal('40.00'),
        'possui_atraso': possui_atraso,
        'maior_atraso_dias': max_atraso,
        'flag_vulnerabilidade': vuln,
        'obrigacoes': rows,
    }


def create_app(db_path: str | Path | None = None, port: int = 8003) -> FastAPI:
    path = Path(db_path or os.getenv('SQUAD3_DB_PATH', 'runtime/poc/squad3_painel.db'))
    _init_db(path)

    app = FastAPI(title='Squad 3 · Painel de Dívidas 601 (Gold)', version='1.0.0', max_body_size=1_048_576)
    app.state.db_path = path
    app.state.port = port

    @app.get('/saude')
    def saude():
        with open_sqlite(path) as db:
            ob = db.execute('SELECT COUNT(*) FROM obrigacoes_divida').fetchone()[0]
            si = db.execute('SELECT COUNT(*) FROM simulacoes_painel').fetchone()[0]
        return {
            'squad': 'Squad 3 · Painel 601',
            'porta': port,
            'banco': path.name,
            'status': 'ok',
            'obrigacoes_silver_gold': ob,
            'simulacoes_registradas': si,
        }

    @app.get('/api/v1/painel-dividas/{id_cliente}')
    def consultar_painel(
        id_cliente: Annotated[int, Field(gt=0)],
        consumidor: Annotated[str, Query(min_length=2, max_length=40)] = 'FRONT_GATEWAY',
        x_correlation_id: Annotated[str | None, Header(alias='X-Correlation-ID')] = None,
    ):
        if id_cliente not in CLIENTES_DEMO:
            raise HTTPException(status_code=404, detail='Cliente não encontrado')
        corr = correlation_id(x_correlation_id)
        with open_sqlite(path) as db:
            gold = _compute_gold(db, id_cliente)
        return {
            'servico': 'squad3_painel',
            'porta': port,
            'banco': path.name,
            'correlation_id': corr,
            'consumidor': consumidor,
            'id_cliente': id_cliente,
            'resumo_gold': {k: v for k, v in gold.items() if k != 'obrigacoes'},
            'obrigacoes_count': len(gold['obrigacoes']),
        }

    @app.post('/api/v1/painel-dividas/{id_cliente}/simular')
    def simular_painel(
        id_cliente: Annotated[int, Field(gt=0)],
        body: SimulacaoInput,
        x_correlation_id: Annotated[str | None, Header(alias='X-Correlation-ID')] = None,
    ):
        if id_cliente not in CLIENTES_DEMO:
            raise HTTPException(status_code=404, detail='Cliente não encontrado')
        corr = correlation_id(x_correlation_id)
        valor_c = to_cents(body.valor_solicitado)
        rate = Decimal('0.0145') if body.modalidade == 'FINANCIAMENTO_VEICULOS_BENS' else Decimal('0.0250')
        n = body.quantidade_parcelas
        factor = (Decimal(1) + rate) ** n
        pmt = int((Decimal(valor_c) * (rate * factor) / (factor - Decimal(1))).quantize(Decimal('1'), rounding=ROUND_HALF_UP))
        with open_sqlite(path) as db:
            gold = _compute_gold(db, id_cliente)
            salario = to_cents(gold['salario_mensal'])
            parcela_atual = to_cents(gold['parcela_mensal_consolidada'])
            nova_total = parcela_atual + pmt
            proj_pct = (Decimal(nova_total) * Decimal(100) / Decimal(salario)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            alerta_40 = proj_pct >= Decimal('40.00')
            blocked = alerta_40 or gold['flag_vulnerabilidade'] == 'ALTA' or (salario - nova_total) < 60_000
            rec = 'BLOQUEADO_RISCO' if blocked else 'APROVAVEL'
            sim_id = str(uuid4())
            db.execute(
                """INSERT INTO simulacoes_painel
                   (simulacao_id, correlation_id, id_cliente, consumidor, modalidade, valor_solicitado, parcela_estimada, comprometimento_projetado_pct, recomendacao, simulado_em)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (sim_id, corr, id_cliente, body.consumidor, body.modalidade, valor_c, pmt, format(proj_pct, '.2f'), rec, utc_now()),
            )
        return {
            'servico': 'squad3_painel',
            'porta': port,
            'banco': path.name,
            'correlation_id': corr,
            'simulacao_id': sim_id,
            'id_cliente': id_cliente,
            'modalidade': body.modalidade,
            'valor_parcela': to_reais(pmt),
            'comprometimento_atual_pct': gold['comprometimento_renda_pct'],
            'comprometimento_projetado_pct': format(proj_pct, '.2f'),
            'alerta_40_pct_projetado': alerta_40,
            'recomendacao': rec,
        }

    return app
