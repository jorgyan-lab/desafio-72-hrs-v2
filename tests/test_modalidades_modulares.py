"""Testes estruturais da arquitetura modular app/modalidades/ (CHG-54 / CHG-62)."""
from pathlib import Path
from app.modalidades import MODULES, financiamento_veiculos, saque_fgts


def test_ca166_only_implemented_modalidades_registered():
    expected_codes = {
        'FINANCIAMENTO_VEICULOS_BENS',
        'SAQUE_FGTS',
    }
    assert {mod.CODIGO for mod in MODULES} == expected_codes
    for mod in MODULES:
        assert callable(mod.build_router)
        assert isinstance(mod.NOME, str) and mod.NOME
    assert Path('app/modalidades/financiamento_veiculos.py').exists()
    assert Path('app/modalidades/saque_fgts.py').exists()
    assert callable(saque_fgts.calculate_saque_fgts)
    assert callable(financiamento_veiculos.calculate_veiculos)
    for removed in (
        '_template.py',
        'antecipacao_credito.py',
        'consignado.py',
        'credito_imobiliario.py',
        'credito_pessoal.py',
        'emprestimo_clt.py',
    ):
        assert not (Path('app/modalidades') / removed).exists()
