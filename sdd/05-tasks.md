# Backlog executável e rastreabilidade

## CHG-72 — Remover `tipos_contas` e adotar apenas Conta Corrente por padrão (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Proposta e dois critérios de aceite](changes/CHG-72-remover-tipos-contas-conta-corrente-padrao.md) · RF-184, RF-185 e RNF-80.

- [x] T-455 · Especificar `CHG-72` (remover `tipos_contas`, conta corrente padrão) e sincronizar os 5 documentos-base SDD.
- [x] T-456 · Obter aprovação explícita do usuário para `CHG-72`.
- [x] T-457 · Atualizar `app/schema.sql`, `app/database.py`, `app/operations.py`, `app/topology.py` e `app/static/js/app.js`.
- [x] T-458 · Atualizar testes, rodar `pytest -v` (67 aprovados), registrar `validation/chg72.md`, reconstruir banco local da demo, commitar separadamente e reiniciar servidor local.

[Resultados dos 67 testes locais](../validation/chg72.md).

## CHG-71 — Remover barra de legendas e exibir apenas chamadas de API e retornos na Sequência ao vivo (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Proposta e critério de aceite](changes/CHG-71-simplificar-diagrama-apenas-apis-sem-legendas.md) · RF-183 e RNF-79.

- [x] T-452 · Especificar `CHG-71` (remover legendas e exibir apenas chamadas de API e retornos na Sequência ao vivo) e sincronizar os 5 documentos-base SDD.
- [x] T-453 · Obter aprovação explícita do usuário para `CHG-71`.
- [x] T-454 · Atualizar `index.html`, `app.js`, `style.css` e `tests/test_browser.py`, rodar `pytest -v` (66 aprovados), registrar `validation/chg71.md`, commitar e reiniciar servidor local.

[Resultados dos 66 testes locais](../validation/chg71.md).

## CHG-70 — Remover exibição de queries SQL do painel "Diagrama: Endpoints ↔ Banco" (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Proposta e critério de aceite](changes/CHG-70-remover-queries-sql-do-diagrama.md) · RF-182 e RNF-78.

- [x] T-449 · Especificar `CHG-70` (remover exibição de queries SQL do diagrama e do modal) e sincronizar os 5 documentos-base SDD.
- [x] T-450 · Obter aprovação explícita do usuário para `CHG-70`.
- [x] T-451 · Atualizar `index.html`, `app.js` e `tests/test_browser.py`, rodar `pytest -v` (66 aprovados), registrar `validation/chg70.md`, commitar e reiniciar servidor local.

[Resultados dos 66 testes locais](../validation/chg70.md).

## CHG-69 — Diagrama Ponta a Ponta (Endpoints ↔ Banco SQLite e Volta) (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Proposta e quatro critérios de aceite](changes/CHG-69-diagrama-endpoints-banco.md) · RF-178…RF-181 e RNF-77.

- [x] T-444 · Criar branch `feat/diagrama-endpoints-banco`, especificar `CHG-69` e sincronizar os 5 documentos-base SDD.
- [x] T-445 · Obter aprovação explícita do usuário para `CHG-69`.
- [x] T-446 · Implementar captura SQL real (`app/database.py` + `app/http.py`) e `GET /api/v1/observabilidade/topologia` (`app/topology.py` + `app/main.py`).
- [x] T-447 · Substituir Fluxo + Raio-X pelo painel **Diagrama: Endpoints ↔ Banco** (`Sequência ao vivo` + `Mapa completo` + modal JSON/SQL) em `index.html`, `style.css` e `app.js`.
- [x] T-448 · Criar `tests/test_diagram_trace.py`, atualizar `tests/test_browser.py`, executar `pytest -v` (66 aprovados), registrar `validation/chg69.md`, commitar separadamente e reiniciar servidor local.

[Resultados dos 66 testes locais](../validation/chg69.md).

## CHG-68 — PoC Isolada de Microsserviços: 5 Apps FastAPI por Squad + Front no Colab (aprovado, implementado e publicado)

[Proposta e três critérios de aceite](changes/CHG-68-poc-microsservicos-5-squads-portas-colab.md) · RF-175…RF-177 e RNF-76.

- [x] T-440 · Especificar `CHG-68` (PoC isolada de microsserviços 5 Squads + Front no Colab) e sincronizar os 5 documentos-base SDD.
- [x] T-441 · Obter aprovação explícita do usuário para `CHG-68`.
- [x] T-442 · Implementar `poc_microsservicos/` (`common.py`, `squad1_consentimento.py`..`squad5_contratos.py`, `front_gateway.py`, `runner.py`) e `tools/build_poc_notebook.py` → `colab/poc_microsservicos_squads.ipynb`.
- [x] T-443 · Implementar `tests/test_poc_microsservicos.py`, rodar a suíte completa (`pytest -v` · 63 aprovados), registrar `validation/chg68.md`, auditar privacidade, commitar separadamente e publicar em `origin/main`.

[Resultados dos 63 testes locais](../validation/chg68.md).

## CHG-67 — Tela prévia de seleção de cliente no Simulador Web (Agência) (aprovado, implementado e publicado)

[Proposta e critério de aceite](changes/CHG-67-tela-selecao-cliente-agencia-web.md) · RF-174 e RNF-75.

- [x] T-437 · Especificar `CHG-67` (tela de seleção prévia de cliente no Simulador Web) e sincronizar os 5 documentos-base SDD.
- [x] T-438 · Obter aprovação explícita do usuário para `CHG-67`.
- [x] T-439 · Implementar tela `select` + transição para `detail` + botão `← Trocar cliente` em `app/static/js/app.js` e `app/static/css/style.css`, atualizar `tests/test_browser.py`, rodar `pytest -v` (60 aprovados), registrar `validation/chg67.md`, commitar, publicar em `origin/main` e reiniciar servidor local.

[Resultados dos 60 testes locais](../validation/chg67.md).

## CHG-66 — Simulador Web (Portal do Técnico Bancário / Agência) com Fluxo e Popup JSON (aprovado, implementado e publicado)

[Proposta e três critérios de aceite](changes/CHG-66-simulador-web-tecnico-bancario.md) · RF-171…RF-173 e RNF-74.

- [x] T-433 · Analisar viabilidade (zero novas APIs/tabelas), especificar `CHG-66` e sincronizar os 5 documentos-base SDD.
- [x] T-434 · Obter aprovação explícita do usuário para `CHG-66`.
- [x] T-435 · Implementar o alternador `Mobile`/`Agência Web`, o container `#web-simulator`, o layout 2 colunas (Web + Fluxo) e o popup JSON no clique do Fluxo em `app/templates/index.html`, `app/static/css/style.css` e `app/static/js/app.js`.
- [x] T-436 · Adicionar testes E2E (`CA171-01`..`CA173-01`) em `tests/test_browser.py`, rodar `pytest -v` completo (60 aprovados), registrar `validation/chg66.md`, commitar, publicar em `origin/main` e reiniciar servidor local.

[Resultados dos 60 testes locais](../validation/chg66.md).

## CHG-65 — Alinhamento cirúrgico às diretrizes oficiais do FastAPI 0.168 (aprovado, implementado e publicado)

[Proposta e dois critérios de aceite](changes/CHG-65-alinhamento-boas-praticas-fastapi.md) · RF-169, RF-170 e RNF-73.

- [x] T-429 · Especificar `CHG-65` (alinhamento cirúrgico FastAPI 0.168) e sincronizar os 5 documentos-base SDD.
- [x] T-430 · Obter aprovação explícita do usuário para `CHG-65`.
- [x] T-431 · Aplicar `iter_route_contexts` em `app/http.py`, `def` em rotas síncronas + `max_body_size=1_048_576` em `app/main.py` e adicionar teste `CA169-01`/`CA170-01`.
- [x] T-432 · Executar `pytest -v` completo (59 aprovados), registrar `validation/chg65.md`, auditar privacidade, commitar separadamente, publicar em `origin/main` e reiniciar servidor local.

[Resultados dos 59 testes locais](../validation/chg65.md).

## CHG-64 — Remover aviso demonstrativo da Home e corrigir selo "Consolidado (Open Finance + SCR)" (aprovado, implementado e publicado)

[Proposta e critério de aceite](changes/CHG-64-limpeza-home-e-badge-consolidado-detalhamento.md) · RF-168 e RNF-72.

- [x] T-426 · Especificar `CHG-64` (limpeza da Home e ajuste do selo Consolidado) e sincronizar os 5 documentos-base SDD.
- [x] T-427 · Obter aprovação explícita do usuário para `CHG-64`.
- [x] T-428 · Atualizar `app/static/js/app.js`, `app/static/css/style.css` e `tests/test_browser.py` (`CA168-01`), rodar `pytest -v` (58 aprovados), registrar `validation/chg64.md`, commitar, publicar em `origin/main` e reiniciar servidor local.

[Resultados dos 58 testes locais](../validation/chg64.md).

## CHG-63 — Corrigir tamanho dos botões radio em "Confirmar Pix → Forma de pagamento" (aprovado, implementado e publicado)

[Proposta e critério de aceite](changes/CHG-63-tamanho-radio-forma-pagamento-pix.md) · RF-167 e RNF-71.

- [x] T-423 · Especificar `CHG-63` (tamanho dos radios em Confirmar Pix) e sincronizar os 5 documentos-base SDD.
- [x] T-424 · Obter aprovação explícita do usuário para `CHG-63`.
- [x] T-425 · Corrigir `app/static/css/style.css`, adicionar verificação geométrica `CA167-01` em `tests/test_browser.py`, rodar `pytest -v` (58 aprovados), registrar `validation/chg63.md`, commitar, publicar em `origin/main` e reiniciar servidor local.

[Resultados dos 58 testes locais](../validation/chg63.md).

## CHG-62 — Exibir em "Empréstimos" apenas as modalidades implementadas (aprovado, implementado e publicado)

[Proposta e dois critérios de aceite](changes/CHG-62-exibir-apenas-modalidades-implementadas-em-emprestimos.md) · RF-165, RF-166 e RNF-70.

- [x] T-419 · Especificar `CHG-62` (exibir apenas modalidades implementadas em Empréstimos e limpar stubs opcionais) e sincronizar os 5 documentos-base SDD.
- [x] T-420 · Obter aprovação explícita do usuário para `CHG-62`.
- [x] T-421 · Filtrar `catalog_loan_modalities()` em `app/operations.py` para `('FINANCIAMENTO_VEICULOS_BENS', 'SAQUE_FGTS')` e limpar stubs não implementados em `app/modalidades/`.
- [x] T-422 · Atualizar os testes (`test_acceptance_sdd.py`, `test_browser.py`, `test_modalidades_modulares.py`), rodar `pytest -v` completo (58 aprovados), registrar `validation/chg62.md`, commitar, publicar em `origin/main` e reiniciar servidor local.

[Resultados dos 58 testes locais](../validation/chg62.md).

## CHG-61 — Ajuste de contenção do botão "Renegociação (sem dinheiro novo)" dentro do card Simulador (aprovado, implementado e publicado)

[Proposta e critério de aceite](changes/CHG-61-ajuste-card-simulador-botao-renegociacao.md) · RF-164 e RNF-69.

- [x] T-416 · Especificar `CHG-61` (contenção do botão `Renegociação (sem dinheiro novo)` no card `.simulator`) e sincronizar os 5 documentos-base SDD.
- [x] T-417 · Obter aprovação explícita do usuário para `CHG-61`.
- [x] T-418 · Ajustar `app/static/css/style.css`, adicionar teste geométrico `CA164-01` em `tests/test_browser.py`, rodar `pytest -v` (58 aprovados), registrar `validation/chg61.md`, commitar, publicar e reiniciar servidor local.

[Resultados dos 58 testes locais](../validation/chg61.md).

## CHG-60 — Entregáveis Executivos: Exportador CSV para Google Sheets (5 Squads) e Roteiro do Pitch de 10 Minutos (aprovado, implementado e publicado)

[Proposta e três critérios de aceite](changes/CHG-60-entregaveis-executivos-sheets-e-pitch-10min.md) · RF-161…RF-163 e RNF-68.

- [x] T-411 · Especificar `CHG-60` (Exportador CSV Google Sheets + Roteiro Pitch 10 min Google Slides) e sincronizar os 5 documentos-base SDD.
- [x] T-412 · Obter aprovação explícita do usuário para `CHG-60` antes de criar o script, os CSVs e o roteiro.
- [x] T-413 · Implementar `tools/export_google_sheets.py` e gerar os 5 CSVs em `docs/entregaveis-sheets/`.
- [x] T-414 · Redigir `docs/roteiro-pitch-10-minutos-google-slides.md` pronto para Google Slides e Confluence.
- [x] T-415 · Criar `tests/test_executive_exports.py`, executar `pytest -v` completo (58 aprovados), registrar `validation/chg60.md`, auditar privacidade, commitar separadamente e publicar em `origin/main`.

[Resultados dos 58 testes locais](../validation/chg60.md).

## CHG-59 — Modalidade obrigatória GECRE: Financiamento de Veículos/Bens (aprovado, implementado e publicado)

[Proposta e três critérios de aceite](changes/CHG-59-modalidade-financiamento-veiculos-bens.md) · RF-158…RF-160 e RNF-67.

- [x] T-406 · Especificar `CHG-59` (Financiamento de Veículos/Bens em `app/modalidades/financiamento_veiculos.py`) e sincronizar documentos-base SDD.
- [x] T-407 · Obter aprovação explícita do usuário para `CHG-59` e confirmação de publicação em `origin/main`.
- [x] T-408 · Implementar rotas, modelos e cálculo Price/LTV em `app/modalidades/financiamento_veiculos.py` e liberar `valor_bem`/`valor_entrada` em `app/http.py`.
- [x] T-409 · Implementar formulário de simulação, ciência formal, bloqueio/contratação e tela de confirmação em `app/static/js/app.js`.
- [x] T-410 · Adicionar testes BDD e Playwright (`CA158-01`..`CA160-01`), rodar `pytest` completo (54 aprovados), registrar `validation/chg59.md`, commitar, publicar e reiniciar servidor local.

[Resultados dos 54 testes locais](../validation/chg59.md).

## CHG-58 — Largura compacta para o popup "Resetar Demo" (aprovado, implementado e publicado)

[Proposta e critério de aceite](changes/CHG-58-largura-compacta-popup-reset.md) · RF-157 e RNF-66.

- [x] T-403 · Especificar `CHG-58` (largura compacta no popup `Resetar Demo`) e sincronizar documentos-base SDD.
- [x] T-404 · Obter aprovação explícita do usuário para `CHG-58`.
- [x] T-405 · Aplicar `.is-compact` em `app/static/css/style.css` e `app/static/js/app.js`, validar `pytest` (52 aprovados), registrar `validation/chg58.md`, commitar, publicar e reiniciar servidor local.

[Resultados dos 52 testes locais](../validation/chg58.md).

## CHG-57 — Devolução (estorno) de Pix-Crédito com SPI/Bacen e recomposição de limite (Res. 603 · Squad 5) (aprovado, implementado e publicado)

