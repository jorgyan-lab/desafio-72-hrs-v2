# Validação — CHG-66 (Simulador Web do Técnico Bancário / Agência com Fluxo e Popup JSON)

- **Aprovação explícita:** registrada pelo usuário (`Aprovo`) antes da implementação.
- **Alterações aplicadas (100% frontend — zero nova API, zero nova tabela):**
  - `app/templates/index.html`: alternador **`Mobile`** (padrão) | **`Agência Web`** no cabeçalho e painel `#web-simulator`.
  - `app/static/css/style.css`: layout 2 colunas `.workspace.is-web-mode` (Simulador Web à esquerda + somente `Fluxo em tempo real` à direita), cartões 360º responsivos e blocos de popup JSON.
  - `app/static/js/app.js`: visão 360º do cliente consumindo exclusivamente APIs existentes (`clientes/{id}`, `dados-profissionais`, `contas`, `capacidades/painel-dividas/{id}?consumidor=REDE_AGENCIAS_WEB`, `autorizacoes-externas`, `preferencias-ofertas`, `cartoes`, `emprestimos`, `pix-credito`, `painel-dividas/{id}/simular`, `ofertas/disparar` com `canal="AGENCIA"`) e abertura automática do popup modal `#inspector-dialog` (Request + Response JSON com syntax highlighting) ao clicar em qualquer endpoint do Fluxo no modo Web.
- **Suíte automatizada:** `.venv\Scripts\python.exe -m pytest -v` → **60 passed in 77.41s** (`CA171-01`, `CA172-01` e `CA173-01` validados no Chromium, além de `test_ca88` responsivo `390px` e `test_ca142` payload leve Colab/Cloudflare).
- **Integridade:** 0 alterações de backend, **25 tabelas** SQLite preservadas, **44 caminhos / 46 operações** OpenAPI 3.0.3 preservados e Constituição (`sdd/01-constitution.md`) intacta.
