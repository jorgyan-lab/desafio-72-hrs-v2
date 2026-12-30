"""Utilitários compartilhados da PoC isolada de microsserviços (zero dependência do app principal)."""

from __future__ import annotations

import hashlib
import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from uuid import UUID, uuid4

CLIENTES_DEMO = {
    1: {
        'id_cliente': 1,
        'nome': 'Carlos Devedor',
        'vinculo': 'CLT_PRIVADO',
        'salario_mensal': '4000.00',
        'poupanca': '500.00',
        'possui_fgts': True,
    },
    2: {
        'id_cliente': 2,
        'nome': 'Mariana Boa Pagadora',
        'vinculo': 'CLT_PUBLICO',
        'salario_mensal': '6000.00',
        'poupanca': '0.00',
        'possui_fgts': True,
    },
    3: {
        'id_cliente': 3,
        'nome': 'Pedro Poupador',
        'vinculo': 'SERVIDOR_ESTATUTARIO',
        'salario_mensal': '8000.00',
        'poupanca': '50000.00',
        'possui_fgts': False,
    },
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')


def plus_five_years(iso_utc: str) -> str:
    dt = datetime.fromisoformat(iso_utc.replace('Z', '+00:00'))
    try:
        future = dt.replace(year=dt.year + 5)
    except ValueError:
        future = dt.replace(year=dt.year + 5, day=28)
    return future.isoformat().replace('+00:00', 'Z')


def correlation_id(raw: str | None) -> str:
    try:
        return str(UUID(raw or ''))
    except (ValueError, TypeError):
        return str(uuid4())


def sha256_canonical(payload: dict) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')
    return hashlib.sha256(encoded).hexdigest()


def to_cents(value: str) -> int:
    return int((Decimal(value) * 100).quantize(Decimal('1'), rounding=ROUND_HALF_UP))


def to_reais(cents_val: int) -> str:
    return format(Decimal(cents_val) / Decimal(100), '.2f')


@contextmanager
def open_sqlite(db_path: Path):
    db_path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(db_path), timeout=10)
    con.row_factory = sqlite3.Row
    con.execute('PRAGMA busy_timeout=5000')
    try:
        yield con
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()