[Proposta e três critérios de aceite](changes/CHG-57-devolucao-estorno-pix-credito-res603.md) · RF-154…RF-156 e RNF-65.

- [x] T-398 · Especificar `CHG-57` (devolução/estorno de Pix-Crédito com propagação SPI/Bacen e recomposição de limite) e sincronizar documentos-base SDD.
- [x] T-399 · Obter aprovação explícita do usuário para `CHG-57` e confirmação de publicação em `origin/main`.
- [x] T-400 · Criar tabela `operacoes_pix_credito` em `app/schema.sql`/`app/database.py` e implementar `POST /external/spi/v1/pix/devolucoes`, `GET /api/v1/clientes/{id}/pix-credito` e `POST /api/v1/pix/devolucoes` em `app/models.py`, `app/operations.py`, `app/main.py` e `app/http.py`.
- [x] T-401 · Implementar tela `Meus Pix no cartão` e ação `Solicitar devolução (estorno)` em `app/static/js/app.js`.
- [x] T-402 · Adicionar testes BDD e Playwright (`CA154-01`..`CA156-01`), rodar `pytest` completo (52 aprovados), registrar `validation/chg57.md`, commitar, publicar e reiniciar servidor local.

[Resultados dos 52 testes locais](../validation/chg57.md).

## CHG-56 — Motor Orquestrador de Ofertas (Squad 4), Suitability/Renegociação (Squad 2), Sino e Log 5 anos (aprovado, implementado e publicado)

[Proposta e três critérios de aceite](changes/CHG-56-orquestrador-ofertas-suitability-renegociacao-e-sino.md) · RF-151…RF-153 e RNF-64.

- [x] T-393 · Especificar `CHG-56` (Orquestrador Squad 4 + Suitability/Renegociação Squad 2 + Sino + Log 5 anos) e sincronizar os documentos-base SDD.
- [x] T-394 · Obter aprovação explícita do usuário para `CHG-56` e confirmação de publicação em `origin/main`.
- [x] T-395 · Criar tabelas `evidencias_ofertas_disparadas` (append-only) e `notificacoes_ofertas` em `app/schema.sql`/`app/database.py`, modelos Pydantic e lógica/rotas em `app/models.py`, `app/operations.py`, `app/main.py` e `app/http.py`.
- [x] T-396 · Implementar barra de disparo de ofertas (Res. 602), sino + tela `Notificações` no smartphone e modal `Log de Ofertas (5 anos)` em `app/templates/index.html`, `app/static/css/style.css` e `app/static/js/app.js`.
- [x] T-397 · Adicionar testes BDD e Playwright (`CA151-01`..`CA153-01`), rodar `pytest` completo (50 aprovados), registrar `validation/chg56.md`, commitar, publicar e reiniciar servidor local.

[Resultados dos 50 testes locais](../validation/chg56.md).

## CHG-55 — Comentários didáticos em `app/modalidades/` (aprovado, implementado e publicado)

[Proposta e critério de aceite](changes/CHG-55-comentarios-didaticos-em-modalidades.md) · RF-150 e RNF-63.

- [x] T-390 · Especificar `CHG-55` (comentários didáticos em `app/modalidades/`) e sincronizar os documentos-base SDD.
- [x] T-391 · Obter aprovação explícita do usuário para `CHG-55` e publicação em `origin/main`.
- [x] T-392 · Adicionar comentários didáticos em `app/modalidades/*.py`, rodar `pytest -v` (48 aprovados), registrar `validation/chg55.md`, commitar e publicar `origin/main`.

[Resultados dos 48 testes locais](../validation/chg55.md).

## CHG-54 — Arquitetura modular `app/modalidades/` e guia para 3 devs (aprovado, implementado e publicado)

[Proposta e dois critérios de aceite](changes/CHG-54-arquitetura-modular-modalidades-para-devs.md) · RF-148, RF-149 e RNF-62.

- [x] T-386 · Especificar `CHG-54` (arquitetura modular `app/modalidades/` + guia para 3 devs) e sincronizar os documentos-base SDD.
- [x] T-387 · Obter aprovação explícita do usuário para `CHG-54` e autorização para publicar em `origin/main`.
- [x] T-388 · Criar `app/modalidades/` (`__init__.py`, `saque_fgts.py`, `_template.py` e 6 módulos isolados), conectar em `app/main.py`, suportar `APIRouter` em `app/http.py` e escrever `docs/guia-devs-modalidades.md`.
- [x] T-389 · Adicionar teste estrutural para `CA148-01`/`CA149-01`, rodar `pytest` completo (48 aprovados), registrar `validation/chg54.md`, commitar, publicar `origin/main` e reiniciar servidor local.

[Resultados dos 48 testes locais](../validation/chg54.md).

## CHG-53 — Carência real de 24h no Crédito no Pix (Res. 603) e Relógio Simulado (+24h) (aprovado, implementado e publicado)

[Proposta e três critérios de aceite](changes/CHG-53-carencia-24h-pix-credito-e-relogio-simulado.md) · RF-145…RF-147 e RNF-61.

- [x] T-381 · Especificar `CHG-53` (carência real de 24h no Pix + relógio simulado `+24h` com atualização da data na barra do celular) e sincronizar os documentos-base SDD.
- [x] T-382 · Obter aprovação explícita do usuário para `CHG-53` e autorização para publicação em `origin/main`.
- [x] T-383 · Implementar relógio simulado e trava `CARENCIA_24H_ATIVA` em `app/models.py`, `app/operations.py`, `app/main.py` e `app/http.py`.
- [x] T-384 · Implementar `Avançar +24h (Res. 603)` em `app/templates/index.html`, atualização de `#phone-date` e aviso/liberação na tela Pix em `app/static/js/app.js`.
- [x] T-385 · Atualizar/adicionar testes BDD e Playwright, rodar `pytest` completo (47 aprovados), registrar `validation/chg53.md`, commitar, publicar `origin/main` e reiniciar servidor local.

[Resultados dos 47 testes locais](../validation/chg53.md).

## CHG-52 — Link opcional para Documentação (Confluence) no menu Opções (aprovado, implementado e publicado)

[Proposta e dois critérios de aceite](changes/CHG-52-link-documentacao-confluence-em-opcoes.md) · RF-143, RF-144 e RNF-60.

- [x] T-377 · Especificar `CHG-52` (link opcional para Confluence via variável de ambiente/Colab Secrets) e sincronizar os documentos-base SDD.
- [x] T-378 · Obter aprovação explícita do usuário para `CHG-52` e para publicação em `origin/main`.
- [x] T-379 · Implementar `{{CONFLUENCE_MENU_ITEM}}` em `app/templates/index.html`, validação/cache em `app/web/rendering.py` e suporte a `CONFLUENCE_URL`/Secrets em `tools/build_notebook.py` + `colab/simulador_banestes.ipynb`.
- [x] T-380 · Adicionar testes para `CA143-01` e `CA144-01`, rodar `pytest` completo (47 aprovados), registrar `validation/chg52.md`, commitar, publicar `git push origin main` e reiniciar servidor local.

[Resultados dos 47 testes locais](../validation/chg52.md).

## CHG-51 — Otimização do payload HTML inline, GZip e HTTP/2 no Cloudflare (aprovado, implementado e publicado)

[Proposta e dois critérios de aceite](changes/CHG-51-otimizacao-payload-html-e-http2-cloudflare.md) · RF-141, RF-142 e RNF-59.

- [x] T-373 · Diagnosticar timeout de `GET /` via Cloudflare e especificar `CHG-51` sincronizando documentos-base SDD.
- [x] T-374 · Obter aprovação explícita do usuário para `CHG-51` e para publicar a correção em `origin/main`.
- [x] T-375 · Adicionar `--protocol http2` em `tools/colab_runtime.py`, habilitar `GZipMiddleware` em `app/main.py`, otimizar as 3 imagens pesadas e cachear `render_page()` em `app/web/rendering.py`.
- [x] T-376 · Adicionar testes para `CA141-01` e `CA142-01`, rodar `pytest` completo (46 aprovados), registrar `validation/chg51.md`, commitar e publicar `git push origin main`.

[Resultados dos 46 testes locais](../validation/chg51.md).

## CHG-50 — Publicação no Google Colab e túnel público Cloudflare (aprovado, implementado e publicado)

[Proposta e dois critérios de aceite](changes/CHG-50-publicacao-colab-e-tunel-cloudflare.md) · RF-139, RF-140 e RNF-58.

- [x] T-368 · Auditar privacidade do Git e especificar `CHG-50` (Colab + túnel Cloudflare confiável + publicação), sincronizando documentos-base SDD.
- [x] T-369 · Obter aprovação explícita do usuário para `CHG-50` e para a publicação em `origin/main`.
- [x] T-370 · Implementar `iniciar_tunel_cloudflare` em `tools/colab_runtime.py`, atualizar `tools/build_notebook.py` e regenerar `colab/simulador_banestes.ipynb`.
- [x] T-371 · Adicionar teste em `tests/test_colab.py`, rodar `pytest` completo (45 aprovados), registrar `validation/chg50.md` e commitar localmente.
- [x] T-372 · Publicar `git push origin main`, verificar SHA remoto e entregar link direto do Colab.

[Resultados dos 45 testes locais](../validation/chg50.md).

## CHG-49 — Modalidade #1: Saque FGTS (Simular, Bloqueio na Caixa e Contratar) (aprovado e implementado localmente)

[Proposta e três critérios de aceite](changes/CHG-49-modalidade-saque-fgts-simular-e-contratar.md) · RF-135…RF-138 e RNF-57.

- [x] T-363 · Especificar simulação, bloqueio externo na Caixa, contratação atômica e jornada UI do **Saque FGTS** em `CHG-49`, sincronizando documentos-base SDD.
- [x] T-364 · Obter aprovação explícita do usuário para `CHG-49`.
- [x] T-365 · Adicionar coluna aditiva `codigo_modalidade` em `emprestimos` e implementar rotas `saque-fgts/simular`, `saque-fgts/contratar` e `/external/caixa/v1/fgts/{id}/bloquear`.
- [x] T-366 · Implementar fluxo completo de simulação, ciência formal, contratação, confirmação e rótulo de modalidade em **Meus contratos** em `app/static/js/app.js` + READMEs.
- [x] T-367 · Adicionar testes BDD e Playwright, rodar `pytest` completo (44 aprovados), registrar `validation/chg49.md`, commitar localmente e reiniciar servidor.

[Resultados dos 44 testes locais](../validation/chg49.md).

## CHG-48 — Simulador de custos, comprometimento futuro e alertas no Painel de Dívidas (aprovado e implementado localmente)

[Proposta e três critérios de aceite](changes/CHG-48-simulador-custos-comprometimento-e-alertas-painel.md) · RF-132…RF-134 e RNF-56.

- [x] T-358 · Especificar Simulador de Custos, Projeção Futura e Alertas de Risco (Arts. 5º–8º) em `CHG-48` e sincronizar documentos-base SDD.
- [x] T-359 · Obter aprovação explícita do usuário para `CHG-48`.
- [x] T-360 · Implementar `PainelSimulationInput`, motor Price/alertas Art. 7º/projeção futura/auditoria 5 anos e rota `POST .../simular` no backend.
- [x] T-361 · Implementar tela *self-service* `Simular crédito` (Chart.js futuro + ciência formal) em `app/static/js/app.js` e atualizar `README.md`/`app/README.md`.
- [x] T-362 · Adicionar testes BDD e Playwright, rodar `pytest` completo (42 aprovados), registrar `validation/chg48.md`, commitar localmente e reiniciar servidor.

[Resultados dos 42 testes locais](../validation/chg48.md).

## CHG-47 — Linguagem amigável ao cliente no Painel de Dívidas e modais (aprovado e implementado localmente)

[Proposta e dois critérios de aceite](changes/CHG-47-linguagem-amigavel-cliente-painel-e-modais.md) · RF-130, RF-131 e RNF-55.

- [x] T-354 · Especificar remoção de jargões técnicos da tela do cliente (mantendo-os no Raio-X) em `CHG-47` e sincronizar documentos-base SDD.
- [x] T-355 · Obter aprovação explícita do usuário para `CHG-47`.
- [x] T-356 · Atualizar textos em `consentModalHTML()`, `debtPanel()`, `debtDetails()` e `debtCharts()` em `app/static/js/app.js`.
- [x] T-357 · Atualizar testes Playwright, rodar `pytest` completo (41 aprovados), registrar `validation/chg47.md`, commitar localmente e reiniciar servidor.

[Resultados dos 41 testes locais](../validation/chg47.md).

## CHG-46 — Tela self-service do Painel de Dívidas e gráficos Chart.js (aprovado e implementado localmente)

[Proposta e três critérios de aceite](changes/CHG-46-tela-self-service-painel-dividas-e-graficos.md) · RF-126…RF-129 e RNF-54.

- [x] T-350 · Especificar tela *self-service* do Painel de Dívidas, conexão Open Finance/SCR, detalhamento com filtros e gráficos Chart.js em `CHG-46`, sincronizando documentos-base SDD.
- [x] T-351 · Obter aprovação explícita do usuário para `CHG-46`.
- [x] T-352 · Implementar telas `debtPanel`, `debtDetails`, `debtCharts` (Chart.js), consentimento contextual de `OPEN_FINANCE`/`SCR` e estilos em `app/static/js/app.js` e `app/static/css/style.css`.
- [x] T-353 · Atualizar e adicionar testes Playwright em `tests/test_browser.py`, rodar `pytest` completo (41 aprovados), registrar `validation/chg46.md`, commitar localmente e reiniciar servidor.

[Resultados dos 41 testes locais](../validation/chg46.md).

## CHG-45 — Capacidade reutilizável do Painel de Dívidas: Open Finance, SCR e Medallion (aprovado e implementado localmente)

[Proposta, DDL e quatro critérios de aceite](changes/CHG-45-painel-dividas-open-finance-scr-medallion.md) · RF-122…RF-125 e RNF-53.

- [x] T-345 · Modelar fontes externas Open Finance/SCR, pipeline Bronze/Silver/Gold, auditoria de 5 anos e capacidade reutilizável em `CHG-45`, sincronizando documentos-base SDD.
- [x] T-346 · Obter aprovação explícita do usuário para `CHG-45`.
- [x] T-347 · Adicionar 6 tabelas aditivas, triggers *append-only* e seed fictício (Carlos 50%, Mariana 10%, Pedro 4%) em `app/schema.sql` e `app/database.py`.
- [x] T-348 · Implementar pipeline Medallion, filtros, evolução, auditoria 5 anos e 4 novas rotas em `app/operations.py`, `app/http.py`, `app/main.py` e `app/static/js/app.js`.
- [x] T-349 · Atualizar/adicionar testes BDD, rodar `pytest` completo (40 aprovados), registrar `validation/chg45.md`, commitar localmente e reiniciar servidor.

[Resultados dos 40 testes locais](../validation/chg45.md).

## CHG-44 — Atalhos da Home, olho SVG, banner Painel de Dívidas e popup de Minhas Contas (aprovado e implementado localmente)

