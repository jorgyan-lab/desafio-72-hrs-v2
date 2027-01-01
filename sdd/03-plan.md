# Plano técnico, visual e de dados

## CHG-72 — Remover `tipos_contas` e adotar apenas Conta Corrente por padrão (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Plano e dois BDD](changes/CHG-72-remover-tipos-contas-conta-corrente-padrao.md) · [Validação](../validation/chg72.md). Remove `tipos_contas` e `contas.id_tipo_conta` em `app/schema.sql`, `app/database.py`, `app/operations.py` e `app/topology.py` (**24 tabelas** SQLite; **45 caminhos / 47 operações** OpenAPI preservados) e ajusta rótulos em `app/static/js/app.js`. 67 testes aprovados.

## CHG-71 — Remover barra de legendas e exibir apenas chamadas de API e retornos na Sequência ao vivo (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Plano e BDD](changes/CHG-71-simplificar-diagrama-apenas-apis-sem-legendas.md) · [Validação](../validation/chg71.md). Ajuste 100% frontend em `app/templates/index.html`, `app/static/js/app.js` e `app/static/css/style.css`, preservando backend, 25 tabelas e 45/47 rotas. 66 testes aprovados.

## CHG-70 — Remover exibição de queries SQL do painel "Diagrama: Endpoints ↔ Banco" (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Plano e BDD](changes/CHG-70-remover-queries-sql-do-diagrama.md) · [Validação](../validation/chg70.md). Ajuste 100% frontend em `app/templates/index.html` e `app/static/js/app.js`, mantendo backend, 25 tabelas e 45/47 rotas intactos. 66 testes aprovados.

## CHG-69 — Diagrama Ponta a Ponta (Endpoints ↔ Banco SQLite e Volta) (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Plano e quatro BDD](changes/CHG-69-diagrama-endpoints-banco.md) · [Validação](../validation/chg69.md). Na branch `feat/diagrama-endpoints-banco`: captura SQL real via `contextvars` + `sqlite3.set_trace_callback` em `app/database.py`/`app/http.py`, módulo `app/topology.py` + `GET /api/v1/observabilidade/topologia` em `app/main.py` (**45 caminhos / 47 operações**, 25 tabelas preservadas) e painel unificado HTML/SVG de diagrama com abas **Sequência ao vivo** e **Mapa completo** + modal JSON/SQL em `index.html`, `style.css` e `app.js`. 66 testes aprovados.

## CHG-68 — PoC Isolada de Microsserviços: 5 Apps FastAPI por Squad + Front no Colab (aprovado, implementado e publicado)

[Plano e três BDD](changes/CHG-68-poc-microsservicos-5-squads-portas-colab.md) · [Validação](../validation/chg68.md). Implementado na branch `main`: pacote isolado `poc_microsservicos/`, `tools/build_poc_notebook.py`, `colab/poc_microsservicos_squads.ipynb` e `tests/test_poc_microsservicos.py`. Zero impacto em `app/`, 25 tabelas ou 44/46 rotas do simulador principal. 63 testes aprovados.

## CHG-67 — Tela prévia de seleção de cliente no Simulador Web (Agência) (aprovado, implementado e publicado)

[Plano e BDD](changes/CHG-67-tela-selecao-cliente-agencia-web.md) · [Validação](../validation/chg67.md). Implementado na branch `main`: tela `select` + transição sob demanda para `detail` + `← Trocar cliente` em `app.js`/`style.css`. Zero alterações em backend, banco (25 tabelas) ou OpenAPI (44/46). 60 testes aprovados.

## CHG-66 — Simulador Web (Portal do Técnico Bancário / Agência) com Fluxo e Popup JSON (aprovado, implementado e publicado)

[Plano e três BDD](changes/CHG-66-simulador-web-tecnico-bancario.md) · [Validação](../validation/chg66.md). Implementado na branch `main` (100% frontend em `index.html`, `style.css` e `app.js` + E2E Chromium). Zero alterações em backend, schema SQLite (**25 tabelas**) ou OpenAPI (**44/46**). 60 testes aprovados.

## CHG-65 — Alinhamento cirúrgico às diretrizes oficiais do FastAPI 0.168 (aprovado, implementado e publicado)

[Plano e dois BDD](changes/CHG-65-alinhamento-boas-praticas-fastapi.md) · [Validação](../validation/chg65.md). Implementado na branch `main`: `iter_route_contexts` em `app/http.py`, `def` em rotas sem `await` e `max_body_size=1_048_576` em `app/main.py`. Sem alteração em schema SQLite (25 tabelas), contratos OpenAPI (44/46) ou UI. 59 testes aprovados.

## CHG-64 — Remover aviso demonstrativo da Home e corrigir selo "Consolidado (Open Finance + SCR)" (aprovado, implementado e publicado)

[Plano e BDD](changes/CHG-64-limpeza-home-e-badge-consolidado-detalhamento.md) · [Validação](../validation/chg64.md). Implementado na branch `main`: ajustes em `app/static/js/app.js`, `app/static/css/style.css` e `tests/test_browser.py`. Sem alteração em backend, banco (25 tabelas) ou OpenAPI (44/46). 58 testes aprovados.

## CHG-63 — Corrigir tamanho dos botões radio em "Confirmar Pix → Forma de pagamento" (aprovado, implementado e publicado)

[Plano e BDD](changes/CHG-63-tamanho-radio-forma-pagamento-pix.md) · [Validação](../validation/chg63.md). Implementado na branch `main`: ajuste localizado em `app/static/css/style.css` + verificação de dimensões em `tests/test_browser.py`. Sem alteração em backend, banco (25 tabelas) ou OpenAPI (44/46). 58 testes aprovados.

## CHG-62 — Exibir em "Empréstimos" apenas as modalidades implementadas (aprovado, implementado e publicado)

[Plano e dois BDD](changes/CHG-62-exibir-apenas-modalidades-implementadas-em-emprestimos.md) · [Validação](../validation/chg62.md). Implementado na branch `main`: `catalog_loan_modalities()` em `app/operations.py`, limpeza de stubs em `app/modalidades/` e atualização dos testes. Sem alteração de schema SQLite (25 tabelas) nem de rotas OpenAPI (44/46). 58 testes aprovados.

## CHG-61 — Ajuste de contenção do botão "Renegociação (sem dinheiro novo)" dentro do card Simulador (aprovado, implementado e publicado)

[Plano e BDD](changes/CHG-61-ajuste-card-simulador-botao-renegociacao.md) · [Validação](../validation/chg61.md). Implementado na branch `main`: ajuste responsivo em `app/static/css/style.css` e validação geométrica em `tests/test_browser.py`. Sem alteração de backend, banco (25 tabelas) ou OpenAPI (44/46). 58 testes aprovados.

## CHG-60 — Entregáveis Executivos: Exportador CSV para Google Sheets (5 Squads) e Roteiro do Pitch de 10 Minutos (aprovado, implementado e publicado)

[Plano e três BDD](changes/CHG-60-entregaveis-executivos-sheets-e-pitch-10min.md) · [Validação](../validation/chg60.md). Implementado na branch `main`: `tools/export_google_sheets.py`, 5 CSVs UTF-8 BOM em `docs/entregaveis-sheets/`, `docs/roteiro-pitch-10-minutos-google-slides.md` e `tests/test_executive_exports.py`. Sem alteração no banco (25 tabelas) ou nas APIs (44/46). 58 testes aprovados.

## CHG-59 — Modalidade obrigatória GECRE: Financiamento de Veículos/Bens (aprovado, implementado e publicado)

[Plano e três BDD](changes/CHG-59-modalidade-financiamento-veiculos-bens.md) · [Validação](../validation/chg59.md). Implementado na branch `main`: rotas `/financiamento-veiculos/simular` e `/contratar` em `app/modalidades/financiamento_veiculos.py`, liberação de `valor_bem`/`valor_entrada` em `app/http.py` e jornada completa no smartphone (`app/static/js/app.js`). Sem novas tabelas (25 preservadas). 54 testes aprovados.

## CHG-58 — Largura compacta para o popup "Resetar Demo" (aprovado, implementado e publicado)

[Plano e BDD](changes/CHG-58-largura-compacta-popup-reset.md) · [Validação](../validation/chg58.md). Implementado na branch `main`: `#tool-dialog.is-compact` (`420px`) em `style.css` + toggle em `app.js`, sem alteração de backend, banco (25 tabelas) ou OpenAPI (42/44). 52 testes aprovados.

## CHG-57 — Devolução (estorno) de Pix-Crédito com SPI/Bacen e recomposição de limite (Res. 603 · Squad 5) (aprovado, implementado e publicado)

[Plano, DDL e três BDD](changes/CHG-57-devolucao-estorno-pix-credito-res603.md) · [Validação](../validation/chg57.md). Implementado na branch `main`: +1 tabela `operacoes_pix_credito` (total 25), API externa simulada `POST /external/spi/v1/pix/devolucoes`, rotas `/clientes/{id}/pix-credito` e `/pix/devolucoes` (**42 caminhos / 44 operações**) e tela `Meus Pix no cartão` no app. 52 testes aprovados.

## CHG-56 — Motor Orquestrador de Ofertas (Squad 4), Suitability/Renegociação (Squad 2), Sino e Log 5 anos (aprovado, implementado e publicado)

[Plano, DDL e três BDD](changes/CHG-56-orquestrador-ofertas-suitability-renegociacao-e-sino.md) · [Validação](../validation/chg56.md). Implementado na branch `main`: +2 tabelas SQLite (`evidencias_ofertas_disparadas` append-only + `notificacoes_ofertas`, total 24), rotas de Suitability, Orquestrador, Notificações e Auditoria (**39 caminhos / 41 operações**), barra de gatilhos abaixo do smartphone, sino na Home e modal `Log de Ofertas (5 anos)`. 50 testes aprovados.

## CHG-55 — Comentários didáticos em `app/modalidades/` (aprovado, implementado e publicado)

[Plano e BDD](changes/CHG-55-comentarios-didaticos-em-modalidades.md) · [Validação](../validation/chg55.md). Implementado na branch `main`: apenas comentários explicativos em `app/modalidades/*.py`, preservando 22 tabelas, 35/37 rotas e todos os 48 testes.

## CHG-54 — Arquitetura modular `app/modalidades/` e guia para 3 devs (aprovado, implementado e publicado)

[Plano e dois BDD](changes/CHG-54-arquitetura-modular-modalidades-para-devs.md) · [Validação](../validation/chg54.md). Implementado na branch `main`: `app/modalidades/` com `APIRouter` por modalidade (`saque_fgts.py` extraído + `_template.py` + 6 arquivos isolados registrados por `register_modalidades` em `app/main.py`, suporte `_IncludedRouter` em `app/http.py`) e guia `docs/guia-devs-modalidades.md` pronto para Confluence, preservando 22 tabelas e 35/37 rotas. 48 testes aprovados.

## CHG-53 — Carência real de 24h no Crédito no Pix (Res. 603) e Relógio Simulado (+24h) (aprovado, implementado e publicado)

[Plano e três BDD](changes/CHG-53-carencia-24h-pix-credito-e-relogio-simulado.md) · [Validação](../validation/chg53.md). Implementado na branch `main`: relógio simulado em `Operations` (base `2027-07-01T09:41:00Z`, zerado no reset), bloqueio `CARENCIA_24H_ATIVA`, rotas técnicas `/api/v1/demo/relogio` e `/api/v1/demo/relogio/avancar` e botão `Avançar +24h (Res. 603)` em `Opções` sincronizando `#phone-date`. Sem novas tabelas (22 preservadas). 47 testes aprovados.

## CHG-52 — Link opcional para Documentação (Confluence) no menu Opções (aprovado, implementado e publicado)

[Plano e dois BDD](changes/CHG-52-link-documentacao-confluence-em-opcoes.md) · [Validação](../validation/chg52.md). Implementado na branch `main`: placeholder `{{CONFLUENCE_MENU_ITEM}}` em `app/templates/index.html`, validação `https://` + `html.escape` + cache por chave em `app/web/rendering.py` e leitura de **Colab Secrets** (`BANESTES_CONFLUENCE_URL`) na Célula 3 de `tools/build_notebook.py` → `colab/simulador_banestes.ipynb`. 47 testes aprovados.

## CHG-51 — Otimização do payload HTML inline, GZip e HTTP/2 no Cloudflare (aprovado, implementado e publicado)

[Plano e dois BDD](changes/CHG-51-otimizacao-payload-html-e-http2-cloudflare.md) · [Validação](../validation/chg51.md). Implementado na branch `main`: `--protocol http2` em `tools/colab_runtime.py`, `GZipMiddleware` (externo ao `install_capture`) em `app/main.py`, otimização de `fundo-app-menina.jpg`/`logo-app.png`/`logo-sicoob.png` e `@lru_cache` em `app/web/rendering.py`. 46 testes aprovados.

## CHG-50 — Publicação no Google Colab e túnel público Cloudflare (aprovado, implementado e publicado)

[Plano e dois BDD](changes/CHG-50-publicacao-colab-e-tunel-cloudflare.md) · [Validação](../validation/chg50.md). Implementado na branch `main`: `iniciar_tunel_cloudflare` em `tools/colab_runtime.py`, notebook regenerado em `tools/build_notebook.py` → `colab/simulador_banestes.ipynb`, 45 testes aprovados em `pytest` e publicação em `origin/main`.

## CHG-49 — Modalidade #1: Saque FGTS (Simular, Bloqueio na Caixa e Contratar) (aprovado e implementado localmente)

[Plano e três BDD](changes/CHG-49-modalidade-saque-fgts-simular-e-contratar.md) · [Validação](../validation/chg49.md). Implementado na branch `main`: coluna aditiva `codigo_modalidade` em `emprestimos` (migração segura, 22 tabelas), bloqueio externo na Caixa (`POST /external/caixa/v1/fgts/{id}/bloquear`), rotas `saque-fgts/simular` e `saque-fgts/contratar` encadeadas com Caixa + Painel de Dívidas e fluxo completo no smartphone. 44 testes aprovados localmente.

## CHG-48 — Simulador de custos, comprometimento futuro e alertas no Painel de Dívidas (aprovado e implementado localmente)

[Plano e três BDD](changes/CHG-48-simulador-custos-comprometimento-e-alertas-painel.md) · [Validação](../validation/chg48.md). Implementado na branch `main`: rota `POST /api/v1/capacidades/painel-dividas/{id}/simular`, cálculo Price em `Decimal`/centavos, alertas Art. 7º, auditoria `SIMULACAO_CREDITO` em `evidencias_painel_dividas` (sem novas tabelas — 22 preservadas) e tela *self-service* `Simular crédito` com Chart.js e ciência formal. 42 testes aprovados localmente.

## CHG-47 — Linguagem amigável ao cliente no Painel de Dívidas e modais (aprovado e implementado localmente)

[Plano e dois BDD](changes/CHG-47-linguagem-amigavel-cliente-painel-e-modais.md) · [Validação](../validation/chg47.md). Implementado na branch `main`: ajuste localizado em `app/static/js/app.js` (e testes Playwright) removendo textos técnicos do smartphone sem alterar backend, SQLite ou contratos REST. 41 testes aprovados localmente.

## CHG-46 — Tela self-service do Painel de Dívidas e gráficos Chart.js (aprovado e implementado localmente)

[Plano e três BDD](changes/CHG-46-tela-self-service-painel-dividas-e-graficos.md) · [Validação](../validation/chg46.md). Implementado na branch `main`: telas `debtPanel`, `debtDetails` (filtros locais) e `debtCharts` (Chart.js inline sob demanda) em `app/static/js/app.js` e `app/static/css/style.css`, reaproveitando `#consent-modal` para `OPEN_FINANCE`/`SCR`, sem alterar backend, banco ou contratos. 41 testes aprovados localmente.

