# Validação — CHG-61 (Contenção do botão "Renegociação (sem dinheiro novo)" no card Simulador)

- **Aprovação explícita:** registrada pelo usuário (`Aprovo`) antes da alteração de CSS.
- **Alteração aplicada:** `app/static/css/style.css` — `.simulator .phone` tornado flexível (`flex: 1 1 0; min-height: 360px; max-height: 604px`) e `.offer-controls` compactado no desktop (`@media (min-width: 851px)`).
- **Verificação geométrica no Chromium (`CA164-01`):** `tests/test_browser.py::test_ca164_renegociacao_button_contained_in_simulator_card` validou `btn.y + btn.height <= sim.y + sim.height + 1` e `btn.x + btn.width <= sim.x + sim.width + 1` sem overflow horizontal em **5 resoluções**: `1280×720`, `1366×768`, `1440×900`, `1920×1080` e `390×844`.
- **Suíte automatizada:** `.venv\Scripts\python.exe -m pytest -v` → **58 passed in 68.92s**.
- **Integridade:** nenhuma alteração em backend, 25 tabelas SQLite, 44 caminhos / 46 operações OpenAPI 3.0.3 ou Constituição.
