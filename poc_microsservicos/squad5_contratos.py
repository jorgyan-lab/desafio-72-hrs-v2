"""Squad 5 — Microsserviço de Contratos e Devolução Pix-Crédito (Porta 8005 · squad5_contratos.db).

Antes de efetivar qualquer contrato, consulta o Squad 3 (:8003 Painel de Dívidas 601)
via HTTP real (httpx2.AsyncClient) para cumprir o Art. 5º e Art. 6º da Res. BCB nº 601.
"""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path
from time import perf_counter
from typing import Annotated, Literal
from uuid import uuid4

import httpx2 as httpx
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field, StrictBool

from poc_microsservicos.common import CLIENTES_DEMO, correlation_id, open_sqlite, to_cents, to_reais, utc_now


class ContratoInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    id_cliente: Annotated[int, Field(strict=True, gt=0)]
    modalidade: Literal['SAQUE_FGTS', 'FINANCIAMENTO_VEICULOS_BENS', 'CREDITO_NO_PIX']
    valor_solicitado: Annotated[str, Field(pattern=r'^(0|[1-9][0-9]{0,9})\.[0-9]{2}$')]
    quantidade_parcelas: Annotated[int, Field(strict=True, ge=1, le=60)]
    ciente_condicoes: StrictBool


def _init_db(db_path: Path) -> None:
    with open_sqlite(db_path) as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS contratos_credito (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contrato_id TEXT NOT NULL UNIQUE,
                correlation_id TEXT NOT NULL,
                id_cliente INTEGER NOT NULL,
                modalidade TEXT NOT NULL,
                valor_liberado INTEGER NOT NULL,
                quantidade_parcelas INTEGER NOT NULL,
                valor_parcela INTEGER NOT NULL,
                status TEXT NOT NULL CHECK (status IN ('ATIVO', 'ESTORNADO_SPI')),
                contratado_em TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS devolucoes_pix (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                devolucao_id TEXT NOT NULL UNIQUE,
                contrato_id TEXT NOT NULL,
                correlation_id TEXT NOT NULL,
                valor_estornado INTEGER NOT NULL,
                encargo_cobrado INTEGER NOT NULL DEFAULT 0,
                estornado_em TEXT NOT NULL
            );
        """)


def create_app(
    db_path: str | Path | None = None,
    port: int = 8005,
    *,
    squad3_url: str | None = None,
) -> FastAPI:
    path = Path(db_path or os.getenv('SQUAD5_DB_PATH', 'runtime/poc/squad5_contratos.db'))
    s3_url = (squad3_url or os.getenv('SQUAD3_URL', 'http://127.0.0.1:8003')).rstrip('/')
    _init_db(path)

    http_client: dict[str, httpx.AsyncClient] = {}

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        async with httpx.AsyncClient(timeout=5.0, trust_env=False) as client:
            http_client['client'] = client
            yield

    app = FastAPI(title='Squad 5 · Contratos e Devolução SPI', version='1.0.0', lifespan=lifespan, max_body_size=1_048_576)
    app.state.db_path = path
    app.state.port = port

    @app.get('/saude')
    def saude():
        with open_sqlite(path) as db:
            ct = db.execute('SELECT COUNT(*) FROM contratos_credito').fetchone()[0]
            dv = db.execute('SELECT COUNT(*) FROM devolucoes_pix').fetchone()[0]
        return {
            'squad': 'Squad 5 · Contratos & SPI',
            'porta': port,
            'banco': path.name,
            'status': 'ok',
            'contratos': ct,
            'devolucoes_spi': dv,
            'upstreams': {'squad3': s3_url},
        }

    @app.get('/api/v1/contratos/{id_cliente}')
    def listar_contratos(id_cliente: Annotated[int, Field(gt=0)]):
        with open_sqlite(path) as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM contratos_credito WHERE id_cliente=? ORDER BY id DESC', (id_cliente,)).fetchall()]
        for r in rows:
            r['valor_liberado'] = to_reais(r['valor_liberado'])
            r['valor_parcela'] = to_reais(r['valor_parcela'])
        return {'servico': 'squad5_contratos', 'porta': port, 'banco': path.name, 'itens': rows}

    @app.post('/api/v1/contratos')
    async def contratar(
        body: ContratoInput,
        x_correlation_id: Annotated[str | None, Header(alias='X-Correlation-ID')] = None,
    ):
        if body.id_cliente not in CLIENTES_DEMO:
            raise HTTPException(status_code=404, detail='Cliente não encontrado')
        if not body.ciente_condicoes:
            raise HTTPException(status_code=422, detail='Ciência formal obrigatória (Res. BCB nº 601, Art. 6º).')
        corr = correlation_id(x_correlation_id)
        client = http_client['client']

        t0 = perf_counter()
        resp = await client.post(
            f'{s3_url}/api/v1/painel-dividas/{body.id_cliente}/simular',
            json={
                'modalidade': body.modalidade,
                'valor_solicitado': body.valor_solicitado,
                'quantidade_parcelas': body.quantidade_parcelas,
                'consumidor': 'SQUAD5_CONTRATOS',
            },
            headers={'X-Correlation-ID': corr},
        )
        ms = round((perf_counter() - t0) * 1000, 1)
        sim = resp.json()
        hop = {
            'origem': f'Squad 5 (:{port})',
            'destino': 'Squad 3 · Painel 601',
            'metodo': 'POST',
            'url': f'{s3_url}/api/v1/painel-dividas/{body.id_cliente}/simular',
            'status_http': resp.status_code,
            'duracao_ms': ms,
            'banco_destino': sim.get('banco'),
        }

        if body.modalidade != 'SAQUE_FGTS' and sim.get('recomendacao') == 'BLOQUEADO_RISCO':
            return JSONResponse(
                {
                    'servico': 'squad5_contratos',
                    'porta': port,
                    'banco': path.name,
                    'correlation_id': corr,
                    'erro': 'RISCO_COMPROMETIMENTO_EXCEDIDO',
                    'mensagem': f"Contratação bloqueada pelo Painel 601 (comprometimento projetado {sim['comprometimento_projetado_pct']}%).",
                    'simulacao_squad3': sim,
                    'saltos_http': [hop],
                },
                status_code=422,
            )

        contrato_id = f"CT-{uuid4().hex[:8].upper()}"
        now = utc_now()
        with open_sqlite(path) as db:
            db.execute(
                """INSERT INTO contratos_credito
                   (contrato_id, correlation_id, id_cliente, modalidade, valor_liberado, quantidade_parcelas, valor_parcela, status, contratado_em)
                   VALUES (?, ?, ?, ?, ?, ?, ?, 'ATIVO', ?)""",
                (contrato_id, corr, body.id_cliente, body.modalidade, to_cents(body.valor_solicitado), body.quantidade_parcelas, to_cents(sim['valor_parcela']), now),
            )
        return JSONResponse(
            {
                'servico': 'squad5_contratos',
                'porta': port,
                'banco': path.name,
                'correlation_id': corr,
                'contrato': {
                    'contrato_id': contrato_id,
                    'id_cliente': body.id_cliente,
                    'modalidade': body.modalidade,
                    'valor_liberado': body.valor_solicitado,
                    'quantidade_parcelas': body.quantidade_parcelas,
                    'valor_parcela': sim['valor_parcela'],
                    'status': 'ATIVO',
                },
                'simulacao_squad3': sim,
                'saltos_http': [hop],
            },
            status_code=201,
        )

    @app.post('/api/v1/contratos/{contrato_id}/estornar-spi')
    def estornar_spi(
        contrato_id: str,
        x_correlation_id: Annotated[str | None, Header(alias='X-Correlation-ID')] = None,
    ):
        corr = correlation_id(x_correlation_id)
        with open_sqlite(path) as db:
            row = db.execute('SELECT * FROM contratos_credito WHERE contrato_id=?', (contrato_id,)).fetchone()
            if not row:
                raise HTTPException(status_code=404, detail='Contrato não encontrado')
            if row['status'] == 'ESTORNADO_SPI':
                raise HTTPException(status_code=409, detail='Contrato já estornado via SPI')
            dev_id = f"DEV-{uuid4().hex[:8].upper()}"
            now = utc_now()
            db.execute("UPDATE contratos_credito SET status='ESTORNADO_SPI' WHERE contrato_id=?", (contrato_id,))
            db.execute(
                """INSERT INTO devolucoes_pix (devolucao_id, contrato_id, correlation_id, valor_estornado, encargo_cobrado, estornado_em)
                   VALUES (?, ?, ?, ?, 0, ?)""",
                (dev_id, contrato_id, corr, row['valor_liberado'], now),
            )
        return {
            'servico': 'squad5_contratos',
            'porta': port,
            'banco': path.name,
            'correlation_id': corr,
            'devolucao_id': dev_id,
            'contrato_id': contrato_id,
            'valor_estornado': to_reais(row['valor_liberado']),
            'encargo_cobrado': '0.00',
            'status': 'ESTORNADO_SPI',
        }

    return app