## CHG-45 — Capacidade reutilizável do Painel de Dívidas: Open Finance, SCR e Medallion (aprovado e implementado localmente)

[Plano, DDL e quatro BDD](changes/CHG-45-painel-dividas-open-finance-scr-medallion.md) · [Validação](../validation/chg45.md). Implementado na branch `main`: 6 tabelas aditivas (`obrigacoes_open_finance`, `carteira_scr`, `datalake_bronze_raw`, `datalake_silver_dividas`, `semantic_painel_dividas`, `evidencias_painel_dividas` *append-only* — total 22 tabelas), seed coerente nos 3 perfis (Carlos 50%, Mariana 10%, Pedro 4%), rotas externas Open Finance/SCR e capacidade reutilizável `/api/v1/capacidades/painel-dividas/{id}` + `/evolucao`. 40 testes aprovados localmente.

## CHG-44 — Atalhos da Home, olho SVG, banner Painel de Dívidas e popup de Minhas Contas (aprovado e implementado localmente)

[Plano e três BDD](changes/CHG-44-atalhos-home-olho-svg-painel-dividas-e-popup-contas.md) · [Validação](../validation/chg44.md). Implementado na branch `main`: `POST /api/v1/sessao/entrar` retorna `conta_selecionada` sem chamar `/clientes/{id}/contas`; clique em **Minhas contas** dispara `/clientes/{id}/contas` e abre `#accounts-modal`; Home ganhou 6 atalhos, banner **Painel de Dívidas** e ícone SVG olho aberto/fechado. Sem mudança de banco (16 tabelas) ou contagem de rotas (25/27). 39 testes aprovados localmente.

## CHG-43 — Título "Preferência de Ofertas" e chamada HTTP causal na entrada (aprovado e implementado localmente)

[Plano e três BDD](changes/CHG-43-titulo-e-chamada-preferencias-na-entrada.md) · [Validação](../validation/chg43.md). Implementado na branch `main`: encadeamento HTTP loopback em `app/main.py` (`enter` → `/preferencias-ofertas`), campos `data_referencia`/`vigencia_resolucoes` em `app/operations.py`, título `Preferência de Ofertas` em `app/static/js/app.js` e barra de rolagem fina/suave (`5px`) em `.offer-notice > section` (`app/static/css/style.css`), sem alteração de banco ou contagem de rotas. 39 testes aprovados localmente.

## CHG-42 — Consentimento seletivo de ofertas (Res. 602/603) e crédito condicional no Pix (aprovado e implementado localmente)

[Plano, DDL e quatro BDD](changes/CHG-42-consentimento-ofertas-602-603-e-pix-credito.md) · [Validação](../validation/chg42.md). Implementado na branch `main`: tabela *append-only* `consentimentos_ofertas` com triggers SQLite (16 tabelas), cartão ativo no seed para Mariana (`2002`, `R$ 4.000,00`), rotas de preferências, enriquecimento de `/sessao/entrar`, `/pix/consultas` e `/pix/transferencias` (`forma_pagamento`), data `01/07/2027` em `index.html`, popup seletivo, **Menu → Preferências de Ofertas** e forma de pagamento condicional no Pix. 39 testes aprovados localmente.

## CHG-41 — Autorização explícita de serviços externos e elegibilidade sob demanda (aprovado e implementado localmente)

[Plano, DDL e quatro BDD](changes/CHG-41-autorizacao-servicos-externos-e-elegibilidade-sob-demanda.md) · [Validação](../validation/chg41.md). Implementado na branch isolada: tabela `autorizacoes_servicos_externos` *append-only* com triggers SQLite (15 tabelas), rotas de concessão/listagem/revogação, catálogo leve `GET /api/v1/modalidades-emprestimo` e elegibilidade sob demanda `/modalidades-emprestimo/{codigo}/elegibilidade`, bloqueio `403` sem autorização, modal de consentimento, tela de modalidade e **Menu → Autorizações externas**. 37 testes aprovados localmente.

## CHG-40 — Base de Antecipação de Crédito: 13º Salário e Restituição IR (aprovado e implementado localmente)

[Plano e quatro BDD](changes/CHG-40-antecipacao-credito-salario-e-receita-ir.md) · [Validação](../validation/chg40.md). Implementado na branch isolada: migração aditiva segura de `banco_recebimento_salario`, criação de `restituicoes_ir`, rotas `/restituicao-ir` → `/external/receita/v1/irpf/{id_cliente}` (`EXTERNA_RECEITA_FEDERAL` / `"Receita Federal"`), cálculo real de 13º/IR em `loan_modalities` e atualização de **Meu perfil** e **Empréstimos** em `app.js`. 38 testes aprovados localmente.

## CHG-39 — Carregamento sob demanda de "Meus contratos" (aprovado e implementado localmente)

[Plano e três BDD](changes/CHG-39-carregar-meus-contratos-sob-demanda.md) · [Validação](../validation/chg39.md). Implementado na branch isolada: separação entre `actions.loans`/`screens.loans()` e `actions.contracts`/`screens.contracts()` em `app/static/js/app.js` e atualização das jornadas em `tests/test_browser.py`. 37 testes aprovados localmente.

## CHG-38 — Listagem visual das modalidades de empréstimo (aprovado e implementado localmente)

[Plano e três BDD](changes/CHG-38-listar-modalidades-emprestimo-por-perfil.md) · [Validação](../validation/chg38.md). Implementado na branch isolada: tabela `modalidades_emprestimo` (`IF NOT EXISTS` + seed idempotente das 7 modalidades), rota `GET /api/v1/clientes/{id_cliente}/modalidades-emprestimo` encadeando HTTP loopback para `/dados-profissionais` e `/fgts` (→ Caixa), e lista estilo Menu em `screens.loans()`/`style.css` acima de **Meus contratos**. 37 testes aprovados localmente.

## CHG-37 — Endpoint externo simulado da Caixa (FGTS) e destaque no Fluxo (aprovado e implementado localmente)

[Plano e cinco BDD](changes/CHG-37-endpoint-externo-fgts-e-destaque-fluxo.md) · [Validação](../validation/chg37.md). Implementado na branch isolada: `GET /external/caixa/v1/fgts/{id_cliente}` em `app/main.py` chamado por `/fgts` via `LocalHTTP`; captura de `/external/*` e `meta.origem_api`/`entidade_externa` em `app/http.py` e `app/models.py`; destaque `.flow-block.is-external` e `.flow-external-tag` no Fluxo (`app.js`, `style.css`). 35 testes aprovados localmente.

## CHG-36 — Dados profissionais e saldo FGTS (aprovado e implementado localmente)

[Plano, DDL e cinco BDD](changes/CHG-36-dados-profissionais-e-saldo-fgts.md) · [Validação](../validation/chg36.md). Implementado na branch isolada: `dados_profissionais` e `saldos_fgts` em `app/schema.sql` (`IF NOT EXISTS`), seed/reset em `app/database.py`, rotas `GET /api/v1/clientes/{id_cliente}/dados-profissionais` e `GET /api/v1/clientes/{id_cliente}/fgts` (além de enriquecimento de `GET /api/v1/clientes/{id_cliente}`) e tela **Meu perfil** em `app/static/js/app.js`. 34 testes aprovados localmente.

## CHG-35 — Simplificação do versionamento e schema extensível (aprovado e implementado localmente)

[Plano e quatro BDD](changes/CHG-35-simplificar-versionamento-e-schema-extensivel.md) · [Validação](../validation/chg35.md). Implementado na branch isolada: `app/schema.sql` com `IF NOT EXISTS`, `check_schema` em `app/database.py` usando `TABLES.issubset(tables)` com reaplicação idempotente, `/api/v1/saude` em `app/main.py` retornando `versao: "1.0"` e caminhos/textos atualizados em `tools/colab_runtime.py`, `tools/build_notebook.py`, `colab/simulador_banestes.ipynb` e `README.md`. 32 testes aprovados localmente.

## CHG-34 — Chave Pix para os três usuários (aprovado e implementado localmente)

[Plano e quatro BDD](changes/CHG-34-chave-pix-para-os-tres-usuarios.md) · [Validação](../validation/chg34.md). Adicionada `(3, 4, 'pedro.demo@example.invalid')` no seed de `app/database.py`, incluída na lista permitida de `safe_body` em `app/http.py` e no `pixCatalog` de `app/static/js/app.js`; ajustada a limpeza de `chaves_pix` na fixture `without_account` (`tests/conftest.py`). Sem mudança de schema (10 tabelas), rotas (15) ou Constituição; 32 testes aprovados localmente.

## CHG-33 — Bloqueio de Pix para o mesmo titular (aprovado e implementado localmente)

[Plano e quatro BDD](changes/CHG-33-bloquear-pix-para-mesmo-titular.md) · [Validação](../validation/chg33.md). Implementado na branch isolada: `Operations.lookup` recebe `client` e valida `id_cliente` distinto em `lookup` e na transação de `transfer` (`422 MESMO_TITULAR`); `app/static/js/app.js` filtra o `<select>` da tela Pix para excluir chaves do `state.client` atual. Preservados 10 tabelas, 15 rotas, Constituição e Fluxo HTTP causal; 31 testes aprovados localmente.

## CHG-32 — Remoção de depósito e saque (aprovado e implementado localmente)

[Plano e cinco BDD](changes/CHG-32-remover-saque-e-deposito.md) · [Validação](../validation/chg32.md). Executado na branch isolada `feat/chg32-remover-saque-deposito` (preservando `main` em `11676ef` para reversão imediata): removidos do backend os handlers `deposit`/`withdrawal` (`app/main.py`), o modelo `Movement` (`app/models.py`) e o método `Operations.movement` (`app/operations.py`), e do frontend os atalhos/menu/tela/handlers de depósito e saque (`app/static/js/app.js`), confirmando limpeza em `index.html` e `style.css`. Mantidos DDL `BASICO_1` (10 tabelas) e compatibilidade com bancos existentes. Atualizados testes, `README.md`, notebook Colab via `tools/build_notebook.py` e ajuste pontual em `C-03`. 29 testes aprovados localmente.

## CHG-31 — Perfis demonstrativos aprovados

[Plano e aceite](changes/CHG-31-perfis-demonstrativos.md). Alterar os dados iniciais e as telas de consulta, mantendo o modelo relacional. Conciliar lançamentos históricos e datas. Bancos existentes são preservados até o reset explícito. Executar testes localmente e demonstrar a versão publicada no Google Colab.

## CHG-30 — Reconstrução simples executada

[Plano, limite destrutivo e BDD](changes/CHG-30-nucleo-bancario-simples.md) · [DDL completo](changes/CHG-30-modelo.sql). **Aprovado explicitamente pelo usuário antes do código.** Uma aplicação FastAPI/porta/SQLite, DTOs, operações diretas, persistência e transporte/trace enxutos; nenhum serviço por tabela ou dupla rota interna/pública para a mesma operação. Empréstimos/cartões existentes são consultas; novas concessões e estruturas regulatórias ficam fora desta fase.

Após aceite: preservar referência recuperável do código local, parar a demo, excluir apenas `runtime/simulador.db` e sidecars explicitamente conferidos, criar dez tabelas/seed e remover inicializadores/rotas/consumidores legados da execução. Não importar/restaurar o banco antigo nem apagar backups/Drive. Dinheiro em INTEGER/centavos; taxa mensal em INTEGER escalado; JSON monetário em strings de reais. Depósito/saque e as duas pontas do Pix usam transação SQLite única sem await HTTP aberto dentro dela. Ver detalhes, seed e verificações no CHG.

Preservar CSS/fontes/marca/colunas/Android/inline e quatro células Colab, adaptando somente os acessos às operações previstas. Trace/histórico técnicos em memória, sem tabela de auditoria/pipeline/sessões. SQL/local não vira card de API. A proposta de Constituição está separada; os seis ajustes aprovados foram aplicados, preservando os quatro princípios restantes. Este plano substitui os componentes anteriores incompatíveis somente após aceite.

## CHG-29 — Simplificação do notebook (aprovado)

[Plano e oito BDD](changes/CHG-29-colab-quatro-celulas-simples.md). Reorganizar tools/build_notebook.py e colab/simulador_banestes.ipynb, com baseline comparável, quatro células diretas, comentários curtos e opções identificadas. Usar main/requirements/check_colab_dependencies/fetch_vendor existentes; configurar banco fora do clone; criar app pela factory e iniciar Uvicorn em thread, verificando saúde e startup sem aceitar servidor estranho na porta. Manter reinício antes de atualizar código carregado, fast-forward, backup/restauração SQLite e validação de dependências. T-257…264. Sem DDL, módulos bancários ou alteração da Constituição.

Aprovado por “Aprovo”, em27/12/2026 antes do código. Implementado com auxiliares configurar_banco/aguardar_servidor em tools/colab_runtime.py; configuração, factory, Uvicorn/thread e abertura permanecem visíveis no notebook. Restauração SQLite usa arquivo temporário fechado antes da troca; banco local prevalece. Prontidão exige instância Uvicorn iniciada, thread viva e saúde HTTP200, com prazo limitado. [Evidências](../validation/chg29.md).

Correção CA80-01 (27/12/2026): executar `tools/check_colab_dependencies.py` na célula 1, após instalar requirements. Mostrar `pip check` global e percorrer metadados das distribuições desde requirements.txt, verificando versões/constraints, marcadores e extras das dependências ativas. Não silenciar falhas da aplicação nem alterar versões para resolver pacotes externos. Preservar servidor em thread, quatro células, SQLite e recursos inline.

## CHG-28 — Evidências obrigatórias e atualização Colab (aprovado)

[CHG-28: fundamentos, DDL, contratos e doze BDD](changes/CHG-28-auditoria-obrigatoria-e-publicacao-colab.md). **Aprovado explicitamente por “Aprovado.” em 26/12/2026, antes do código, incluindo o ajuste pontual de C-05. Publicação autorizada.**

RF-78/CA-78 limita a guarda aos procedimentos com fundamento identificado: escolhas/revogações, avaliações efetivas, painel/simulações/medidas e comprovações necessárias de fontes. Acessos, leituras comuns e Pix com saldo não geram cinco anos automaticamente. RF-79/CA-79 distingue criação, referência e não aplicabilidade, minimiza documentos e preserva o histórico. A autorização SCR recebe marcos de consulta efetiva, com prazo projetado desde a última consulta sem reescrever a prova original. RF-80/CA-80 inclui publicação das evoluções aprovadas em main e atualização segura do notebook/SQLite persistido. RNF-33 preserva contratos, idempotência/atomicidade, proprietários, Medallion, fontes e Fluxo HTTP causal.

A classificação de auditoria está separada da classificação técnica/transacional do executor. Provas obrigatórias acompanham a unidade financeira/recibo; falhas não autorizam contratação sem prova. Migração6 adiciona audit_marcos_retencao, com DDL no CHG, índice, unicidade e triggers append-only; backup/rollback e checksums anteriores preservados. Projeção de prazo não altera documento/hash original. Notebook e gerador exigem reinício se módulos antigos estiverem carregados, antes de pull/importar código novo. Revisar candidatos, separar commits SDD/implementação e confirmar SHA remoto após push normal. A leitura do remoto foi recuperada; a escrita Git continua impedindo a publicação neste perfil.