[Proposta e três critérios de aceite](changes/CHG-44-atalhos-home-olho-svg-painel-dividas-e-popup-contas.md) · RF-118…RF-121 e RNF-52.

- [x] T-340 · Especificar atalhos da Home, banner `Painel de Dívidas`, olho SVG e popup sob demanda de `Minhas contas` em `CHG-44` e sincronizar documentos-base SDD.
- [x] T-341 · Obter aprovação explícita do usuário para `CHG-44`.
- [x] T-342 · Atualizar `POST /api/v1/sessao/entrar` (`app/main.py`) e `default_account` (`app/operations.py`) para retornar `conta_selecionada` sem pré-carregar `/clientes/{id}/contas`.
- [x] T-343 · Atualizar Home (6 atalhos, banner `Painel de Dívidas`, SVG olho aberto/fechado, popup `#accounts-modal`) em `app/static/js/app.js`, `app/templates/index.html` e `app/static/css/style.css`.
- [x] T-344 · Atualizar testes BDD e Playwright, rodar `pytest` completo (39 aprovados), registrar `validation/chg44.md`, commitar localmente e reiniciar servidor.

[Resultados dos 39 testes locais](../validation/chg44.md).

## CHG-43 — Título "Preferência de Ofertas" e chamada HTTP causal na entrada (aprovado e implementado localmente)

[Proposta e três critérios de aceite](changes/CHG-43-titulo-e-chamada-preferencias-na-entrada.md) · RF-115…RF-117 e RNF-51.

- [x] T-336 · Especificar título **Preferência de Ofertas**, chamada HTTP `Entrada → Preferências de Ofertas` e `data_referencia`/`vigencia_resolucoes` em `CHG-43`, sincronizando documentos-base SDD.
- [x] T-337 · Obter aprovação explícita do usuário para `CHG-43`.
- [x] T-338 · Atualizar `app/main.py`, `app/operations.py`, `app/static/js/app.js` e `app/static/css/style.css` (scroll fino/suave no popup).
- [x] T-339 · Atualizar testes BDD e Playwright, rodar `pytest` completo (39 aprovados), registrar `validation/chg43.md`, commitar localmente e reiniciar servidor.

[Resultados dos 39 testes locais](../validation/chg43.md).

## CHG-42 — Consentimento seletivo de ofertas (Res. 602/603) e crédito condicional no Pix (aprovado e implementado localmente)

[Proposta, DDL e quatro critérios de aceite](changes/CHG-42-consentimento-ofertas-602-603-e-pix-credito.md) · RF-111…RF-114 e RNF-50.

- [x] T-331 · Modelar `consentimentos_ofertas` (*append-only*), rotas de preferências e Pix com cartão condicional; criar `CHG-42` e sincronizar documentos-base SDD.
- [x] T-332 · Obter aprovação explícita do usuário para `CHG-42`.
- [x] T-333 · Implementar `consentimentos_ofertas`, cartão de Mariana no seed, rotas `/preferencias-ofertas` e Pix condicional (`SALDO_CONTA` / `CARTAO_CREDITO`) no backend.
- [x] T-334 · Implementar data `01/07/2027`, popup seletivo inicial, aviso pós-salvamento, **Menu → Preferências de Ofertas** e forma de pagamento condicional no Pix na UI.
- [x] T-335 · Atualizar/adicionar testes BDD, rodar `pytest` completo (39 aprovados), registrar `validation/chg42.md`, commitar localmente e reiniciar servidor.

[Resultados dos 39 testes locais](../validation/chg42.md).

## CHG-41 — Autorização explícita de serviços externos e elegibilidade sob demanda (aprovado e implementado localmente)

[Proposta, DDL e quatro critérios de aceite](changes/CHG-41-autorizacao-servicos-externos-e-elegibilidade-sob-demanda.md) · RF-107…RF-110 e RNF-49.

- [x] T-326 · Modelar `autorizacoes_servicos_externos` (*append-only* auditável), rotas de consentimento e elegibilidade sob demanda; criar `CHG-41` e sincronizar documentos-base SDD.
- [x] T-327 · Obter aprovação explícita do usuário para `CHG-41`.
- [x] T-328 · Implementar `autorizacoes_servicos_externos`, bloqueio `403` sem consentimento e elegibilidade sob demanda no backend.
- [x] T-329 · Atualizar **Meu perfil**, **Empréstimos**, tela de modalidade, modal de autorização e **Menu → Autorizações externas** em `app.js`.
- [x] T-330 · Atualizar/adicionar testes BDD, rodar `pytest` completo (37 aprovados), registrar `validation/chg41.md`, commitar localmente e reiniciar servidor.

[Resultados dos 37 testes locais](../validation/chg41.md).

## CHG-40 — Base de Antecipação de Crédito: 13º Salário e Restituição IR (aprovado e implementado localmente)

[Proposta, regras e quatro critérios de aceite](changes/CHG-40-antecipacao-credito-salario-e-receita-ir.md) · RF-104, RF-105, RF-106 e RNF-48.

- [x] T-320 · Definir `banco_recebimento_salario`, `restituicoes_ir`, regras de 13º/IR e rota externa da Receita Federal; criar `CHG-40` e sincronizar documentos-base SDD.
- [x] T-321 · Obter aprovação explícita do usuário para `CHG-40`.
- [x] T-322 · Atualizar `app/schema.sql`, `app/database.py` (migração aditiva segura + seed) e `app/http.py` (`receita` → `Receita Federal`).
- [x] T-323 · Implementar `/restituicao-ir`, `/external/receita/v1/irpf/{id_cliente}` e avaliação real de 13º/IR em `app/operations.py` e `app/main.py`.
- [x] T-324 · Atualizar **Meu perfil** e **Empréstimos** em `app/static/js/app.js`, mais `README.md`/`app/README.md`.
- [x] T-325 · Adicionar testes BDD, rodar `pytest` completo (38 aprovados), registrar `validation/chg40.md`, commitar localmente e reiniciar servidor.

[Resultados dos 38 testes locais](../validation/chg40.md).

## CHG-39 — Carregamento sob demanda de "Meus contratos" (aprovado e implementado localmente)

[Proposta, impacto e três critérios de aceite](changes/CHG-39-carregar-meus-contratos-sob-demanda.md) · RF-103 e RNF-47.

- [x] T-316 · Analisar jornada Empréstimos/Contratos; criar `CHG-39` e sincronizar documentos-base SDD.
- [x] T-317 · Obter aprovação explícita do usuário para `CHG-39`.
- [x] T-318 · Separar `actions.loans`/`screens.loans()` de `actions.contracts`/`screens.contracts()` em `app/static/js/app.js`.
- [x] T-319 · Atualizar testes Playwright em `tests/test_browser.py`, rodar `pytest` completo (37 aprovados), registrar `validation/chg39.md`, commitar localmente e reiniciar servidor.

[Resultados dos 37 testes locais](../validation/chg39.md).

## CHG-38 — Listagem visual das modalidades de empréstimo (aprovado e implementado localmente)

[Proposta, regras e três critérios de aceite](changes/CHG-38-listar-modalidades-emprestimo-por-perfil.md) · RF-101, RF-102 e RNF-46.

- [x] T-311 · Definir tabela `modalidades_emprestimo`, regra visual e encadeamento HTTP; criar `CHG-38` e sincronizar documentos-base SDD.
- [x] T-312 · Obter aprovação explícita do usuário para `CHG-38`.
- [x] T-313 · Adicionar `modalidades_emprestimo` em `app/schema.sql`/`app/database.py` e rota `/modalidades-emprestimo` em `app/operations.py`, `app/http.py` e `app/main.py`.
- [x] T-314 · Atualizar tela **Empréstimos** e estilos em `app.js`/`style.css` (somente visualização), mais `README.md`/`app/README.md`.
- [x] T-315 · Adicionar testes BDD, rodar `pytest` completo (37 aprovados), registrar `validation/chg38.md`, commitar localmente e reiniciar servidor.

[Resultados dos 37 testes locais](../validation/chg38.md).

## CHG-37 — Endpoint externo simulado da Caixa (FGTS) e destaque no Fluxo (aprovado e implementado localmente)

[Proposta, impacto e cinco critérios de aceite](changes/CHG-37-endpoint-externo-fgts-e-destaque-fluxo.md) · RF-99, RF-100 e RNF-45.

- [x] T-306 · Inspecionar `http.py`, `main.py`, `app.js` e `style.css`; criar `CHG-37` e sincronizar documentos-base SDD.
- [x] T-307 · Obter aprovação explícita do usuário para `CHG-37`.
- [x] T-308 · Implementar `GET /external/caixa/v1/fgts/{id_cliente}`, encadeamento loopback em `/fgts` e `meta.origem_api`/`entidade_externa` em `app/http.py`, `app/models.py` e `app/main.py`.
- [x] T-309 · Aplicar borda diferenciada e tag `↗ EXTERNO · Caixa` nos cards do Fluxo (`app.js`, `style.css`) e atualizar `README.md`/`app/README.md`.
- [x] T-310 · Adicionar testes BDD, rodar `pytest` completo (35 aprovados), registrar `validation/chg37.md`, commitar localmente e reiniciar servidor.

[Resultados dos 35 testes locais](../validation/chg37.md).

## CHG-36 — Dados profissionais e saldo FGTS (aprovado e implementado localmente)

[Proposta, DDL e cinco critérios de aceite](changes/CHG-36-dados-profissionais-e-saldo-fgts.md) · RF-96, RF-97, RF-98 e RNF-44.

- [x] T-301 · Definir modelo relacional de `dados_profissionais` e `saldos_fgts`; criar `CHG-36` e sincronizar documentos-base SDD.
- [x] T-302 · Obter aprovação explícita do usuário para `CHG-36` (Pedro como `SERVIDOR_ESTATUTARIO`).
- [x] T-303 · Adicionar tabelas em `app/schema.sql`, seed/reset em `app/database.py` e consultas REST em `app/operations.py` e `app/main.py`.
- [x] T-304 · Adicionar item e tela somente leitura **Meu perfil** em `app/static/js/app.js` e atualizar `README.md`/`app/README.md`.
- [x] T-305 · Adicionar testes BDD, rodar `pytest` completo (34 aprovados), registrar `validation/chg36.md`, commitar localmente e reiniciar servidor.

[Resultados dos 34 testes locais](../validation/chg36.md).

## CHG-35 — Simplificação do versionamento e schema extensível (aprovado e implementado localmente)

[Proposta, impacto e quatro critérios de aceite](changes/CHG-35-simplificar-versionamento-e-schema-extensivel.md) · RF-95 e RNF-43.

- [x] T-296 · Inspecionar todas as ocorrências de `BASICO_1` e `check_schema`; criar `CHG-35` e sincronizar documentos-base SDD.
- [x] T-297 · Obter aprovação explícita do usuário para `CHG-35`.
- [x] T-298 · Atualizar `app/schema.sql`, `app/database.py` e `app/main.py` (DDL idempotente, `check_schema` extensível e `/api/v1/saude` simplificado).
- [x] T-299 · Atualizar `tools/colab_runtime.py`, `tools/build_notebook.py`, `colab/simulador_banestes.ipynb` e `README.md`.
- [x] T-300 · Atualizar/adicionar testes, rodar `pytest` completo (32 aprovados), registrar `validation/chg35.md`, commitar localmente e reiniciar servidor.

[Resultados dos 32 testes locais](../validation/chg35.md).

## CHG-34 — Chave Pix para os três usuários (aprovado e implementado localmente)

[Proposta, impacto e quatro critérios de aceite](changes/CHG-34-chave-pix-para-os-tres-usuarios.md) · RF-94 e RNF-42.

- [x] T-291 · Inspecionar seed, sanitização HTTP, catálogo JS e fixtures; criar `CHG-34` e sincronizar documentos-base SDD.
- [x] T-292 · Obter aprovação explícita do usuário para `CHG-34`.
- [x] T-293 · Adicionar `pedro.demo@example.invalid` em `app/database.py`, `app/http.py` e `app/static/js/app.js`.
- [x] T-294 · Atualizar `tests/conftest.py` (`without_account`) e adicionar testes BDD em `tests/test_acceptance_sdd.py` e `tests/test_browser.py`.
- [x] T-295 · Executar suíte completa `pytest` (32 aprovados), registrar `validation/chg34.md`, commitar localmente e reiniciar servidor.

[Resultados dos 32 testes locais](../validation/chg34.md).

## CHG-33 — Bloqueio de Pix para o mesmo titular (aprovado e implementado localmente)

[Proposta, impacto e quatro critérios de aceite](changes/CHG-33-bloquear-pix-para-mesmo-titular.md) · RF-93 e RNF-41.

- [x] T-286 · Inspecionar fluxo Pix (backend, frontend e testes); criar `CHG-33` e sincronizar documentos-base SDD.
- [x] T-287 · Obter aprovação explícita do usuário para `CHG-33`.
- [x] T-288 · Implementar bloqueio `MESMO_TITULAR` em `app/main.py` e `app/operations.py` (`lookup` e `transfer`).
- [x] T-289 · Filtrar seletor da tela Pix em `app/static/js/app.js` para ocultar chaves do cliente logado.
- [x] T-290 · Adicionar testes BDD, rodar `pytest` completo (31 aprovados), registrar `validation/chg33.md`, commitar localmente e reiniciar servidor.

[Resultados dos 31 testes locais](../validation/chg33.md).

## CHG-32 — Remoção de depósito e saque (aprovado e implementado localmente)

[Proposta, impacto e cinco critérios de aceite](changes/CHG-32-remover-saque-e-deposito.md) · RF-91, RF-92 e RNF-40.

- [x] T-280 · Inspecionar código, UI, testes e documentação; criar `CHG-32` e sincronizar os documentos-base SDD.
- [x] T-281 · Obter aprovação explícita do usuário para `CHG-32` e para o ajuste pontual proposto em `C-03`.
- [x] T-282 · Remover rotas, DTO `Movement` e `Operations.movement` no backend e atualizar `C-03`.
- [x] T-283 · Remover atalhos, itens de menu, tela `movement`, ações e submit no frontend (`app.js`), verificando limpeza em HTML/CSS.
- [x] T-284 · Atualizar testes automatizados, `README.md` e notebook Colab (`build_notebook.py`).
- [x] T-285 · Rodar `pytest` completo (29 aprovados), reiniciar servidor local para teste e registrar evidências em `validation/chg32.md`.

[Resultados dos 29 testes locais](../validation/chg32.md).

## CHG-31 — Perfis demonstrativos aprovados

[Proposta, dados e cinco critérios de aceite](changes/CHG-31-perfis-demonstrativos.md) · RF-89, RF-90 e RNF-39.

- [x] T-275 · Inspecionar dados, APIs e telas e preparar o incremento.
- [x] T-276 · Obter aceite da proposta e do reset da sessão de demonstração.
- [x] T-277 · Implementar perfis, extratos, contratos, parcelas e apresentação.
- [x] T-278 · Validar os cenários e as regressões em ambiente de testes.
- [x] T-279 · Publicar e verificar no Colab e atualizar a documentação no Confluence.

