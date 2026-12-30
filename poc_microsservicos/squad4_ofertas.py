"""Squad 4 — Orquestrador de Ofertas (Porta 8004 · squad4_ofertas.db).

Orquestra chamadas HTTP reais entre portas via httpx2.AsyncClient:
  Squad 4 (:8004) -> Squad 1 (:8001 Consentimento)
                  -> Squad 3 (:8003 Painel de Dívidas 601)
                  -> Squad 2 (:8002 Suitability)
"""

from __future__ import annotations

import json
import os
from contextlib import asynccontextmanager
from pathlib import Path
from time import perf_counter
from typing import Annotated, Literal
from uuid import uuid4

import httpx2 as httpx
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from poc_microsservicos.common import CLIENTES_DEMO, correlation_id, open_sqlite, plus_five_years, sha256_canonical, to_cents, utc_now

OfferCode = Literal[
    'CONSIGNADO',
    'CREDITO_PESSOAL',
    'SAQUE_FGTS',
    'FINANCIAMENTO_VEICULOS_BENS',
    'RENEGOCIACAO_SEM_DINHEIRO_NOVO',
]


class OfferDispatchRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    id_cliente: Annotated[int, Field(strict=True, gt=0)]
    tipo_oferta: OfferCode
    valor_dinheiro_novo: Annotated[str, Field(pattern=r'^(0|[1-9][0-9]{0,9})\.[0-9]{2}$')] = '0.00'
    canal: Literal['APP_BANESTES', 'AGENCIA', 'NOVO_IB', 'PUSH_APP'] = 'APP_BANESTES'