**Implementado e validado localmente:** 276 testes distintos aprovados no consolidado, sem falhas ou pulos pendentes; inclui14 verificações novas de auditoria/Colab/UX e rechecagens dos consumidores afetados. [Evidências, execuções e limites](../validation/chg28.md). Migração6, fontes, contratos e recibos preservados; C-05 modificada somente no trecho aprovado. **Publicação pendente:** index.lock com permissão negada; a leitura do remoto foi recuperada, mas main permanece no commit antigo. Nenhum commit/push novo. CA80-02 não tem aceite remoto; Colab/Drive reais não executados nesta rodada.

## CHG-27 — Plano do popup de onboarding adiável (concluído localmente)

[Plano detalhado e oito BDD](changes/CHG-27-popup-inicial-preferencias-de-ofertas.md). **Aprovado explicitamente por “Sim” em 26/12/2026 antes do código.** Preservar baseline/testes; reutilizar preferencias_pendentes e versao para um aviso local do smartphone sobre a Home. Continuar reutiliza openPreferences(); fechar apenas adia. Guardar início compartilhado de modalidades enquanto a versão for zero, sem consultas financeiras/avanço após cancelamento; salvar escolhas mantém confirmação e retorno ao início. Separar aviso das ferramentas externas, conter foco/Tab, tratar Android/logout/reset/conta/sessão e descartar respostas tardias. Preservar recusa salva, Pix com saldo, Sicoob, grade/FAB/JSON CHG-26, Fluxo e auditoria. Atualizar expectativas de onboarding e ajudas afetadas; oito BDD com regressão bancária e proxy local. RF-76/77; RNF-32; T-238…T-246. Diagnóstico atual sem necessidade de backend/DDL/dependências novos; Constituição preservada.


89 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os oito BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg27.md). Popup/adiamento/retomada de configuração implementados; recusa salva, backend, contratos/SQLite e Constituição preservados.

## CHG-26 — Plano da Home/Menu e distribuição de JSON (concluído localmente)

[Plano detalhado e dez BDD](changes/CHG-26-atalhos-home-menu-fgts-e-json-adaptativo.md). **Aprovado explicitamente por “Aprovo” em 26/12/2026 antes do código.** Preservar baseline/capturas e testes históricos. Reutilizar ações Pix/preferências/data-product em grade 4×2, ancorar FAB à área visível útil do smartphone com reserva de conteúdo e reduzir apenas screens.menu() a FGTS, sem alterar loanRows()/catálogo compartilhado dos demais caminhos. Atualizar orientação de preferências/descrições afetadas. Distribuir orçamento vertical do Raio-X entre cards por demanda natural: metade para cada card longo, limitar curtos à necessidade real e redistribuir sobra; considerar cabeçalhos/bordas/espaços e presença/vazio. Recalcular em seleção/renderização/resize/fontes, sem ciclos de medição, perda de payload ou alteração da fonte. Validar dez BDD e regressão afetada em cinco viewports/altura reduzida e proxy prefixado. RF-73/74/75; RNF-31; T-229…T-237. Sem backend, DDL, dependências ou Constituição novos.


103 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os dez BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg26.md). Fontes, Opções/Histórico e Fluxo causal preservados; campo caminho_alteracao apenas atualiza o texto do acesso às preferências.

## CHG-25 — plano de Histórico em Opções (concluído localmente)

[Plano detalhado e BDD](changes/CHG-25-historico-no-menu-opcoes.md). **Aprovação explícita “sim” recebida em 26/12/2026 antes do código; implementação concluída e validada localmente.** Preservar baseline; mover #open-history/#history-count para o nav superior, remover contêiner/separador/estilos exclusivos antigos e manter #correlation. Reutilizar popup/snapshot/seleção locais; fechar menu na abertura e devolver foco ao item reexibido, sem interferir com outro modal ou fechamento tardio. Renomear rótulos visíveis/acessíveis para Opções e usar aparência comum dos itens, sem reduzir fontes gerais. Manter classes técnicas, seis ações/divisor, Fluxo causal e renderização inline. Atualizar apenas expectativas superadas/manifests incrementais; validar cinco BDD, regressão afetada e viewports. RF-71/72; RNF-30; T-221…T-228. Sem backend, DDL ou dependências novos; Constituição preservada.


244 testes distintos aprovados no consolidado integral/rechecagem, incluindo os cinco BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg25.md). Histórico/contador no menu Opções, retorno de foco visível e limpeza local após reset bem-sucedido; snapshot/Fluxo preservados.

## CHG-24 — plano visual executado

[Plano detalhado/BDD](changes/CHG-24-logo-dobra-verde-e-conectores-causais.md). **Aprovado explicitamente por “aprovo”, antes do código.** Baseline de assets/HTML/JS/CSS; derivação limpa da marca horizontal com dobra verde localizada e injeção inline. Separar projeção dos cards da lista de arestas reais por call_id/parent_call_id/contexto. Substituir pseudo-elemento de sequência por conectores laterais direcionais/ramificados (SVG local), atualizados com reveal/reconcile/resize em coordenadas do conteúdo rolável; não ligar irmãos nem raízes. Preservar DOM/foco, fontes, breakpoints,120ms e reduced-motion; sem novo HTTP/banco/dependência. Capturas e dez BDD com árvores/raízes/erros/chegada parcial/geometria. RF-69/70; RNF-29; T-211…T-220. Constituição intacta.

124 testes distintos aprovados na regressão afetada, incluindo dez BDD; zero falhas/erros/pulos. [Evidências e limites](../validation/chg24.md). Dobra SVG inline e conectores causais implementados; fontes, contratos, PNGs originais e Constituição preservados.

## CHG-23 — cartão e empréstimo separados (concluído localmente)

[Plano, contratos e treze BDD](changes/CHG-23-pix-cartao-e-emprestimo-separados.md). Aprovação explícita “Sim”, em 26/12/2026, antes do código. RF-67/68; CA-67/68. Implementados owner Cartões, limite/cotação/parcelas próprios, três formas Pix, reservas de capacidade/limite, saga persistida e reconciliação201/202 após falha/reinício. Exposições chegam por HTTP a CORE_BANESTES/Medallion/Gold; reservas observadas não duplicam dívida. OpenAPI3.0.3 tem60 caminhos (17 novos); comparações incrementais conservam fixtures históricas. A categoria Cartões não retorna ao Menu. Migrações administrativas têm backup, rollback e preservação dos históricos. **229 testes distintos aprovados no consolidado da execução integral e rechecagem, sem pendências de falha/erro/pulo**; [evidências e limites](../validation/chg23.md); [guia das jornadas](../docs/pix-instrumentos.md). Execução local, sem publicação.

## CHG-22 — CNPJ e consentimento contextual no Pix (concluído localmente)

[Escopo e sete BDD](changes/CHG-22-pix-cnpj-e-clareza-credito.md). RF-65/66; CA-65/66. CNPJ sintético estável compartilhado por catálogo e JS inline, aceitando máscara/sem máscara; e-mails existentes preservados. Textos removidos, carência preservada no contrato técnico. Cada financiamento mostra seu motivo de ausência. Autorizar fontes dentro do Pix volta à mesma consulta; recusa conserva saldo e expiração exige nova identificação. Crédito legado é identificado corretamente como empréstimo. Aprovação explícita “Sim” registrada antes do código; validação concluída com229 testes distintos aprovados no consolidado integral/rechecagem; [evidências e limites](../validation/chg23.md).

## CHG-21 — funções ilustrativas removidas e validadas

[CHG-21 e cinco BDD](changes/CHG-21-remover-funcoes-ilustrativas.md), aprovado por “Sim” antes do código. RF-64 / CA-64; T-177…T-182 concluídas localmente. JS/CSS atualizados após baseline de 211 arquivos. Removidos handlers/tela/estado exclusivos e estilos de favoritos; layout de Pix/Menu separado do Painel e espaços verticais menores em áreas baixas. Ícones decorativos não interferem no nome acessível dos controles do login. Nove viewports × login/Home/Menu com fontes comparadas à referência independente; contratos/DDL/notebook preservados. 85 testes distintos aprovados no consolidado, incluindo cinco BDD novos. [Evidências e limites](../validation/chg21.md).

## CHG-20 — títulos simplificados implementados e validados

[CHG-20 e quatro BDD](changes/CHG-20-titulos-fluxo-sem-prefixo-app.md), aprovado explicitamente por “Aprovado.” antes do código. RF-63 / CA-63; T-171…T-176 concluídas localmente. Implementada composição centralizada flowCallTitle a partir de origem/destino/endpoint capturados. Query não altera a identificação da operação Sicoob; tela atual não participa da decisão. Somente app.js alterado na aplicação, com manifesto incremental JS. CSS/HTML, backend, notebook/dependências e fixtures históricas preservados. 24 testes distintos aprovados e ensaio complementar de resposta Sicoob atrasada/retorno ao Banestes sem replay. [Evidências e limites](../validation/chg20.md).

## CHG-19 — plano visual aprovado e executado localmente

[Plano técnico e referência inspecionada](changes/CHG-19-json-condicional-e-fluxo-separado.md), aprovado por “Aprovado.” antes do código. Baseline independente preservado em artifacts/chg19-before; estado hidden por card e presença capturada separada de conteúdo no frontend, aplicado a showHTTP/histórico/Fluxo/reset. GET sem corpo com Request oculto. Cada card HTTP tem título, método/endpoint e badges verdadeiros de status/duração; cards/marcadores/conectores alinhados conforme a imagem, mantendo identidades/pais/ordem e cadência. Fontes, breakpoints/altura útil CHG-18 e renderização inline preservados; manifesto incremental sem regravar fixtures históricas. Dez BDD/viewport/erros/segurança aprovados; regressão afetada concluída; 109 testes distintos aprovados no consolidado, incluindo dez BDD; T-162…T-170 concluídas; [evidências e limites](../validation/chg19.md). RF-61/62; RNF-28; T-162…T-170. Sem novos backend/banco/dependências/notebook/PDF.

## CHG-18 — plano visual executado localmente

[Plano/BDD](changes/CHG-18-altura-colunas-sem-reduzir-fontes.md), autorizado por “Continue”. Somente CSS alterado: panel-height clamp(656px,100dvh - 84px,866px), padding externo vertical de 12px, margens menores do Simulador e smartphone com altura 480–624px/mesma largura de 300px no desktop. Fluxo/JSON com espaço flexível e scroll interno; fontes intactas. Breakpoints de três/duas/uma coluna em ≥1366px/851–1365px/≤850px. Baseline CSS independente e manifesto incremental de apenas style.css; notebook/renderização inline preservados. Oito BDD, regressão afetada e capturas verificados; T-155…T-161 concluídas. [Medições, contagem e limites](../validation/chg18.md). Testes físicos dos monitores e Colab real não executados.

## CHG-17 — plano de atualização executado

[Plano e decisões](changes/CHG-17-atualizar-fastapi-e-skill.md), aprovados por “Aprovo” em 26/12/2026. Ambiente isolado Python 3.12.14 com FastAPI 0.168.5, Starlette 1.11.2, HTTPX2 2.18.2, Pydantic 2.10.4, Uvicorn 0.34.0 e AnyIO 4.16.0; resolução transitiva fixada em constraints.txt e conferida por hashes/pip check. Depois da suíte integral, a mesma resolução foi instalada na `.venv` e revalidada. Retorno preservado em artifacts/chg17-before/. Rotas efetivas, Query/Annotated, tipos HTTPX2 e notebook atualizados. Factory, lifespan/middleware, gate/recibos, sqlite3, DDL, seeds, interface e uma porta preservados. RF-58/59; RNF-26; T-144…T-154 concluídas. [Validação e limites de plataforma/skill](../validation/chg17.md).

## CHG-16 — plano implementado e validado localmente

[Plano e BDD](changes/CHG-16-json-vazio-e-historico-popup.md), aprovado explicitamente por “aprovo” em 26/12/2026. Implementados renderização visual de corpos vazios com classe nos cards, preservação de payload/metadados, botão com aparência de link e diálogo dedicado com snapshot estável, fechamento/seleção/foco e coordenação com inspeção/reset. Escape limpa o estado imediatamente; eventos atrasados de fechamento não invalidam uma nova inspeção. Atualizados testes e manifesto incremental de assets; oito BDD aprovados e captura desktop/móvel inspecionada. Sem backend, DDL, dependência ou notebook novos. RF-56/57; CA-56/57; T-138…T-143 concluídas. Evidências/limites em `validation/chg16.md`.

## CHG-15 — remoção aprovada do resumo do Fluxo

[Plano e BDD](changes/CHG-15-remover-resumo-interacao.md), aprovado por “Remova” em 26/12/2026. Remover `.flow-context` do template, seis atribuições aos elementos internos e estilos exclusivos. Preservar o objeto `flowContext`, trace/polling/gerações e cards HTTP. Atualizar snapshots de isolamento para observar a identidade técnica e retirar expectativas antigas do bloco; validar navegação, falhas, reset, responsividade e inline. Sem backend ou banco novos. RF-55 / CA-55; T-134…T-137.

## CHG-14 — retirada de seção redundante aprovada

[Plano e BDD](changes/CHG-14-remover-rastro-stack.md), aprovado por “remova” em 26/12/2026. Remover `.stack` do template, suas atualizações no `showHTTP` e seletores exclusivos de CSS, preservando `state.stack` da navegação. O Response já usa flex e recebe o espaço liberado sem reduzir fontes ou redimensionar os painéis. Atualizar referências incrementais de assets e a expectativa antiga do card; verificar navegador, inspeção, histórico, inline e geometria. Sem backend, DDL ou notebook novos. T-130…T-133; RF-54 / CA-54.

## CHG-13 — ferramenta e PDF implementados e validados localmente

[Plano detalhado](changes/CHG-13-fluxogramas-cenarios-pdf-paisagem.md), **aprovado explicitamente em 25/12/2026 antes da implementação**. Módulo `app/modules/documentacao/` sem repository/tabela. Consumir avaliação didática somente leitura do Motor por HTTP, com fixtures do servidor e reutilização da decisão existente. Comprovante educacional não pode autorizar contratação/Pix. Inventário de contratos e testes de paridade detectam diagramas desatualizados.

Um modelo canônico versionado de cenário/grafo/páginas alimenta prévia SVG local e PDF vetorial. Interface amplia a ferramenta e permite seleção/zoom/teclado/download sem alterar o smartphone ou Fluxo. ReportLab 4.4.10 fixado e verificado localmente, fontes locais incorporadas e sem Graphviz/browser headless/serviço externo. Todas as páginas A3 paisagem, fonte mínima11pt, quebras/medições e continuidade entre páginas. Bytes em memória/temporário controlado, sem guardar PDF em banco.

Não há DDL/migração/política financeira novos. Proprietário `documentacao: []` adicionado ao manifesto após aprovação. Manter um FastAPI, um SQLite e uma porta; instalação da dependência via requirements.txt na célula existente do Colab. Validar12 BDD e renderizar/inspecionar todas as páginas dos PDFs de exemplo antes de declarar a funcionalidade pronta. T-120…T-129.

## CHG-12 — arquitetura implementada e validada localmente

[Plano completo](changes/CHG-12-servicos-http-e-fluxo-de-chamadas.md), **aprovado em 25/12/2026; implementado e validado localmente**. Uma factory FastAPI, Uvicorn com uma porta/worker e um SQLite; módulos Empréstimos, Operações Bancárias, Consentimentos, Motor, Painel, Ofertas, Pix e Fontes Externas. Clientes HTTP/TCP assíncronos usam loopback/porta configurada, sem ASGITransport em execução integrada, sem handlers diretos e sem Core transversal. Estrutura por módulo com router/schemas/service/clients/repository proprietário; infraestrutura comum restrita a persistência, contexto, trace, auditoria/idempotência e demo.

