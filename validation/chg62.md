# Validação — CHG-62 (Exibir apenas modalidades implementadas em Empréstimos)

- **Aprovação explícita:** registrada pelo usuário (`Pode.`) antes da alteração de código.
- **Alterações aplicadas:**
  - `app/operations.py`: `catalog_loan_modalities()` filtrado para `codigo IN ('FINANCIAMENTO_VEICULOS_BENS', 'SAQUE_FGTS')` — tela **Empréstimos** exibe exclusivamente as 2 modalidades implementadas (produtos PF obrigatórios da GECRE).
  - `app/modalidades/`: removidos os 5 stubs vazios opcionais (`antecipacao_credito.py`, `consignado.py`, `credito_imobiliario.py`, `credito_pessoal.py`, `emprestimo_clt.py`) e `_template.py`; `app/modalidades/__init__.py` registra apenas `financiamento_veiculos` e `saque_fgts`.
- **Suíte automatizada:** `.venv\Scripts\python.exe -m pytest -v` → **58 passed in 71.32s** (`CA165-01` e `CA166-01` aprovados em backend e Chromium).
- **Integridade:** 25 tabelas SQLite, 44 caminhos / 46 operações OpenAPI 3.0.3, Painel de Dívidas 601, Orquestrador de Ofertas 602, Pix-Crédito + Devolução SPI 603, exportador CSV (CHG-60) e Constituição (`sdd/01-constitution.md`) preservados integralmente.