[Resultados dos 29 testes e da demonstração no Colab](../validation/chg31.md).

## CHG-30 — Base simples entregue localmente

[Escopo e 13 BDD](changes/CHG-30-nucleo-bancario-simples.md), [DDL](changes/CHG-30-modelo.sql), [ajustes constitucionais propostos](changes/CHG-30-constituicao-proposta.md) e [REST](04-contracts.md#chg-30--contratos-propostos-para-a-base-simples). RF-82…88/RNF-35…38. “Faça” solicitou a preparação documental; o aceite do pacote detalhado antecede a exclusão/código. Os seis princípios aprovados foram aplicados; somente o banco local delimitado foi recriado. C-04/C-08/C-09/C-10 permanecem intactos. [Validação: 23 testes aprovados e print local](../validation/chg30.md). Entrega para teste do usuário; sem publicação remota.

- [x] T-265 — Inspecionar novo modelo; preparar escopo mínimo, DDL/REST/BDD/proposta constitucional e sincronizar bases.
- [x] T-266 — Receber aprovação explícita do pacote, da exclusão delimitada e dos seis textos constitucionais.
- [x] T-267 — Aplicar ajustes aprovados e preservar referência recuperável do código anterior.
- [x] T-268 — Recriar somente o banco local autorizado com dez tabelas/seed, sem importar legado.
- [x] T-269 — Implementar as 14 operações básicas e três técnicas, removendo rotas/consumidores legados.
- [x] T-270 — Adaptar telas existentes e trace HTTP às funções previstas, preservando visual/fontes.
- [x] T-271 — Ajustar Colab/bootstrap para a base nova, sem restauração automática de banco antigo/Drive.
- [x] T-272 — Executar 13 BDD, integridade/precisão/concorrência, OpenAPI e inspeção de UI/HTTP.
- [x] T-273 — Registrar resultados/privacidade e separar commits documentais/implementação quando autorizado.
- [x] T-274 — Entregar ao usuário para testes; aguardar pedidos de funções individuais.

Não executar pendências regulatórias/publicações antigas como parte desta fase. Resultados de validação abaixo pertencem ao histórico anterior; não validam a nova implementação. Ordem: T-265 → aceite T-266 → T-267/268 → T-269/270/271 → T-272/273 → teste do usuário T-274.

## CHG-29 — Colab em quatro células simples (aprovado)

[Objetivo, requisitos, plano e oito BDD](changes/CHG-29-colab-quatro-celulas-simples.md). RF-81/RNF-34/CA81-01…08; sem alteração de banco/REST/Constituição.

- [x] T-257 — Inspecionar referência e notebook; criar CHG-29 e sincronizar documentos-base antes do código.
- [x] T-258 — Obter aprovação explícita do CHG-29 (“Aprovo”, 27/12/2026).
- [x] T-259 — Preservar baseline e simplificar gerador/notebook em quatro células.
- [x] T-260 — Organizar opcionais Drive/túnel/testes e atualizar instruções.
- [x] T-261 — Validar oito BDD e regressões de dependências/factory/SQLite/inline/HTTP.
- [x] T-262 — Conferir redução de linhas/legibilidade e geração determinística; registrar evidências e limites.
- [ ] T-263 — Revisar privacidade e versionar SDD separado da implementação.
- [ ] T-264 — Publicar main, verificar SHA remoto e entregar link Colab atualizado.

Aprovação explícita registrada antes do código; implementação autorizada conforme T-259…264.

Implementado e validado localmente:61 testes aprovados; quatro células59→42 linhas. [Resultados e limites](../validation/chg29.md). T-263/264 pendentes por bloqueio de escrita em .git; nenhum commit/push novo desta entrega. Execução no Colab real da versão nova permanece pendente.

Correção CA80-01 (27/12/2026), dentro de T-253/254: substituir o bloqueio global indiferenciado por diagnóstico visível e verificação obrigatória da árvore do simulador. Testar conflito externo, incompatibilidade direta/transitiva, ausência, constraints, marcadores/extras e sincronismo do notebook. Publicação desta correção e execução real no Colab serão informadas separadamente dos testes locais.

## CHG-28 — Evidências obrigatórias e atualização Colab (aprovado)

[CHG-28: fundamentos, DDL, contratos e doze BDD](changes/CHG-28-auditoria-obrigatoria-e-publicacao-colab.md). **Aprovado explicitamente por “Aprovado.” em 26/12/2026, antes do código, incluindo o ajuste pontual de C-05. Publicação autorizada.**

RF-78/CA-78 limita a guarda aos procedimentos com fundamento identificado: escolhas/revogações, avaliações efetivas, painel/simulações/medidas e comprovações necessárias de fontes. Acessos, leituras comuns e Pix com saldo não geram cinco anos automaticamente. RF-79/CA-79 distingue criação, referência e não aplicabilidade, minimiza documentos e preserva o histórico. A autorização SCR recebe marcos de consulta efetiva, com prazo projetado desde a última consulta sem reescrever a prova original. RF-80/CA-80 inclui publicação das evoluções aprovadas em main e atualização segura do notebook/SQLite persistido. RNF-33 preserva contratos, idempotência/atomicidade, proprietários, Medallion, fontes e Fluxo HTTP causal.

T-247 → aprovação T-248 → T-249 → T-250/251/252/253 → T-254 → T-255 → T-256. Revisão local de arquivos não equivale a commits ou push. A negativa de escrita Git é o limite atual do ambiente, não falta de autorização do usuário; a falha de conexão inicial foi superada.

- [x] T-247 — Inspecionar política atual, fundamentos primários, Git/notebook e registrar CHG-28 nos documentos-base antes do código.
- [x] T-248 — Obter aprovação explícita do CHG-28 e da substituição proposta de C-05.
- [x] T-249 — Preservar baseline e inventariar dependências de provas, ações, testes e arquivos de publicação.
- [x] T-250 — Implementar política explícita por procedimento, minimização e separação da coordenação transacional.
- [x] T-251 — Migrar vínculos append-only, marcos SCR/prazos e metadados de contrato com compatibilidade histórica.
- [x] T-252 — Atualizar apresentação da auditoria, documentação e cenários sem alterar o Fluxo HTTP.
- [x] T-253 — Sincronizar notebook/gerador e atualização segura do servidor/SQLite persistido.
- [ ] T-254 — Executar doze BDD, suíte completa, migrações, OpenAPI e verificação visual/proxy/notebook.
- [ ] T-255 — Sincronizar evidências/SDD, revisar privacidade e criar commits documentais/implementação separados.
- [ ] T-256 — Publicar main, verificar SHA remoto e entregar link Colab com limites de validação reais.

**Implementado e validado localmente:** 276 testes distintos aprovados no consolidado, sem falhas ou pulos pendentes; inclui14 verificações novas de auditoria/Colab/UX e rechecagens dos consumidores afetados. [Evidências, execuções e limites](../validation/chg28.md). Migração6, fontes, contratos e recibos preservados; C-05 modificada somente no trecho aprovado. **Publicação pendente:** index.lock com permissão negada; a leitura do remoto foi recuperada, mas main permanece no commit antigo. Nenhum commit/push novo. CA80-02 não tem aceite remoto; Colab/Drive reais não executados nesta rodada.

## CHG-27 — Popup inicial de preferências e adiamento (concluído localmente)

[Requisitos, plano e oito BDD](changes/CHG-27-popup-inicial-preferencias-de-ofertas.md). RF-76/77; RNF-32; CA-76/77. **Aprovado explicitamente por “Sim” em 26/12/2026 antes do código (AGENTS.md §1.4).**

- [x] T-238 — Inspecionar onboarding/crédito e criar CHG-27/documentos-base antes do código.
- [x] T-239 — Receber aprovação explícita do CHG-27.
- [x] T-240 — Preservar baseline/capturas e inventariar consumidores/testes do onboarding.
- [x] T-241 — Criar popup inicial com mensagem/ações e adiamento sem consentimento implícito.
- [x] T-242 — Reapresentar em crédito pendente, preservando recusa salva e acessos independentes.
- [x] T-243 — Tratar foco, Android, limpeza de contexto, falhas e respostas tardias.
- [x] T-244 — Validar oito BDD e regressão afetada, fontes/teclado/contratos/inline.
- [x] T-245 — Sincronizar SDD/evidências/manifests e verificar integridade/privacidade.
- [x] T-246 — Entregar localmente com limites reais, sem publicação nesta rodada.


89 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os oito BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg27.md). Popup/adiamento/retomada de configuração implementados; recusa salva, backend, contratos/SQLite e Constituição preservados.

## CHG-26 — Atalhos da Home, Menu FGTS e JSON adaptativo (concluído localmente)

[Requisitos, plano e dez BDD](changes/CHG-26-atalhos-home-menu-fgts-e-json-adaptativo.md). RF-73/74/75; RNF-31; CA-73/74/75. **Aprovado explicitamente por “Aprovo” antes do código, em 26/12/2026 (AGENTS.md §1.4).**

- [x] T-229 — Inspecionar estado atual e registrar CHG-26/documentos-base antes do código.
- [x] T-230 — Receber aprovação explícita do CHG-26.
- [x] T-231 — Preservar baseline/capturas e inventariar consumidores de navegação/altura.
- [x] T-232 — Implementar oito atalhos 4×2 e atualizar orientação de preferências.
- [x] T-233 — Ancorar FAB no smartphone e simplificar Menu para FGTS sem reduzir catálogo.
- [x] T-234 — Distribuir altura Request/Response por demanda, preservando presença/vazio/inspeção.
- [x] T-235 — Validar dez BDD, regressão afetada, fontes/geometria/teclado/proxy.
- [x] T-236 — Sincronizar SDD/evidências/manifests e verificar integridade/privacidade.
- [x] T-237 — Entregar localmente com limites reais, sem publicação nesta rodada.


103 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os dez BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg26.md). Fontes, Opções/Histórico e Fluxo causal preservados; campo caminho_alteracao apenas atualiza o texto do acesso às preferências.

## CHG-25 — Histórico no menu Opções (concluído localmente)

[Requisitos, plano e cinco BDD](changes/CHG-25-historico-no-menu-opcoes.md). RF-71/72; RNF-30; CA-71/72. **Aprovação explícita “sim” recebida antes do código (AGENTS.md §1.4).**

- [x] T-221 — Inspecionar menu/histórico/foco e sincronizar CHG-25/documentos-base antes do código.
- [x] T-222 — Receber aprovação explícita do CHG-25 antes da implementação.
- [x] T-223 — Preservar baseline/capturas e inventariar consumidores/testes afetados.
- [x] T-224 — Mover histórico/contador e adaptar abertura/foco/estilos, preservando snapshot e Fluxo.
- [x] T-225 — Renomear menu/nomes acessíveis para Opções, preservando seis ações/divisor.
- [x] T-226 — Validar cinco BDD, regressão afetada, fontes/geometria/capturas e contratos/inline.
- [x] T-227 — Sincronizar resultados/evidências e conferir integridade/privacidade/Constituição.
- [x] T-228 — Entregar localmente, sem publicação nesta rodada.


244 testes distintos aprovados no consolidado integral/rechecagem, incluindo os cinco BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg25.md). Histórico/contador no menu Opções, retorno de foco visível e limpeza local após reset bem-sucedido; snapshot/Fluxo preservados.

## CHG-24 — dobra verde e conexões causais (concluído localmente)

[Requisitos, plano e dez BDD](changes/CHG-24-logo-dobra-verde-e-conectores-causais.md). RF-69/70; RNF-29; CA-69/70. CHG-22/23 concluídos antes desta proposta. **Aprovação explícita “aprovo” recebida antes do código (AGENTS.md §1.4).**

- [x] T-211 — Concluir CHG-22/23; inspecionar referência/trace/CSS e sincronizar a proposta SDD antes do código.
- [x] T-212 — Receber aprovação explícita antes da implementação.
- [x] T-213 — Preservar baseline e reproduzir árvores/raízes independentes reais.
- [x] T-214 — Aplicar dobra verde localizada à marca limpa, mantendo dimensões/inline.
- [x] T-215 — Projetar arestas pai→filho por IDs/contexto, sem inferência por adjacência.
- [x] T-216 — Renderizar conectores direcionais/ramificados com ciclo de vida/resize/scroll/foco preservados.
- [x] T-217 — Validar dez BDD, referência visual, acessibilidade e viewports/capturas.
- [x] T-218 — Executar regressão afetada e preservar contratos/fixtures/dados.
- [x] T-219 — Sincronizar evidências/bases e conferir integridade/Constituição/privacidade.
- [x] T-220 — Entregar localmente, sem publicação nesta rodada.

124 testes distintos aprovados na regressão afetada, incluindo dez BDD; zero falhas/erros/pulos. [Evidências e limites](../validation/chg24.md). Dobra SVG inline e conectores causais implementados; fontes, contratos, PNGs originais e Constituição preservados.

## CHG-23 — cartão parcelado e empréstimo separados (concluído localmente)

[Plano/contratos/treze BDD](changes/CHG-23-pix-cartao-e-emprestimo-separados.md) e [DDL proposto](changes/CHG-23-cartao-pix-ddl.sql). RF-67/68; CA-67/68. Aprovação explícita “Sim”, em 26/12/2026, antes do código. Depende de CHG-22.

- [x] T-191 — Registrar escolha explícita e inventariar ausência do modelo de cartão.
- [x] T-192 — Especificar requisitos/DDL/contratos/BDD/owners e sincronizar documentos-base antes do código.
- [x] T-193 — Receber aprovação explícita do plano CHG-22/23.
- [x] T-194 — Concluir CHG-22 e preservar baseline/backups/contratos/DDL/fixtures.
- [x] T-195 — Implementar migração/seeds de Cartões sem reset de banco existente.
- [x] T-196 — Implementar módulo Cartões e cálculo/contextos/consultas próprios.
- [x] T-197 — Separar autorização e avaliação de cartão das sete modalidades de empréstimo.
- [x] T-198 — Implementar reservas atômicas de capacidade e vínculo com dívida observada em Gold.
- [x] T-199 — Implementar reserva/confirmar/cancelar limite e parcelas idempotentes.
- [x] T-200 — Evoluir Pix/Operações para três instrumentos com efeito exclusivo por consulta.
- [x] T-201 — Implementar saga persistida e recuperação após resultado desconhecido/reinício.
- [x] T-202 — Integrar Cartões a CORE_BANESTES/Medallion/Gold por HTTP, sem duplicar reservas/dívidas.
- [x] T-203 — Implementar UI distinta de cartão/parcelamento e empréstimo, sem categoria Cartões no Menu.
- [x] T-204 — Atualizar OpenAPI/exemplos/docs/owners/regras e cenários/PDF pertinentes.
- [x] T-205 — Validar treze BDD financeiros, risco/limite/falhas/concorrência/recuperação.
- [x] T-206 — Validar migração/rollback/restart/sessões/auditoria e contratos incrementais.
- [x] T-207 — Validar browser/Fluxo/JSON/fontes/responsividade/proxy/notebook.
- [x] T-208 — Executar regressão financeira completa e rechecagens justificadas.
- [x] T-209 — Sincronizar artefatos-base/guias/evidências, Constituição e privacidade.
- [x] T-210 — Entregar localmente com limites reais, sem publicação nesta rodada.