**Dados:** [manifesto completo das 27 tabelas](changes/CHG-12-propriedade-tabelas.json). Operações Bancárias é dono de contas/instituições/simulações/contratos/parcelas/pagamentos; Empréstimos coordena por HTTP sem SQL. Demais owners são explícitos; remover JOIN Silver→instituições/contratos e leitura cruzada de snapshots, compondo DTOs de APIs. Não propor DDL novo, renomeação/migração destrutiva, bancos adicionais ou reescrita histórica. Bootstrap/reset/migração são exceções administrativas fechadas, não acesso de negócio cruzado.

**Consistência:** nenhuma transação SQLite aberta enquanto espera HTTP; exclusão de mutações raiz com vínculo interno validado para filhos. Obter autorização/dados/decisão e revalidar versões antes do comando financeiro; proprietário confirma todos os efeitos e recibo/evidência/idempotência numa transação. Coordenador não faz nova gravação obrigatória depois do commit. Perda de resposta após commit exige recuperar recibo com a mesma chave, sem declarar rollback. Timeout/ciclo têm prazo finito e não aprovam crédito.

**Fluxo:** instrumentar cliente/middleware do transporte, identificando interacao_id/correlation_id/call_id/pai e evitando duplicação. Um card por tentativa real, hierarquia pai→filho e início antes da resposta; status/tempo atualizados no mesmo card. Remover cards de auditoria/Medallion/regras/navegação local; manter esses detalhes nos seus contratos. Cache e replay não inventam filhos. Ferramentas/histórico preservam contexto; primeira chamada imediata, cadeia120ms, gerações e movimento reduzido. Preservar medidas/tipografia CHG-10.

**Execução:** ciclo de vida do cliente local; `BANESTES_INTERNAL_BASE_URL` não deriva do Host/proxy. Testes de cadeia com Uvicorn/porta livre real; Colab conserva quatro células principais, porta8000, recursos inline/no-store e fetch relativo do browser. Aprovar T-107, executar T-108…T-119 e vinte BDD com falhas/concorrência/banco existente. Constituição e código atuais preservados nesta entrega documental.

CHG-11 concluído: **123 testes distintos aprovados no consolidado final**, incluindo dez BDD novos; execução integral e rechecagem descritas em [validation/chg11.md](../validation/chg11.md). Constituição preservada; sem commit/push.

Implementação CHG-12: árvore atual e sequência detalhadas em [app/README.md](../app/README.md). DDL físico movido para `app/infrastructure/persistence/schema.sql` sem alterar seu conteúdo. Tipos comuns em `app/shared/contracts.py`; schemas públicos antigos são reexports. Seeds administrativos têm entradas por proprietário e lista fechada. Não há transporte ASGI em execução integrada. O navegador usa interação por ação, consulta HTTP_CALL_V1 e inspeção por card; nenhuma etapa interna vira chamada inferida.

## CHG-11 — plano de consistência aprovado

[Achados, mapa de nomes e plano](changes/CHG-11-consistencia-nomenclatura-e-decisoes.md), RF-43/44/45 e RNF-18; **aprovado explicitamente em 25/12/2026; implementado e validado localmente**. Renomear módulos `credito.py` para `emprestimos.py` em routers/services/repositories/schemas, separar Offer/ExternalLoan por assunto, usar classes de serviço explícitas e operações de negócio em português. Distinguir `evidencias.py` da consulta `auditoria.py` e `painel_dividas.py` de capacidades genéricas. Preservar identidades públicas de schemas/operações com reexports e `name=` estável nas rotas quando necessário; manter classificação técnica CHG-05.

Introduzir resultado de decisão tipado, sem status HTTP/tuplas posicionais; adaptar separadamente empréstimos, ofertas e Pix. Simular avaliação concluída responde 200 com decisão/motivos; efetivação financeira recusada 422; autorização ausente continua 403. Tipar/validar resposta da simulação, sincronizar metadados/OpenAPI e adaptar UI para não oferecer contratação da negativa. Unificar instante de criação/expiração da simulação no relógio de negócio, preservando relógio real de auditoria. Não alterar DDL/nomes do banco, cálculos, histórico/replays, dependências ou dimensões aprovadas. Validar dez BDD e suíte completa, comparar diferenças autorizadas de OpenAPI e preservar demais contratos/proxy inline. T-97/98 concluídas; T-99…T-105 acompanhadas no backlog; sem commit/push ou alteração da Constituição.

Reversão concluída localmente: **26 testes distintos afetados aprovados**, com comparação independente de fontes/medidas, menu/Fluxo preservados e JS/HTML idênticos ao CHG-09. [Evidências e limites](../validation/chg10.md). Sem commit/push; Constituição preservada.

## CHG-10 — reversão do redimensionamento

[Plano da reversão autorizada](changes/CHG-10-restaurar-dimensoes-anteriores.md): usar CSS histórico pré-CHG-07 com hash verificado, preservar bloco atual do menu CHG-08 e normalizar seletores/retirar estilos do × conforme painel permanente CHG-09. Remover regras de encaixe/compactação; recuperar dimensões e breakpoints anteriores, permitindo rolagem vertical. Atualizar somente expectativas revogadas e hash CSS; validar fontes/geometria, acesso, menu/Fluxo e proxy nos testes afetados, com capturas. RF-42/CA-42, T-93…T-96; pedido explícito de retorno registrado antes do código. JS/HTML, backend, DDL, notebook e Constituição intactos.

## CHG-09 — isolamento do Fluxo e remoção da ocultação (aprovado)

Plano executado e validado localmente: captura limitada ao simulador, `inspectAPI`/seleção do Raio-X independentes da geração do Fluxo, guardas para respostas antigas, histórico por snapshot, painel permanente e reset neutro. T-87…T-92 concluídas; **110 testes aprovados**, zero falhas/erros/pulos. [Evidências](../validation/chg09.md). OpenAPI/DDL e demais recursos preservados; Constituição intacta; sem commit/push ou reexecução no Colab/Drive reais.

[Plano completo](changes/CHG-09-fluxo-exclusivo-simulador.md): restringir eventos locais ao smartphone/disparadores e separar origem de apresentação de consultas de ferramentas/inspeção do contexto vivo de rastreamento. Não usar a flag de consulta técnica para dispensar auditoria. Histórico seleciona snapshot apenas no Raio-X; respostas tardias não mudam o Fluxo nem sobrescrevem seleção mais recente. Remover opção/×/bindings/estilos exclusivos de ocultação, mantendo painel visível, menu com cinco itens e encaixe CHG-07. Reset confirmado cancela callbacks da sessão antiga e apresenta estado neutro até nova interação do simulador. Atualizar expectativas/hashes somente no escopo superado, verificar oito BDD, concorrência, regressão, capturas e proxy local. RF-40/41, RNF-17, CA-40/41; T-87/88 concluídas pela aprovação explícita “aprovo” em 24/12/2026 antes do código; T-89…T-92 autorizadas. Sem mudança de contratos/DDL/notebook/Constituição ou publicação.

## CHG-08 — menu Ferramentas (aprovado)

[Plano incremental](changes/CHG-08-subopcoes-ferramentas.md): ajustar markup/SVG inline em `templates/index.html` e CSS do menu; reutilizar `data-tool`/handlers, link relativo docs e confirmação existente do reset. Menu sobreposto ancorado ao botão, largura/altura limitadas à janela e rolagem interna acessível quando necessária. Preservar composição sem scroll CHG-07; revisar hashes afetados com rastreabilidade. RF-39/CA-39, quatro BDD e T-83…T-86; T-84 concluída pela aprovação “Aprovo o CHG-08” em 24/12/2026 antes do código do menu. Sem dependências externas, backend, DDL ou notebook novos.

## CHG-07 — ajuste à área útil do navegador (aprovado)

Plano CHG-07/08 executado e validado localmente: CSS adaptativo, login compacto, regiões internas e menu/SVG inline; correção do clique de abertura do seletor para preservar a visibilidade do Fluxo. T-77…T-86 concluídas, **102 testes aprovados**, contratos/DDL e demais recursos preservados. [Resultados e limites](../validation/chg07-08.md). Constituição intacta; sem commit/push ou reexecução no Colab/Drive reais.

[Plano e BDD completos](changes/CHG-07-tela-inicial-sem-scroll.md). RF-38/RNF-16: substituir mínimo externo de 866px e quebra para segunda linha em desktop suportado por grade com altura disponível baseada no viewport, espaçamentos adaptativos e smartphone proporcional. A partir de 1280×640, manter três painéis na ordem aprovada e todos os elementos iniciais visíveis; dimensionar regiões internas de JSON/Fluxo/Histórico sem aumentar o workspace. Preservar alvos de interação e conteúdo integral, evitando corte de página/zoom global. Abaixo desses limites, manter refluxo acessível. Verificar oito viewports desktop (1280×640 até 1920×1080), 390×844, redimensionamento, modais e proxy inline. Atualizar somente expectativas geométricas/hashes dos recursos visualmente alterados, preservando demais referências. T-77…T-82; T-78 concluída pela aprovação “aprovo” em 24/12/2026 antes do código. Sem mudanças em backend, DDL ou notebook; Constituição preservada.

**CHG-06 autorizado explicitamente por “refatore” em 24/12/2026:** [estrutura e plano completos](changes/CHG-06-refatoracao-modular-e-organizacao-assets.md). Main fica com `create_app`/composição; api/routers organiza transporte por assunto, schemas tipam contratos, services coordenam casos de uso, repositories encapsulam SQL operacional, integrations transportam chamadas simuladas e web/rendering monta HTML inline. Motor/capacidade/infra SQLite mantêm algoritmos e transações existentes. HTML em templates; static subdividido em css/js/img/fonts/vendor. Atualizar imports, renderizador, instalador Chart.js, ferramentas e notebook impactados. Preservar factory local/Colab, contrato1.0.0/OpenAPI3.0.3, auditoria CHG-05 e bytes dos recursos. T-68…T-76; oito BDD, comparação de contratos/dados/hashes e regressão integral após T-69. Sem DDL/remodelagem; T-69 registrada antes do código.

Incremento **aprovado explicitamente em 24/12/2026**: [CHG-04](changes/CHG-04-ordem-paineis-layout-v2.md), composição Simulador → Fluxo → Raio-X da API. Após aprovação, o plano incremental da seção 13 substitui a ordem/posições de colunas definidas no CHG-03; tema, capacidades e jornadas permanecem vigentes.

Incremento visual **aprovado explicitamente em 24/12/2026**: [CHG-03](changes/CHG-03-redesign-novo-layout.md). O plano da seção 12 substitui a composição externa da seção 3 após aprovação; demais jornadas e contratos permanecem vigentes.

Incremento **aprovado explicitamente em 24/12/2026**: [CHG-02](changes/CHG-02-documentacao-endpoint-json-ampliado.md), com documentação contextual no Raio-X e modais para JSON integral. Plano incremental na seção 11; nenhuma mudança de DDL ou Constituição.

Incremento aprovado em 24/12/2026: [CHG-01](changes/CHG-01-fluxo-em-todas-interacoes.md), aprovado explicitamente pelo usuário. Alteração somente no frontend: fluxo inicialmente visível, passos locais em memória, trace real em chamadas e reabertura na próxima interação após ocultação manual. Sem migração SQLite ou alteração da Constituição.

Versão 1.0 · Plano aprovado em 24/12/2026; implementação e validação técnica local/Colab efêmero realizadas; Drive real e aceites de áreas pendentes. Resultados efetivos em `validation/README.md`.

## 1. Arquitetura no Google Colab

Uma aplicação FastAPI serve HTML e APIs na porta 8000. Uvicorn roda em `threading.Thread` do notebook, com verificação de saúde antes da abertura. O frontend é Vanilla ES6+, Chart.js e SVG para fluxograma. SQLite é o único armazenamento operacional. Open Finance, SCR e Sicoob são provedores locais simulados, não integrações de produção.

```mermaid
flowchart LR
  U[Smartphone Android / apresentador] --> F[FastAPI /api/v1]
  F --> G[Governança e consentimentos]
  G --> P[Capacidade Painel de Dívidas]
  P --> C[Core Banestes]
  P --> O[/external/open-finance/v1]
  P --> S[/external/scr/v1]
  B[App Sicoob] --> E[/external/banco-externo/v1]
  E --> O
  E --> S
  C --> BR[Bronze bruto]
  O --> BR
  S --> BR
  BR --> SI[Silver normalização e dedupe]
  SI --> GO[Gold / Camada Semântica]
  GO --> A[App PF]
  GO --> M[Motor: governança / vulnerabilidade / fit]
  GO --> CRM[CRM 602]
  M --> PR[Pro-forma Antes e Depois]
  PR --> CT[Contrato / parcelas ou recusa]
  F --> AU[SQLite audit_evidencias: 5 anos]
  E --> AU
  F --> TR[Eventos de trace / Raio-X / fluxograma]
```

Organização da implementação:

| Caminho | Responsabilidade |
| --- | --- |
| `app/main.py` | Fábrica FastAPI, rotas internas/externas, handlers uniformes de erro. |
| `app/models.py` | DTOs Pydantic de request, response, enums e envelope. |
| `app/core.py`, `app/domain.py` | Casos de uso, contexto de canal, erros e transações. |
| `app/capabilities/painel_dividas/` | Bronze, ETL Silver, Gold, catálogo e leitura multi-consumidor. |
| `app/engine/` | Regras SQLite versionadas, fit e avaliação pro-forma Decimal. |
| `app/capabilities/painel_dividas/pipeline.py` (`source`/`normalize`) | Adaptação Core/OF/SCR; Sicoob publica nas fontes pelas rotas de `app/main.py`. |
| `app/storage/`, `app/audit.py` | Migração/seed, repositórios, unidade transacional e evidência. |
| `app/static/` | HTML/CSS/JS/Chart.js local e somente os cinco ativos autorizados. |
| `colab/simulador_banestes.ipynb` | Quatro células principais e duas opcionais. |
| `tests/test_acceptance_sdd.py` | Todos os CA-01…CA-28; auxiliares de contrato e checagens visuais. |

Dependências a fixar e comprovar após aprovação: FastAPI, Pydantic, Uvicorn, httpx, pytest e validador OpenAPI; Playwright/Chromium no ambiente de testes de interface. O notebook padrão não depende de instalar navegador; a célula opcional de testes instala os componentes de navegação quando necessário. Chart.js terá distribuição local com licença preservada. A saída OpenAPI deve ser efetivamente 3.0.3: não basta mudar o campo `openapi`; schemas gerados devem ser compatíveis com o dialeto 3.0 (nullable, unions, exemplos e referências validados). A versão de dependências será selecionada por compatibilidade comprovada, pois versões recentes podem gerar 3.1 por padrão.

## 2. Ciclo de chamada e execução em tempo real

1. UI gera correlation UUID, envia cabeçalhos de sessão/conta e registra horário monotônico local. Navegação sem acesso a dados não fabrica chamada.
2. Rotas validam DTOs, sessão, conta e contexto; nó de governança evita consultas externas não autorizadas.
3. Capacidade chama rotas OF/SCR por cliente HTTP ASGI local (httpx/ASGITransport), preservando semântica request/status/response/tempo. Adaptadores Core leem fonte interna. As respostas reais dos simuladores abastecem trace e Bronze; não reconstituir payloads na UI.
4. Eventos `INICIADO`/`CONCLUIDO`/`FALHOU` são gravados por etapa, com sequência por correlação. UI consulta eventos a cada 250ms enquanto houver ação pendente, com cursor e encerramento após resposta final. Não há dependência de WebSocket através do proxy Colab. Tempos exibidos são medidos, sem latência artificial.
5. Normalizar Silver, validar completude e calcular Gold. Motor e pro-forma leem a mesma versão semântica. Evidência final e mutação de negócio são atômicas.
6. Retorno inclui trace resumido e IDs de eventos; histórico permite selecionar chamada externa individual. Pipeline pode terminar rapidamente; os eventos persistidos preservam a sequência observada sem fingir tráfego futuro.

