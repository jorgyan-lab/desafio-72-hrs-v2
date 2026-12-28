# Validação — CHG-64 (Limpeza da Home e ajuste do selo "Consolidado (Open Finance + SCR)")

- **Aprovação explícita:** registrada pelo usuário (`Pode`) antes das alterações de UI.
- **Alterações aplicadas:**
  - `app/static/js/app.js`: removido o aviso `"Ambiente demonstrativo · todas as operações e os dados são fictícios."` da tela `home()`, e movido `<span class="badge-new">Consolidado (Open Finance + SCR)</span>` em `debtDetails()` para linha própria dentro do `.contract-item`.
  - `app/static/css/style.css`: adicionado `.contract-item .badge-new{display:inline-block;margin:6px 0 2px;padding:3px 8px;line-height:1.3;white-space:normal;max-width:100%}`.
- **Verificação no Chromium (`CA168-01`):** confirmou ausência do texto demonstrativo na Home e verificou via `bounding_box` que o selo `.badge-new` está 100% contido em seu `.contract-item` pai e estritamente acima do `<p>` irmão sem sobreposição.
- **Suíte automatizada:** `.venv\Scripts\python.exe -m pytest -v` → **58 passed in 67.02s**.
- **Integridade:** nenhuma alteração em backend, 25 tabelas SQLite, 44 caminhos / 46 operações OpenAPI 3.0.3 ou Constituição.