## CHG-22 — CNPJ no Pix e clareza do crédito (concluído localmente)

[Requisitos e sete BDD](changes/CHG-22-pix-cnpj-e-clareza-credito.md). RF-65/66; CA-65/66. Diagnóstico reproduzido: opt-ins sem fontes autorizadas mostram só SALDO; com fontes e elegibilidade, SALDO/CREDITO. Cartão independente foi escolhido e está especificado no CHG-23. Aprovação explícita dos dois artefatos recebida antes do código; regressão integral e rechecagem concluídas; [evidências](../validation/chg23.md).

- [x] T-183 — Inspecionar/reproduzir cenários e sincronizar CHG-22 e documentos-base antes do código.
- [x] T-184 — Receber aprovação explícita e registrar escolha de produto separada da autorização de novos modelos.
- [x] T-185 — Implementar CNPJ/catálogo compartilhado, normalização e atualização aditiva do SQLite existente.
- [x] T-186 — Remover frases e corrigir erro/rótulo, preservando carência e risco.
- [x] T-187 — Implementar causas e autorização/retorno ao Pix com recusa/expiração/reavaliação.
- [x] T-188 — Validar sete BDD, jornadas afetadas e preservação ao reabrir banco.
- [x] T-189 — Registrar overlays/manifests e conferir contratos/DDL/Constituição/capturas.
- [x] T-190 — Sincronizar resultados e entregar localmente com evidências/limites.

## CHG-21 — remover funções ilustrativas (concluído localmente)

[Requisitos e cinco BDD](changes/CHG-21-remover-funcoes-ilustrativas.md). RF-64 / CA-64. Remoção dos itens solicitados e demais controles ilustrativos BToken/Menu de acesso; Notificações sai da UI, com ofertas/APIs/dados preservados. Aprovação explícita “Sim” registrada antes do código; implementação concluída. 85 testes distintos aprovados, incluindo cinco BDD; [evidências](../validation/chg21.md).

- [x] T-177 — Inventariar controles/Notificações e sincronizar CHG-21 e documentos-base antes do código.
- [x] T-178 — Aprovação explícita “Sim” registrada, incluindo BToken/Menu de acesso e alcance de Notificações.
- [x] T-179 — Remover controles/telas/ações/estado sem uso e ajustar espaços sem reduzir fontes.
- [x] T-180 — Validar cinco BDD e jornadas afetadas, Fluxo/responsividade e capturas.
- [x] T-181 — Registrar manifestos e verificar contratos/DDL/assets históricos/Constituição.
- [x] T-182 — Sincronizar resultados e entregar localmente com evidências/limites.

## CHG-20 — títulos sem prefixo App (concluído localmente)

[Requisitos e quatro BDD](changes/CHG-20-titulos-fluxo-sem-prefixo-app.md). RF-63 / CA-63. Banestes somente destino; App Sicoob explícito na contratação externa; chamadas entre serviços preservadas. Aprovação explícita “Aprovado.” registrada antes do código; implementação concluída. 24 testes distintos aprovados; [evidências](../validation/chg20.md).

- [x] T-171 — Inspecionar títulos e sincronizar CHG-20 e documentos-base antes do código.
- [x] T-172 — Aprovação explícita “Aprovado.” registrada antes do código.
- [x] T-173 — Implementar títulos derivados dos eventos e acessibilidade, preservando chamadas entre serviços.
- [x] T-174 — Validar quatro BDD e regressão afetada nas jornadas reais, incluindo troca de tela e inspeção sem replay.
- [x] T-175 — Registrar manifesto incremental JS e verificar integridade de contratos/DDL/fontes/fixtures/Constituição.
- [x] T-176 — Sincronizar resultados e entregar localmente com evidências/limites.

## CHG-19 — JSON condicional e Fluxo separado (concluído localmente)

[Requisitos e dez BDD](changes/CHG-19-json-condicional-e-fluxo-separado.md). RF-61/62; RNF-28; CA-61/62. GET sem corpo: Request oculto por definição explícita do usuário. Aprovação “Aprovado.” registrada antes do código; implementação e validação locais concluídas. 109 testes distintos aprovados no consolidado, incluindo dez BDD; [evidências e limites](../validation/chg19.md).

- [x] T-162 — Inspecionar imagem/código, esclarecer GET sem corpo e sincronizar os documentos SDD antes do código.
- [x] T-163 — Receber aprovação explícita “Aprovado.” antes da implementação.
- [x] T-164 — Preservar baseline e inventariar seleção/presença/reset.
- [x] T-165 — Implementar cards condicionais, estado inicial/reset e seleção histórica com foco/conteúdo preservados.
- [x] T-166 — Separar campos do Fluxo em markup/dados mantendo identidade/ordem/estados reais.
- [x] T-167 — Aplicar design da imagem com badges/conectores responsivos, sem reduzir fontes.
- [x] T-168 — Atualizar apenas expectativas superadas/manifesto e validar dez BDD e regressão afetada.
- [x] T-169 — Inspecionar capturas, comparar fontes/hierarquia visual e registrar medições/limites.
- [x] T-170 — Sincronizar resultados SDD/evidências e conferir Constituição/privacidade para entrega local.

## CHG-18 — colunas sem scroll externo e sem reduzir fontes (concluído localmente)

[Escopo e oito BDD](changes/CHG-18-altura-colunas-sem-reduzir-fontes.md). RF-60 / CA-60; RNF-27. Autorização “Continue” registrada antes do código; execução concluída.

- [x] T-155 — Medir/capturar layout atual e preparar CHG-18/documentos-base antes da implementação.
- [x] T-156 — Autorização explícita “Continue” registrada antes do código. Configuração principal: 1920×1080, Windows/zoom 100%; usar área útil real do navegador.
- [x] T-157 — Guardar referência independente e ajustar altura útil/espaços preservando fontes.
- [x] T-158 — Redistribuir Simulador/Fluxo/JSON em três/duas/uma coluna conforme largura, com fallback acessível e fontes/conteúdos/controles preservados.
- [x] T-159 — Atualizar somente expectativas superadas/manifesto e validar oito BDD, contratos e regressão afetada, incluindo desktop principal, monitor maior, tablet, celular e fronteiras dos breakpoints.
- [x] T-160 — Inspecionar capturas e comparar tipografia; registrar medições/limites reais e validação manual prevista pelo usuário nos monitores de 24 e 20 polegadas, sem presumir a resolução do segundo.
- [x] T-161 — Sincronizar resultados SDD, conferir Constituição/privacidade e entregar localmente.

**99 testes distintos aprovados**, oito BDD e comparação independente de fontes. [Evidências e limites](../validation/chg18.md). Testes físicos de 24/20 polegadas ainda não realizados pelo usuário.

## CHG-17 — atualizar FastAPI e aplicar guia da skill (concluído localmente)

[Versões, achados e11 BDD](changes/CHG-17-atualizar-fastapi-e-skill.md). RF-58/59; RNF-26; CA-58/59. Aprovação explícita “Aprovo”, em 26/12/2026, antes da implementação.

- [x] T-144 — Ler skill/guia oficiais da tag alvo, revisar stack e sincronizar SDD antes do código.
- [x] T-145 — Receber aprovação explícita do CHG-17 antes de T-146…T-154.
- [x] T-146 — Guardar referências/retorno e resolver pins em ambiente isolado. RF-58; RNF-26.
- [x] T-147 — Atualizar dependências e verificar/instalar skill por meio autorizado. RF-58.
- [x] T-148 — Adaptar inspeção de rotas/documentação/mascaramento e OpenAPI3.0.3. RF-59.
- [x] T-149 — Migrar Query para Annotated preservando contratos/validação. RF-59.
- [x] T-150 — Migrar transporte, fixtures e ferramentas para HTTPX2. RF-59.
- [x] T-151 — Corrigir incompatibilidades comprovadas de execução sem mudar regras financeiras. RF-59.
- [x] T-152 — Atualizar documentação/notebook/checks de ambiente e retorno. RNF-26.
- [x] T-153 — Validar11 BDD, suíte completa e instalação limpa, comparando contratos/banco. CA-58/59.
- [x] T-154 — Inspecionar UI, registrar evidências/limites e preservar Constituição/privacidade.

Suíte integral e rechecagem da `.venv` aprovadas; [evidências e limites](../validation/chg17.md). Skill descoberta e legível no pacote; link no diretório protegido não criado.

T-153 — Revisão complementar concluída em 26/12/2026: guia instalado relido; atalho obsoleto do validador no teste CHG-02 substituído por validate. Esse caso + 11 BDD CHG-17 passaram (12/12, 19,51s), com DeprecationWarning tratado como erro. Sem novo escopo funcional; resultado registrado no relatório CHG-17.

## CHG-16 — JSON vazio e histórico em popup (aprovado)

[Escopo e oito BDD](changes/CHG-16-json-vazio-e-historico-popup.md). RF-56/57; CA-56/57. Aprovação explícita “aprovo”, em 26/12/2026, antes da implementação.

- [x] T-138 — Inspecionar estado atual e sincronizar SDD antes do código.
- [x] T-139 — Receber aprovação explícita do CHG-16, antes de T-140…T-143.
- [x] T-140 — Implementar cards vazios de uma linha, sem perder conteúdo/metadados. RF-56.
- [x] T-141 — Implementar histórico como link visual/popup com snapshot/seleção/foco/reset. RF-57.
- [x] T-142 — Atualizar referências e validar BDD/regressões/inline/teclado/geometria/seleção concorrente. CA-56/57.
- [x] T-143 — Inspecionar capturas e registrar evidências/limites; Constituição preservada. Oito BDD e56 testes distintos aprovados no consolidado; `validation/chg16.md`.

## CHG-15 — remoção aprovada do resumo da interação

[Escopo e BDD](changes/CHG-15-remover-resumo-interacao.md). Aprovação explícita “Remova”, em 26/12/2026. RF-55 / CA-55.

- [x] T-134 — Registrar aprovação e sincronizar SDD antes do código.
- [x] T-135 — Remover bloco, atribuições e estilos exclusivos, preservando trace e cards.
- [x] T-136 — Atualizar referências e validar fluxo, ferramentas, reset, falhas, geometria e inline.
- [x] T-137 — Inspecionar captura e registrar evidências/limites; preservar Constituição. 36 testes aprovados; `validation/chg15.md`.

## CHG-14 — remoção aprovada do Rastro da Stack

[Escopo e BDD](changes/CHG-14-remover-rastro-stack.md). Aprovação explícita “remova”, em 26/12/2026, após a proposta concreta. RF-54 / CA-54.

- [x] T-130 — Registrar aprovação e sincronizar SDD antes do código; Constituição preservada.
- [x] T-131 — Remover seção, atualizações JS e estilos exclusivos; liberar área para o Response.
- [x] T-132 — Atualizar referências e verificar navegador, dimensões, histórico, JSON ampliado e recursos inline.
- [x] T-133 — Registrar resultados e inspeção visual, sem commit/push. 26 verificações aprovadas; `validation/chg14.md`.

## CHG-13 — ferramenta aprovada, implementada e validada localmente

[Escopo,13 cenários e12 BDD](changes/CHG-13-fluxogramas-cenarios-pdf-paisagem.md). RF-51…53; RNF-23…25; CA-51…53. **Aprovação explícita recebida em 25/12/2026 antes do código.**

- [x] T-120 — Criar CHG-13 e sincronizar README/spec/plan/contracts/tasks. Constituição preservada.
- [x] T-121 — Obter aprovação explícita do CHG-13 antes de código/dependência/testes/notebook.
- [x] T-122 — Catálogo/DTOs/premissas/versionamento e mapa de contratos para13 cenários/sete modalidades aplicáveis. RF-52.
- [x] T-123 — Avaliação didática somente leitura no Motor e isolamento do comprovante financeiro. RF-52; RNF-25.
- [x] T-124 — Modelo/layout de grafos e prévia SVG, páginas/condições/continuidade legíveis. RF-51/52; RNF-23.
- [x] T-125 — ReportLab fixado/verificado, PDF A3 paisagem vetorial, fonte incorporada e paginação/medições. RF-53.
- [x] T-126 — Menu/modal/seleção/zoom/acessibilidade/download/erros, preservando Fluxo e sessão. RF-51; RNF-24.
- [x] T-127 — OpenAPI/exemplos/owner sem tabelas/guias/notebook/dependência, mantendo uma porta. RF-51…53; RNF-25.
- [x] T-128 —12 BDD, paridade com execuções temporárias, invariância/regressão e inspeção de todas as páginas PDF. CA-51…53.
- [x] T-129 — Evidências/versões/limites e exemplos PDF fictícios, sem publicação não solicitada.

Dependências: T-121→T-122→T-123→T-124→T-125/T-126→T-127→T-128→T-129. Rastreabilidade completa no CHG-13. Validação específica:12 BDD CHG-13 e155 testes distintos aprovados no consolidado. Ver `validation/chg13.md`.

## CHG-12 — serviços HTTP e Fluxo real (implementação aprovada)

[Escopo completo e vinte BDD](changes/CHG-12-servicos-http-e-fluxo-de-chamadas.md); [manifesto de propriedade das tabelas](changes/CHG-12-propriedade-tabelas.json). RF-46…50; RNF-19…22; CA-46…50. **Aprovado explicitamente em 25/12/2026; implementação e validação local concluídas.** Constituição preservada; sem commit/push.

- [x] T-106 — Inspecionar arquitetura/DDL/trace, criar CHG-12/manifesto e sincronizar cinco documentos-base.
- [x] T-107 — Obter aprovação explícita do plano CHG-12 antes de código/testes/notebook. Depende de T-106.
- [x] T-108 — Fixar referências de contratos/DDL/dados/layout e detalhar DTOs/receipts/testes de falha. Depende de T-107.
- [x] T-109 — Modularizar owners/repositories e remover Core/imports/SQL cruzados, preservando seeds/dados. Depende de T-108. RF-47/50.
- [x] T-110 — Cliente TCP/lifespan/porta local, contexto interno/prazos/erros e servidor real de teste. Depende de T-109. RF-46; RNF-20/22.
- [x] T-111 — APIs de Consentimentos e contexto/consultas de Operações, fachadas públicas e classificação técnica. Depende de T-110. RF-46/47/49.
- [x] T-112 — Painel/fontes/Medallion por HTTP, cache/dedupe/linhagem e DTOs sem JOIN cruzado. Depende de T-111. RF-46/47/49.
- [x] T-113 — Motor/cotação e coordenação HTTP de simular/ofertas/formas Pix, preservando CHG-11 e comentários. Depende de T-112. RF-46/49/50.
- [x] T-114 — Commit financeiro único, exclusão raiz/filhos, recibo/idempotência/evidência e perda de resposta; contratação/Pix/Sicoob. Depende de T-111/T-113. RF-49.
- [x] T-115 — Trace de transporte com chamada/pai/interação, endpoint de consulta e tratamento de replay/legado. Depende de T-110/T-114. RF-48.
- [x] T-116 — Fluxo somente HTTP real, hierarquia/ordem/estados, neutralidade sem HTTP, inspeção e animação120ms. Depende de T-115. RF-48/50.
- [x] T-117 — DTOs/OpenAPI/exemplos/guia/notebook, porta única/shutdown e local/proxy. Depende de T-114/T-116. RF-50.
- [x] T-118 — Vinte BDD e regressão integral de arquitetura/SQL/TCP/contratos/domínio/navegador/banco/concorrência/falhas e capturas. Depende de T-117. CA-46…50.
- [x] T-119 — Evidências reais, limitações, privacidade/Constituição/Colab e entrega local. Depende de T-118.