Proposta para “tempo real”: refresh após retorno de uma ação externa e ao retomar Banestes; se a conta estiver ativa no painel, consulta leve de revisão a cada 1s e reconsolidação quando mudar. Sem consentimento, exibir necessidade de autorização, sem consulta OF/SCR. Indicador `atualizado_em` e revisão de dados sempre visíveis.

## 3. Plano visual derivado das imagens

**Precedência visual proposta pelo CHG-03:** a referência `material-apoio/novo-layout.png` passa a orientar cabeçalho, grade, cards, tipografia e fluxo da página após aprovação explícita. A descrição de quadro macOS/seta abaixo documenta a base anterior, não a meta do redesign. O conteúdo interno do smartphone continua sujeito às jornadas Banestes/Android aprovadas.

O mockup inspecionado tem quadro único, margem externa ampla, painel do celular próximo de 40% e Raio-X próximo de 60%, seta curva tracejada, dois cards JSON empilhados e três cards de stack. A referência usa dispositivo iOS e conteúdo genérico; a especificação atual exige Android/Banestes.

| Elemento | Especificação de implementação/verificação |
| --- | --- |
| Janela | Fundo `#f1f5f9`, branco elevado, borda cinza fina, raio 14px, sombra suave, barra cinza clara com três pontos. Largura alvo até 1600px, margem ≥24px em desktop. |
| Cabeçalho | Título exato `Simulador de App e Raio-X da API`, pill `Banestes App • BCB 601, 602 e 603`, menu `⋮ Ferramentas` alinhado à direita. |
| Grade | Fluxograma oculto: aproximadamente 40/60. Visível: telefone 320–400px, Raio-X flexível mínimo 420px, fluxograma 240–300px; cabeçalho único. Em larguras insuficientes, reorganizar painéis verticalmente dentro do mesmo quadro. |
| Telefone | Corpo escuro com cantos arredondados, viewport de projeto 328×700px ajustável mantendo proporção; não reduzir fonte para caber JSON. Painel externo cinza-azulado. Punch-hole circular discreto central. |
| Android | Status e navegação sobrepostos e transparentes; safe areas em conteúdo rolável. ◁ volta na pilha (login → desktop), ▢ abre desktop, ||| alterna apps. Cor de texto muda conforme fundo. |
| Seta | SVG curva tracejada entre borda do celular e endpoint; recalcular âncoras em resize/abertura de fluxograma. Não atravessar controles; em grade vertical adaptar ou ocultar em favor do trace textual acessível. |
| Raio-X | Ícone sliders SVG, badge API INTERNA/API EXTERNA com provedor; endpoint método/caminho/status/ms; cabeçalhos claros Request/Response, corpo `#242f3f`, monoespaçada 12–14px, scroll próprio, destaque de chaves/strings/números/booleanos escapados. |
| Rastro | Três cards: `SQLite Auditoria 5a`, `Motor / Data Lake`, `APIs Externas`; status/IDs reais e histórico recolhível da sessão. |
| Fluxograma | Blocos quadrados/arredondamento discreto, conectores direcionais, estados com texto + ícone ✅/⚠️/❌ e NAO_AVALIADO/NAO_APLICAVEL; correlação compartilhada com Raio-X. Abre automaticamente no próximo evento externo mesmo após ocultação manual anterior. |
| Responsividade | Referência principal 1440×900, também 1920×1080; 1280×720 admite rolagem, 390px empilha. Nenhuma sobreposição do FAB/navegação ou dos controles externos. |

### Telas e transições

| Tela | Fundo/topo e conteúdo | Destino |
| --- | --- | --- |
| Login inicial | Fundo menina em cover, logo oficial branco respeitando proporção; card flutuante branco, avatar verde/iniciais sintéticas, saudação/máscara, divisória e Entrar acima de Trocar com mesmo estilo; rodapé Alterar conta/Pix. BToken/Menu de acesso removidos pelo CHG-21. | Entrar → preferências se ausentes, senão Home. Trocar/Alterar conta → seletor no app. Pix exige sessão demonstrativa. |
| Seletor | Dentro Banestes; três contas/perfis fictícios, sem dados reais. | Seleciona conta e retorna login. |
| Desktop | `fundo-desktop.jpg` em cover; somente relógio/data e ícones oficiais Banestes/Sicoob com seus nomes. | Abre app respectivo; sem seletor, subtítulo ou instruções. |
| Preferências / confirmação | Topo branco, seta azul, sete checkboxes e Pix separado ao final; nenhum pré-marcado. Confirmação ensina o caminho do menu. | Salvar → confirmação → Home. |
| Home | Único topo pós-login azul `#0052e0`; avatar/sair, card saldo sobreposto com olho, Pix/Menu circular na mesma faixa e Painel destacado. Sem atalhos ilustrativos/favoritos/sino conforme CHG-21; espaços verticais menores em áreas desktop baixas, sem reduzir fontes. | Pix/Painel/Menu, saldo/olho e sair; sem ações ilustrativas. |
| Menu | Topo branco, seta azul, avatar/busca, divisores e duas Novidades com Novo: Painel de Dívidas (Res.601) e Preferências de Ofertas (602/603); categoria Empréstimos. Conta Global e categorias ilustrativas removidas pelo CHG-21. | Painel/Preferências/Empréstimos. |
| Empréstimos | Acordeão no Menu; Todas as opções, Antecipação de crédito, Consignado, Empréstimo CLT, Crédito imobiliário, Crédito pessoal, Financiamento de Veículos/Bens, Saque FGTS. | Operações de Crédito. |
| Pix | Topo branco; chave/valor → recebedor → confirmação → formas → simulação se crédito → resultado. | Respeita autorização e risco no backend. |
| Consentimento OF | Topo branco; propósito, fontes OF/SCR simuladas, escopo e escolha aceitar/recusar; revogação acessível pelo próprio Painel. | Pipeline ou retorno sem consolidação externa. |
| Painel de Dívidas | Topo branco; seis métricas/resumo, linha mensal 6 meses, projeção diferenciada, composição por instituição, contratos e data de atualização. | Detalhe de parcelas e orientação de risco. |
| Crédito / parcelas | Topo branco; modalidade, valor/prazo, taxa/custos, Antes/Depois, margem segura; contratar ou recusa com ação educativa. | Contrato → cronograma. |
| Sicoob | Logo oficial, paleta teal/verde derivada do ícone (`#003641`, `#00ae9d`, `#c9d200` aproximados); conta atual, campo valor/prazo e botão contratar; badge simulado. | Resultado externo; sem outros produtos ou navegação bancária adicional. |

Sair limpa estado de navegação autenticada fictícia, não consentimentos persistidos. Multitarefa preserva sessão de tela; trocar conta invalida operações/formulários pendentes e não mistura cache de outra conta. Ofertas autorizadas mostram mensagem transitória discreta; não há sino/lista no frontend após CHG-21. APIs/dados de notificações permanecem no backend. Campos e botões têm labels, foco, erro junto ao campo e estados carregando/desabilitado.

## 4. Modelo financeiro e motor

Dinheiro em SQLite usa inteiros de centavos; API usa números JSON com no máximo duas casas via DTO Decimal. Taxas são strings decimais no banco e Decimal no cálculo. Percentuais só são arredondados para exibição; decisões usam comparação cruzada de inteiros (`100 × parcela` contra `35 × renda`, por exemplo).

Proposta de catálogo sintético (taxas mensais educativas, não preços reais Banestes):

| Produto | Taxa a.m. | Prazos demo | Elegibilidade sintética | Permitido MODERADA |
| --- | ---: | --- | --- | --- |
| CONSIGNADO | 1,20% | 6–60 meses | vínculo consignável | Sim |
| EMPRESTIMO_CLT | 1,80% | 6–48 | vínculo CLT | Não |
| CREDITO_PESSOAL | 3,00% | 3–36 | cadastro PF | Não |
| ANTECIPACAO_CREDITO | 1,50% | 1–12 | recebível sintético | Não |
| CREDITO_IMOBILIARIO | 0,80% | 12–120 | garantia imobiliária fictícia | Não |
| FINANCIAMENTO_VEICULOS_BENS | 1,40% | 6–60 | bem fictício | Não |
| SAQUE_FGTS | 1,00% | 1–12 | elegibilidade FGTS sintética | Sim |

Valor mínimo R$100 e máximo demonstrativo R$1.000.000, sempre sujeito à pro-forma; limite técnico não é limite de crédito aprovado. Plano mensal padronizado é simplificação explícita para antecipação/FGTS; não reproduz cronogramas reais desses produtos. Sem IOF, seguros ou tarifas: informar exclusão e chamar `custo_total_simulado`, sem rotular como CET regulatório completo.

Parcela fixa Price: `P × i / (1 − (1+i)^(-n))`; se taxa zero, `P/n`. Calcular com Decimal, arredondar parcelas a centavos HALF_UP e ajustar última para eliminar resíduo, reconciliando juros/amortização/saldo. Para pro-forma usar a maior parcela do cronograma, inclusive ajuste final, e comparar contra margem truncada para centavos. Primeiro vencimento em um mês calendário; limitar dia ao último dia do mês. Fixtures Sicoob usam taxa zero e 12×R$2.000 para cenário determinístico, sem aplicar política Banestes.

Oferta ativa sem valor não simula capacidade de um contrato inexistente: árvore verifica opt-in, vulnerabilidade e fit e retorna `prospectiva.aplicavel=false`. Oferta com proposta de valor/prazo deve também passar pro-forma. UI não apresenta notificação sem valor como crédito pré-aprovado. Pix CREDITO usa produto CREDITO_PESSOAL e o mesmo simulador.

Regras iniciais em versão `POL-DEMO-1`: limite saudável 30; alerta/vulnerável 35; mínimo 60000 centavos; atraso 30 dias; proibir dinheiro novo vulnerável=true; allowlist MODERADA Consignado/FGTS; carência Pix referência 24h/demo 0h; validade simulação 600s. Fit `FIT-DEMO-1`: sete produtos elegíveis ALTO_FIT nos três perfis, exceto Pedro/Pessoal MEDIO_FIT; ausência de garantia/vínculo requerido sobrepõe SEM_FIT. Configuração SQLite pode evoluir em nova versão por procedimento de manutenção; não há ferramenta pública de edição de política nesta entrega.

Seeds de carteira: dois contratos por conta, um Banestes e um Sicoob, nos valores de saldo/parcela da Spec §2, todos no produto CREDITO_PESSOAL `PROD-1`. Por serem contratos históricos de origem, têm taxa sintética contratada 0%, sem recalcular pela taxa de oferta atual de 3%. Principal inicial = saldo inicial; cronograma restante = parcelas mensais até quitar, última com o saldo remanescente, prazo = teto(saldo/parcela). Custo total restante = saldo. `contrato_origem_id` é `INT-<conta_id>-001` ou `EXT-<conta_id>-001`; UUID interno é novo por sessão. Atraso SCR externo de Carlos=45d, demais=0d. Dados datados de seed são fictícios e identificados como tal. Campos de amortização/juros das parcelas históricas obedecem saldo e taxa zero; novas operações seguem taxa de produto vigente e Price.

Invariantes adicionais de seed: Carlos tem renda livre 2.200, margem segura 0 e exposição externa 62,5%; Mariana tem renda livre 5.400, margem segura 1.500 e exposição externa 33,333…%; Pedro tem renda livre 7.680, margem segura 2.480 e exposição externa 33,333…%. Essas verificações complementam os índices 45/10/4% sem usar valores arredondados para decidir.

`margem_segura_disponivel_brl` Gold e `parcela_maxima_segura` pro-forma usam a mesma fórmula. Índice não implica sozinho aprovação: atraso, residual, fit e disponibilidade de fontes também contam. No modo MODERADA, produto permitido ainda precisa respeitar 35% e mínimo existencial. Sem dados suficientes, decisão = NAO_CONCLUIDA, HTTP 503; falta de autorização é 403, não fonte “vazia”.

## 5. Medallion, linhagem e catálogo semântico

### Bronze

Cada execução captura um payload por fonte `CORE_BANESTES`, `OPEN_FINANCE`, `SCR_BACEN`, com conta/sessão/revisão/data de coleta/hash/correlação. Bruto preservado como JSON, inclusive contratos duplicados e histórico sintético. Contratos internos e externos são ledgers de origem dos simuladores, não a própria Silver. Não consultar suas tabelas diretamente para contornar integração na capacidade.

### Silver

Chave canônica `instituicao_id + ':' + contrato_origem_id`, normalizada pelo adapter e contextualizada por conta/sessão. A mesma identidade é fornecida pelos mocks OF/SCR; nenhuma deduplicação por nome, valor aproximado ou CPF. Por competência e execução, preferir Core para instituição Banestes e OF para instituição externa; SCR complementa e fornece maior atraso observado. Entre registros da mesma fonte, preferir `atualizado_em` mais recente. Divergência de valor fica registrada em qualidade com fonte escolhida e motivos; não somar cópias nem apagar Bronze. Contrato sem identidade é rejeitado em quarentena lógica de qualidade, impedindo publicação completa quando houver impacto no total.

Silver tem uma linha por contrato/competência/execução, valores em centavos, atraso máximo, fonte vencedora e referências a todas as linhas Bronze. Snapshot corrente é a competência do relógio de negócio; histórico mantém seis competências reais de demonstração (sintéticas), não repetição do saldo atual rotulada como histórico real.

### Gold

Uma linha publicada por execução completa e conta com revisão de fonte e versão de política; consultas reutilizam mesma execução se revisão/consentimento/regras não mudarem. Ao revogar consentimento ou mudar dívida, invalidar leitura atual; nova publicação só depois de pipeline completo. Gold guarda centavos e razões; nomes canônicos em BRL são apresentados pelo mapper e catálogo. Colunas com sufixo `_centavos` correspondem às métricas `_brl`; não realizar conversão duplicada na UI.

| Métrica canônica | Fórmula/semântica | Unidade / origem |
| --- | --- | --- |
| `divida_total_consolidada_brl` | Soma saldos devedores correntes únicos, sem duplicar OF/SCR. | BRL; Silver corrente. |
| `parcela_mensal_consolidada_brl` | Soma compromissos mensais correntes únicos. | BRL/mês; Silver corrente. |
| `indice_comprometimento_renda_pct` | 100 × parcelas / renda mensal; renda inválida impede publicação completa. | %; Silver + renda Core. |
| `exposicao_externa_pct` | 100 × saldo devedor fora do Banestes / dívida total; dívida zero →0. | % do saldo, não % das parcelas. |
| `margem_segura_disponivel_brl` | max(0,min(35% renda − parcelas, renda − parcelas −600)), truncada em centavos. | BRL/mês; política versionada. |
| `flag_vulnerabilidade_semantica` | ALTA se índice>35 ou residual<600 ou atraso>30; MODERADA se índice>30; senão BAIXA. | Enum; Gold + versão regras. |

Catálogo contém descrição, fórmula, unidade, granularidade conta/sessão/execução/competência, proprietário `SQUAD_DADOS`, fontes, versão `SEM-1`, política de nulidade, dedupe e frequência sob demanda. Renda livre e maior atraso são campos auxiliares usados pelo motor. App, CRM e Risco não recalculam fórmulas.