def _init_db(db_path: Path) -> None:
    with open_sqlite(db_path) as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS evidencias_ofertas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                evidencia_id TEXT NOT NULL UNIQUE,
                correlation_id TEXT NOT NULL,
                id_cliente INTEGER NOT NULL,
                tipo_oferta TEXT NOT NULL,
                valor_dinheiro_novo INTEGER NOT NULL,
                canal TEXT NOT NULL,
                decisao TEXT NOT NULL CHECK (decisao IN ('PERMITIR', 'ALERTAR', 'SUPRIMIR')),
                codigo_motivo TEXT NOT NULL,
                motivo TEXT NOT NULL,
                saltos_http_json TEXT NOT NULL,
                ocorrido_em TEXT NOT NULL,
                retencao_ate TEXT NOT NULL,
                hash_sha256 TEXT NOT NULL CHECK (length(hash_sha256) = 64)
            );
            CREATE TRIGGER IF NOT EXISTS trg_s4_no_update BEFORE UPDATE ON evidencias_ofertas
            BEGIN SELECT RAISE(ABORT, 'Squad 4 append-only: UPDATE proibido'); END;
            CREATE TRIGGER IF NOT EXISTS trg_s4_no_delete BEFORE DELETE ON evidencias_ofertas
            BEGIN SELECT RAISE(ABORT, 'Squad 4 append-only: DELETE proibido'); END;
        """)


def create_app(
    db_path: str | Path | None = None,
    port: int = 8004,
    *,
    squad1_url: str | None = None,
    squad2_url: str | None = None,
    squad3_url: str | None = None,
) -> FastAPI:
    path = Path(db_path or os.getenv('SQUAD4_DB_PATH', 'runtime/poc/squad4_ofertas.db'))
    s1_url = (squad1_url or os.getenv('SQUAD1_URL', 'http://127.0.0.1:8001')).rstrip('/')
    s2_url = (squad2_url or os.getenv('SQUAD2_URL', 'http://127.0.0.1:8002')).rstrip('/')
    s3_url = (squad3_url or os.getenv('SQUAD3_URL', 'http://127.0.0.1:8003')).rstrip('/')
    _init_db(path)

    http_client: dict[str, httpx.AsyncClient] = {}

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        async with httpx.AsyncClient(timeout=5.0, trust_env=False) as client:
            http_client['client'] = client
            yield

    app = FastAPI(title='Squad 4 · Orquestrador de Ofertas (602)', version='1.0.0', lifespan=lifespan, max_body_size=1_048_576)
    app.state.db_path = path
    app.state.port = port

    @app.get('/saude')
    def saude():
        with open_sqlite(path) as db:
            total = db.execute('SELECT COUNT(*) FROM evidencias_ofertas').fetchone()[0]
        return {
            'squad': 'Squad 4 · Orquestrador 602',
            'porta': port,
            'banco': path.name,
            'status': 'ok',
            'evidencias_5_anos': total,
            'upstreams': {'squad1': s1_url, 'squad2': s2_url, 'squad3': s3_url},
        }

    @app.get('/api/v1/ofertas/auditoria')
    def auditoria():
        with open_sqlite(path) as db:
            rows = [dict(r) for r in db.execute('SELECT * FROM evidencias_ofertas ORDER BY id DESC LIMIT 30').fetchall()]
        for r in rows:
            r['saltos_http'] = json.loads(r.pop('saltos_http_json'))
        return {'servico': 'squad4_ofertas', 'porta': port, 'banco': path.name, 'total': len(rows), 'itens': rows}

    @app.post('/api/v1/ofertas/disparar')
    async def disparar_oferta(
        body: OfferDispatchRequest,
        x_correlation_id: Annotated[str | None, Header(alias='X-Correlation-ID')] = None,
    ):
        if body.id_cliente not in CLIENTES_DEMO:
            raise HTTPException(status_code=404, detail='Cliente não encontrado')
        corr = correlation_id(x_correlation_id)
        client = http_client['client']
        headers = {'X-Correlation-ID': corr}
        hops: list[dict] = []

        async def call_service(label: str, method: str, url: str, payload: dict | None = None) -> dict:
            t0 = perf_counter()
            resp = await client.request(method, url, json=payload, headers=headers)
            ms = round((perf_counter() - t0) * 1000, 1)
            data = resp.json()
            hops.append({
                'origem': f'Squad 4 (:{port})',
                'destino': label,
                'metodo': method,
                'url': url,
                'status_http': resp.status_code,
                'duracao_ms': ms,
                'banco_destino': data.get('banco'),
            })
            if resp.status_code >= 400:
                raise HTTPException(status_code=502, detail=f'Upstream {label} retornou HTTP {resp.status_code}')
            return data

        # 1) Squad 1 (:8001) — Consentimento
        s1 = await call_service('Squad 1 · Consentimento', 'GET', f'{s1_url}/api/v1/consentimentos/{body.id_cliente}')
        # 2) Squad 3 (:8003) — Painel de Dívidas 601 (Gold)
        s3 = await call_service('Squad 3 · Painel 601', 'GET', f'{s3_url}/api/v1/painel-dividas/{body.id_cliente}?consumidor=SQUAD4_ORQUESTRADOR')
        gold = s3['resumo_gold']
        # 3) Squad 2 (:8002) — Suitability e Vulnerabilidade
        s2 = await call_service(
            'Squad 2 · Suitability',
            'POST',
            f'{s2_url}/api/v1/suitability/{body.id_cliente}/avaliar',
            {
                'tipo_oferta': body.tipo_oferta,
                'valor_dinheiro_novo': body.valor_dinheiro_novo,
                'flag_vulnerabilidade': gold['flag_vulnerabilidade'],
                'possui_atraso': gold['possui_atraso'],
                'comprometimento_pct': gold['comprometimento_renda_pct'],
            },
        )

        opt_in_ok = True if body.tipo_oferta == 'RENEGOCIACAO_SEM_DINHEIRO_NOVO' else bool(s1['escolhas'].get(body.tipo_oferta, {}).get('autorizada'))
        if not opt_in_ok:
            decisao, cod, motivo = 'SUPRIMIR', 'OPT_OUT_OU_NAO_AUTORIZADO', 'Oferta suprimida (Res. 602): cliente não autorizou ou revogou esta modalidade no Squad 1.'
        elif not s2['permitido_vulneravel'] or s2['fit_produto'] == 'SEM_FIT':
            decisao, cod, motivo = 'SUPRIMIR', s2['codigo_motivo'], s2['motivo']
        elif s2['fit_produto'] == 'MEDIO_FIT':
            decisao, cod, motivo = 'ALERTAR', s2['codigo_motivo'], s2['motivo']
        else:
            decisao, cod, motivo = 'PERMITIR', s2['codigo_motivo'], s2['motivo']

        ev_id = str(uuid4())
        now = utc_now()
        ret = plus_five_years(now)
        digest = sha256_canonical({
            'evidencia_id': ev_id,
            'correlation_id': corr,
            'id_cliente': body.id_cliente,
            'tipo_oferta': body.tipo_oferta,
            'canal': body.canal,
            'decisao': decisao,
            'codigo_motivo': cod,
            'ocorrido_em': now,
            'retencao_ate': ret,
        })
        with open_sqlite(path) as db:
            db.execute(
                """INSERT INTO evidencias_ofertas
                   (evidencia_id, correlation_id, id_cliente, tipo_oferta, valor_dinheiro_novo, canal, decisao, codigo_motivo, motivo, saltos_http_json, ocorrido_em, retencao_ate, hash_sha256)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (ev_id, corr, body.id_cliente, body.tipo_oferta, to_cents(body.valor_dinheiro_novo), body.canal, decisao, cod, motivo, json.dumps(hops, ensure_ascii=False), now, ret, digest),
            )

        result = {
            'servico': 'squad4_ofertas',
            'porta': port,
            'banco': path.name,
            'correlation_id': corr,
            'id_cliente': body.id_cliente,
            'tipo_oferta': body.tipo_oferta,
            'canal': body.canal,
            'decisao': decisao,
            'codigo_motivo': cod,
            'motivo': motivo,
            'saltos_http': hops,
            'resumo_squads': {
                'squad1_opt_in': opt_in_ok,
                'squad3_comprometimento_pct': gold['comprometimento_renda_pct'],
                'squad3_vulnerabilidade': gold['flag_vulnerabilidade'],
                'squad2_fit': s2['fit_produto'],
            },
            'auditoria': {
                'evidencia_id': ev_id,
                'retencao_ate': ret,
                'politica_retencao': 'BCB_5_ANOS_IMUTAVEL',
                'hash_sha256': digest,
            },
        }
        return JSONResponse(result, status_code=403 if decisao == 'SUPRIMIR' else 200)

    return app
