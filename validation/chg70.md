# Validação CHG-70 — Remover exibição de queries SQL do painel "Diagrama: Endpoints ↔ Banco"

- **Branch:** `feat/diagrama-endpoints-banco`
- **Aprovação prévia do usuário:** Sim (`AGENTS.md` §1.4)
- **Suíte executada:** `.venv\Scripts\python.exe -m pytest -v`
- **Resultado:** **66 passed in 61.50s** (0 falhas)

## Cobertura do critério de aceite (BDD)

- **CA182-01 (`tests/test_browser.py::test_ca180_ca181_diagram_tabs_roundtrip_and_sql_json_modal` e `test_ca171_ca173_web_simulator_360_view_and_flow_json_popup`):** validado no Chromium que o painel **Diagrama: Endpoints ↔ Banco** exibe as setas de ida e volta até o **Banco SQLite** com rótulos amigáveis (`Leitura · ...` / `Gravação · ...` → `Retorno · N tabelas`) sem exibir `SELECT`, `INSERT`, `UPDATE`, `DELETE` ou contagem `SQL` na legenda, métricas ou diagrama; e que o modal `#inspector-dialog` exibe apenas os chips das **Tabelas acessadas no Banco** + **Request JSON** + **Response JSON**, sem lista de queries SQL (`.sql-ops-list` ausente).