Histórico mensal: adapters fornecem seis snapshots por contrato a partir de seeds declarados; último mês reconcilia com corrente. Para saldos históricos usar fatores sintéticos `[1,25;1,20;1,15;1,10;1,05;1,00]` sobre saldo inicial, com parcelas históricas iguais às iniciais. Identificar “Histórico fictício”. Novas contratações afetam somente competência atual/futura, sem reescrever passado. Projeção futura usa cronogramas restantes e é identificada como projeção, inclusive linha Antes/Depois na simulação; empréstimos novos não retroagem em competências anteriores.

## 6. DDL completo proposto — SQLite

Este bloco é a definição de schema para implementação posterior. SQLite deve oferecer JSON1 e foreign keys; verificar no notebook. Dinheiro ≥0, timestamps UTC ISO-8601, UUIDs validados na camada tipada. Escopos compostos impedem misturar dados de conta/sessão. Auditoria deliberadamente não depende de linhas mutáveis de domínio para manter evidências históricas. Triggers protegem append-only das evidências; não substituem controle de acesso ao arquivo.

```sql
PRAGMA foreign_keys = ON;
PRAGMA journal_mode = WAL;
PRAGMA busy_timeout = 5000;

CREATE TABLE schema_migrations (
  versao INTEGER PRIMARY KEY,
  aplicada_em TEXT NOT NULL,
  checksum_sha256 TEXT NOT NULL CHECK(length(checksum_sha256)=64)
);

CREATE TABLE demo_sessoes (
  sessao_id TEXT PRIMARY KEY,
  criada_em TEXT NOT NULL,
  encerrada_em TEXT,
  ativa INTEGER NOT NULL CHECK(ativa IN (0,1)),
  modo TEXT NOT NULL CHECK(modo IN ('DEMONSTRACAO','REFERENCIA')),
  seed_versao TEXT NOT NULL,
  revisao_dados INTEGER NOT NULL DEFAULT 1 CHECK(revisao_dados>0)
);
CREATE UNIQUE INDEX ux_sessao_ativa ON demo_sessoes(ativa) WHERE ativa=1;

CREATE TABLE instituicoes (
  instituicao_id TEXT PRIMARY KEY,
  nome TEXT NOT NULL,
  interna INTEGER NOT NULL CHECK(interna IN (0,1))
);

CREATE TABLE contas (
  sessao_id TEXT NOT NULL REFERENCES demo_sessoes(sessao_id),
  conta_id TEXT NOT NULL CHECK(conta_id IN ('ACC-01','ACC-02','ACC-03')),
  nome_ficticio TEXT NOT NULL,
  perfil TEXT NOT NULL CHECK(perfil IN ('DEVEDOR','BOM_PAGADOR','POUPADOR')),
  agencia_ficticia TEXT NOT NULL,
  numero_ficticio TEXT NOT NULL,
  renda_mensal_centavos INTEGER NOT NULL CHECK(renda_mensal_centavos>0),
  saldo_centavos INTEGER NOT NULL CHECK(saldo_centavos>=0),
  reserva_centavos INTEGER NOT NULL CHECK(reserva_centavos>=0),
  elegibilidades_json TEXT NOT NULL CHECK(json_valid(elegibilidades_json)),
  PRIMARY KEY(sessao_id,conta_id),
  UNIQUE(sessao_id,numero_ficticio)
);

CREATE TABLE produtos_credito (
  produto_id TEXT NOT NULL CHECK(produto_id IN
    ('CONSIGNADO','EMPRESTIMO_CLT','CREDITO_PESSOAL','ANTECIPACAO_CREDITO',
     'CREDITO_IMOBILIARIO','FINANCIAMENTO_VEICULOS_BENS','SAQUE_FGTS')),
  versao TEXT NOT NULL,
  nome TEXT NOT NULL,
  taxa_mensal_decimal TEXT NOT NULL CHECK(CAST(taxa_mensal_decimal AS REAL)>=0),
  prazo_min INTEGER NOT NULL CHECK(prazo_min>0),
  prazo_max INTEGER NOT NULL CHECK(prazo_max>=prazo_min),
  valor_min_centavos INTEGER NOT NULL CHECK(valor_min_centavos>0),
  valor_max_centavos INTEGER NOT NULL CHECK(valor_max_centavos>=valor_min_centavos),
  requisito_elegibilidade TEXT NOT NULL,
  permite_moderada INTEGER NOT NULL CHECK(permite_moderada IN (0,1)),
  finalidade TEXT NOT NULL CHECK(finalidade='DINHEIRO_NOVO'),
  PRIMARY KEY(produto_id,versao)
);

CREATE TABLE regras_motor_decisao (
  versao TEXT NOT NULL,
  chave TEXT NOT NULL,
  valor_json TEXT NOT NULL CHECK(json_valid(valor_json)),
  unidade TEXT NOT NULL,
  origem_politica TEXT NOT NULL,
  vigente_desde TEXT NOT NULL,
  PRIMARY KEY(versao,chave)
);

CREATE TABLE matriz_fit_produto (
  fit_versao TEXT NOT NULL,
  perfil TEXT NOT NULL CHECK(perfil IN ('DEVEDOR','BOM_PAGADOR','POUPADOR')),
  produto_id TEXT NOT NULL,
  produto_versao TEXT NOT NULL,
  fit TEXT NOT NULL CHECK(fit IN ('ALTO_FIT','MEDIO_FIT','SEM_FIT')),
  motivo TEXT NOT NULL,
  PRIMARY KEY(fit_versao,perfil,produto_id,produto_versao),
  FOREIGN KEY(produto_id,produto_versao) REFERENCES produtos_credito(produto_id,versao)
);

CREATE TABLE consentimentos_ofertas (
  consentimento_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL,
  conta_id TEXT NOT NULL,
  versao INTEGER NOT NULL CHECK(versao>0),
  pix_autorizado INTEGER NOT NULL CHECK(pix_autorizado IN (0,1)),
  pix_habilitado_em TEXT,
  pix_eficaz_em TEXT,
  carencia_efetiva_horas INTEGER NOT NULL CHECK(carencia_efetiva_horas>=0),
  texto_versao TEXT NOT NULL,
  criado_em TEXT NOT NULL,
  correlation_id TEXT NOT NULL,
  UNIQUE(sessao_id,conta_id,versao),
  FOREIGN KEY(sessao_id,conta_id) REFERENCES contas(sessao_id,conta_id)
);

CREATE TABLE consentimentos_ofertas_itens (
  consentimento_id TEXT NOT NULL REFERENCES consentimentos_ofertas(consentimento_id),
  produto_id TEXT NOT NULL,
  produto_versao TEXT NOT NULL,
  autorizado INTEGER NOT NULL CHECK(autorizado IN (0,1)),
  PRIMARY KEY(consentimento_id,produto_id),
  FOREIGN KEY(produto_id,produto_versao) REFERENCES produtos_credito(produto_id,versao)
);

CREATE TABLE consentimentos_open_finance (
  consentimento_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL,
  conta_id TEXT NOT NULL,
  versao INTEGER NOT NULL CHECK(versao>0),
  status TEXT NOT NULL CHECK(status IN ('AUTORIZADO','RECUSADO','REVOGADO')),
  escopo_json TEXT NOT NULL CHECK(json_valid(escopo_json)),
  texto_versao TEXT NOT NULL,
  criado_em TEXT NOT NULL,
  correlation_id TEXT NOT NULL,
  UNIQUE(sessao_id,conta_id,versao),
  FOREIGN KEY(sessao_id,conta_id) REFERENCES contas(sessao_id,conta_id)
);

CREATE TABLE contratos_credito (
  contrato_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL,
  conta_id TEXT NOT NULL,
  instituicao_id TEXT NOT NULL REFERENCES instituicoes(instituicao_id),
  contrato_origem_id TEXT NOT NULL,
  produto_id TEXT NOT NULL,
  produto_versao TEXT NOT NULL,
  origem TEXT NOT NULL CHECK(origem IN ('CORE_BANESTES','BANCO_SICOOB')),
  principal_centavos INTEGER NOT NULL CHECK(principal_centavos>0),
  saldo_devedor_centavos INTEGER NOT NULL CHECK(saldo_devedor_centavos>=0),
  parcela_mensal_centavos INTEGER NOT NULL CHECK(parcela_mensal_centavos>=0),
  taxa_mensal_decimal TEXT NOT NULL,
  custo_total_centavos INTEGER NOT NULL CHECK(custo_total_centavos>=principal_centavos),
  prazo_meses INTEGER NOT NULL CHECK(prazo_meses>0),
  atraso_dias_scr INTEGER NOT NULL DEFAULT 0 CHECK(atraso_dias_scr>=0),
  contratado_em TEXT NOT NULL,
  atualizado_em TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ('ATIVO','QUITADO')),
  correlation_id TEXT NOT NULL,
  UNIQUE(sessao_id,conta_id,instituicao_id,contrato_origem_id),
  UNIQUE(contrato_id,sessao_id,conta_id),
  FOREIGN KEY(sessao_id,conta_id) REFERENCES contas(sessao_id,conta_id),
  FOREIGN KEY(produto_id,produto_versao) REFERENCES produtos_credito(produto_id,versao)
);

CREATE TABLE parcelas_credito (
  contrato_id TEXT NOT NULL REFERENCES contratos_credito(contrato_id),
  numero INTEGER NOT NULL CHECK(numero>0),
  vencimento TEXT NOT NULL,
  valor_centavos INTEGER NOT NULL CHECK(valor_centavos>0),
  amortizacao_centavos INTEGER NOT NULL CHECK(amortizacao_centavos>=0),
  juros_centavos INTEGER NOT NULL CHECK(juros_centavos>=0),
  saldo_apos_centavos INTEGER NOT NULL CHECK(saldo_apos_centavos>=0),
  status TEXT NOT NULL CHECK(status IN ('A_VENCER','PAGA','VENCIDA')),
  PRIMARY KEY(contrato_id,numero),
  CHECK(valor_centavos=amortizacao_centavos+juros_centavos)
);

CREATE TABLE snapshots_dividas_fonte (
  snapshot_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL,
  conta_id TEXT NOT NULL,
  fonte TEXT NOT NULL CHECK(fonte IN ('CORE_BANESTES','OPEN_FINANCE','SCR_BACEN')),
  instituicao_id TEXT NOT NULL REFERENCES instituicoes(instituicao_id),
  contrato_origem_id TEXT NOT NULL,
  competencia TEXT NOT NULL CHECK(length(competencia)=7),
  saldo_centavos INTEGER NOT NULL CHECK(saldo_centavos>=0),
  parcela_centavos INTEGER NOT NULL CHECK(parcela_centavos>=0),
  atraso_dias INTEGER NOT NULL CHECK(atraso_dias>=0),
  atualizado_em TEXT NOT NULL,
  UNIQUE(sessao_id,conta_id,fonte,instituicao_id,contrato_origem_id,competencia),
  FOREIGN KEY(sessao_id,conta_id) REFERENCES contas(sessao_id,conta_id)
);

CREATE TABLE pipeline_execucoes (
  execucao_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL,
  conta_id TEXT NOT NULL,
  consumidor TEXT NOT NULL,
  consentimento_id TEXT NOT NULL REFERENCES consentimentos_open_finance(consentimento_id),
  revisao_dados INTEGER NOT NULL CHECK(revisao_dados>0),
  regras_versao TEXT NOT NULL,
  semantica_versao TEXT NOT NULL,
  correlation_id TEXT NOT NULL,
  iniciada_em TEXT NOT NULL,
  concluida_em TEXT,
  status TEXT NOT NULL CHECK(status IN ('EM_EXECUCAO','CONCLUIDA','FALHOU')),
  qualidade_json TEXT NOT NULL CHECK(json_valid(qualidade_json)),
  UNIQUE(execucao_id,sessao_id,conta_id),
  FOREIGN KEY(sessao_id,conta_id) REFERENCES contas(sessao_id,conta_id)
);

CREATE TABLE datalake_bronze_raw (
  bronze_id TEXT PRIMARY KEY,
  execucao_id TEXT NOT NULL REFERENCES pipeline_execucoes(execucao_id),
  fonte TEXT NOT NULL CHECK(fonte IN ('CORE_BANESTES','OPEN_FINANCE','SCR_BACEN')),
  coletado_em TEXT NOT NULL,
  correlation_id TEXT NOT NULL,
  http_status INTEGER NOT NULL CHECK(http_status BETWEEN 100 AND 599),
  payload_json TEXT NOT NULL CHECK(json_valid(payload_json)),
  hash_sha256 TEXT NOT NULL CHECK(length(hash_sha256)=64),
  UNIQUE(execucao_id,fonte)
);

CREATE TABLE datalake_silver_dividas (
  silver_id TEXT PRIMARY KEY,
  execucao_id TEXT NOT NULL REFERENCES pipeline_execucoes(execucao_id),
  chave_canonica TEXT NOT NULL,
  instituicao_id TEXT NOT NULL REFERENCES instituicoes(instituicao_id),
  contrato_origem_id TEXT NOT NULL,
  produto_id TEXT NOT NULL,
  produto_versao TEXT NOT NULL,
  competencia TEXT NOT NULL CHECK(length(competencia)=7),
  saldo_centavos INTEGER NOT NULL CHECK(saldo_centavos>=0),
  parcela_centavos INTEGER NOT NULL CHECK(parcela_centavos>=0),
  atraso_max_dias INTEGER NOT NULL CHECK(atraso_max_dias>=0),
  fonte_preferida TEXT NOT NULL CHECK(fonte_preferida IN ('CORE_BANESTES','OPEN_FINANCE','SCR_BACEN')),
  fontes_json TEXT NOT NULL CHECK(json_valid(fontes_json)),
  qualidade_json TEXT NOT NULL CHECK(json_valid(qualidade_json)),
  UNIQUE(execucao_id,chave_canonica,competencia),
  FOREIGN KEY(produto_id,produto_versao) REFERENCES produtos_credito(produto_id,versao)
);

CREATE TABLE silver_linhagem_bronze (
  silver_id TEXT NOT NULL REFERENCES datalake_silver_dividas(silver_id),
  bronze_id TEXT NOT NULL REFERENCES datalake_bronze_raw(bronze_id),
  caminho_json TEXT NOT NULL,
  PRIMARY KEY(silver_id,bronze_id,caminho_json)
);

CREATE TABLE semantic_painel_dividas (
  execucao_id TEXT PRIMARY KEY REFERENCES pipeline_execucoes(execucao_id),
  competencia_atual TEXT NOT NULL CHECK(length(competencia_atual)=7),
  renda_centavos INTEGER NOT NULL CHECK(renda_centavos>0),
  divida_total_consolidada_centavos INTEGER NOT NULL CHECK(divida_total_consolidada_centavos>=0),
  parcela_mensal_consolidada_centavos INTEGER NOT NULL CHECK(parcela_mensal_consolidada_centavos>=0),
  saldo_externo_centavos INTEGER NOT NULL CHECK(saldo_externo_centavos>=0),
  indice_comprometimento_renda_pct TEXT NOT NULL,
  exposicao_externa_pct TEXT NOT NULL,
  margem_segura_disponivel_centavos INTEGER NOT NULL CHECK(margem_segura_disponivel_centavos>=0),
  renda_livre_centavos INTEGER NOT NULL,
  maior_atraso_scr_dias INTEGER NOT NULL CHECK(maior_atraso_scr_dias>=0),
  flag_vulnerabilidade_semantica TEXT NOT NULL CHECK(flag_vulnerabilidade_semantica IN ('BAIXA','MODERADA','ALTA')),
  calculada_em TEXT NOT NULL,
  catalogo_versao TEXT NOT NULL
);

CREATE TABLE semantic_evolucao_mensal (
  execucao_id TEXT NOT NULL REFERENCES semantic_painel_dividas(execucao_id),
  competencia TEXT NOT NULL CHECK(length(competencia)=7),
  tipo TEXT NOT NULL CHECK(tipo IN ('HISTORICO_FICTICIO','ATUAL','PROJECAO')),
  divida_centavos INTEGER NOT NULL CHECK(divida_centavos>=0),
  parcela_centavos INTEGER NOT NULL CHECK(parcela_centavos>=0),
  PRIMARY KEY(execucao_id,competencia,tipo)
);

CREATE TABLE simulacoes_credito (
  simulacao_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL,
  conta_id TEXT NOT NULL,
  execucao_id TEXT NOT NULL,
  produto_id TEXT NOT NULL,
  produto_versao TEXT NOT NULL,
  regras_versao TEXT NOT NULL,
  fit_versao TEXT NOT NULL,
  canal TEXT NOT NULL CHECK(canal IN ('SOLICITACAO_CLIENTE','OFERTA_ATIVA','PIX')),
  valor_centavos INTEGER NOT NULL CHECK(valor_centavos>0),
  prazo_meses INTEGER NOT NULL CHECK(prazo_meses>0),
  parcela_pro_forma_centavos INTEGER NOT NULL CHECK(parcela_pro_forma_centavos>0),
  custo_total_centavos INTEGER NOT NULL CHECK(custo_total_centavos>=valor_centavos),
  resultado TEXT NOT NULL CHECK(resultado IN ('APROVADO','APROVADO_COM_ALERTA','NEGADO')),
  fit TEXT NOT NULL CHECK(fit IN ('ALTO_FIT','MEDIO_FIT','SEM_FIT')),
  antes_json TEXT NOT NULL CHECK(json_valid(antes_json)),
  depois_json TEXT NOT NULL CHECK(json_valid(depois_json)),
  trilha_json TEXT NOT NULL CHECK(json_valid(trilha_json)),
  cronograma_json TEXT NOT NULL CHECK(json_valid(cronograma_json)),
  criada_em TEXT NOT NULL,
  expira_em TEXT NOT NULL,
  contrato_id TEXT UNIQUE REFERENCES contratos_credito(contrato_id),
  correlation_id TEXT NOT NULL,
  FOREIGN KEY(sessao_id,conta_id) REFERENCES contas(sessao_id,conta_id),
  FOREIGN KEY(execucao_id,sessao_id,conta_id) REFERENCES pipeline_execucoes(execucao_id,sessao_id,conta_id),
  FOREIGN KEY(produto_id,produto_versao) REFERENCES produtos_credito(produto_id,versao)
);

CREATE TABLE ofertas_eventos (
  oferta_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL,
  conta_id TEXT NOT NULL,
  produto_id TEXT NOT NULL,
  produto_versao TEXT NOT NULL,
  resultado TEXT NOT NULL CHECK(resultado IN ('PERMITIDA','BLOQUEADA')),
  motivo TEXT NOT NULL,
  motor_json TEXT NOT NULL CHECK(json_valid(motor_json)),
  criada_em TEXT NOT NULL,
  lida_em TEXT,
  correlation_id TEXT NOT NULL,
  FOREIGN KEY(sessao_id,conta_id) REFERENCES contas(sessao_id,conta_id),
  FOREIGN KEY(produto_id,produto_versao) REFERENCES produtos_credito(produto_id,versao)
);

CREATE TABLE pix_destinatarios (
  destinatario_id TEXT PRIMARY KEY,
  chave_ficticia TEXT NOT NULL UNIQUE,
  nome_ficticio TEXT NOT NULL,
  documento_mascarado_ficticio TEXT NOT NULL,
  instituicao_ficticia TEXT NOT NULL
);

CREATE TABLE pix_consultas (
  consulta_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL,
  conta_id TEXT NOT NULL,
  destinatario_id TEXT NOT NULL REFERENCES pix_destinatarios(destinatario_id),
  valor_centavos INTEGER NOT NULL CHECK(valor_centavos>0),
  confirmada_em TEXT,
  criada_em TEXT NOT NULL,
  expira_em TEXT NOT NULL,
  correlation_id TEXT NOT NULL,
  UNIQUE(consulta_id,sessao_id,conta_id),
  FOREIGN KEY(sessao_id,conta_id) REFERENCES contas(sessao_id,conta_id)
);

CREATE TABLE pix_transacoes (
  pix_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL,
  conta_id TEXT NOT NULL,
  consulta_id TEXT NOT NULL UNIQUE,
  forma_pagamento TEXT NOT NULL CHECK(forma_pagamento IN ('SALDO','CREDITO')),
  valor_centavos INTEGER NOT NULL CHECK(valor_centavos>0),
  valor_recebido_centavos INTEGER NOT NULL,
  contrato_id TEXT UNIQUE REFERENCES contratos_credito(contrato_id),
  criada_em TEXT NOT NULL,
  correlation_id TEXT NOT NULL,
  CHECK(valor_recebido_centavos=valor_centavos),
  CHECK((forma_pagamento='SALDO' AND contrato_id IS NULL) OR
        (forma_pagamento='CREDITO' AND contrato_id IS NOT NULL)),
  FOREIGN KEY(consulta_id,sessao_id,conta_id) REFERENCES pix_consultas(consulta_id,sessao_id,conta_id)
);

CREATE TABLE idempotencia_requisicoes (
  sessao_id TEXT NOT NULL REFERENCES demo_sessoes(sessao_id),
  chave TEXT NOT NULL,
  metodo TEXT NOT NULL,
  rota TEXT NOT NULL,
  request_hash TEXT NOT NULL CHECK(length(request_hash)=64),
  response_status INTEGER NOT NULL,
  response_json TEXT NOT NULL CHECK(json_valid(response_json)),
  criada_em TEXT NOT NULL,
  PRIMARY KEY(sessao_id,chave)
);

CREATE TABLE trace_eventos (
  evento_id TEXT PRIMARY KEY,
  sessao_id TEXT NOT NULL REFERENCES demo_sessoes(sessao_id),
  conta_id TEXT,
  correlation_id TEXT NOT NULL,
  sequencia INTEGER NOT NULL CHECK(sequencia>0),
  etapa TEXT NOT NULL,
  estado TEXT NOT NULL CHECK(estado IN ('INICIADO','CONCLUIDO','FALHOU')),
  origem_api TEXT NOT NULL,
  timestamp_utc TEXT NOT NULL,
  duracao_ms INTEGER CHECK(duracao_ms>=0),
  detalhes_json TEXT NOT NULL CHECK(json_valid(detalhes_json)),
  UNIQUE(correlation_id,sequencia)
);

CREATE TABLE audit_evidencias (
  sequencia INTEGER PRIMARY KEY AUTOINCREMENT,
  evidencia_id TEXT NOT NULL UNIQUE,
  sessao_id TEXT,
  conta_id TEXT,
  correlation_id TEXT NOT NULL,
  acao TEXT NOT NULL,
  origem_api TEXT NOT NULL CHECK(origem_api IN
    ('INTERNA','EXTERNA_OPEN_FINANCE','EXTERNA_SCR','EXTERNA_BANCO_SICOOB')),
  timestamp_utc TEXT NOT NULL,
  retencao_ate TEXT NOT NULL CHECK(retencao_ate>timestamp_utc),
  politica_retencao TEXT NOT NULL CHECK(politica_retencao='BCB_5_ANOS_IMUTAVEL'),
  http_status INTEGER NOT NULL CHECK(http_status BETWEEN 100 AND 599),
  documento_canonico_json TEXT NOT NULL CHECK(json_valid(documento_canonico_json)),
  hash_sha256 TEXT NOT NULL CHECK(length(hash_sha256)=64)
);
CREATE TRIGGER audit_sem_update BEFORE UPDATE ON audit_evidencias
BEGIN
  SELECT RAISE(ABORT,'audit_evidencias append-only: UPDATE proibido');
END;
CREATE TRIGGER audit_sem_delete BEFORE DELETE ON audit_evidencias
BEGIN
  SELECT RAISE(ABORT,'audit_evidencias append-only: DELETE proibido');
END;

CREATE INDEX ix_audit_correlacao ON audit_evidencias(correlation_id,sequencia);
CREATE INDEX ix_audit_conta_data ON audit_evidencias(sessao_id,conta_id,timestamp_utc);
CREATE INDEX ix_audit_retencao ON audit_evidencias(retencao_ate);
CREATE INDEX ix_pipeline_atual ON pipeline_execucoes(sessao_id,conta_id,revisao_dados,status);
CREATE INDEX ix_bronze_execucao ON datalake_bronze_raw(execucao_id);
CREATE INDEX ix_silver_competencia ON datalake_silver_dividas(execucao_id,competencia);
CREATE INDEX ix_trace_cursor ON trace_eventos(sessao_id,correlation_id,sequencia);
CREATE INDEX ix_ofertas_conta ON ofertas_eventos(sessao_id,conta_id,criada_em);
CREATE INDEX ix_contratos_conta ON contratos_credito(sessao_id,conta_id,status);
```

