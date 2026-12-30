"""Squad 1 — Microsserviço de Consentimento (Porta 8001 · squad1_consentimento.db)."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Annotated, Literal
from uuid import uuid4

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field, StrictBool

from poc_microsservicos.common import CLIENTES_DEMO, correlation_id, open_sqlite, plus_five_years, sha256_canonical, utc_now

OfferType = Literal['CONSIGNADO', 'CREDITO_PESSOAL', 'SAQUE_FGTS', 'FINANCIAMENTO_VEICULOS_BENS', 'CREDITO_NO_PIX']


class ConsentInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    tipo_oferta: OfferType
    autorizada: StrictBool


def _init_db(db_path: Path) -> None:
    with open_sqlite(db_path) as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS consentimentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                evidencia_id TEXT NOT NULL UNIQUE,
                correlation_id TEXT NOT NULL,
                id_cliente INTEGER NOT NULL,
                tipo_oferta TEXT NOT NULL,
                norma_referencia TEXT NOT NULL,
                acao TEXT NOT NULL CHECK (acao IN ('AUTORIZADA', 'REVOGADA')),
                ocorrido_em TEXT NOT NULL,
                retencao_ate TEXT NOT NULL,
                hash_sha256 TEXT NOT NULL CHECK (length(hash_sha256) = 64)
            );
            CREATE TRIGGER IF NOT EXISTS trg_s1_no_update BEFORE UPDATE ON consentimentos
            BEGIN SELECT RAISE(ABORT, 'Squad 1 append-only: UPDATE proibido'); END;
            CREATE TRIGGER IF NOT EXISTS trg_s1_no_delete BEFORE DELETE ON consentimentos
            BEGIN SELECT RAISE(ABORT, 'Squad 1 append-only: DELETE proibido'); END;
        """)


def create_app(db_path: str | Path | None = None, port: int = 8001) -> FastAPI:
    path = Path(db_path or os.getenv('SQUAD1_DB_PATH', 'runtime/poc/squad1_consentimento.db'))
    _init_db(path)

    app = FastAPI(title='Squad 1 · Consentimento (602/603)', version='1.0.0', max_body_size=1_048_576)
    app.state.db_path = path
    app.state.port = port

    @app.get('/saude')
    def saude():
        with open_sqlite(path) as db:
            total = db.execute('SELECT COUNT(*) FROM consentimentos').fetchone()[0]
        return {
            'squad': 'Squad 1 · Consentimento',
            'porta': port,
            'banco': path.name,
            'status': 'ok',
            'registros_consentimento': total,
        }

    @app.get('/api/v1/consentimentos/{id_cliente}')
    def listar_consentimentos(
        id_cliente: Annotated[int, Field(gt=0)],
        x_correlation_id: Annotated[str | None, Header(alias='X-Correlation-ID')] = None,
    ):
        if id_cliente not in CLIENTES_DEMO:
            raise HTTPException(status_code=404, detail='Cliente não encontrado')
        corr = correlation_id(x_correlation_id)
        with open_sqlite(path) as db:
            rows = db.execute(
                'SELECT * FROM consentimentos WHERE id_cliente=? ORDER BY id DESC',
                (id_cliente,),
            ).fetchall()
        latest: dict[str, dict] = {}
        for r in rows:
            if r['tipo_oferta'] not in latest:
                latest[r['tipo_oferta']] = dict(r)
        escolhas = {}
        for code in ('CONSIGNADO', 'CREDITO_PESSOAL', 'SAQUE_FGTS', 'FINANCIAMENTO_VEICULOS_BENS', 'CREDITO_NO_PIX'):
            item = latest.get(code)
            escolhas[code] = {
                'autorizada': bool(item and item['acao'] == 'AUTORIZADA'),
                'status': item['acao'] if item else 'NAO_CONFIGURADA',
                'evidencia_id': item['evidencia_id'] if item else None,
                'retencao_ate': item['retencao_ate'] if item else None,
            }
        return {
            'servico': 'squad1_consentimento',
            'porta': port,
            'banco': path.name,
            'correlation_id': corr,
            'id_cliente': id_cliente,
            'escolhas': escolhas,
            'historico_total': len(rows),
        }

    @app.post('/api/v1/consentimentos/{id_cliente}')
    def gravar_consentimento(
        id_cliente: Annotated[int, Field(gt=0)],
        body: ConsentInput,
        x_correlation_id: Annotated[str | None, Header(alias='X-Correlation-ID')] = None,
    ):
        if id_cliente not in CLIENTES_DEMO:
            raise HTTPException(status_code=404, detail='Cliente não encontrado')
        corr = correlation_id(x_correlation_id)
        ev_id = str(uuid4())
        now = utc_now()
        ret = plus_five_years(now)
        acao = 'AUTORIZADA' if body.autorizada else 'REVOGADA'
        norma = 'BCB_603' if body.tipo_oferta == 'CREDITO_NO_PIX' else 'BCB_602'
        digest = sha256_canonical({
            'evidencia_id': ev_id,
            'correlation_id': corr,
            'id_cliente': id_cliente,
            'tipo_oferta': body.tipo_oferta,
            'norma_referencia': norma,
            'acao': acao,
            'ocorrido_em': now,
            'retencao_ate': ret,
        })
        with open_sqlite(path) as db:
            db.execute(
                """INSERT INTO consentimentos
                   (evidencia_id, correlation_id, id_cliente, tipo_oferta, norma_referencia, acao, ocorrido_em, retencao_ate, hash_sha256)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (ev_id, corr, id_cliente, body.tipo_oferta, norma, acao, now, ret, digest),
            )
        return {
            'servico': 'squad1_consentimento',
            'porta': port,
            'banco': path.name,
            'correlation_id': corr,
            'id_cliente': id_cliente,
            'tipo_oferta': body.tipo_oferta,
            'acao': acao,
            'norma_referencia': norma,
            'auditoria': {
                'evidencia_id': ev_id,
                'retencao_ate': ret,
                'politica_retencao': 'BCB_5_ANOS_IMUTAVEL',
                'hash_sha256': digest,
            },
        }

    return app