Rastreabilidade: RF-46→CA-46/CHG12-CA-01/11/13/17→T-110…T-115/T-118; RF-47→CA-47/CHG12-CA-02/03/19→T-109/T-111/T-112/T-118; RF-48→CA-48/CHG12-CA-04…07/13/15/16→T-115/T-116/T-118; RF-49→CA-49/CHG12-CA-07…14/17/19→T-111…T-115/T-118; RF-50→CA-50/CHG12-CA-03/18/19/20→T-109/T-117/T-118/T-119. RNF-19…22 possuem verificações arquiteturais/TCP/trace/regressão nos mesmos cenários. Evidências atuais em validation/chg12.md; resultados de versões anteriores permanecem históricos.

## CHG-11 — consistência de nomenclatura e decisões (aprovado)

[Escopo, achados e dez BDD](changes/CHG-11-consistencia-nomenclatura-e-decisoes.md). RF-43/44/45; RNF-18; CA-43/44/45. Aprovação explícita “Aprovo” registrada em 25/12/2026 antes da implementação; revisão/correções concluídas e validadas localmente. Entrega local sem commit/push; Constituição preservada.

- [x] T-97 — Revisar código, registrar nove achados e sincronizar artefatos antes da implementação.
- [x] T-98 — Aprovação explícita “Aprovo” em 25/12/2026 antes da implementação do CHG-11. Depende de T-97.
- [x] T-99 — Mapear/alinhar nomes de módulos/classes/casos de uso, separar schemas e atualizar imports/composição/guia, preservando identidades públicas e consultas técnicas. Depende de T-98. RF-44.
- [x] T-100 — Decisão tipada sem HTTP; simulação 200 negativo e efetivação financeira 422; contratos próprios de ofertas/Pix e auditoria. Depende de T-99. RF-43/45.
- [x] T-101 — UI distingue sucesso HTTP e aprovação financeira; mensagens/status reais, Fluxo e layout preservados. Depende de T-100. RF-45.
- [x] T-102 — DTO de simulação validado, OpenAPI/exemplos/metadados/respostas por operação e diferenças de contrato autorizadas. Depende de T-100. RF-43/44; RNF-18.
- [x] T-103 — Criação/expiração da simulação no mesmo relógio de negócio; auditoria UTC real. Depende de T-99. RNF-18.
- [x] T-104 — Dez BDD e regressão integral domínio/API/navegador/contratos/dados/proxy; expectativas alteradas somente para escopo aprovado. Depende de T-101/T-102/T-103. CA-43/44/45.
- [x] T-105 — Evidências reais, limites, privacidade/Constituição e entrega local sem commit/push. Depende de T-104.

Rastreabilidade: RF-43 → CA-43 / CHG11-CA-01…05/09 → T-100/T-102/T-104; RF-44 → CA-44 / CHG11-CA-07/09 → T-99/T-102/T-104; RF-45 → CA-45 / CHG11-CA-04…06/08 → T-100/T-101/T-104; RNF-18 → CHG11-CA-07/09/10 → T-99…T-105. T-97…T-105 concluídas; 123 testes distintos aprovados no consolidado final (execução integral + rechecagem dos quatro cenários com expectativas atualizadas). [Evidências e limites](../validation/chg11.md). Sem commit/push ou Colab/Drive reais nesta rodada.

Reversão concluída localmente: **26 testes distintos afetados aprovados**, com comparação independente de fontes/medidas, menu/Fluxo preservados e JS/HTML idênticos ao CHG-09. [Evidências e limites](../validation/chg10.md). Sem commit/push; Constituição preservada.

## CHG-10 — restaurar dimensões anteriores (reversão explicitamente solicitada)

[CHG-10](changes/CHG-10-restaurar-dimensoes-anteriores.md), RF-42/CA-42. “Volte como estava antes” autoriza restaurar o dimensionamento pré-CHG-07, permitindo rolagem vertical e preservando CHG-08/09. Sem commit/push; Constituição intacta.

- [x] T-93 — Registrar a reversão solicitada, verificar referência histórica e sincronizar documentos antes do código. RF-42.
- [x] T-94 — Restaurar fontes/dimensões/breakpoints, preservando menu/painel permanente. Depende de T-93. CHG10-CA-01/02.
- [x] T-95 — Atualizar expectativas revogadas/hash CSS, validar testes afetados/três BDD e inspecionar capturas. Depende de T-94. CA-42.
- [x] T-96 — Registrar evidências/limites e conferir JS/HTML/Constituição preservados; entrega local. Depende de T-95.

Mapa: RF-42 → CA-42 → T-94/T-95; preservação RF-40/41 e RNF-03/09/10/17 → T-95/T-96. A exigência de ausência de rolagem e compactação de RF-38/RNF-16 fica revogada; resultados anteriores são históricos.

## CHG-09 — Fluxo exclusivo do simulador e sempre visível (aprovado)

[CHG-09](changes/CHG-09-fluxo-exclusivo-simulador.md), RF-40/41, RNF-17, CA-40/41. Remover controles de ocultação e isolar Ferramentas/inspeções/histórico da cadeia do simulador. Oito BDD e atualização de requisitos superados; sem mudança da Constituição, contratos REST ou banco. Sem commit/push.

- [x] T-87 — Diagnosticar eventos/chamadas e preparar/sincronizar proposta documental. RF-40/41; RNF-17.
- [x] T-88 — Aprovação explícita “aprovo” registrada em 24/12/2026 antes de alterar aplicação/testes. Depende de T-87.
- [x] T-89 — Separar origem de ações/chamadas de inspeção, histórico e respostas tardias. Depende de T-88. RF-40; RNF-17; CHG09-CA-01…05.
- [x] T-90 — Remover opção/×/ramificações de ocultação e adaptar menu/painel/reset neutro. Depende de T-88/T-89. RF-41; CHG09-CA-06/07.
- [x] T-91 — Atualizar BDD/hashes autorizados e verificar oito critérios, concorrência e regressão. Depende de T-89/T-90. CA-40/41; CHG09-CA-01…08.
- [x] T-92 — Inspecionar capturas/desktop/mobile/proxy e registrar evidências/privacidade/limites localmente. Depende de T-91.

Mapa: RF-40 → CA-40 / CHG09-CA-01…05/07 → T-89/T-91; RF-41 → CA-41 / CHG09-CA-06/08 → T-90/T-91/T-92; RNF-17 → CHG09-CA-02/04/05. T-87…T-92 concluídas com **110 testes aprovados**, zero falhas/erros/pulos em 385,06s (JUnit). [Evidências CHG-09](../validation/chg09.md). Constituição e contratos/DDL preservados; sem commit/push; Colab real não repetido.

## CHG-08 — subopções de Ferramentas (aprovado)

[CHG-08](changes/CHG-08-subopcoes-ferramentas.md), RF-39/CA-39; referência privada `novas-subopcoes.png` inspecionada. Menu com seis ações/ícones e divisor, preservando RF-38 e contratos. Sem commit/push.

- [x] T-83 — Inspecionar referência e preparar/sincronizar proposta documental. RF-39.
- [x] T-84 — Aprovação explícita “Aprovo o CHG-08” registrada em 24/12/2026 antes de alterar o menu. Depende de T-83.
- [x] T-85 — Reproduzir composição/SVG/CSS responsivo com ações atuais preservadas. Depende de T-84. CHG08-CA-01/02/03.
- [x] T-86 — Verificar quatro BDD, hashes, regressão e capturas; registrar evidências e limites. Depende de T-85. CHG08-CA-01…04.

Mapa: RF-39 → CA-39 → T-85/T-86; RNF-09/10/16 e RF-38 → CHG08-CA-03/04. A execução aprovada do CHG-07 continua independente.

## CHG-07 — tela inicial sem scroll (aprovado)

[CHG-07](changes/CHG-07-tela-inicial-sem-scroll.md), RF-38/RNF-16/CA-38. Desktop a partir de 1280×640 com três painéis e controles iniciais inteiros, sem rolagem externa; regiões extensas com rolagem interna e fallback acessível abaixo dos limites. Constituição preservada; entrega local sem commit/push.

- [x] T-77 — Diagnosticar dimensões e criar/sincronizar proposta e documentos-base. RF-38; RNF-16.
- [x] T-78 — Aprovação explícita “aprovo” registrada em 24/12/2026 antes de alterar aplicação/testes. Depende de T-77.
- [x] T-79 — Adaptar grade desktop, altura útil e modo sem Fluxo. Depende de T-78. CHG07-CA-01/02/05.
- [x] T-80 — Dimensionar smartphone/controles/regiões internas e fallback acessível. Depende de T-79. CHG07-CA-03/04/06.
- [x] T-81 — Atualizar expectativas geométricas/hashes autorizados, verificar oito BDD, regressão, proxy e capturas. Depende de T-80. CHG07-CA-01…08; RF-28.
- [x] T-82 — Registrar evidências reais/limites, revisar privacidade/Constituição e entregar localmente. Depende de T-81.

Rastreabilidade: RF-38 → CA-38 / CHG07-CA-01/02/05 → T-79/T-81; RNF-16 → CHG07-CA-03/04/06 → T-80/T-81; compatibilidade/contratos → CHG07-CA-07/08 → T-81/T-82. T-77/78 cobrem proposta e aprovação. T-77…T-86 concluídas: **102 testes aprovados**, zero falhas/erros/pulos em 338,84s (JUnit). [Evidências CHG-07/08](../validation/chg07-08.md). Sem commit/push; Constituição preservada; Colab real não repetido.

## CHG-06 — refatoração modular e organização dos assets (aprovado)

[CHG-06](changes/CHG-06-refatoracao-modular-e-organizacao-assets.md), RF-36/37, RNF-15, CA-36/37: autorizado explicitamente por “refatore” em 24/12/2026 antes da refatoração. Integra pedidos de separar os arquivos da interface e a arquitetura concentrada em main. CHG-05 tem aprovação/validação independentes; entrega local sem commit/push.

- [x] T-68 — Inventariar e criar/sincronizar proposta com README/Spec/Plan/Contracts/Tasks.
- [x] T-69 — Autorização explícita “refatore” registrada em 24/12/2026 antes do código.
- [x] T-70 — Fixar referência validada CHG-05, operações/schemas e hashes; depende de T-69 e validação CHG-05. RNF-15.
- [x] T-71 — Separar schemas/serviços/repositórios/utilitários; preservar capacidades/algoritmos/unidade de trabalho. Depende de T-70. RF-36; CHG06-CA-01/03/04.

Revisão corretiva de T-71 solicitada durante os testes e confirmada por “exatamente”: nomes de funções em português por intenção, com atualização dos usos e verificação de equivalência/regressão; sem mudança de escopo, SQL ou publicação.
- [x] T-72 — Extrair integrações/executor/erros/OpenAPI/routers; main somente compõe. Depende de T-71. RF-36; CHG06-CA-01…04.
- [x] T-73 — Organizar template/css/js/img/fonts/vendor e renderização inline; atualizar instalador/consumidores. Depende de T-69/T-70. RF-37; CHG06-CA-05/06/07.
- [x] T-74 — Atualizar imports/ferramentas/documentação local e Colab; preservar factory/notebook. Depende de T-72/T-73. RF-36/37; CHG06-CA-01/02/07.
- [x] T-75 — Validar oito BDD, contratos/dados/hashes, suíte integral e inspeção/proxy. Depende de T-74. CA-36/37; RNF-15.
- [x] T-76 — Registrar evidências e revisar diff/privacidade/Constituição; sem commit/push. Depende de T-75. CHG06-CA-08.

## CHG-05 — inicialização sem auditoria regulatória (aprovado)

[CHG-05](changes/CHG-05-inicializacao-sem-auditoria-regulatoria.md), RF-35/CA-35; aprovado explicitamente por “aprovo” em 24/12/2026 antes do código. A correção textual de RF-33 autorizada por “Corrija” é independente, registrada no CHG-04; sem commit/push nesta rodada local.

- [x] T-62 — Preparar proposta e sincronizar README/Spec/Plan/Contracts/Tasks.
- [x] T-63 — Aprovação explícita “aprovo” registrada em 24/12/2026 antes de mudar auditoria.
- [x] T-64 — Classificação técnica de contas/regras no servidor, erros e documentação; depende de T-63. RF-21/25/35; CHG05-CA-02/03/04/05.
- [x] T-65 — Boot técnico sem sobrepor ação do apresentador; depende de T-63. RF-23/33/35; CHG05-CA-01/06.
- [x] T-66 — Validar seis BDD, contagens SQLite e regressão; depende de T-64/T-65. RF-28/35; CA-35.
- [x] T-67 — Registrar validação/diff/privacidade locais, sem commit/push; depende de T-66. RNF-01/12.

## CHG-04 — layout v2 e fluxo contextual aprovados em 24/12/2026

[CHG-04](changes/CHG-04-ordem-paineis-layout-v2.md), RF-32/33/34: Simulador → Fluxo central → Raio-X largo à direita; somente etapas participantes e revelação cancelável em cadeia de 120ms. Dez BDD. Aprovação explícita “aprovo” registrada; T-57…T-60 concluídas, 78 testes aprovados localmente; T-61 concluída; push em main confirmado em 24/12/2026. [Evidências](../validation/chg04.md).

- [x] T-55 — Inspecionar v2 e sincronizar CHG-04/README/Spec/Plan/Contracts/Tasks, incluindo complemento solicitado para fluxo contextual. Commit docs(sdd).
- [x] T-56 — Aprovação explícita do escopo completo em 24/12/2026: “aprovo”.
- [x] T-57 — Reordenar DOM/grade, redistribuir painéis ao ocultar fluxo e adaptar larguras menores. Depende de T-56. RF-32; CHG04-CA-01/02/03/05. Commit style(ui).
- [x] T-58 — Implementar projeção contextual de etapas comprovadas, cache/recusas, origem externa e histórico. Depende de T-56. RF-33; CHG04-CA-04/06/07/09. Commit feat(ui).
- [x] T-59 — Implementar cadeia de 120ms, cancelamento/identidade da interação, reconciliação de polling e movimento reduzido. Depende de T-58. RF-34; CHG04-CA-08/09/10. Commit feat(ui).
- [x] T-60 — Validar dez BDD, substituir expectativas geométricas/contagens superadas, verificar cadência com relógio controlado, regressão e cinco resoluções. Depende de T-57/T-58/T-59. RF-28/32/33/34; CHG04-CA-01…10. Commit test(sdd).
- [x] T-61 — Registrar evidências reais, revisar privacidade e publicar commits separados no remoto autorizado. Depende de T-60. RNF-01/03/12/13; CHG04-CA-06. Commit docs(demo).