Constraints de domínio adicionais a verificar no serviço/seed: sete itens exatos por snapshot de preferências; consentimento pipeline da mesma conta/sessão e vigente; linhas Bronze/Silver de mesma execução; regra e fit de versões existentes; taxa decimal válida, finita e não negativa; total/quitação do cronograma; concordância de conta em empréstimo/Pix. `CAST AS REAL` no CHECK do catálogo é apenas guarda mínima de schema, nunca cálculo financeiro. GET de dados não altera conteúdo de evidências existentes.

## 7. Transações, concorrência e recuperação

Conexão SQLite por operação, foreign_keys/busy_timeout em todas; não compartilhar conexão entre threads. Coordenar mutações com lock por sessão no processo, incluindo Sicoob, preferências, Pix, contratação e reset. Fazer consultas externas antes de abrir transação de escrita; provedores GET só leem e não adquirem o lock de mutação. Na persistência usar BEGIN IMMEDIATE, verificar de novo revisão de fontes, consentimento e regras. Se mudou, repetir avaliação com dados novos; nunca contratar usando versão antiga silenciosamente. Não manter transação aberta aguardando HTTP.

Sucesso de contratação: crédito/cronograma, atualização do saldo (somente Banestes), revisão de dados, simulação consumida, evidência e resultado idempotente são atômicos. Pix crédito credita e debita no mesmo commit, sem saldo residual fictício do valor transferido. Sicoob escreve ledger externo, parcelas e revisão; dívida é exposta pelos dois mocks com a mesma identidade. Reconsolidação posterior publica nova Gold; não editar snapshots anteriores.

Recusa: persistir evidência e resultado idempotente sem mutar saldo/contratos. Falha ao persistir auditoria de comando regulatório causa rollback e 503 `AUDITORIA_INDISPONIVEL`; resposta explica `auditoria.registrada=false` sem inventar UUID/hash. Trace pode registrar falha sem substituir evidência. Para falhas de validação com conta inválida, evidência guarda conta nula e somente campos sintéticos saneados.

Idempotência por sessão/chave, fingerprint de método/rota/conta/corpo canônico, resultado retido durante a sessão e após encerramento para retries. Antes de rejeitar sessão encerrada, permitir replay exato de reset; novas operações em sessão encerrada retornam 409. GET /demo/estado informa sessão ativa para recuperação. Mesmo comando reexecutado com chave nova passa por unicidade da simulação/consulta Pix.

Reset encerra sessão anterior e cria outra com novos UUIDs e seeds, sem DELETE de auditoria, snapshots, contratos ou consentimentos. Idempotência do reset fica vinculada à sessão anterior. Tabelas de versões de produto/regras e destinatários são globais e não se duplicam. Retenção dos dados históricos acompanha evidências; não há job de expurgo automático nesta entrega.

## 8. Evidências e cinco anos

Uma evidência para cada ação regulatória e subchamada OF/SCR/Sicoob, com mesma correlação e UUID próprio; auditoria da resposta aponta evidência principal e IDs relacionados. Definir ações: CONSENTIMENTO_OFERTAS_SALVO, CONSENTIMENTO_OF_AUTORIZADO/RECUSADO/REVOGADO, CONSULTA_OPEN_FINANCE, CONSULTA_SCR, PAINEL_CONSULTADO, OFERTA_PERMITIDA/BLOQUEADA, CREDITO_SIMULADO/NEGADO/CONTRATADO, PIX_CONSULTADO/CONFIRMADO/NEGADO, EMPRESTIMO_EXTERNO_CONTRATADO, DEMO_RESET e AUDITORIA_CONSULTADA. Rotas técnicas de eventos/saúde não criam evidência por polling. Leituras de regras/catálogo/notificações incluem evidência principal de consulta de domínio; lista de auditoria consulta até um watermark e só depois insere sua evidência para não entrar em recursão.

Documento canônico preservado inclui identificação, UTC, retenção, ação, status, request saneado, resultado de negócio, versões, consentimentos e métricas usadas. JSON UTF-8 com chaves ordenadas, separadores compactos, strings Unicode não escapadas, sem NaN/Infinity, sem duplicidade de chaves; valores decimais são strings com escala definida dentro do documento canônico. SHA-256 é calculado sobre esses bytes, excluindo o próprio hash e o envelope de auditoria para evitar autorreferência. A reprodução usa exatamente o documento armazenado.

Adicionar cinco anos calendários ao UTC; 29/02 passa a 28/02 no ano alvo não bissexto, preservando horário. `timestamp_utc` é relógio real de evidência, nunca alterado para simular carência. O storage Colab é efêmero: guarda de cinco anos é política lógica demonstrada; continuidade requer backup persistente e governança de acesso. Triggers/SHA-256 não defendem contra administrador que substitua o arquivo e recalcule hashes; produção requer retenção e armazenamento imutável próprios.

## 9. Notebook e persistência Drive

| Célula | Conteúdo futuro e resultado esperado |
| --- | --- |
| 1 — Obter e instalar | Configurar URL GitHub real/ref aprovado; clonar ou atualizar checkout controlado, instalar dependências fixadas, informar commit e versões. Não colocar tokens em notebook/output. |
| 2 — Banco | Escolher modo efêmero ou persistente, montar Drive se escolhido, restaurar backup para disco local, aplicar migrações idempotentes e seeds somente se não houver sessão. |
| 3 — Servidor | Criar app, iniciar Uvicorn em thread daemon porta 8000, checar /api/v1/saude, reutilizar servidor saudável ou encerrá-lo controladamente antes de reiniciar. |
| 4 — Abrir | `google.colab.output.serve_kernel_port_as_window(8000)`, mostrar link de acesso e instrução de manter runtime ativo. |
| Opcional A | Túnel cloudflared voluntário, somente dados sintéticos, sem exigir túnel para funcionar. |
| Opcional B | Executar suíte BDD/contratos e apresentar resultado; testes usam outro DB. |

Preferir SQLite ativo em `/content/...` e backup consistente para Drive via API `sqlite3.backup`, com arquivo temporário e substituição após backup concluído. Evita depender de locking/WAL em filesystem montado remoto. Backup após mutações regulatórias e ação explícita de salvar; exibir último backup e estado de falha sem afirmar persistência bem-sucedida. Reinício restaura banco completo, incluindo histórico e auditoria. Não copiar arquivo `.db` em escrita ignorando WAL. Em disco local, checkpoint e encerramento controlado no shutdown. O Drive é opcional; montagem interativa ocorrerá com o usuário no Colab.

