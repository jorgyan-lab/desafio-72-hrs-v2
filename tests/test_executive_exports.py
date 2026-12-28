"""Testes automatizados dos entregáveis executivos (CHG-60): CSVs Google Sheets e Roteiro Pitch 10 min."""

from __future__ import annotations

import csv
import re
from pathlib import Path

from tools.export_google_sheets import CSV_FILES, export_all_csvs

ROOT = Path(__file__).resolve().parent.parent
SHEETS_DIR = ROOT / 'docs' / 'entregaveis-sheets'
PITCH_DOC = ROOT / 'docs' / 'roteiro-pitch-10-minutos-google-slides.md'
HEX64_RE = re.compile(r'^[0-9a-f]{64}$')


def _read_csv_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    raw = path.read_bytes()
    assert raw.startswith(b'\xef\xbb\xbf'), f'{path.name} deve ser salvo em UTF-8 com BOM (utf-8-sig)'
    with path.open('r', encoding='utf-8-sig', newline='') as fh:
        reader = csv.DictReader(fh)
        return list(reader.fieldnames or []), list(reader)


def test_ca161_export_google_sheets_isolated_and_clean(tmp_path):
    """CA161-01: exportador gera os 5 CSVs em diretório isolado sem alterar runtime/simulador.db."""
    runtime_db = ROOT / 'runtime' / 'simulador.db'
    before_mtime = runtime_db.stat().st_mtime_ns if runtime_db.exists() else None

    generated = export_all_csvs(tmp_path)
    assert [p.name for p in generated] == list(CSV_FILES)
    for csv_path in generated:
        assert csv_path.exists()
        headers, rows = _read_csv_rows(csv_path)
        assert len(headers) >= 10
        assert len(rows) >= 5, f'{csv_path.name} deveria conter registros reais suficientes'
        text = csv_path.read_text(encoding='utf-8-sig')
        assert 'material-apoio' not in text

    # Verifica que os 5 arquivos versionados em docs/entregaveis-sheets/ também existem e são válidos
    for fname in CSV_FILES:
        versioned = SHEETS_DIR / fname
        assert versioned.exists(), f'Arquivo ausente em docs/entregaveis-sheets/: {fname}'
        _, rows = _read_csv_rows(versioned)
        assert len(rows) >= 5

    if before_mtime is not None:
        assert runtime_db.stat().st_mtime_ns == before_mtime


def test_ca162_squad4_csv_has_at_least_10_audited_cases_with_hashes():
    """CA162-01: CSV do Squad 4 contém >= 10 casos reais (PERMITIR/ALERTAR/SUPRIMIR, Renegociação, Pix 603, 5 anos, SHA-256)."""
    squad4_path = SHEETS_DIR / CSV_FILES[3]
    _, rows = _read_csv_rows(squad4_path)
    assert len(rows) >= 10

    decisions = {r['decisao'] for r in rows}
    assert {'PERMITIR', 'ALERTAR', 'SUPRIMIR'}.issubset(decisions)

    offer_types = {r['tipo_oferta'] for r in rows}
    assert 'RENEGOCIACAO_SEM_DINHEIRO_NOVO' in offer_types
    assert 'CREDITO_NO_PIX' in offer_types

    for r in rows:
        assert r['evidencia_id']
        assert r['correlation_id']
        assert r['politica_retencao'] == 'BCB_5_ANOS_IMUTAVEL'
        assert r['retencao_ate_utc'] > r['timestamp_utc']
        assert HEX64_RE.match(r['hash_sha256']), f"Hash inválido em {r['caso_teste']}: {r['hash_sha256']}"


def test_ca163_pitch_10_minutes_script_covers_all_mandatory_elements():
    """CA163-01: roteiro do Pitch tem 10 slides, 10:00, 5 Squads, 3 produtos GECRE, 6 áreas de campo e datas 2027."""
    assert PITCH_DOC.exists()
    text = PITCH_DOC.read_text(encoding='utf-8')

    for i in range(1, 11):
        assert f'### Slide {i:02d}' in text, f'Falta Slide {i:02d} no roteiro'

    required_terms = (
        '10:00',
        '31/03/2027',
        '01/07/2027',
        'Squad 1',
        'Squad 2',
        'Squad 3',
        'Squad 4',
        'Squad 5',
        'Saque FGTS',
        'Crédito no Pix',
        'Financiamento de Veículos/Bens',
        'GECAN',
        'GECEL',
        'GEMEP',
        'GECRE',
        'Riscos',
        'Compliance',
        '5 anos',
    )
    for term in required_terms:
        assert term in text, f'Termo obrigatório ausente no roteiro do Pitch: {term}'
