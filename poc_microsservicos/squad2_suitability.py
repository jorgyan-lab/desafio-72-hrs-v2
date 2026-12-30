"""Squad 2 — Microsserviço de Suitability e Vulnerabilidade (Porta 8002 · squad2_suitability.db)."""

from __future__ import annotations

import os
from decimal import Decimal
from pathlib import Path
from typing import Annotated, Literal
from uuid import uuid4

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field, StrictBool

from poc_microsservicos.common import CLIENTES_DEMO, correlation_id, open_sqlite, to_cents, utc_now

ProductType = Literal[
    'CONSIGNADO',
    'CREDITO_PESSOAL',
    'SAQUE_FGTS',
    'FINANCIAMENTO_VEICULOS_BENS',
    'RENEGOCIACAO_SEM_DINHEIRO_NOVO',
]


class SuitabilityRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    tipo_oferta: ProductType
    valor_dinheiro_novo: Annotated[str, Field(pattern=r'^(0|[1-9][0-9]{0,9})\.[0-9]{2}$')] = '0.00'
    flag_vulnerabilidade: Literal['BAIXA', 'MODERADA', 'ALTA'] = 'BAIXA'
    possui_atraso: StrictBool = False
    comprometimento_pct: Annotated[str, Field(pattern=r'^(0|[1-9][0-9]{0,3})\.[0-9]{2}$')] = '0.00'


def _init_db(db_path: Path) -> None:
    with open_sqlite(db_path) as db:
        db.executescript("""
            CREATE TABLE IF NOT EXISTS avaliacoes_suitability (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                avaliacao_id TEXT NOT NULL UNIQUE,
                correlation_id TEXT NOT NULL,
                id_cliente INTEGER NOT NULL,
                tipo_oferta TEXT NOT NULL,
                fit_produto TEXT NOT NULL,
                vulneravel INTEGER NOT NULL,
                permitido_vulneravel INTEGER NOT NULL,
                codigo_motivo TEXT NOT NULL,
                motivo TEXT NOT NULL,
                avaliado_em TEXT NOT NULL
            );
        """)


def create_app(db_path: str | Path | None = None, port: int = 8002) -> FastAPI:
    path = Path(db_path or os.getenv('SQUAD2_DB_PATH', 'runtime/poc/squad2_suitability.db'))
    _init_db(path)

    app = FastAPI(title='Squad 2 · Suitability e Vulnerabilidade', version='1.0.0', max_body_size=1_048_576)
    app.state.db_path = path
    app.state.port = port

    @app.get('/saude')
    def saude():
        with open_sqlite(path) as db:
            total = db.execute('SELECT COUNT(*) FROM avaliacoes_suitability').fetchone()[0]
        return {
            'squad': 'Squad 2 · Suitability',
            'porta': port,
            'banco': path.name,
            'status': 'ok',
            'avaliacoes_registradas': total,
        }

    @app.post('/api/v1/suitability/{id_cliente}/avaliar')
    def avaliar(
        id_cliente: Annotated[int, Field(gt=0)],
        body: SuitabilityRequest,
        x_correlation_id: Annotated[str | None, Header(alias='X-Correlation-ID')] = None,
    ):
        cli = CLIENTES_DEMO.get(id_cliente)
        if not cli:
            raise HTTPException(status_code=404, detail='Cliente não encontrado')
        corr = correlation_id(x_correlation_id)
        dinheiro_novo = to_cents(body.valor_dinheiro_novo)
        vulneravel = body.flag_vulnerabilidade == 'ALTA' or body.possui_atraso or Decimal(body.comprometimento_pct) >= Decimal('40.00')

        permitido_vulneravel = True
        excecao_reneg = False
        if body.tipo_oferta == 'RENEGOCIACAO_SEM_DINHEIRO_NOVO':
            if dinheiro_novo > 0:
                fit, permitido_vulneravel, cod, motivo = (
                    'SEM_FIT', False, 'VEDACAO_DINHEIRO_NOVO_VULNERAVEL',
                    'Renegociação de alívio não pode incluir dinheiro novo (Res. 602).',
                )
            else:
                fit, excecao_reneg = 'ALTO_FIT', vulneravel
                cod = 'EXCECAO_RENEGOCIACAO_VULNERAVEL' if vulneravel else 'OFERTA_PERMITIDA'
                motivo = 'Exceção permitida pela Res. BCB nº 602: renegociação sem dinheiro novo.'
        elif vulneravel:
            fit, permitido_vulneravel, cod, motivo = (
                'SEM_FIT', False, 'VEDACAO_DINHEIRO_NOVO_VULNERAVEL',
                'Oferta de dinheiro novo vedada pela Res. BCB nº 602 para cliente vulnerável ou inadimplente.',
            )
        elif body.tipo_oferta == 'CONSIGNADO' and cli['vinculo'] not in ('CLT_PUBLICO', 'SERVIDOR_ESTATUTARIO'):
            fit, cod, motivo = 'SEM_FIT', 'SEM_FIT_PRODUTO', 'Consignado incompatível com o vínculo profissional.'
        elif body.tipo_oferta == 'SAQUE_FGTS' and not cli['possui_fgts']:
            fit, cod, motivo = 'SEM_FIT', 'SEM_FIT_PRODUTO', 'Cliente sem conta FGTS elegível ao Saque-Aniversário.'
        elif body.tipo_oferta == 'CREDITO_PESSOAL' and Decimal(cli['poupanca']) >= Decimal('10000.00'):
            fit, cod, motivo = 'MEDIO_FIT', 'OFERTA_PERMITIDA_COM_ALERTA', 'Cliente possui reserva relevante em poupança; exibir alerta educativo de suitability.'
        else:
            fit, cod, motivo = 'ALTO_FIT', 'OFERTA_PERMITIDA', 'Produto adequado ao perfil financeiro e profissional do cliente.'

        av_id = str(uuid4())
        now = utc_now()
        with open_sqlite(path) as db:
            db.execute(
                """INSERT INTO avaliacoes_suitability
                   (avaliacao_id, correlation_id, id_cliente, tipo_oferta, fit_produto, vulneravel, permitido_vulneravel, codigo_motivo, motivo, avaliado_em)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (av_id, corr, id_cliente, body.tipo_oferta, fit, int(vulneravel), int(permitido_vulneravel), cod, motivo, now),
            )
        return {
            'servico': 'squad2_suitability',
            'porta': port,
            'banco': path.name,
            'correlation_id': corr,
            'avaliacao_id': av_id,
            'id_cliente': id_cliente,
            'tipo_oferta': body.tipo_oferta,
            'fit_produto': fit,
            'vulneravel': vulneravel,
            'permitido_vulneravel': permitido_vulneravel,
            'excecao_renegociacao': excecao_reneg,
            'codigo_motivo': cod,
            'motivo': motivo,
        }

    return app