Renderização de GET / lê assets locais autorizados, injeta CSS/JS/Chart.js e data URI das imagens; retorna HTML com no-store. Não servir capturas pessoais nem caminhos de `material-apoio/`. Fetch usa caminhos relativos à página (`api/v1/...`, `external/...`), sem barra inicial que descarte o prefixo do proxy. Links /docs/openapi também resolvem o prefixo; configurar Swagger para não requisitar schema em raiz absoluta e, se necessário, embutir seus assets localmente.

## 10. Validação planejada

A aprovação da especificação foi registrada em 24/12/2026. A validação requerida abrange DDL em SQLite temporário; seeds/totais/linhagem; Decimal e calendário; contratos/Pydantic/OpenAPI; BDD integral; concorrência/idempotência/reset; navegação renderizada; Colab efêmero e Drive; tempos em runtime aquecido. Consultar [resultados de execução](../validation/README.md) para distinguir verificações concluídas de pendências. A aprovação das áreas permanece um gate de aceite final, com os limites regulatórios registrados no [guia](README.md).

## 11. CHG-02 — plano incremental aprovado

Referência normativa do incremento: [CHG-02](changes/CHG-02-documentacao-endpoint-json-ampliado.md), RF-29/30 e CHG02-CA-01…10. O usuário aprovou explicitamente sua implementação em 24/12/2026.

1. Enriquecer operações internas/externas em `app/main.py` ou módulo documental dedicado com summaries, descrições, tags, `operationId` estável e metadados `x-demo` definidos nos Contratos. Manter o OpenAPI 3.0.3 validável e os schemas reais como fonte dos campos. Descrever regras implementadas e referências aos parâmetros existentes, sem duplicar limiares em uma política documental independente.
2. Em `app/static/app.js`, representar a chamada selecionada (método, caminho/query, origem, status, tempo, request, response e correlação) independentemente da posição no array de histórico. Criar snapshot ao abrir um visualizador. Histórico, polling e chamadas concorrentes não podem sobrescrevê-lo.
3. Resolver `openapi.json` relativo à página e identificar operação por método + path: remover query para matching, priorizar literal e casar templates por segmento. Mostrar caminho concreto e template. Resolver somente `$ref` locais, com controle de ciclos e apresentação de tipos obrigatórios/nullable/enums/listas/objetos e respostas. Uma falha documental é recuperável e não reexecuta a chamada selecionada.
4. Acrescentar indicação de documentação no endpoint e um modal com finalidade, parâmetros, corpo, respostas, regras e resultado capturado quando aplicável; fornecer atalho relativo a `docs` com tag/operationId codificados. Texto do schema e valores da resposta são inertes. O modal integrado não depende dos assets CDN do Swagger para renderizar seu próprio conteúdo.
5. Adicionar botões nos cabeçalhos Request/Response e visualizador grande baseado em dialog nativo/estrutura existente. Área alvo até 96vw × 94dvh, título/fechamento sempre alcançáveis, JSON integral monoespaçado e colorido, quebra visual de linhas longas e rolagem vertical quando exceder a altura. Não cortar arrays/chaves, alterar strings ou diminuir fonte para forçar encaixe. Nenhum modal adicional fica empilhado sobre outro.
6. Aplicar foco inicial, contenção de teclado, Escape/Fechar e devolução ao acionador. Integrar abertura/fechamento como interação local do CHG-01 sem inventar chamadas financeiras. Consulta ao schema é documental e não substitui request/response/correlação exibidos no Raio-X.
7. Verificar matching, referências recursivas, ausência/falha de schema, versão 3.0.3, JSON extenso até último campo, snapshots históricos, teclado, conteúdo malicioso inerte e quatro resoluções. Executar regressão e registrar separadamente a confirmação no Colab/proxy real, quando disponível.

Banco, Medallion, regras financeiras, seeds, envelopes de negócio e retenção permanecem com seus contratos atuais. Não há migração; estado de visualização e schema carregado ficam em memória. CSS/JS continuam inline em GET / e documentação/fetch conservam prefixo Colab. Constituição não é alterada.

## 12. CHG-03 — plano visual aprovado

Referência: [CHG-03](changes/CHG-03-redesign-novo-layout.md), RF-31/CA-31 e CHG03-CA-01…10; **aprovação explícita registrada: “sim, aprovo”**. A imagem foi inspecionada localmente em 1585×992. Sua composição externa substitui a moldura macOS e o conector curvo da base; as telas internas Android/Banestes, regras, dados e observabilidade continuam com comportamento aprovado.

1. Reestruturar `app/static/index.html`: cabeçalho azul de aproximadamente 60px com logo branco, divisor verde, título, pill e Ferramentas; três cards separados para simulador, Raio-X e fluxo. Incluir títulos e SVGs inline de telefone, sliders, sinal, alvo, documento, relógio, camadas, banco de dados e integração. Decoração verde/ciano é não interativa e fica fora da árvore acessível.
2. Em `app/static/style.css`, criar tokens do tema externo e estilos restritos à página, evitando alterar indiscriminadamente as telas do telefone. Alvo 1585×992: margem 20px, gap 12px, painéis 369/789/365px e altura próxima de 866px; smartphone próximo de 301×624px. Usar grid proporcional com limites mínimos legíveis. Comparar bordas principais com tolerância de 8px e telefone de 12px; registrar desvios por acessibilidade/conteúdo dinâmico. Não usar screenshot como elemento visual da aplicação.
3. Ajustar título do simulador e ofertas para distribuição 3+2. Preservar chaves de modalidade, handlers, conta selecionada, áreas seguras Android, login inicial e navegação. Na referência, o card do smartphone continua sendo a aplicação funcional, não uma captura estática.
4. Estilizar barra de endpoint, cabeçalhos, corpos JSON azul-marinho, syntax highlighting ciano/amarelo-lima, retenção, stack e histórico. Manter o endpoint como acionador documental e os dois botões Ampliar; harmonizar modais sem alterar seus snapshots, schemas ou gestão de foco.
5. Adaptar renderer do fluxo em `app/static/app.js` somente onde necessário para círculos/linha vertical/cards/rodapé contextual. Mapear estados existentes para ícones e texto; não inferir aprovação pelo estilo. Remover ou desativar de forma segura o conector antigo, incluindo listeners e medições que dependem de seu DOM. Preservar ocultação manual, reabertura na próxima interação, correlação e seleção histórica.
6. Responsividade: conferir 1920×1080, 1585×992, 1440×900, 1280×720 e 390×844. A composição de três colunas é prioritária onde cabe; reduzir/empilhar cards nas larguras menores, sem overflow horizontal da página e sem esconder ações. Manter rolagem de conteúdo longo, fonte legível, contraste AA, foco visível e alvos ≥44px no telefone. Tipografia arredondada local/embutida quando disponível/licenciada, com fallback; sem nova dependência de fonte/CDN externa.
7. Preservar GET / inline/no-store e URLs relativas para proxy Colab. Reutilizar somente as cinco imagens limpas já autorizadas; o PNG privado não entra em assets, snapshots públicos, notebook ou commits. Não há migração, novos endpoints ou alterações de modelo.
8. Criar testes incrementais de geometria/visibilidade/ações reais e inspecionar screenshots do sistema nas cinco resoluções. Executar suíte integral e critérios dos CHG-01/02; verificar JSON extenso, histórico, menu, estados locais/HTTP e externos. Registrar resultados e limites reais separando teste local e Colab; publicar documentação, estilos e testes em commits distintos após os gates.

## 13. CHG-04 — composição v2 e fluxo contextual (aprovado)

Correção de clareza de RF-33 autorizada por “Corrija”: explicitar **Origem · App bancário** no participante APP e usar a ação realizada como título de LOCAL, com abertura **Abertura do app**. Sem alterar chaves, eventos, animação ou negócio.

[CHG-05](changes/CHG-05-inicializacao-sem-auditoria-regulatoria.md), aprovado explicitamente por “aprovo” em 24/12/2026: classificar contas/regras como consultas técnicas no servidor, incluindo erros e documentação; executar boot como preparação técnica sem cards regulatórios; preservar domínio, histórico append-only e guardas de concorrência. Sem DDL/migração. T-63 concluída antes do código; validar seis BDD e regressão, conforme T-62…T-67 no backlog. Somente entrega local nesta rodada.

Referência: [CHG-04](changes/CHG-04-ordem-paineis-layout-v2.md), RF-32/33/34 e dez critérios CHG04-CA-01…10. Aprovação explícita “aprovo” registrada antes do código em 24/12/2026.

1. Reordenar as regiões no DOM como Simulador → Fluxo → Raio-X. Em 1585×992, usar alvos x20/400/777, larguras 369/365/789 e altura 866, com gaps 12px e tolerância 8px. Preservar cabeçalho, telefone, tema e controles CHG-02/03. Adaptar larguras menores com ordem de leitura coerente; fluxo oculto não deixa coluna vazia.
2. Substituir a projeção fixa do fluxo por etapas participantes da interação corrente. Na navegação local, apenas App/Ação local/Interface atualizada. No HTTP, derivar participação de eventos da correlação e resultados explícitos; não exibir slots sem evento, nós NAO_AVALIADO/NAO_APLICAVEL ou pipeline presumido a partir de métricas em cache. Identificar a API realmente acionada, inclusive Sicoob direto, e auditoria somente quando comprovada. Etapa iniciada pode mostrar pendência; não antecipar aprovação/conclusão.
3. Separar estado lógico observado e apresentação. Cada ação tem identidade própria e cada chamada real conserva a correlação. Reconciliar cards por chave de etapa e sequência observada; atualizar estado sem recriar a lista nem reapresentar entradas já visíveis. A árvore respeita a ordem dos nós realmente avaliados. Não fabricar fontes, medições, evidências ou durações.
4. Criar fila cancelável de revelação em memória: primeiro card imediato e próximos com intervalo padrão de 120ms. Não aguardar animação para enviar request, retornar resultado, renderizar tela ou efetivar operações. Novos eventos comprovados entram uma vez na fila; polls e rerenders da mesma interação não reiniciam a cadeia. CSS anima apenas entrada; o relógio visual não altera timestamp UTC/retencao/HTTP ms.
5. Nova ação local/HTTP ou seleção histórica invalida a geração anterior, limpa sua apresentação e cancela timers. Aplicar a mesma guarda a callbacks de eventos/respostas tardios antes de alterar o fluxo; resultados reais anteriores podem entrar no histórico. Ocultar cancela entradas pendentes e não permite reabertura por polling/timer; próxima interação segue CHG-01. Se trace falhar, mostrar apenas o que estiver comprovado, com indicação de indisponibilidade.
6. Com prefers-reduced-motion: reduce, apresentar cards conhecidos imediatamente sem transição/intervalo. Atualização não toma foco nem força scroll de página; estados usam texto/ícones e cor. Manter rolagem manual para etapas longas e modais acessíveis.
7. Atualizar verificações antigas cuja ordem/quantidade fixa de placeholders foi substituída expressamente. Acrescentar testes de participação, cache, recusa antes de outros nós, Sicoob direto, ordem DOM/teclado e troca rápida de interação. Verificar cadência/cancelamento com relógio de navegador controlado, polling repetido, callbacks tardios, histórico e movimento reduzido. Executar regressão integral e inspeção em 1920/1585/1440/1280/390px.
8. Preservar SQLite/motor/Medallion, contratos públicos, fonte licenciada e assets inline/no-store/URLs relativas. Registrar evidências locais e limites de Colab real; commits separados de documentos, estilo, funcionalidade e testes. T-55…T-61 governam execução e publicação. Constituição permanece intacta.

## Resultado local do CHG-06

Revisão de clareza de T-71 confirmada por “exatamente”: renomear funções de repositório e referências por intenção em português, preservando assinaturas/SQL/retornos; comparar AST normalizando somente os nomes autorizados e executar regressão. A correção pertence ao CHG-06 já autorizado.

Refatoração autorizada por “refatore” e concluída conforme RF-36/37, RNF-15 e CA-36/37: 90 testes aprovados, zero falhas/pulos em 253,19s; contrato OpenAPI completo idêntico ao CHG-05 e DDL/recursos preservados. Estrutura vigente em [app/README.md](../app/README.md), substituindo caminhos internos históricos deste documento. [Evidências e limites](../validation/chg06.md). Sem commit/push; Constituição intacta.

## Aprovação registrada

Em 25/12/2026, o usuário respondeu “aprovo” ao CHG-13. Implementação local autorizada, sem commit/push. Constituição preservada.


## CHG-13 — detalhes implementados após aprovação

O inventário OpenAPI trafega por `GET /api/v1/documentacao/contratos`, rota interna exclusiva do módulo Documentação. Não consulta tabelas e não executa as jornadas do catálogo. O módulo obtém essa referência e a avaliação educacional do Motor por TCP loopback com ticket/orçamento do CHG-12. As cinco rotas novas estão no delta OpenAPI CHG-13; os contratos financeiros anteriores foram preservados.

A operação educacional retorna `AvaliacaoCenarioDTO` (`finalidade=EDUCACIONAL`), sem DTO de simulação operacional. O transporte vincula o recibo à finalidade; `conferir` recusa recibos educacionais mesmo na execução em que foram emitidos. O cálculo financeiro e o didático passam pelo mesmo `ServicoMotor.calcular`, com fixtures controladas no proprietário Motor.

O DTO gráfico inclui nós, arestas, posições/páginas e primitivas vetoriais. `layout.py` mede texto com Nunito estática de peso450, derivada da fonte local sob SIL OFL. SVG e PDF desenham as mesmas primitivas. O PDF não contém capturas/imagens rasterizadas. Referências Nxx/página mantêm ligações entre páginas e ramos. Sumário multi-cenário usa páginas globais; setas/rodapés usam páginas locais do cenário, conforme legenda.

`cenarios.js` e `cenarios.css` são recursos separados, embutidos no HTML pelo renderer. Requisições técnicas têm interação própria; a ferramenta não usa `api()` do simulador nem altera seu Flow, conta ou tela. Seleção com contagem de páginas, sete modalidades aplicáveis, zoom/scroll por teclado, Escape, foco, erro/retry e download Blob com URL revogada.

ReportLab4.4.10 em requirements.txt; pypdf6.6.0/PyMuPDF1.26.7 em requirements-test.txt. Notebook mantém quatro células principais e instala requirements; sem Graphviz/CDN/serviço PDF externo. Colab real não foi executado nesta etapa, nem houve publicação.

## CHG-13 — fechamento local

T-120…T-129 concluídas após aprovação explícita. **155 testes distintos aprovados no consolidado**, incluindo53 rechecagens e12 BDD finais;64 páginas PDF A3 paisagem renderizadas/inspecionadas. [Evidências](../validation/chg13.md). Constituição/DDL preservados. Sem commit/push; Colab real e evidências das áreas não revalidados.


Refinamento técnico CHG-23 aprovado: migração 4 reconstrói Silver e sua linhagem, preservando todas as linhas, para remover o vínculo exclusivo ao catálogo de empréstimos. Cartão mantém produto/natureza CARTAO_PIX, sem criar uma oitava modalidade de ofertas. A versão 1 e os seus checksums permanecem intactos. As versões 2/3 cuidam do catálogo CNPJ e das oito tabelas/cartão. A migração5 atualiza somente a chave sintética do mesmo destinatário, conservando o checksum da versão2 intermediária já aplicada pelo reload; bancos novos/existentes convergem sem reset. Backup/rollback e históricos/FKs foram conferidos.
