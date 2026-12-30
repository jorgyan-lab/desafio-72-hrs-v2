# Validação — CHG-67 (Tela prévia de seleção de cliente no Simulador Web)

- **Aprovação explícita:** registrada pelo usuário (`pode`) antes da alteração de código.
- **Alterações aplicadas:**
  - `app/static/js/app.js` + `app/static/css/style.css`: adicionada tela inicial dedicada de seleção de cliente (`state.web.view = 'select'`) ao clicar em **Agência Web**, exibindo os 3 cartões de clientes sem disparar chamadas financeiras antecipadamente; ao selecionar um cliente, carrega a visão 360º ao vivo no **Fluxo em tempo real** e oferece botão `← Trocar cliente` para voltar à seleção.
- **Verificação no Chromium (`CA174-01`):** `tests/test_browser.py::test_ca171_ca173_web_simulator_360_view_and_flow_json_popup` confirmou 3 cards de seleção sem `.web-kpi-strip` nem `/capacidades/painel-dividas/` antes do clique, disparo das 6 APIs após selecionar Carlos, popup JSON no clique do Fluxo e retorno à seleção via `← Trocar cliente`.
- **Suíte automatizada:** `.venv\Scripts\python.exe -m pytest -v` → **60 passed in 80.44s**.
- **Integridade:** 0 alterações de backend, **25 tabelas** SQLite preservadas, **44 caminhos / 46 operações** OpenAPI 3.0.3 preservados e Constituição (`sdd/01-constitution.md`) intacta.