Mapa: RF-32 → CA-32 / CHG04-CA-01…06 → T-57/T-60; RF-33 → CA-33 / CHG04-CA-07/09 → T-58/T-60; RF-34 → CA-34 / CHG04-CA-08/09/10 → T-59/T-60. T-55/56/61 cobrem documentação, gate e publicação. Constituição e contratos financeiros não mudam; os resultados anteriores permanecem históricos.

## CHG-03 — redesign aprovado em 24/12/2026

[Redesign conforme novo-layout.png](changes/CHG-03-redesign-novo-layout.md). A referência privada foi inspecionada em 1585×992. RF-31/CA-31 propõem cabeçalho azul, três painéis independentes e timeline vertical, preservando os incrementos anteriores. T-48…T-54 concluídas após aprovação explícita “sim, aprovo”; 68 testes aprovados e push para main confirmado em 24/12/2026. Relatório: [CHG-03](../validation/chg03.md).

| Tarefa | Ação e resultado verificável | Depende de | Rastreabilidade | Commit previsto |
| --- | --- | --- | --- | --- |
| T-48 | Criar CHG-03 e sincronizar README/Spec/Plan/Contracts/Tasks com referência, critérios e impactos. | Pedido de redesign | RF-31; CHG03-CA-01…10 | docs(sdd): especifique o redesign conforme a nova referencia |
| T-49 | Registrar aprovação explícita da proposta antes do código de aplicação. | T-48 | Gate SDD CHG-03 | docs(sdd): registre a aprovacao do redesign |
| T-50 | Reproduzir cabeçalho, grade de três cards, painel do smartphone e ofertas em duas linhas. | T-49 | RF-31/01/09; CHG03-CA-01…03 | style(ui): reproduza a composicao do novo layout |
| T-51 | Aplicar paleta/ícones ao Raio-X, stack e histórico; transformar fluxo em timeline e remover conector antigo com segurança. | T-50 | RF-31/22/23; CHG03-CA-04…06 | style(ui): alinhe raio x e timeline a nova referencia |
| T-52 | Integrar documentação e JSON ampliado; garantir cinco resoluções, teclado, contraste e assets inline. | T-50/T-51 | RF-29/30/31; RNF-03/09/10/14; CHG03-CA-07…09 | style(ui): adapte o redesign a modais e telas menores |
| T-53 | Verificar dez BDD, regressão integral e geometria; inspecionar renderizações e corrigir diferenças. | T-52 | RF-28/31; CHG03-CA-01…10 | test(sdd): valide o redesign e preserve as jornadas |
| T-54 | Documentar evidências reais/limites, revisar privacidade e publicar commits separados no remoto autorizado. | T-53 | RNF-01/12/13; CHG03-CA-09/10 | docs(demo): registre a validacao do redesign |

- [x] T-48 — Inspeção visual e proposta documental sincronizada.
- [x] T-49 — Aprovação explícita em 24/12/2026: “sim, aprovo”.
- [x] T-50 — Cabeçalho, composição e simulador.
- [x] T-51 — Raio-X, stack, histórico e timeline.
- [x] T-52 — Modais, responsividade e acessibilidade.
- [x] T-53 — BDD, regressão e comparação visual.
- [x] T-54 — Evidências, privacidade e push para main confirmado em 24/12/2026.

Mapa incremental: RF-31 → CA-31 / CHG03-CA-01…10 → T-50…T-53. RF-01/09 → T-50/T-53; RF-22/23 → T-51/T-53; RF-29/30 → T-52/T-53; RNF-01/03/09/10/11/14 → T-52…T-54. T-48/49/54 cobrem documentação, gate e entrega. A conclusão de incrementos anteriores não aprova nem valida o redesign.

## CHG-02 — incremento aprovado em 24/12/2026

[Documentação do endpoint e JSON ampliado](changes/CHG-02-documentacao-endpoint-json-ampliado.md). O usuário aprovou explicitamente RF-29/30 em 24/12/2026. T-41/42 concluídas; implementação local concluída, com 24 testes distintos aprovados e ensaio complementar de resposta atrasada. [Evidências e limites](../../validation/chg20.md). O escopo previamente aprovado conserva seu estado.

| Tarefa | Ação e resultado verificável | Depende de | Rastreabilidade | Commit previsto |
| --- | --- | --- | --- | --- |
| T-41 | Criar CHG-02 e sincronizar guia/Spec/Plan/Contracts/Tasks como proposta. | Pedido do usuário | RF-29/30; CHG02-CA-01…10 | docs(sdd): especifique documentacao contextual e json ampliado |
| T-42 | Registrar aprovação explícita deste incremento antes do código. | T-41 | Gate SDD CHG-02 | docs(sdd): registre a aprovacao do chg 02 |
| T-43 | Enriquecer OpenAPI por operação com contratos/regras reais, tags, operationId estável e x-demo; manter 3.0.3 válido. | T-42 | RF-29; CHG02-CA-01…04/10 | feat(api): documente regras e contratos das operacoes |
| T-44 | Implementar endpoint clicável e modal documental por método/template, snapshot histórico, referências locais, estados de falha e link relativo ao Swagger. | T-43 | RF-29; CHG02-CA-01…04/07…10 | feat(ui): abra a documentacao do endpoint selecionado |
| T-45 | Implementar Ampliar Request/Response com JSON integral, contexto congelado e modal quase em tela inteira, foco/fechamento e quebra visual de linhas. | T-42 | RF-30; CHG02-CA-05…10 | feat(ui): amplie request e response do raio x |
| T-46 | Verificar os dez BDD, OpenAPI, regressão, teclado, segurança e quatro resoluções; distinguir teste local de Colab real. | T-43/T-44/T-45 | RF-28/29/30; RNF-03/05/09/10/11/14 | test(sdd): valide documentacao contextual e json ampliado |
| T-47 | Registrar resultados reais, revisar privacidade e publicar commits SDD/implementação/testes separados no remoto autorizado. | T-46 | RF-29/30; RNF-01/12/13 | docs(demo): registre a validacao do chg 02 |

- [x] T-41 — Proposta e documentos-base sincronizados.
- [x] T-42 — Aprovação explícita do CHG-02 em 24/12/2026: “Sim, aprovo”.
- [x] T-43 — Metadados e contratos documentais no OpenAPI.
- [x] T-44 — Documentação contextual no endpoint.
- [x] T-45 — Request/Response ampliados.
- [x] T-46 — BDD, regressão e inspeção visual.
- [x] T-47 — Evidências e publicação separada em main; push confirmado em 24/12/2026. Confirmação do incremento no Colab real continua pendente no relatório.

Mapa incremental: RF-29 → CA-29 / CHG02-CA-01…04/08…10 → T-43/T-44/T-46; RF-30 → CA-30 / CHG02-CA-05…10 → T-45/T-46. T-41/42/47 cobrem documentação, gate e entrega de ambos. Os checkboxes anteriores não certificam este incremento.

## Incremento solicitado após a aprovação inicial

[CHG-01 — fluxo em todas as interações](changes/CHG-01-fluxo-em-todas-interacoes.md), **aprovado explicitamente pelo usuário em 24/12/2026**. T-36 [x] artefato e sincronização; T-37 [x] aprovação; T-38 [x] frontend; T-39 [x] BDD/inspeção; T-40 [x] evidências e commits separados. Rastreabilidade: RF-01/02/22/23/24 e RNF-09/10/11/14. A execução autorizada das tarefas T-01…T-35 continua independente.

Versão 1.0 · SDD aprovado explicitamente em 24/12/2026, conforme [aprovacao.md](aprovacao.md). Implementação integrada e ambiente completo instalados; resultados e limites em validation/README.md. Checkboxes indicam verificação concluída, não apenas código escrito.

## 1. Ordem e gates

G0: usuário revisa os seis artefatos e autoriza implementação. G1: base de dados/contratos/motor verificáveis. G2: jornadas, Raio-X e fluxograma integrados. G3: Colab/testes/inspeção visual aprovados. G4: evidências reais EV-01…EV-06 e aceite de negócio. G0 não significa G4; pendências de áreas não serão declaradas concluídas artificialmente.

| Tarefa | Ação e resultado verificável | Depende de | Rastreabilidade | Commit previsto |
| --- | --- | --- | --- | --- |
| T-01 | Revisar os seis artefatos, decisões de conciliação e limites da demo; registrar aprovação explícita e versão autorizada. | — | RF-01…RF-28; RNF-01…RNF-14 | docs(sdd): registre a aprovação da especificação |
| T-02 | Preparar Git local/remoto conforme contexto real; validar ignore de material-apoio/AGENTS/DBs; versionar somente documentação permitida em commit separado. | T-01 | RNF-01/12/13; CA-27 | docs(sdd): especifique o simulador regulatório |
| T-03 | Abrir mapa de decisões EV-01…EV-06 usando matriz e ata; ligar cada dúvida e requisito, mantendo pendentes até prova fornecida. Não enviar mensagens externas sem instrução. | T-01 | RF-27; RNF-13; CA-27 | docs(governanca): vincule requisitos às evidências |
| T-04 | Fixar ambiente Python/dependências compatíveis, estrutura futura e configuração sem segredos; comprovar JSON1/SQLite e estratégia OpenAPI 3.0.3. | T-01/T-02 | RF-25/26; RNF-02/05/12; CA-25/26 | chore(env): prepare o ambiente reproduzível |
| T-05 | Implementar migração do DDL completo, constraints, índices e triggers audit; conexões por operação e banco temporário de teste. | T-04 | RF-11/15/21; RNF-04/06/08; CA-11/15/21 | feat(db): crie o schema e a proteção de evidências |
| T-06 | Criar seeds sintéticos das três contas, seis competências, contratos sobrepostos, parcelas, sete produtos, regras e fit; comprovar totais iniciais. | T-05 | RF-02/11/13/15; RNF-01/06/12; CA-02/11/13/15 | feat(db): inicialize os cenários fictícios |
| T-07 | Implementar serviço de evidência, canonização/hash/calendário, falhas sem UUID inventado e retenção; teste de integridade/triggers e 29/02. | T-05 | RF-21; RNF-04/06; CA-21 | feat(audit): preserve evidências por cinco anos |
| T-08 | Definir DTOs/envelope/erros/correlação, sessão técnica, validação estrita e exportação OpenAPI 3.0.3 comprovada. | T-04/T-07 | RF-25; RNF-05/14; CA-25 | feat(api): padronize contratos e erros |
| T-09 | Implementar preferências sete+Pix, snapshots/versionamento/revogação, carência demo/referência e consentimento OF separado. | T-06/T-08 | RF-03/04/07/10; RNF-04/08; CA-03/04/07/08/10 | feat(api): controle consentimentos granulares |
| T-10 | Implementar mocks/adapters Core/OF/SCR com payloads reais da simulação, histórico e divergências de formato; validar consentimento e falhas de fonte. | T-06/T-08/T-09 | RF-10/11/25; RNF-06/11; CA-10/11/25 | feat(api): simule fontes de endividamento |
| T-11 | Implementar pipeline Bronze/Silver, chave canônica, precedência, atraso máximo, linhagem e falha de qualidade; impedir soma duplicada. | T-10 | RF-11; RNF-06/12; CA-11 | feat(data): normalize e deduplique dívidas |
| T-12 | Publicar Gold/catálogo/métricas e série histórica/projeção, revisão/invalidação; disponibilizar endpoint multi-consumidor e testar igualdade App/Risco/CRM. | T-11 | RF-12/13; RNF-06/11; CA-12/13 | feat(data): exponha a capacidade semântica |
| T-13 | Implementar motor de três nós, versões de regras/fit, distinção oferta ativa/crédito voluntário, fronteiras e dados insuficientes. | T-09/T-12 | RF-14/15; RNF-06/12; CA-14/15 | feat(engine): explique elegibilidade e vulnerabilidade |
| T-14 | Implementar Price/cronograma Decimal/pro-forma em todas as modalidades; Antes/Depois, máximo seguro e alerta Pedro; reconciliar custos/parcelas. | T-13 | RF-16/17; RNF-06; CA-16/17 | feat(engine): avalie a capacidade prospectiva |
| T-15 | Implementar simular/contratar/listar parcelas com lock, BEGIN IMMEDIATE, revalidação, ciência, validade 10min e idempotência; testar concorrência. | T-14/T-07 | RF-17/18; RNF-08; CA-17/18 | feat(credito): efetive contratos com revalidação |
| T-16 | Implementar ofertas/notificações para sete produtos com cinco gatilhos obrigatórios; 403 sem notificação e pro-forma quando houver proposta com valor. | T-13/T-14 | RF-09/14; RNF-11; CA-09/14 | feat(ofertas): respeite preferências e risco |
| T-17 | Implementar Pix fictício: consulta/identificação/confirmação/formas/efetivação; saldo ou crédito sob motor, carência e atomicidade; rejeitar tipos fora de escopo. | T-09/T-15 | RF-07/08; RNF-06/08; CA-07/08 | feat(pix): controle a jornada e o crédito autorizado |
| T-18 | Implementar contratação externa Sicoob com revisão e duplicata OF/SCR canônica; cenário 24.000/12/0%; comprovar mudança Mariana e revalidação de simulação anterior. | T-10/T-15 | RF-19/20; RNF-08/11; CA-19/20 | feat(external): reflita a dívida contratada no Sicoob |
| T-19 | Implementar trace por etapa/chamada, cursor de polling, histórico e estado de revisão; sem evidência por polling técnico e sem latência artificial. | T-08/T-10/T-13 | RF-22/23; RNF-07/11; CA-22/23 | feat(observability): exponha eventos correlacionados |
| T-20 | Preparar frontend/Chart.js local, copiar apenas cinco imagens autorizadas, injetar assets e recursos base64 no GET /, no-store e caminhos relativos. | T-04/T-08 | RF-26; RNF-01/03/14; CA-26 | feat(ui): sirva recursos compatíveis com o Colab |
| T-21 | Construir quadro fiel ao mockup, cabeçalho/pill/Ferramentas, grade, telefone Android e seta curva; ajustar tamanhos desktop/mobile e safe areas. | T-20 | RF-01/22/23/24; RNF-09/10; CA-01/22/23/24 | style(ui): reproduza a composição do mockup |
| T-22 | Implementar login inicial, seletor, desktop limpo, Home/Voltar/multitarefa, sessão por conta e tela Sicoob com função única. | T-21/T-18 | RF-01/02/19; RNF-01/09/10; CA-01/02/19 | feat(ui): implemente a navegação dos dois apps |
| T-23 | Construir Home, Menu, busca/acordeão e submenu; somente Home pós-login azul, todos demais topos brancos; atalhos fora do escopo com aviso ilustrativo. | T-22 | RF-05/06; RNF-09/10; CA-05/06 | feat(ui): reproduza a Home e o menu Banestes |
| T-24 | Integrar consentimentos/confirmacão/alteração/revogação e Pix; controles sem pré-seleção, identificação antes de pagamento e aviso de carência demo. | T-23/T-09/T-17 | RF-03/04/07/08/10; RNF-10; CA-03/04/07/08/10 | feat(ui): conecte preferências e jornada Pix |
| T-25 | Integrar Painel e gráficos Chart.js, lista e parcelas, simular/contratar/negativas; mostrar Antes/Depois, máximo seguro, alertas e atualização após Sicoob. | T-23/T-12/T-15/T-18 | RF-13/16/17/18/20; RNF-06/09/10; CA-13/16/17/18/20 | feat(ui): apresente dívidas e decisões de crédito |
| T-26 | Integrar gatilhos externos ao telefone/sino; Raio-X com JSON escapado/origens/status/ms/retenção, Rastro e histórico; selecionar chamadas individuais. | T-16/T-19/T-21 | RF-09/22; RNF-11/14; CA-09/22 | feat(ui): conecte ofertas e o Raio-X da API |
| T-27 | Integrar fluxograma autoaberto com eventos, fontes/Medallion/nós/pro-forma/auditoria; ocultar/exibir e estados não aplicáveis/falha. | T-19/T-26 | RF-23; RNF-09/10/11; CA-23 | feat(ui): acompanhe o fluxo em blocos |
| T-28 | Implementar seis ferramentas: catálogo, regras, auditoria paginada, toggle de fluxo, docs e reset com confirmação; reset preserva sessão histórica/evidências. | T-07/T-12/T-19/T-27 | RF-21/24/25; RNF-04/08; CA-21/24/25 | feat(demo): organize ferramentas e reinício seguro |
| T-29 | Criar notebook de quatro células + túnel/testes opcionais; instalação reproduzível, thread/saúde/abertura e reexecução sem duplicação. | T-04/T-20/T-28 | RF-26; RNF-02/03/12; CA-26 | feat(colab): execute o simulador no notebook |
| T-30 | Integrar backup consistente sqlite3.backup local→Drive, restauração, status e falhas; comprovar retenção após reinício sem copiar DB ativo incompleto. | T-07/T-29 | RF-21/26; RNF-02/04; CA-21/26 | feat(colab): preserve o banco no Drive |
| T-31 | Consolidar suíte tests/test_acceptance_sdd.py com mapeamento CA, parametrização 7×3, contratos e falhas; testar saldo/contratos imutáveis na recusa e hash. | T-09…T-19/T-24…T-28 | RF-28; RNF-04/05/06/08/12/14; CA-01…CA-28 | test(sdd): verifique os critérios de aceite |
| T-32 | Inspecionar renderização das jornadas em resoluções alvo; teclado/contraste/foco, JSON inerte e gráficos textuais; registrar diferenças do mockup e aprovar com UX. | T-24…T-28/T-31 | RF-01…RF-08/13/19/22/23; RNF-09/10/14; CA-01…CA-08/13/19/22/23 | test(ui): confira fidelidade e acessibilidade |
| T-33 | Executar Colab limpo no proxy, modo efêmero/Drive, medição p95 30 amostras, refresh Sicoob, OpenAPI/docs e testes opcionais; registrar commit e resultados reais. | T-29/T-30/T-31/T-32 | RF-20/25/26/28; RNF-02/03/07/12; CA-20/25/26/28 | test(colab): valide a demonstração completa |
| T-34 | Vincular provas reais e “De acordo” EV-01…EV-06, registrar limites aceitos de política/Pix/retencão; manter bloqueio de aceite final enquanto faltar evidência. | T-03/T-33 | RF-27; RNF-13; CA-27 | docs(governanca): registre as validações das áreas |
| T-35 | Preparar roteiro de apresentação e handoff dos contratos, resultados e limitações; conferir privacidade do conjunto versionável e separar commits SDD/implementação. | T-33/T-34 | RF-25/27/28; RNF-01/12/13; CA-25/27/28 | docs(demo): documente a apresentação e o handoff |

