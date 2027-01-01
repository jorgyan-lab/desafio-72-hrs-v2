# Validação CHG-71 — Remover barra de legendas e exibir apenas chamadas de API e retornos na Sequência ao vivo

- **Branch:** `feat/diagrama-endpoints-banco`
- **Aprovação prévia do usuário:** Sim (`AGENTS.md` §1.4)
- **Suíte executada:** `.venv\Scripts\python.exe -m pytest -v` (todos os 66 testes aprovados)

## Cobertura do critério de aceite (BDD)

- **CA183-01 (`tests/test_browser.py::test_ca180_ca181_diagram_tabs_roundtrip_and_sql_json_modal`):** validado no Chromium que `.diagram-legend` não existe no DOM, que `#seq-svg` renderiza exclusivamente chamadas de API (`req` / `ext`) e retornos HTTP (`ret-ok` / `ret-err`) em 3 raias (`Canal ⇄ API Interna ⇄ APIs Externas`) sem setas de banco (`sql-r`/`sql-w` = 0; 6 passos no login = 3 idas + 3 voltas), preservando o modal `#inspector-dialog` no clique e a aba **`Mapa completo`** com todos os endpoints e 25 tabelas.
