# Validação CHG-58 — Largura Compacta no Popup "Resetar Demo"

- **Data:** 28/12/2026
- **Branch:** `main`
- **Escopo:** [CHG-58](../sdd/changes/CHG-58-largura-compacta-popup-reset.md) (`RF-157`, `RNF-66`)
- **Aprovação prévia do usuário:** Explícita (`"Aprovado"`) antes da codificação (`AGENTS.md` §1.4).

## 1. Alterações validadas

- `app/static/css/style.css`: adicionada regra `#tool-dialog.is-compact { max-width: 420px; width: min(90vw, 420px); }`.
- `app/static/js/app.js`: aplica `is-compact` em `#tool-dialog` ao abrir `Resetar Demo` e remove ao abrir `Log de Ofertas (5 anos)`.
- `tests/test_browser.py`: validada classe `is-compact` e largura real renderizada `<= 421 px` no Chromium real.

## 2. Evidência de execução da suíte completa (`pytest`)

- **52 passed, 0 failed, 0 skipped** em **64,98 s** (Python 3.12.14, pytest 8.3.4).
- Schema preservado (**25 tabelas**), contratos preservados (**42 caminhos / 44 operações**), Constituição intacta e zero arquivos privados no Git.