### Checkboxes de execução

- [x] T-01 — Aprovação explícita do pacote SDD.
- [x] T-02 — Git e commit documental privado seguro.
- [x] T-03 — Matriz de decisões/evidências preparada.
- [x] T-04 — Ambiente e versões fixados.
- [x] T-05 — DDL/migração/constraints.
- [x] T-06 — Seeds sintéticos e históricos.
- [x] T-07 — Evidências/retencão/hash.
- [x] T-08 — DTOs/envelope/OpenAPI.
- [x] T-09 — Consentimentos e revogação.
- [x] T-10 — Fontes e adapters.
- [x] T-11 — Bronze/Silver/dedupe.
- [x] T-12 — Gold/catálogo/reuso.
- [x] T-13 — Motor e fit.
- [x] T-14 — Cálculo/pro-forma.
- [x] T-15 — Crédito/parcelas/idempotência.
- [x] T-16 — Ofertas/notificações.
- [x] T-17 — Pix.
- [x] T-18 — Sicoob/reflexo externo.
- [x] T-19 — Trace e revisão.
- [x] T-20 — Assets/inline/proxy.
- [x] T-21 — Quadro/Android/seta.
- [x] T-22 — Login/desktop/multitarefa.
- [x] T-23 — Home/Menu/submenu.
- [x] T-24 — UI consentimentos/Pix.
- [x] T-25 — UI Painel/crédito/gráficos.
- [x] T-26 — UI ofertas/Raio-X/histórico.
- [x] T-27 — Fluxograma.
- [x] T-28 — Ferramentas/auditoria/reset.
- [x] T-29 — Notebook Colab.
- [x] T-30 — Drive/backup/restauração.
- [x] T-31 — Suíte BDD/contratos.
- [ ] T-32 — Inspeção técnica realizada; aceite UX/EV-06 pendente.
- [ ] T-33 — Colab efêmero/proxy/testes/tempos concluídos; Drive real pendente.
- [ ] T-34 — Validação com as seis áreas.
- [ ] T-35 — Roteiro/handoff/privacidade.

## 2. Matriz requisito → aceite → tarefas

| Requisito | BDD | Tarefas principais |
| --- | --- | --- |
| RF-01 | CA-01 | T-21/T-22/T-32 |
| RF-02 | CA-02 | T-06/T-22/T-31 |
| RF-03 | CA-03 | T-09/T-24/T-31 |
| RF-04 | CA-04 | T-09/T-24/T-31 |
| RF-05 | CA-05 | T-23/T-32 |
| RF-06 | CA-06 | T-23/T-32 |
| RF-07 | CA-07 | T-09/T-17/T-24/T-31 |
| RF-08 | CA-08 | T-17/T-24/T-31 |
| RF-09 | CA-09 | T-16/T-26/T-31 |
| RF-10 | CA-10 | T-09/T-10/T-24/T-31 |
| RF-11 | CA-11 | T-05/T-10/T-11/T-31 |
| RF-12 | CA-12 | T-12/T-31 |
| RF-13 | CA-13 | T-06/T-12/T-25/T-32 |
| RF-14 | CA-14 | T-13/T-16/T-31 |
| RF-15 | CA-15 | T-05/T-06/T-13/T-31 |
| RF-16 | CA-16 | T-14/T-25/T-31 |
| RF-17 | CA-17 | T-14/T-15/T-25/T-31 |
| RF-18 | CA-18 | T-15/T-25/T-31 |
| RF-19 | CA-19 | T-18/T-22/T-32 |
| RF-20 | CA-20 | T-18/T-25/T-33 |
| RF-21 | CA-21 | T-07/T-28/T-30/T-31 |
| RF-22 | CA-22 | T-19/T-21/T-26/T-32 |
| RF-23 | CA-23 | T-19/T-27/T-32 |
| RF-24 | CA-24 | T-21/T-28/T-31 |
| RF-25 | CA-25 | T-08/T-10/T-28/T-33/T-35 |
| RF-26 | CA-26 | T-04/T-20/T-29/T-30/T-33 |
| RF-27 | CA-27 | T-03/T-34/T-35 |
| RF-28 | CA-28 | T-31/T-33/T-35 |

| Qualidade | Tarefas / verificações |
| --- | --- |
| RNF-01 Privacidade | T-02/T-06/T-20/T-35; nenhum dado de captura real em artefatos. |
| RNF-02 Stack/Colab | T-04/T-29/T-30/T-33; runtime limpo. |
| RNF-03 Proxy/no-store | T-20/T-29/T-33; assets/docs/fetch sob prefixo real. |
| RNF-04 Retenção | T-05/T-07/T-28/T-30/T-31; trigger/reset/backup. |
| RNF-05 Contratos | T-08/T-31/T-33; OpenAPI 3.0.3 e envelopes de erro. |
| RNF-06 Precisão | T-06/T-11/T-12/T-14/T-17/T-31; centavos e fronteiras. |
| RNF-07 Tempo | T-19/T-33; p95 com 30 amostras e ambiente identificado. |
| RNF-08 Transações | T-05/T-09/T-15/T-17/T-18/T-28/T-31; concorrência/replay. |
| RNF-09 Fidelidade | T-21…T-28/T-32; quatro larguras e referência local. |
| RNF-10 Acessibilidade | T-21…T-27/T-32; foco, texto alternativo, contraste. |
| RNF-11 Trace | T-10/T-12/T-16/T-18/T-19/T-26/T-27; evidência real da simulação. |
| RNF-12 Reprodutibilidade | T-04/T-06/T-13/T-29/T-31/T-33/T-35; versões/fixtures. |
| RNF-13 Governança | T-03/T-34/T-35; não concluir sem provas reais. |
| RNF-14 Conteúdo seguro | T-08/T-20/T-26/T-31/T-32; escaping/validação. |

## 3. Estratégia BDD e evidências de qualidade

`tests/test_acceptance_sdd.py` terá nomes/prefixos que identifiquem CA-01…CA-28. API e domínio usam TestClient/ASGI e DB isolado; relógio de negócio injetável nos testes para simulação expirada, carência e 29/02. Frontend é exercitado por testes de navegação/renderização e critérios visuais associados, acionáveis pela suíte de aceitação ou seus auxiliares; não marcar CA de UI coberto apenas por teste de API. Não criar testes de aplicação nesta etapa SDD.

Parametrizações mínimas: sete produtos × três contas; opt-in true/false/ausente/revogado; ALTA/MODERADA/BAIXA; fit ALTO/MEDIO/SEM; pro-forma abaixo/exato/acima; residual 600/599,99; índice 30/30,01/35/>35; atraso30/31; renda inválida; OF/SCR falhando/conflitantes; repetição/concorrência e conta divergente. Para MODERADA usar fixtures calculadas, não mudar os três seeds da apresentação. Predicados de motor usam centavos e dados autorizados reais dos mocks.

Critério de saída G3: todos os CA passaram com resultados verificáveis, documentação e contratos sincronizados com implementação, sem falhas abertas de privacidade/cálculo/dedupe/consentimento/auditoria. Verificação visual confirma topos, ícones, proporções, barras transparentes, labels e setas, sem armazenar capturas pessoais. Critério de saída G4: seis EV reais e aceite; listas pendentes não contam como evidência.

## 4. Agenda das evidências de áreas

| EV | Responsável pela validação | Perguntas/decisões a registrar | Requisitos afetados |
| --- | --- | --- | --- |
| EV-01 | Jurídico/Compliance/Regulatório | Texto 602/603/OF, limiares apresentados como política demo, carência Pix abreviada, cinco anos/limites Colab e distinção oferta ativa/solicitação voluntária. | RF-03/04/07/08/10/14/15/21/27 |
| EV-02 | Risco/Política de Crédito | Fórmulas, 30/35/600/30d, MODERADA, fit, pro-forma, risco externo e cronogramas sintéticos. | RF-11…RF-20/27 |
| EV-03 | Produtos Pix/Empréstimos | Identificação antes de pagamento, carência, sete produtos, custos simulados/ciência, fluxo de parcelas. | RF-06/07/08/16/17/18/27 |
| EV-04 | CRM/Marketing | Opt-in por modalidade, gatilhos, notificações sem pré-aprovação e bloqueio ALTA. | RF-03/04/09/12/14/27 |
| EV-05 | TI/Arquitetura/Open Finance | Contratos/schemas/adapters, dedupe, Gold, trace, retenção/backup e integração entre squads. | RF-10…RF-26/27 |
| EV-06 | UX/Canais | Fidelidade, login inicial, seletor, desktop limpo, transparência de escolhas/alertas e acessibilidade. | RF-01…RF-10/13/16/17/19/22/23/24/27 |

Estado atual de todas: **Pendente**. Usuário/organização fornece contatos e provas; não inventar nomes, datas, conversas ou aprovações. Utilizar modelos existentes em Docs/Sheets se solicitado, preservando evidências pessoais em destino restrito.

## 5. Evolução e disciplina de commits

Primeiro commit documental separado, depois commits de schema/API/dados/motor/UI/Colab/testes conforme a tabela. Não incluir `material-apoio/`, AGENTS, DBs ou artefatos de referência pessoais, nem forçar arquivos ignorados. Antes de cada commit, revisar conjunto staged. Publicação em main autorizada pelo usuário; escrita Git e rede funcionam na execução elevada aprovada pelo aplicativo, conforme relatório de validação.

Mudança futura de função/escopo: criar CHG incremental com objetivo, requisitos, BDD, contratos/banco e tarefas, sincronizar Spec/Plan/Contracts/Tasks e obter aprovação explícita antes do código. Constituição não recebe regras operacionais do agente nem alterações sem solicitação/aprovação do usuário. Registro de aprovação ficará no guia/alteração, não como princípio de produto.

## 6. Situação da execução

Código de dados, APIs, motor, interface e Colab integrado. Dependências fixadas instaladas, Chart.js local e testes HTTP/Chromium executados. T-32 tem inspeção técnica local concluída e aceite UX/EV-06 pendente; T-33 tem Colab efêmero/proxy/54 testes/30 amostras concluídos e Drive real pendente; T-34 depende de evidências das áreas; T-35 tem roteiro e contratos preparados, com aceite final dependente desses gates. Resultados em [validation/README.md](../validation/README.md). A Constituição não foi alterada.

Correção de nomenclatura de RF-36/T-71 concluída após “exatamente”: 68 funções de repositório por intenção em português, usos atualizados e AST equivalente; 90 testes aprovados. [Evidências](../validation/repository-names.md). Entrega local sem commit/push.

## Aprovação registrada

Em 25/12/2026, o usuário respondeu “aprovo” ao CHG-13. Implementação local autorizada, sem commit/push. Constituição preservada.

## CHG-13 — fechamento local

T-120…T-129 concluídas após aprovação explícita. **155 testes distintos aprovados no consolidado**, incluindo53 rechecagens e12 BDD finais;64 páginas PDF A3 paisagem renderizadas/inspecionadas. [Evidências](../validation/chg13.md). Constituição/DDL preservados. Sem commit/push; Colab real e evidências das áreas não revalidados.
