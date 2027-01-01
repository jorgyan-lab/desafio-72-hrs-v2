# Especificação funcional e critérios de aceite

## CHG-72 — Remover `tipos_contas` e adotar apenas Conta Corrente por padrão (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[RF-184, RF-185, RNF-80 e dois cenários BDD](changes/CHG-72-remover-tipos-contas-conta-corrente-padrao.md) · [Validação](../validation/chg72.md). Elimina a tabela `tipos_contas` e a distinção poupança/corrente (**24 tabelas** SQLite, 1 Conta Corrente por cliente), mantendo o alerta de Suitability por reserva em conta e a topologia sincronizada. 67 testes aprovados.

## CHG-71 — Remover barra de legendas e exibir apenas chamadas de API e retornos na Sequência ao vivo (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[RF-183, RNF-79 e BDD](changes/CHG-71-simplificar-diagrama-apenas-apis-sem-legendas.md) · [Validação](../validation/chg71.md). Remove `.diagram-legend` e exibe exclusivamente chamadas de API (ida) e retornos HTTP (volta) em 3 raias na aba **`Sequência ao vivo`**, mantendo a aba **`Mapa completo`** e o modal de detalhes. 66 testes aprovados.

## CHG-70 — Remover exibição de queries SQL do painel "Diagrama: Endpoints ↔ Banco" (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[RF-182, RNF-78 e BDD](changes/CHG-70-remover-queries-sql-do-diagrama.md) · [Validação](../validation/chg70.md). Remove a exibição de comandos/queries SQL e verbos SQL da legenda, métricas, setas da sequência e modal de inspeção, preservando o percurso completo de ida e volta até as tabelas do banco e o JSON no modal. 66 testes aprovados.

## CHG-69 — Diagrama Ponta a Ponta (Endpoints ↔ Banco SQLite e Volta) (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[RF-178…RF-181, RNF-77 e quatro cenários BDD](changes/CHG-69-diagrama-endpoints-banco.md) · [Validação](../validation/chg69.md). Instrumenta a captura real de operações SQL por chamada HTTP, expõe `GET /api/v1/observabilidade/topologia` e substitui Fluxo + Raio-X pelo painel **Diagrama: Endpoints ↔ Banco** com abas **Sequência ao vivo (Ida e Volta)** e **Mapa completo (Todos os Endpoints)** + modal de inspeção JSON/SQL no clique. 66 testes aprovados.

## CHG-68 — PoC Isolada de Microsserviços: 5 Apps FastAPI por Squad + Front no Colab (aprovado, implementado e publicado)

[RF-175…RF-177, RNF-76 e três cenários BDD](changes/CHG-68-poc-microsservicos-5-squads-portas-colab.md) · [Validação](../validation/chg68.md). Aprovado explicitamente antes da implementação. Criados `poc_microsservicos/` (portas `8000..8005`, 5 SQLites separados), `colab/poc_microsservicos_squads.ipynb` e `tests/test_poc_microsservicos.py`, preservando integralmente o simulador principal. 63 testes aprovados.

## CHG-67 — Tela prévia de seleção de cliente no Simulador Web (Agência) (aprovado, implementado e publicado)

[RF-174, RNF-75 e BDD](changes/CHG-67-tela-selecao-cliente-agencia-web.md) · [Validação](../validation/chg67.md). Aprovado explicitamente antes da implementação. Incluída tela dedicada de seleção de cliente antes da visão 360º no modo `Agência Web` com botão `← Trocar cliente`. 60 testes aprovados.

## CHG-66 — Simulador Web (Portal do Técnico Bancário / Agência) com Fluxo e Popup JSON (aprovado, implementado e publicado)

[RF-171…RF-173, RNF-74 e três cenários BDD](changes/CHG-66-simulador-web-tecnico-bancario.md) · [Validação](../validation/chg66.md). Aprovado explicitamente antes da implementação. Adicionado modo `Agência Web` (visão 360º + Fluxo + popup JSON no clique), preservando `Mobile` como padrão e zero novas rotas/tabelas. 60 testes aprovados.

## CHG-65 — Alinhamento cirúrgico às diretrizes oficiais do FastAPI 0.168 (aprovado, implementado e publicado)

[RF-169, RF-170, RNF-73 e dois cenários BDD](changes/CHG-65-alinhamento-boas-praticas-fastapi.md) · [Validação](../validation/chg65.md). Aprovado explicitamente antes da edição. Adotados `iter_route_contexts`, `def` regular em rotas síncronas e `max_body_size=1_048_576`. 59 testes aprovados.

## CHG-64 — Remover aviso demonstrativo da Home e corrigir selo "Consolidado (Open Finance + SCR)" (aprovado, implementado e publicado)

[RF-168, RNF-72 e BDD](changes/CHG-64-limpeza-home-e-badge-consolidado-detalhamento.md) · [Validação](../validation/chg64.md). Aprovado explicitamente antes das alterações. Home limpa e selo `Consolidado (Open Finance + SCR)` sem sobreposição validados no Chromium. 58 testes aprovados.

## CHG-63 — Corrigir tamanho dos botões radio em "Confirmar Pix → Forma de pagamento" (aprovado, implementado e publicado)

[RF-167, RNF-71 e BDD](changes/CHG-63-tamanho-radio-forma-pagamento-pix.md) · [Validação](../validation/chg63.md). Aprovado explicitamente antes da edição. Corrigido o tamanho dos radios `input[name="pix_pay"]` em `app/static/css/style.css` para `16×16px`, validado no Chromium. 58 testes aprovados.

## CHG-62 — Exibir em "Empréstimos" apenas as modalidades implementadas (aprovado, implementado e publicado)

[RF-165, RF-166, RNF-70 e dois cenários BDD](changes/CHG-62-exibir-apenas-modalidades-implementadas-em-emprestimos.md) · [Validação](../validation/chg62.md). Aprovado explicitamente antes da alteração. Restringido `GET /api/v1/modalidades-emprestimo` e `app/modalidades/` às 2 modalidades implementadas (`FINANCIAMENTO_VEICULOS_BENS` e `SAQUE_FGTS`). 58 testes aprovados.

## CHG-61 — Ajuste de contenção do botão "Renegociação (sem dinheiro novo)" dentro do card Simulador (aprovado, implementado e publicado)

[RF-164, RNF-69 e BDD](changes/CHG-61-ajuste-card-simulador-botao-renegociacao.md) · [Validação](../validation/chg61.md). Aprovado explicitamente antes da alteração. Contenção completa do botão `Renegociação (sem dinheiro novo)` dentro de `.simulator` validada em 5 resoluções no Chromium. 58 testes aprovados.

## CHG-60 — Entregáveis Executivos: Exportador CSV para Google Sheets (5 Squads) e Roteiro do Pitch de 10 Minutos (aprovado, implementado e publicado)

[RF-161…RF-163, RNF-68 e três cenários BDD](changes/CHG-60-entregaveis-executivos-sheets-e-pitch-10min.md) · [Validação](../validation/chg60.md). Aprovado explicitamente antes da implementação. Criado `tools/export_google_sheets.py`, gerados os 5 CSVs em `docs/entregaveis-sheets/` (12 casos reais auditados no Squad 4) e redigido `docs/roteiro-pitch-10-minutos-google-slides.md`. 58 testes aprovados.

## CHG-59 — Modalidade obrigatória GECRE: Financiamento de Veículos/Bens (aprovado, implementado e publicado)

[RF-158…RF-160, RNF-67 e três cenários BDD](changes/CHG-59-modalidade-financiamento-veiculos-bens.md) · [Validação](../validation/chg59.md). Aprovado explicitamente antes do código e do `git push`. Fechados **100% dos produtos PF da GECRE** com simulação (LTV <= 80%, 6–60 meses, Price 1,45% a.m.), integração obrigatória ao Painel de Dívidas, bloqueio de risco em `/contratar` e efetivação atômica com cronograma de parcelas. 54 testes aprovados.

## CHG-58 — Largura compacta para o popup "Resetar Demo" (aprovado, implementado e publicado)

[RF-157, RNF-66 e BDD](changes/CHG-58-largura-compacta-popup-reset.md) · [Validação](../validation/chg58.md). Aprovado explicitamente antes do código. Reduzida a largura do popup `Resetar Demo` para `420px` preservando `880px` no modal de auditoria. 52 testes aprovados.

## CHG-57 — Devolução (estorno) de Pix-Crédito com SPI/Bacen e recomposição de limite (Res. 603 · Squad 5) (aprovado, implementado e publicado)

[RF-154…RF-156, RNF-65 e três cenários BDD](changes/CHG-57-devolucao-estorno-pix-credito-res603.md) · [Validação](../validation/chg57.md). Aprovado explicitamente antes do código e do `git push`. Concluída **100% da Res. BCB nº 603** propagando devoluções (voluntária/MED) via SPI simulado (`↗ EXTERNO · SPI · Bacen`), estornando o recebedor e recompondo atomicamente o limite do cartão do pagador. 52 testes aprovados.

## CHG-56 — Motor Orquestrador de Ofertas (Squad 4), Suitability/Renegociação (Squad 2), Sino e Log 5 anos (aprovado, implementado e publicado)

[RF-151…RF-153, RNF-64 e três cenários BDD](changes/CHG-56-orquestrador-ofertas-suitability-renegociacao-e-sino.md) · [Validação](../validation/chg56.md). Aprovado explicitamente antes do código e do `git push`. Concluída **100% da Res. BCB nº 602** com orquestração real entre Consentimento, Affordability e Suitability, decisão `PERMITIR`/`ALERTAR`/`SUPRIMIR`, exceção de renegociação sem dinheiro novo para vulneráveis, sino de notificações no app e log imutável de 5 anos. 50 testes aprovados.

## CHG-55 — Comentários didáticos em `app/modalidades/` (aprovado, implementado e publicado)

[RF-150, RNF-63 e BDD](changes/CHG-55-comentarios-didaticos-em-modalidades.md) · [Validação](../validation/chg55.md). Aprovado explicitamente antes da edição. Documentadas inline em português todas as etapas de `app/modalidades/saque_fgts.py` e dos 6 módulos pendentes sem alterar comportamento. 48 testes aprovados.

## CHG-54 — Arquitetura modular `app/modalidades/` e guia para 3 devs (aprovado, implementado e publicado)

[RF-148, RF-149, RNF-62 e dois cenários BDD](changes/CHG-54-arquitetura-modular-modalidades-para-devs.md) · [Validação](../validation/chg54.md). Aprovado explicitamente antes do código e do `git push`. Modularizadas as modalidades de crédito em `app/modalidades/` (com `saque_fgts.py` funcionando como referência, `_template.py`, 6 módulos isolados e `docs/guia-devs-modalidades.md` pronto para Confluence), preservando 100% dos contratos e testes (48 aprovados).

## CHG-53 — Carência real de 24h no Crédito no Pix (Res. 603) e Relógio Simulado (+24h) (aprovado, implementado e publicado)

[RF-145…RF-147, RNF-61 e três cenários BDD](changes/CHG-53-carencia-24h-pix-credito-e-relogio-simulado.md) · [Validação](../validation/chg53.md). Aprovado explicitamente antes do código e do `git push`. Fecha **100% da Res. BCB nº 603** bloqueando Pix com cartão durante a carência de 24h (`CARENCIA_24H_ATIVA`) e permitindo demonstrar a liberação ao vivo via `Opções → Avançar +24h (Res. 603)` com mudança da data na barra superior do smartphone. 47 testes aprovados.

## CHG-52 — Link opcional para Documentação (Confluence) no menu Opções (aprovado, implementado e publicado)

[RF-143, RF-144, RNF-60 e dois cenários BDD](changes/CHG-52-link-documentacao-confluence-em-opcoes.md) · [Validação](../validation/chg52.md). Aprovado explicitamente antes do código e do `git push`. Exibe o link `Documentação (Confluence)` em **Opções** apenas quando `BANESTES_CONFLUENCE_URL` (`https://`) estiver configurada em ambiente ou **Colab Secrets**, mantendo a URL fora do GitHub. 47 testes aprovados.

## CHG-51 — Otimização do payload HTML inline, GZip e HTTP/2 no Cloudflare (aprovado, implementado e publicado)

[RF-141, RF-142, RNF-59 e dois cenários BDD](changes/CHG-51-otimizacao-payload-html-e-http2-cloudflare.md) · [Validação](../validation/chg51.md). Aprovado explicitamente antes do código e do `git push`. Garante abertura rápida da URL pública Cloudflare com `--protocol http2`, `GZipMiddleware`, imagens otimizadas e HTML de `853 KB` bruto / `372 KB` comprimido. 46 testes aprovados.

## CHG-50 — Publicação no Google Colab e túnel público Cloudflare (aprovado, implementado e publicado)

[RF-139, RF-140, RNF-58 e dois cenários BDD](changes/CHG-50-publicacao-colab-e-tunel-cloudflare.md) · [Validação](../validation/chg50.md). Aprovado explicitamente antes do código e do `git push`. Garante exibição imediata da URL pública `trycloudflare.com` na célula do Colab, comentários explicativos atualizados, 45 testes aprovados e publicação segura em `origin/main`.

## CHG-49 — Modalidade #1: Saque FGTS (Simular, Bloqueio na Caixa e Contratar) (aprovado e implementado localmente)

[RF-135…RF-138, RNF-57 e três cenários BDD](changes/CHG-49-modalidade-saque-fgts-simular-e-contratar.md) · [Validação](../validation/chg49.md). Aprovado explicitamente antes do código. Modalidade **Saque FGTS** concluída de ponta a ponta: simulação (1 a 3 parcelas anuais, 1,79% a.m.) integrada à Caixa e ao Painel de Dívidas, ciência formal, bloqueio do saldo FGTS na Caixa, geração de contrato/parcelas, crédito na conta corrente e exibição em **Meus contratos**. 44 testes aprovados localmente.

## CHG-48 — Simulador de custos, comprometimento futuro e alertas no Painel de Dívidas (aprovado e implementado localmente)

[RF-132…RF-134, RNF-56 e três cenários BDD](changes/CHG-48-simulador-custos-comprometimento-e-alertas-painel.md) · [Validação](../validation/chg48.md). Aprovado explicitamente antes do código. Entregue o simulador de custos e comprometimento (Art. 6º I–V), alertas de risco automáticos (Art. 7º I–IV, incluindo 40%), ciência formal (Art. 6º parágrafo único), gráfico de evolução futura (Chart.js) e registro auditável de 5 anos (Art. 8º) no Painel de Dívidas. 42 testes aprovados localmente.

## CHG-47 — Linguagem amigável ao cliente no Painel de Dívidas e modais (aprovado e implementado localmente)

[RF-130, RF-131, RNF-55 e dois cenários BDD](changes/CHG-47-linguagem-amigavel-cliente-painel-e-modais.md) · [Validação](../validation/chg47.md). Aprovado explicitamente antes do código. Separada claramente a experiência do cliente final (linguagem simples no smartphone) da visão técnica (Medallion Bronze/Silver/Gold, termos e guarda de 5 anos mantidos no Raio-X da API). 41 testes aprovados localmente.

## CHG-46 — Tela self-service do Painel de Dívidas e gráficos Chart.js (aprovado e implementado localmente)

[RF-126…RF-129, RNF-54 e três cenários BDD](changes/CHG-46-tela-self-service-painel-dividas-e-graficos.md) · [Validação](../validation/chg46.md). Aprovado explicitamente antes do código. Entregue no smartphone o **Painel de Dívidas** completo em modo *self-service* (resumo Gold, alertas 40%, conexão sob demanda a Open Finance/SCR via modal auditável, detalhamento individual com filtros por instituição/modalidade e 2 gráficos Chart.js sob demanda). 41 testes aprovados localmente.

## CHG-45 — Capacidade reutilizável do Painel de Dívidas: Open Finance, SCR e Medallion (aprovado e implementado localmente)

[RF-122…RF-125, RNF-53 e quatro cenários BDD](changes/CHG-45-painel-dividas-open-finance-scr-medallion.md) · [Validação](../validation/chg45.md). Aprovado explicitamente antes do código. Implementadas fontes externas **Open Finance** (posição hoje) e **SCR** (último dia do mês anterior) condicionadas ao consentimento `autorizacoes_servicos_externos`, pipeline Medallion (**Bronze → Silver deduplicada → Gold**), alertas automáticos (incluindo 40% — Art. 7º, IV), filtros por instituição/modalidade, série de evolução sob demanda e guarda imutável de 5 anos. 40 testes aprovados localmente.

## CHG-44 — Atalhos da Home, olho SVG, banner Painel de Dívidas e popup de Minhas Contas (aprovado e implementado localmente)

[RF-118…RF-121, RNF-52 e três cenários BDD](changes/CHG-44-atalhos-home-olho-svg-painel-dividas-e-popup-contas.md) · [Validação](../validation/chg44.md). Aprovado explicitamente antes do código. Home reorganizada com 6 atalhos (incluindo **Preferências** abaixo de **Extrato** e **Minhas contas** como ícone abrindo popup sob demanda), banner **Painel de Dívidas** (ainda não implementado), ícone SVG de olho aberto/fechado no saldo e remoção do pré-carregamento de `/clientes/{id}/contas` na entrada. 39 testes aprovados localmente.

## CHG-43 — Título "Preferência de Ofertas" e chamada HTTP causal na entrada (aprovado e implementado localmente)

[RF-115…RF-117, RNF-51 e três cenários BDD](changes/CHG-43-titulo-e-chamada-preferencias-na-entrada.md) · [Validação](../validation/chg43.md). Aprovado explicitamente antes do código. Renomeado o título do popup para **Preferência de Ofertas** com scroll fino/suave, encadeada `GET /api/v1/clientes/{id}/preferencias-ofertas` por HTTP real a partir de `/sessao/entrar` (exibindo `Entrada → Preferências de Ofertas` no Fluxo) e retornados `data_referencia: "2027-07-01"` e `vigencia_resolucoes` no JSON. 39 testes aprovados localmente.

## CHG-42 — Consentimento seletivo de ofertas (Res. 602/603) e crédito condicional no Pix (aprovado e implementado localmente)

[RF-111…RF-114, RNF-50 e quatro cenários BDD](changes/CHG-42-consentimento-ofertas-602-603-e-pix-credito.md) · [Validação](../validation/chg42.md). Aprovado explicitamente antes do código. Incluídos data discreta `01/07/2027` na barra superior, popup seletivo inicial na entrada (7 modalidades Res. 602 + seção separada `CREDITO_NO_PIX` Res. 603, todas desmarcadas e sem aceite em lote), aviso orientando **Menu → Preferências de Ofertas**, alteração/revogação individual com histórico de 5 anos e condicionamento real (UI + API `403`) do pagamento com **Cartão de crédito no Pix** à autorização de `CREDITO_NO_PIX`. 39 testes aprovados localmente.

## CHG-41 — Autorização explícita de serviços externos e elegibilidade sob demanda (aprovado e implementado localmente)

[RF-107…RF-110, RNF-49 e quatro cenários BDD](changes/CHG-41-autorizacao-servicos-externos-e-elegibilidade-sob-demanda.md) · [Validação](../validation/chg41.md). Aprovado explicitamente antes do código. Consentimento prévio *append-only* (com prova auditável de 5 anos e revogação em **Menu → Autorizações externas**) exigido antes de Caixa (FGTS) e Receita Federal (IRPF); saldo FGTS restrito a **Saque FGTS** e restituição IR restrita a **Antecipação de Crédito** (removidos de **Meu perfil**); **Empréstimos** lista as 7 modalidades habilitadas via catálogo leve e valida elegibilidade sob demanda no clique. 37 testes aprovados localmente.

## CHG-40 — Base de Antecipação de Crédito: 13º Salário e Restituição IR (aprovado e implementado localmente)

[RF-104, RF-105, RF-106, RNF-48 e quatro cenários BDD](changes/CHG-40-antecipacao-credito-salario-e-receita-ir.md) · [Validação](../validation/chg40.md). Aprovado explicitamente antes do código. Incluídos `banco_recebimento_salario` em `dados_profissionais`, tabela `restituicoes_ir`, endpoint externo simulado da Receita Federal (`↗ EXTERNO · Receita Federal`) e avaliação real de elegibilidade para 13º Salário e Restituição do IR em `/modalidades-emprestimo`, exibida em **Meu perfil** e **Empréstimos** (sem contratação ainda). 38 testes aprovados localmente.

## CHG-39 — Carregamento sob demanda de "Meus contratos" (aprovado e implementado localmente)

[RF-103, RNF-47 e três cenários BDD](changes/CHG-39-carregar-meus-contratos-sob-demanda.md) · [Validação](../validation/chg39.md). Aprovado explicitamente antes do código. Clicar em **Empréstimos** consulta apenas `/modalidades-emprestimo` (e seus filhos HTTP reais); clicar em **Meus contratos** dispara `GET /api/v1/clientes/{id_cliente}/emprestimos` no Fluxo em tempo real e abre a tela com os contratos e parcelas. 37 testes aprovados localmente.

## CHG-38 — Listagem visual das modalidades de empréstimo (aprovado e implementado localmente)

[RF-101, RF-102, RNF-46 e três cenários BDD](changes/CHG-38-listar-modalidades-emprestimo-por-perfil.md) · [Validação](../validation/chg38.md). Aprovado explicitamente antes do código. Ao abrir **Empréstimos**, exibe as 7 modalidades em linhas estilo Menu indicando habilitadas (incluindo condição diferenciada para `CLT_PUBLICO`) e desabilitadas (com motivo) conforme `dados_profissionais` e `fgts`/Caixa, somente para visualização e preservando **Meus contratos**. 37 testes aprovados localmente.

## CHG-37 — Endpoint externo simulado da Caixa (FGTS) e destaque no Fluxo (aprovado e implementado localmente)

[RF-99, RF-100, RNF-45 e cinco cenários BDD](changes/CHG-37-endpoint-externo-fgts-e-destaque-fluxo.md) · [Validação](../validation/chg37.md). Aprovado explicitamente antes do código. Consulta de FGTS encadeada para `GET /external/caixa/v1/fgts/{id_cliente}` por HTTP real em loopback, com `origem_api = "EXTERNA_CAIXA"` / `entidade_externa = "Caixa"` e destaque visual no Fluxo (borda diferenciada + tag `↗ EXTERNO · Caixa`), reutilizável para futuras APIs externas (`Bacen` — Open Finance/SCR). 35 testes aprovados localmente.

## CHG-36 — Dados profissionais e saldo FGTS (aprovado e implementado localmente)

[RF-96, RF-97, RF-98, RNF-44 e cinco cenários BDD](changes/CHG-36-dados-profissionais-e-saldo-fgts.md) · [Validação](../validation/chg36.md). Aprovado explicitamente antes do código. Cadastrados vínculo profissional (`CLT_PRIVADO`, `CLT_PUBLICO`, `SERVIDOR_ESTATUTARIO`, `APOSENTADO_INSS`, `AUTONOMO`), salário mensal e saldo FGTS opcional por cliente, expondo consultas somente leitura na API e a tela **Meu perfil** no Menu, sem antecipar regras ou modalidades de crédito. 34 testes aprovados localmente.

## CHG-35 — Simplificação do versionamento e schema extensível (aprovado e implementado localmente)

[RF-95, RNF-43 e quatro cenários BDD](changes/CHG-35-simplificar-versionamento-e-schema-extensivel.md) · [Validação](../validation/chg35.md). Aprovado explicitamente antes do código. `check_schema` extensível (`TABLES.issubset(tables)`) com DDL idempotente (`IF NOT EXISTS`), rótulo `BASICO_1` removido, `/api/v1/saude` retornando `{"status": "ok", "versao": "1.0"}` e caminhos limpos `/content/simulador.db` e `MyDrive/SimuladorBanestes/simulador.db` no Colab/Drive, mantendo proteção contra bancos incompatíveis. 32 testes aprovados localmente.

## CHG-34 — Chave Pix para os três usuários (aprovado e implementado localmente)

[RF-94, RNF-42 e quatro cenários BDD](changes/CHG-34-chave-pix-para-os-tres-usuarios.md) · [Validação](../validation/chg34.md). Aprovado explicitamente antes do código. Incluída `pedro.demo@example.invalid` na conta 4 de Pedro Poupador, garantindo que cada um dos três usuários (Carlos, Mariana e Pedro) possa consultar e enviar Pix para qualquer um dos outros dois, mantendo bloqueio `MESMO_TITULAR` e **Minhas chaves Pix** para os três perfis. 32 testes aprovados localmente.

## CHG-33 — Bloqueio de Pix para o mesmo titular (aprovado e implementado localmente)

[RF-93, RNF-41 e quatro cenários BDD](changes/CHG-33-bloquear-pix-para-mesmo-titular.md) · [Validação](../validation/chg33.md). Aprovado explicitamente antes do código. Refina `RF-85` para impedir Pix para o próprio titular: tela Pix oculta chaves do cliente logado no seletor de destinatário (mantendo **Minhas chaves Pix** intacta), e a API recusa com `HTTP 422` (`MESMO_TITULAR`) consultas e transferências cujo destino pertença ao mesmo `id_cliente`, mesmo entre contas diferentes do titular. 31 testes aprovados localmente.

## CHG-32 — Remoção de depósito e saque (aprovado e implementado localmente)

[RF-91, RF-92, RNF-40 e cinco cenários BDD](changes/CHG-32-remover-saque-e-deposito.md) · [Validação](../validation/chg32.md). Aprovado explicitamente antes do código. Retiradas as ações de **Depositar** e **Sacar** do app (Home com 4 atalhos, Menu e sem tela/handlers de movimentação) e removidos os endpoints `POST /api/v1/contas/{id_conta}/depositos` e `POST /api/v1/contas/{id_conta}/saques`, o DTO `Movement` e `Operations.movement`. Substitui somente o trecho de `RF-84` referente a depósito/saque na API e na UI, preservando saldo/extrato, Pix com saldo, atomicidade/concorrência e o modelo de 10 tabelas `BASICO_1`. 29 testes aprovados localmente.

## CHG-31 — Perfis demonstrativos aprovados

[RF-89, RF-90, RNF-39 e cinco cenários BDD](changes/CHG-31-perfis-demonstrativos.md). Reutilizar Carlos com parcela vencida, Mariana com contrato quitado e Pedro com R$ 50.000,00 em poupança e sem empréstimos. A condição de cliente sem conta permanece coberta por testes isolados.

## CHG-30 — Escopo da base simples implementada

[Requisitos RF-82…RF-88, RNF-35…RNF-38 e 13 BDD](changes/CHG-30-nucleo-bancario-simples.md). **Aprovado explicitamente pelo usuário; implementação concluída e validada localmente: 23 testes aprovados.** Cliente torna-se o titular dos produtos; conta é opcional; cartão independe de conta; empréstimo tem destino opcional. Dez tabelas do novo modelo, entrada/seleção, saldo/extrato, depósito/saque e Pix com saldo entre contas fictícias. Cartão/limite e empréstimo/parcelas são somente consulta nesta rodada. Sem CRUD integral, contratação nova, motor, ofertas, consentimentos, Medallion ou fontes externas.

Saldo e livro-razão devem conciliar em centavos. Pix confirma destinatário e grava as duas pontas atomicamente. Preservar apresentação, Raio-X/Fluxo HTTP verdadeiro e Colab. T-265…T-274. Após aceite, este incremento substitui os requisitos anteriores incompatíveis nesta fase; os textos abaixo permanecem como histórico. A Constituição só recebe o ajuste pontual proposto após aprovação explícita.

## CHG-29 — Execução Colab didática (aprovado)

[RF-81, RNF-34 e CA81-01…08](changes/CHG-29-colab-quatro-celulas-simples.md): quatro células curtas e numeradas para obter/preparar código, configurar SQLite, iniciar/verificar servidor e abrir a interface. **Aprovado por “Aprovo”, em27/12/2026 antes do código.** Implementado preservando dados, atualização segura, validação de dependências e opcionais Drive/túnel/testes. Quatro células:59→42 linhas, sem esconder toda a inicialização em um comando. T-257…264; sem mudança bancária. [Resultados e limites](../validation/chg29.md).

Correção CA80-01 (27/12/2026): a célula 1 mostra conflitos globais do Colab, valida obrigatoriamente requisitos/constraints e dependências ativas do simulador e bloqueia incompatibilidades nessa árvore. Conflitos externos são avisos visíveis. [BDD complementar no CHG-28](changes/CHG-28-auditoria-obrigatoria-e-publicacao-colab.md). Sem requisito funcional bancário novo.

## CHG-28 — Evidências obrigatórias e atualização Colab (aprovado)

[CHG-28: fundamentos, DDL, contratos e doze BDD](changes/CHG-28-auditoria-obrigatoria-e-publicacao-colab.md). **Aprovado explicitamente por “Aprovado.” em 26/12/2026, antes do código, incluindo o ajuste pontual de C-05. Publicação autorizada.**

RF-78/CA-78 limita a guarda aos procedimentos com fundamento identificado: escolhas/revogações, avaliações efetivas, painel/simulações/medidas e comprovações necessárias de fontes. Acessos, leituras comuns e Pix com saldo não geram cinco anos automaticamente. RF-79/CA-79 distingue criação, referência e não aplicabilidade, minimiza documentos e preserva o histórico. A autorização SCR recebe marcos de consulta efetiva, com prazo projetado desde a última consulta sem reescrever a prova original. RF-80/CA-80 inclui publicação das evoluções aprovadas em main e atualização segura do notebook/SQLite persistido. RNF-33 preserva contratos, idempotência/atomicidade, proprietários, Medallion, fontes e Fluxo HTTP causal.

Matriz de procedimentos e BDD CA78-01…06, CA79-01…04 e CA80-01…02 no CHG. Regra substitui a abrangência genérica de RF-21/RNF-04 para novos procedimentos; não elimina históricos nem promete expurgo ou conformidade de produção. T-247…T-256.

**Implementado e validado localmente:** 276 testes distintos aprovados no consolidado, sem falhas ou pulos pendentes; inclui14 verificações novas de auditoria/Colab/UX e rechecagens dos consumidores afetados. [Evidências, execuções e limites](../validation/chg28.md). Migração6, fontes, contratos e recibos preservados; C-05 modificada somente no trecho aprovado. **Publicação pendente:** index.lock com permissão negada; a leitura do remoto foi recuperada, mas main permanece no commit antigo. Nenhum commit/push novo. CA80-02 não tem aceite remoto; Colab/Drive reais não executados nesta rodada.

## CHG-27 — Aviso de preferências no primeiro acesso e crédito pendente (concluído localmente)

[Requisitos e oito BDD](changes/CHG-27-popup-inicial-preferencias-de-ofertas.md). **Aprovado explicitamente por “Sim” em 26/12/2026 antes do código.** RF-76/CA-76: entrada com preferencias_pendentes exibe Home + popup no smartphone, mensagem exata e Continuar/Ver depois; ×/Escape/Voltar equivalem a adiar. Continuar abre o formulário sem aceite/PUT implícito; salvar permanece explícito e versionado. RF-77/CA-77: início das sete modalidades com versão zero reapresenta aviso antes de fontes/simulação; adiar cancela tentativa, salvar leva à confirmação/retorno ao início sem crédito automático. Preferências já salvas, inclusive todas recusadas, resolvem a pendência. Pix com saldo/dívidas/Opções/Sicoob preservados. RNF-32: foco/teclado, diálogo local, fontes/CHG-26, contexto por conta/sessão, falhas/tardios e inline. Não redefinir governança de ofertas como aprovação de crédito voluntário. T-238…T-246; implementado e validado localmente.


89 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os oito BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg27.md). Popup/adiamento/retomada de configuração implementados; recusa salva, backend, contratos/SQLite e Constituição preservados.

## CHG-26 — Home 4×2, Menu FGTS e altura JSON por demanda (concluído localmente)

[Requisitos e dez BDD](changes/CHG-26-atalhos-home-menu-fgts-e-json-adaptativo.md). **Aprovado explicitamente por “Aprovo” em 26/12/2026 antes do código.** RF-73/CA-73: grade ordenada com Pix/Antecipação/Consignado/CLT e Imobiliário/Pessoal/Veículos-Bens/Preferências; oito atalhos funcionais, sem FGTS ou duplicação do Painel de Dívidas, com orientação pós-consentimento pelo novo acesso. RF-74/CA-74: botão Menu flutuante no canto inferior direito útil do aparelho e Menu com somente Saque FGTS; catálogo compartilhado/parcelas preservados. RF-75/CA-75: dois cards JSON longos compartilham igualmente a altura útil; corpos curtos ajustam-se ao conteúdo e cedem espaço; card único, ocultação por presença, GET sem Request e vazio de uma linha preservados. RNF-31: fontes intactas, grade 4×2 com rótulos quebráveis, teclado e FAB sem sobreposição à navegação/conteúdo, responsividade/scroll interno e proxy inline. Fluxo, regras, APIs e dados preservados. T-229…T-237; implementado e validado localmente.


103 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os dez BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg26.md). Fontes, Opções/Histórico e Fluxo causal preservados; campo caminho_alteracao apenas atualiza o texto do acesso às preferências.

## CHG-25 — Histórico no menu e novo nome Opções (concluído localmente)

[Requisitos e cinco BDD](changes/CHG-25-historico-no-menu-opcoes.md). **Aprovação explícita “sim” recebida em 26/12/2026 antes do código; implementação concluída e validada localmente.** RF-71/CA-71: único acesso Histórico da sessão como primeiro item do menu, contador local e mesmo popup com snapshot estável/seleção sem replay; retirar bloco/separador do rodapé do Raio-X, preservando correlação. Retorno de foco ao item visível, sem interferir em outro modal. RF-72/CA-72: acionador Opções, navegação Opções da apresentação e sete ações (histórico mais as seis atuais), com divisor de Resetar Demo preservado. RNF-30: padrão tipográfico do menu, restante das fontes/colunas intacto, contador/teclado/viewport acessíveis e inline/no-store. Fluxo/arestas/contratos/dados não mudam. T-221…T-228; implementação concluída e validada localmente.


244 testes distintos aprovados no consolidado integral/rechecagem, incluindo os cinco BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg25.md). Histórico/contador no menu Opções, retorno de foco visível e limpeza local após reset bem-sucedido; snapshot/Fluxo preservados.

## CHG-24 — marca e causalidade implementadas

[Dez BDD e fronteiras](changes/CHG-24-logo-dobra-verde-e-conectores-causais.md). **Aprovado explicitamente por “aprovo” em 26/12/2026, antes do código.** RF-69/CA-69: dobra triangular verde no “b” da marca horizontal do cabeçalho/login, preservando demais letras/dimensões e referência privada limpa. RF-70/CA-70: aresta somente para parent_call_id→call_id representados no mesmo contexto; raízes consecutivas/irmãos não viram cadeia por adjacência. Pais ausentes aguardam captura; repetição/erro não inventa relação. RNF-29: fontes, alinhamento, direção, scroll/resize, foco, descrição acessível,120ms/reduced-motion e inspeção isolada preservados. T-211…T-220; implementado e validado localmente.

124 testes distintos aprovados na regressão afetada, incluindo dez BDD; zero falhas/erros/pulos. [Evidências e limites](../validation/chg24.md). Dobra SVG inline e conectores causais implementados; fontes, contratos, PNGs originais e Constituição preservados.

## CHG-23 — cartão e empréstimo separados (concluído localmente)

[Plano, contratos e treze BDD](changes/CHG-23-pix-cartao-e-emprestimo-separados.md). Aprovação explícita “Sim”, em 26/12/2026, antes do código. RF-67/68; CA-67/68. Implementados owner Cartões, limite/cotação/parcelas próprios, três formas Pix, reservas de capacidade/limite, saga persistida e reconciliação201/202 após falha/reinício. Exposições chegam por HTTP a CORE_BANESTES/Medallion/Gold; reservas observadas não duplicam dívida. OpenAPI3.0.3 tem60 caminhos (17 novos); comparações incrementais conservam fixtures históricas. A categoria Cartões não retorna ao Menu. Migrações administrativas têm backup, rollback e preservação dos históricos. **229 testes distintos aprovados no consolidado da execução integral e rechecagem, sem pendências de falha/erro/pulo**; [evidências e limites](../validation/chg23.md); [guia das jornadas](../docs/pix-instrumentos.md). Execução local, sem publicação.

## CHG-22 — CNPJ e consentimento contextual no Pix (concluído localmente)

[Escopo e sete BDD](changes/CHG-22-pix-cnpj-e-clareza-credito.md). RF-65/66; CA-65/66. CNPJ sintético estável compartilhado por catálogo e JS inline, aceitando máscara/sem máscara; e-mails existentes preservados. Textos removidos, carência preservada no contrato técnico. Cada financiamento mostra seu motivo de ausência. Autorizar fontes dentro do Pix volta à mesma consulta; recusa conserva saldo e expiração exige nova identificação. Crédito legado é identificado corretamente como empréstimo. Aprovação explícita “Sim” registrada antes do código; validação concluída com229 testes distintos aprovados no consolidado integral/rechecagem; [evidências e limites](../validation/chg23.md).

## CHG-21 — funções ilustrativas removidas e validadas

[CHG-21 e cinco BDD](changes/CHG-21-remover-funcoes-ilustrativas.md), aprovado por “Sim” antes do código. RF-64 / CA-64; T-177…T-182 concluídas localmente. Home sem Transferir/Pagar/Recarga, favoritos ou Notificações; Menu com duas Novidades e Empréstimos/sete modalidades; login sem BToken/Menu de acesso. Ofertas autorizadas, Pix e jornadas reais preservadas. Atualizados RF-05/06 e CA-02/05/06 conforme a mudança aprovada; RF-03 de consentimentos permanece intacto. 85 testes distintos aprovados no consolidado, incluindo cinco BDD novos. [Evidências e limites](../validation/chg21.md).

## CHG-20 — títulos simplificados implementados e validados

[CHG-20 e quatro BDD](changes/CHG-20-titulos-fluxo-sem-prefixo-app.md), aprovado explicitamente por “Aprovado.” antes do código. RF-63 / CA-63; T-171…T-176 concluídas localmente. Implementado título somente com destino para origem app no Banestes, mantendo origem → destino entre serviços. App Sicoob explícito na contratação externa, sem card de abertura local. Títulos e nomes acessíveis baseados no evento capturado, estáveis após troca de tela; ausência de replay e geração anterior cancelada preservadas. 24 testes distintos aprovados e ensaio complementar de resposta Sicoob atrasada/retorno ao Banestes sem replay. [Evidências e limites](../validation/chg20.md).

## CHG-19 — requisitos aprovados e implementados localmente

[RF-61/62, CA-61/62 e dez BDD](changes/CHG-19-json-condicional-e-fluxo-separado.md), aprovados por “Aprovado.” antes do código. Ocultar Request/Response sem seleção/corpo capturado; GET sem corpo oculta Request por escolha explícita do usuário. Presença não é truthiness: JSON vazio real continua uma linha, ausência não cria placeholder. Reset bem-sucedido invalida seleção antiga; histórico/foco/payload e auditoria preservados. Fluxo redesenhado conforme imagem, com card por chamada HTTP real e campos separados de origem/destino, método/endpoint, status/tempo e eventual decisão NEGADO. Mantidos identidade/pai, 120ms, gerações, acessibilidade, fontes e responsividade RNF-28. Supera somente placeholders de ausência e composição/recuo visual anteriores. Dez BDD aprovados; regressão afetada concluída; 109 testes distintos aprovados no consolidado, incluindo dez BDD; T-162…T-170 concluídas; [evidências e limites](../validation/chg19.md).

## CHG-18 — requisitos implementados e validados

[RF-60 / CA-60 e oito BDD](changes/CHG-18-altura-colunas-sem-reduzir-fontes.md), autorizados por “Continue” após a proposta. Desktop ≥1366×740px CSS sem scroll externo; tipografia RNF-27 idêntica à referência no mesmo viewport, sem zoom/escala. Smartphone de 300px de largura no desktop e altura adaptável 480–624px. Três colunas ≥1366px, duas em 851–1365px e uma até 850px; fallback permite scroll vertical e mantém conteúdo acessível. JSON vazio continua em uma linha, preenchido tem scroll interno, histórico em popup e Fluxo real preservados. Referência 1920×1080/Windows e navegador 100%. Somente geometria/rolagem do RF-42 superada; legibilidade do CHG-10 preservada. T-155…T-161 concluídas. [Resultados e limites](../validation/chg18.md).

## CHG-17 — requisitos implementados e validados

[Revisão e 11 BDD](changes/CHG-17-atualizar-fastapi-e-skill.md), aprovados por “Aprovo” em 26/12/2026. RF-58 / CA-58: stack fixada e reproduzível, skill oficial incluída no pacote e descoberta pelo Library Skills; registro do link em `.agents` limitado pela proteção do ambiente. RF-59 / CA-59: rotas efetivas, Query/Annotated e HTTPX2 atualizados com preservação de decisões financeiras, auditoria/idempotência e Fluxo real. RNF-26: instalação limpa, comparação de contratos, suíte integral, retorno e `.venv` atualizada. T-144…T-154 concluídas. O framework exige Content-Type JSON e acrescenta dois campos opcionais de metadados de validação; [evidências e limites](../validation/chg17.md). Colab real não executado nesta atualização.

## CHG-16 — aprovado, implementado e validado localmente

[Requisitos e oito BDD](changes/CHG-16-json-vazio-e-historico-popup.md). RF-56 / CA-56: Request/Response vazios em uma linha de corpo, independentemente, mantendo fontes e alturas atuais para conteúdo preenchido; envelope com `dados` vazio continua completo. RF-57 / CA-57: histórico como link visual que abre popup, seleção de snapshot sem replay/mudança de Fluxo, teclado/Escape/foco e lista com rolagem interna. Substitui a expansão local prevista no RF-22. T-138…T-143 concluídas; aprovação explícita “aprovo”, em 26/12/2026, antes do código. Oito BDD aprovados;56 testes distintos aprovados no consolidado. Ver `validation/chg16.md` para execuções/limites.

## CHG-15 — remover resumo da interação

RF-55 / CA-55, [escopo e BDD](changes/CHG-15-remover-resumo-interacao.md): retirar o bloco azul do Fluxo e o ID abreviado, conservando os cards HTTP reais, animação, inspeção e identificadores nos detalhes técnicos. Aprovado explicitamente por “Remova”, em 26/12/2026, após a recomendação concreta. Abrange estados inicial/local/HTTP/reset/falha, sem alterar contratos.

## CHG-14 — remoção aprovada do Rastro da Stack

RF-54 / CA-54, [escopo e BDD](changes/CHG-14-remover-rastro-stack.md): retirar a seção e os três cards abaixo do Response; redistribuir a área ao JSON mantendo tipografia, histórico, correlação, ampliação e Fluxo existentes. Aprovação explícita “remova”, em 26/12/2026, após a proposta concreta. Substitui o trecho de RF-22 referente aos três cards. Informações regulatórias permanecem nos retornos e ferramentas; sem mudança funcional nas APIs.

## CHG-13 — documentação gráfica por cenário aprovada

[Requisitos e12 BDD](changes/CHG-13-fluxogramas-cenarios-pdf-paisagem.md). **Aprovado em 25/12/2026; implementação local validada.**

| Requisito | Comportamento proposto | Aceite |
| --- | --- | --- |
| RF-51 | Ferramentas → Fluxogramas por cenário, com seleção, prévia gráfica ampla, legenda/zoom e acessibilidade; manter opções existentes e Fluxo atual. | CA-51 |
| RF-52 | Catálogo de13 cenários, perfis/modalidades/premissas fictícios, chamadas e etapas/condições/resultados esperados versionados; reutilizar decisão do Motor sem efetivar operações. | CA-52 |
| RF-53 | Baixar um/vários cenários em PDF gráfico/vetorial A3 paisagem, legível, paginado e completo. | CA-53 |

RNF-23: fonte mínima11pt, fonte local incorporada, layout sem cortes/sobreposições, páginas adicionais em vez de reduzir letras. RNF-24: somente leitura, privacidade, recursos locais e preservação do Fluxo/sessão/dados/evidências. RNF-25: módulo Documentação sem tabelas; avaliação didática no proprietário Motor por HTTP, sem segundo motor nem comprovante aceito na efetivação financeira.

**CA-51** — Dado o menu existente, quando abrir/usar a ferramenta, então preservar as cinco opções, foco/teclado e Fluxo atual; adicionar somente a opção aprovada. CHG13-CA-01/07/10/11.

**CA-52** — Dados os13 cenários controlados, quando consultar o diagrama, então explicar APIs, regras, dados e ramos corretos para os perfis/sete modalidades aplicáveis, com resultado esperado separado de execução real. CHG13-CA-02…07/09/12.

**CA-53** — Dados cenários selecionados, quando exportar, então obter PDF vetorial integralmente paisagem, legível e independente do app, com conteúdo equivalente à prévia e sem efeitos financeiros. CHG13-CA-07…11.

RF-48 continua vigente: no Fluxo em tempo real somente HTTP observado; no novo material, tipos de bloco/legenda identificam processamento/decisão/auditoria projetados. Nenhuma regra financeira, DDL ou dimensão do simulador muda nesta proposta.

## CHG-12 — serviços HTTP e Fluxo de chamadas (aprovado)

[Especificação detalhada e vinte BDD](changes/CHG-12-servicos-http-e-fluxo-de-chamadas.md). **Aprovado explicitamente em 25/12/2026; implementado e validado localmente.** Um app/porta/SQLite, serviços com dados próprios e comunicação por HTTP/TCP real. Os critérios abaixo se aplicam à implementação aprovada e substituem somente os aspectos explicitamente identificados; requisitos financeiros/regulatórios e histórico permanecem.

| Requisito | Comportamento proposto | Aceite |
| --- | --- | --- |
| RF-46 | APIs de capacidades se chamam em loopback; sem acesso direto à implementação/repository de outro serviço ou substituição por ASGITransport. | CA-46 / CHG12-CA-01/11/13/17 |
| RF-47 | Proprietário único para cada uma das 27 tabelas, manifesto completo e verificações de SQL/imports; Empréstimos sem SQL próprio. | CA-47 / CHG12-CA-02/03/19 |
| RF-48 | Fluxo representa somente HTTP real da interação atual, com origem/destino, método/path, chamada/pai, início/fim, status e tempo. | CA-48 / CHG12-CA-04…07/13/15/16 |
| RF-49 | Preservar autorizações/decisões, commit financeiro único, revalidação, idempotência, evidência e tratamento de perda de resposta/concorrência. | CA-49 / CHG12-CA-07…14/17/19 |
| RF-50 | Código organizado por serviço, clientes/DTOs/owners claros e comentários explicativos; documentação e execução local/Colab com uma porta. | CA-50 / CHG12-CA-03/18/19/20 |

RNF-19: isolamento lógico verificável sem Core/JOIN cruzado; RNF-20: transporte com configuração/prazo/contexto confiáveis e sem deadlock ou transação esperando HTTP; RNF-21: trace causal de transporte separado de regras/auditoria; RNF-22: regressão, preservação de banco/histórico e operação local/Colab inline/no-store. Rastreabilidade e tarefas completas no CHG-12.

**Precedência visual proposta:** RF-48 substitui os cards de processamento de RF-23/33 e os cards locais do CHG-01/04. Auditoria, Bronze/Silver/Gold, nós/pro-forma e navegação sem HTTP deixam de ser cards; seus detalhes continuam no Raio-X/documentação/telas. Ação local sem HTTP deixa estado neutro sem cards. RF-40/41 preservam painel permanente e isolamento de Ferramentas/histórico/modais; manter120ms/movimento reduzido/gerações e dimensões CHG-10. RF-43…45 continuam distinguindo simulação200/NEGADO de efetivação422. Nenhuma regra financeira é substituída pela disponibilidade do transporte.

CHG-11 concluído: **123 testes distintos aprovados no consolidado final**, incluindo dez BDD novos; execução integral e rechecagem descritas em [validation/chg11.md](../validation/chg11.md). Constituição preservada; sem commit/push.

## CHG-11 — consistência e semântica de decisões (aprovado)

[Revisão e BDD completos](changes/CHG-11-consistencia-nomenclatura-e-decisoes.md). **Aprovado explicitamente por “Aprovo” em 25/12/2026; implementado e validado localmente.** RF-43: simulação concluída retorna 200 com `aprovada`, `resultado`, `motivos` e `erro=null`, inclusive vulnerabilidade/fit/pro-forma; erros de autorização, entrada, contexto e fontes preservam 403/422/409/503. RF-44: alinhar as quatro camadas e atributo de empréstimos, classes específicas, verbos por intenção e schemas por assunto. RF-45: decisão tipada sem HTTP, contratos específicos dos consumidores e UI que distingue avaliação executada de crédito aprovado. RNF-18: nomes/responsabilidades legíveis, contratos verificáveis e regressão sem mudanças de dados/layout.

CA-43 corresponde a CHG11-CA-01…05/09; CA-44 a CHG11-CA-07/09; CA-45 a CHG11-CA-04…06/08/10. Dez cenários `Dado/Quando/Então` no incremental, rastreados a T-97…T-105. RF-43/45 substituem somente os códigos de negativa financeira da simulação/efetivação previstos em RF-16/17/18/20 e CA-14/16/17/18/20; os cálculos, bloqueios, consentimentos e auditoria permanecem. Ofertas ativas continuam 403 por risco/fit/opt-out e 422 por pro-forma. Os critérios abaixo foram sincronizados com esse contrato; resultados de testes anteriores continuam históricos.

Reversão concluída localmente: **26 testes distintos afetados aprovados**, com comparação independente de fontes/medidas, menu/Fluxo preservados e JS/HTML idênticos ao CHG-09. [Evidências e limites](../validation/chg10.md). Sem commit/push; Constituição preservada.

## CHG-10 — RF-42 e CA-42 (reversão explicitamente solicitada)

[Restaurar dimensões anteriores](changes/CHG-10-restaurar-dimensoes-anteriores.md): retornar à tipografia, smartphone 300×624, espaçamentos e breakpoints anteriores ao CHG-07 para recuperar legibilidade. O pedido “volte como estava antes” autoriza essa reversão conhecida, sem novo redesign. RF-38 e as exigências de RNF-16/CA-38 de encaixe sem rolagem, redução automática e login compacto ficam revogadas; rolagem vertical volta a ser permitida. Preservar RF-40/41 e menu de cinco opções, isolamento do Fluxo, dados/contratos/auditoria e Constituição. Três BDD CHG10-CA-01…03 constituem CA-42; T-93…T-96, entrega local sem commit/push.

## CHG-09 — RF-40/41, RNF-17 e CA-40/41 (aprovado)

Implementado e validado localmente: RF-40/41, RNF-17, CA-40/41 e T-87…T-92 concluídos com **110 testes aprovados**, zero falhas/erros/pulos. [Evidências e limites CHG-09](../validation/chg09.md). Contratos, dados e Constituição preservados; sem commit/push. As regras de ocultação/projeção de inspeções anteriores permanecem somente como histórico superado.

[Fluxo exclusivo do simulador](changes/CHG-09-fluxo-exclusivo-simulador.md): somente interações no smartphone/Android e disparadores do Simulador iniciam/substituem a cadeia; Ferramentas, consultas, documentação/JSON e histórico preservam seu contexto, inclusive em erros e concorrência. Histórico continua disponível para leitura no Raio-X. Fluxo sempre visível, removendo Mostrar/Ocultar e ×; menu conserva cinco opções com o tema aprovado. Reset confirmado limpa a sessão antiga para estado neutro, sem jornada de ferramentas. RF-40/41 e RNF-17 substituem explicitamente ocultação/reabertura e projeção de inspeções dos CHG anteriores; demais requisitos permanecem. CA-40/41 abrangem CHG09-CA-01…08. T-87/88 concluídas; aprovação explícita “aprovo” registrada em 24/12/2026 antes do código. Sem alteração de auditoria, APIs ou banco.

## CHG-08 — RF-39 e CA-39 (aprovado)

[Subopções de Ferramentas](changes/CHG-08-subopcoes-ferramentas.md): reproduzir menu branco flutuante, ícones de contorno azul, rótulos escuros e divisor antes de Resetar Demo conforme `novas-subopcoes.png`. Seis ações e ordem preservadas; SVG inline, controles nativos com foco/alvos de 44px e menu contido no viewport, sem afetar RF-38. CA-39 reúne CHG08-CA-01…04; T-83/84 concluídas pela aprovação explícita “Aprovo o CHG-08” em 24/12/2026 antes do código do menu. Contratos e dados permanecem iguais.

## CHG-07 — RF-38, RNF-16 e CA-38 (aprovado)

RF-38/39, RNF-16, CA-38/39 e T-77…T-86 concluídos localmente: oito BDD de encaixe e quatro do menu, **102 testes aprovados** na suíte integral, zero falhas/erros/pulos. [Evidências CHG-07/08](../validation/chg07-08.md). Sem commit/push; Constituição preservada. Os requisitos adaptativos substituem apenas a geometria anterior explicitamente superada.

[Tela inicial sem scroll](changes/CHG-07-tela-inicial-sem-scroll.md): RF-38 exige abertura completa do login e dos três painéis em viewports desktop a partir de 1280×640 pixels CSS, sem rolagem externa vertical/horizontal. Inclui cabeçalho, smartphone completo, cinco disparadores, Fluxo, Raio-X, Stack e acesso ao Histórico. RNF-16 exige dimensões adaptativas, legibilidade e controles acessíveis, sem mascarar excedentes com corte/zoom global. Conteúdo extenso usa rolagem interna; abaixo dos limites desktop admite-se refluxo e rolagem vertical acessível. CA-38 compreende CHG07-CA-01…08, matriz desktop e mobile definidas no incremento. Substitui apenas geometria fixa/breakpoints incompatíveis do CHG-03/04; preserva identidade visual, ordem e comportamentos. T-77/78 concluídas; aprovação explícita “aprovo” em 24/12/2026 registrada antes do código.

Incremento **aprovado explicitamente em 24/12/2026 (“aprovo”)**: [CHG-04 — composição v2 e fluxo contextual](changes/CHG-04-ordem-paineis-layout-v2.md). RF-32/33/34 propõem Simulador → Fluxo → Raio-X conforme `novo-layout-v2.png`, somente cards participantes e efeito em cadeia de 120ms, cancelável na próxima interação. Substitui ordem e placeholders do CHG-03 após aprovação; implementação autorizada.

Incremento **aprovado explicitamente em 24/12/2026 (“sim, aprovo”)**: [CHG-03 — redesign conforme nova referência](changes/CHG-03-redesign-novo-layout.md). RF-31/CA-31 propõem substituir a composição externa pelo layout de `material-apoio/novo-layout.png` (1585×992), preservando jornadas e CHG-01/02. Implementação deste incremento autorizada.

Incremento **aprovado explicitamente em 24/12/2026**: [CHG-02 — documentação do endpoint e JSON ampliado](changes/CHG-02-documentacao-endpoint-json-ampliado.md). O usuário autorizou RF-29/30 e CA-29/30 abaixo, que complementam a versão 1.0 e o CHG-01.

Incremento aprovado em 24/12/2026: [CHG-01 — fluxo em todas as interações](changes/CHG-01-fluxo-em-todas-interacoes.md). Amplia RF-23/CA-23 para visibilidade inicial e interações locais/internas/externas; seis critérios adicionais no CHG. **Aprovado pelo usuário**; estes critérios complementam o escopo 1.0 abaixo.

Versão 1.0 · Aprovado para implementação em 24/12/2026 · Dependências: [Constituição](01-constitution.md), [Plano](03-plan.md), [Contratos](04-contracts.md).

## 1. Escopo e atores

Cliente PF fictício usa Banestes e Sicoob no mesmo smartphone. Apresentador dispara ofertas e consulta ferramentas. Squads App PF, Risco, CRM, Dados, Pix, Open Finance e Auditoria consomem contratos. As seis áreas EV-01…EV-06 validam decisões; não há conversas comprovadas nos arquivos existentes.

Inclui jornadas demonstrativas completas, motor calculado, dados Medallion, auditoria, Raio-X/fluxograma e notebook Colab. Não inclui acesso real a bancos/BCB, autenticação bancária real, transferência financeira real, onboarding de clientes reais ou renegociação/portabilidade efetiva. Atalhos fora das jornadas especificadas exibem aviso “Função ilustrativa”, sem chamadas bancárias inventadas. Sicoob é integração local simulada, sem representar suas políticas reais.

## 2. Dados iniciais determinísticos

Valores abaixo são novos dados sintéticos. Cada reset cria uma sessão isolada com o mesmo conjunto inicial. Saldo não se confunde com reserva; renda positiva é mensal e informada pelo seed. Perfil é rótulo de cenário, nunca decisão automática.

| Conta / perfil | Renda | Saldo | Reserva | Dívida Core / externa | Parcela Core / externa | Índice / atraso SCR | Flag inicial |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| ACC-01 Carlos Devedor / DEVEDOR | R$4.000 | R$850 | R$100 | R$18.000 / R$30.000 | R$800 / R$1.000 | 45% / 45 dias | ALTA |
| ACC-02 Mariana Bom Pagador / BOM_PAGADOR | R$6.000 | R$3.200 | R$8.000 | R$6.000 / R$3.000 | R$400 / R$200 | 10% / 0 dias | BAIXA |
| ACC-03 Pedro Poupador / POUPADOR | R$8.000 | R$5.500 | R$80.000 | R$4.000 / R$2.000 | R$200 / R$120 | 4% / 0 dias | BAIXA |

Agência fictícia `900`, contas sintéticas `900001-0`, `900002-0`, `900003-0`; máscaras no login, sem CPF real. Instituição externa inicial é Sicoob simulado. Cada contrato externo inicial aparece nas duas fontes Open Finance/SCR com a mesma identidade canônica: não duplicar os totais da tabela. SCR de Carlos informa 45 dias mesmo quando o valor preferido vem do Open Finance.

Consentimentos iniciais ausentes; sete preferências e Pix desmarcados. Consulta externa requer aceite. Destinatários Pix são `destino.demo@example.invalid` (Loja Horizonte Demo) e `amigo.demo@example.invalid` (Alex Exemplo), com documentos sintéticos mascarados. Chaves desconhecidas não são resolvidas em serviços reais.

## 3. Requisitos funcionais

| ID | Comportamento obrigatório | Aceite |
| --- | --- | --- |
| RF-01 | Iniciar no login Banestes; Voltar no login e Home abrem desktop; multitarefa alterna Banestes/Sicoob e preserva conta. | CA-01 |
| RF-02 | Entrar/Trocar com mesma formatação; Alterar conta e Trocar selecionam as três contas dentro do Banestes; sessão de demo não é autenticação bancária. | CA-02 |
| RF-03 | Primeira entrada de cada conta exige uma tela única opcional de preferências: sete modalidades e checkbox Pix específico, sem pré-seleção; aceitar nenhuma permite continuar. | CA-03 |
| RF-04 | Salvar/alterar/revogar preferências com versão e auditoria; confirmação ensina Menu → Novidades → Preferências de Ofertas; não repetir onboarding já respondido. | CA-04 |
| RF-05 | Home com topo azul, avatar/dados fictícios, sair, saldo com olho, Pix, Painel de Dívidas e Menu circular, sem atalhos ilustrativos/favoritos/Notificações conforme CHG-21 aprovado. | CA-05; CA-64 |
| RF-06 | Menu pesquisável com duas Novidades/Novo (Painel de Dívidas e Preferências de Ofertas) e Empréstimos, que expande Todas as opções e sete modalidades; categorias ilustrativas removidas conforme CHG-21 aprovado. | CA-06; CA-64 |
| RF-07 | Pix resolve somente chave fictícia, mostra recebedor e exige confirmação antes das formas de pagamento; saldo sempre listado, crédito só com autorização Pix e elegibilidade. | CA-07 |
| RF-08 | Pix simulado permite confirmação com saldo ou crédito elegível, gera registro sem dinheiro real; recusa destinatário não confirmado, saldo insuficiente e crédito sem autorização; não oferece crédito em Agendado/Saque/Troco. | CA-08 |
| RF-09 | Gatilhos do apresentador para Consignado, CLT, Pessoal, Veículos/Bens e Saque FGTS; API suporta as sete modalidades; autorizado cria notificação, vedado retorna 403 e não notifica. | CA-09 |
| RF-10 | Painel pede consentimento Open Finance antes de integrar; explicar também consulta SCR simulada, escopo, fontes e revogação; recusa/revogação impede novas consultas externas. | CA-10 |
| RF-11 | Pipeline dedicado ingere três fontes em Bronze, normaliza/deduplica Silver e publica Gold com linhagem, qualidade, versão e timestamps. | CA-11 |
| RF-12 | Capacidade multi-consumidor e catálogo semântico expõem as seis métricas canônicas com mesma fórmula, unidade e resultado para App/Risco/CRM na mesma versão. | CA-12 |
| RF-13 | Painel mostra KPIs, evolução mensal histórica, projeção distinguível, gráfico por instituição e contratos/parcelas consolidados; atualização sem dupla contagem. | CA-13 |
| RF-14 | Motor de três nós ordenados: governança/opt-in, vulnerabilidade, fit PF; todas as modalidades passam pelo motor; árvore mostra PASSOU/ALERTA/BLOQUEADO/NAO_AVALIADO. | CA-14 |
| RF-15 | Parametrizar/ versionar em SQLite limites 30%, 35%, R$600 e atraso >30d, política de produtos e matriz de fit; GET regras expõe valores/origens da política. | CA-15 |
| RF-16 | Simulação usa parcelas consolidadas + nova parcela; acima de 35% ou residual <R$600 retorna avaliação NEGADO em HTTP 200; retorna Antes/Depois, parcela máxima segura e árvore também na recusa. | CA-16 |
| RF-17 | Simular → Contratar → Visualizar parcelas para sete produtos; mostrar valor, taxa, custo total, parcela e impacto; MEDIO_FIT exige ciência; SEM_FIT bloqueia. | CA-17 |
| RF-18 | Contratação revalida dados, consentimento necessário e regras; impede simulação expirada, conta divergente e duplicação; parcela futura não pode ignorar dívida recém-chegada. | CA-18 |
| RF-19 | Sicoob com paleta própria e função única de contratar dívida externa; endpoint externo e destaque de simulação; atualizar fonte Open Finance/SCR em transação. | CA-19 |
| RF-20 | Retorno ao Banestes atualiza dados e motor; dívida Sicoob eleva Mariana acima de 35% e impede crédito novo mesmo com simulação anterior aprovada. | CA-20 |
| RF-21 | Toda ação regulatória, inclusive negada e consulta externa, grava evidência append-only UUID/correlação/UTC/+5 anos/SHA-256; endpoint permite inspeção paginada. | CA-21 |
| RF-22 | Raio-X mostra origem interna/externa, método/URL/status/ms, request e response reais, JSON colorido seguro, auditoria e histórico recolhível; três cards Rastro da Stack. | CA-22 |
| RF-23 | Conforme CHG-01 aprovado: coluna visível desde o login, mostrando todas as interações locais/internas/externas. Navegação local é identificada sem fabricar HTTP; chamadas reais acompanham App → API → fontes → Bronze/Silver/Gold → nós → auditoria. Ocultação manual dura até a próxima interação. | CA-23; CHG01-CA-01…06 |
| RF-24 | Ferramentas abre catálogo semântico, regras, auditoria, fluxograma e OpenAPI; Reset cria sessão com seeds e preserva evidências anteriores. | CA-24 |
| RF-25 | Contratos internos/externos tipados, envelope uniforme de sucesso/erro, correlação propagada, adapters e OpenAPI 3.0 válidos e revisáveis entre squads. | CA-25 |
| RF-26 | Notebook Colab enxuto executa instalação, SQLite/Drive, servidor thread 8000 e abertura; opcionais túnel e testes; página inline e fetch relativo. | CA-26 |
| RF-27 | Governança liga cada decisão a EV-01…EV-06; estado pendente permanece visível na documentação até prova real e “De acordo”. | CA-27 |
| RF-28 | Cada critério e ramo de política tem teste BDD rastreável; fluxos e identidade visual têm verificação renderizada adicional. | CA-28 |
| RF-29 (CHG-02 aprovado) | Endpoint do Raio-X clicável abre documentação contextual por método/template: finalidade, parâmetros, schemas, respostas e regras; distinguir política demo de decisão real e oferecer atalho para operação no OpenAPI, sem reexecutar ações. | CA-29; CHG02-CA-01…04/08…10 |
| RF-30 (CHG-02 aprovado) | Botões Ampliar Request/Response abrem modal quase em tela inteira com JSON integral e snapshot da chamada atual ou histórica, leitura acessível e quebra visual de linhas; rolagem vertical apenas quando o conteúdo exceder a área útil. | CA-30; CHG02-CA-05…10 |
| RF-31 (CHG-03 aprovado) | Reproduzir cabeçalho azul Banestes, três painéis independentes, proporções, hierarquia, tipografia, paleta, ícones e timeline vertical da nova referência local; preservar ações, dados reais da simulação, documentação e JSON ampliado, com adaptação responsiva e assets inline. | CA-31; CHG03-CA-01…10 |

### RF-32 — Composição v2 (CHG-04 aprovado)

Ordenar a composição e a leitura estrutural como Simulador → Fluxo → Raio-X, mantendo o Raio-X mais largo, conforme medidas e seis critérios CHG04-CA-01…06. Preservar funções e identidade do CHG-03, redistribuição ao ocultar fluxo, responsividade, acessibilidade e execução Colab. Aceite: CA-32.

**RF-33 — Fluxo contextual (CHG-04 aprovado).** Mostrar apenas etapas participantes da ação atual, comprovadas por interação local ou eventos/resultados da correlação. Excluir etapas não aplicáveis/não avaliadas e cancelar contexto antigo na nova ação; cache não inventa pipeline executado. Aceite: CA-33; CHG04-CA-07/09.

**RF-34 — Cadeia visual (CHG-04 aprovado).** Primeiro card imediato; próximos com intervalo de 120ms, sem atrasar API ou negócio. Cancelar entradas antigas, reconciliar polling sem duplicar/reiniciar e respeitar movimento reduzido/foco. Aceite: CA-34; CHG04-CA-08/09/10.

## 4. Modalidades, elegibilidade e decisão

Enums: `CONSIGNADO`, `EMPRESTIMO_CLT`, `CREDITO_PESSOAL`, `ANTECIPACAO_CREDITO`, `CREDITO_IMOBILIARIO`, `FINANCIAMENTO_VEICULOS_BENS`, `SAQUE_FGTS`. Enum `canal`: `OFERTA_ATIVA`, `SOLICITACAO_CLIENTE`, `PIX`. Todos os contratos da demo representam PF e finalidade `DINHEIRO_NOVO`; renegociação é orientação educativa, não operação disponível.

Nó 1: oferta ativa exige opt-in da modalidade; Pix exige opt-in Pix e modalidade de crédito aplicável. Crédito iniciado voluntariamente pelo cliente não exige consentimento de publicidade, mas exige consentimento para consolidar as fontes externas usadas pelo motor. Esta distinção evita transformar opt-out em impedimento comercial indevido. Sem dados externos autorizados, o app orienta consentir e a concessão completa fica indisponível nesta demo.

Nó 2: comparar valores exatos sem arredondamento de exibição. BAIXA se índice ≤30%, renda livre ≥600 e atraso ≤30d; MODERADA se >30% e ≤35%, mantendo os outros critérios; ALTA se >35% **ou** renda livre <600 **ou** atraso >30d. O intervalo aberto em 30% cobre 30,01%, sem lacuna entre 30 e 30,1. Renda ausente/nula/≤0 ou fonte indisponível gera DADOS_INSUFICIENTES e não aprova. MODERADA permite somente Consignado e Saque FGTS com elegibilidade sintética válida; os demais são inelegíveis. ALTA bloqueia dinheiro novo para todos os sete produtos. Em simular, a avaliação concluída responde 200 com NEGADO; ofertas ativas usam 403, e efetivações financeiras recusadas usam 422.

Nó 3: matriz de fit versionada por perfil/produto e elegibilidade. Como proposta inicial, todos os produtos elegíveis têm ALTO_FIT, exceto Pedro em Crédito Pessoal: MEDIO_FIT e alerta para comparar custo com sua reserva, sem movimentá-la automaticamente. Inexistência de vínculo/garantia sintética exigida gera SEM_FIT (simular: 200/NEGADO; oferta ativa: 403; efetivação: 422). MEDIO_FIT admite simulação segura e só contrata com ciência do alerta. Seeds tornam as sete modalidades elegíveis para isolar as demonstrações; fixtures negativas exercitam SEM_FIT.

Após os três nós, avaliar pro-forma para todo produto elegível, incluindo baixo custo/garantia. Nova parcela superior à capacidade segura gera NEGADO, mesmo para BAIXA/MODERADA e MEDIO_FIT. Ordem de precedência: validação 422 → governança 403 → dados externos 503/403 → vulnerabilidade → fit → prospectiva → aprovado/alerta. Em simular, uma avaliação financeira concluída retorna 200 com aprovada/resultado/motivos e erro=null; as negativas não permitem contratar. Efetivações financeiras recusadas retornam 422; ofertas ativas mantêm 403 por risco/fit e 422 por pro-forma. Registrar nós não percorridos como NAO_AVALIADO, nunca como PASSOU. Negativa prospectiva tem etapa própria `PRO_FORMA`, preservando os três nós originais.

`parcela_maxima_segura = max(0, min(0,35 × renda − parcelas_atuais, renda − parcelas_atuais − 600))`, com truncamento para centavos. Renda livre = renda − parcelas; reserva não substitui renda. O plano define cálculo de parcelas, arredondamento, chave canônica e versões. Nenhum endpoint aceita taxa ou nova parcela arbitrária como decisão do Banestes.

## 5. Pix e limites da demonstração

Consentimento Pix tem `habilitado_em` e `eficaz_em`. A referência de carência é 24h; a proposta de apresentação usa `modo=DEMONSTRACAO`, carência efetiva 0h e mensagem “Demonstração: carência de 24h abreviada”. Registrar parâmetro efetivo em cada evidência/retorno, sem backdating do UTC. No modo de referência/teste, antes de 24h não listar crédito; em 24h liberar se demais requisitos passarem. Revogar remove oferta de crédito imediatamente. A simplificação é submetida à aprovação EV-01/EV-03, conforme apoio; não afirmar atendimento integral à Res.603 neste modo.

Formas Pix: `SALDO` e `CREDITO`. Mostrar SALDO mesmo se insuficiente, com motivo ao confirmar. CREDITO requer oferta elegível, simulação e ciência de custos, limite não superior ao Pix e mesma avaliação prospectiva. Destinatário recebe o valor integral apenas no ledger fictício. Agendado/Saque/Troco não têm jornada própria e não aceitam oferta de crédito por chamada direta. MED/devoluções/rotativo não são implementados nesta demonstração e não se declara cobertura integral de todos os dispositivos normativos.

## 6. Requisitos não funcionais

| ID | Requisito verificável | Evidência planejada |
| --- | --- | --- |
| RNF-01 | Somente dados sintéticos; material privado e AGENTS ignorados; cópia limitada aos cinco ativos autorizados. | Varredura de arquivos versionáveis + revisão dos ativos. |
| RNF-02 | Python/FastAPI/Pydantic/Uvicorn/SQLite + HTML/CSS/JS/Chart.js; execução integral Colab, sem serviço pago obrigatório. | Smoke test do notebook limpo. |
| RNF-03 | GET / com CSS/JS/Chart.js locais inline, imagens data URI, Cache-Control: no-store; fetch e documentação sob prefixo relativo do proxy. | Inspeção HTML/headers e fluxo no proxy real. |
| RNF-04 | Evidências imutáveis por UPDATE/DELETE; UTC e cinco anos calendários; reset mantém histórico; hash reproduzível. | Testes de triggers, calendário e integridade. |
| RNF-05 | HTTP tipado, envelope em 403/404/409/422/503/500, OpenAPI 3.0; sem detalhes internos sensíveis. | Validação de contrato e JSON Schema. |
| RNF-06 | Precisão em centavos/Decimal; decisões sem float e sem arredondar percentuais antes de comparar. | Casos de fronteira, dedupe e soma de parcelas. |
| RNF-07 | Ação simulada comum com alvo ≤2s p95 em runtime Colab aquecido, conjunto de três contas e 30 amostras; medir, não prometer SLA. | Relatório de tempo frontend/backend separado. |
| RNF-08 | Escritas atômicas, idempotência em contratações/Pix/reset, isolamento de sessão/conta e revalidação concorrente. | Repetição e duas contratações concorrentes. |
| RNF-09 | Base aprovada: quadro fiel ao mockup em 1440×900 e 1920×1080, adaptação a 1280×720 e 390px. CHG-03 propõe nova referência principal em 1585×992, com três painéis e cabeçalho azul, substituindo moldura macOS/seta curva após aprovação; manter as demais resoluções, rolagem interna sem sobreposição e empilhamento responsivo. | Comparação renderizada com alvos e tolerâncias do CHG-03; referência privada não publicada. |
| RNF-10 | Teclado, foco visível, rótulos/aria-live, contraste AA de texto, alvos ≥44px no telefone; gráficos com resumo textual, redução de movimento. | Checklist UX e inspeção de acessibilidade. |
| RNF-11 | Trace e histórico por correlação; nenhuma chamada externa real, nenhum payload inventado pela UI; pure navigation não fabrica endpoint. | Comparação trace/resposta/banco. |
| RNF-12 | Seeds e testes reproduzíveis, relógio injetável nos testes, SQLite por teste; versões de regras e dependências registradas. | Suíte BDD e manifesto da execução. |
| RNF-13 | Contratos e decisões revisáveis por squads, EV pendentes não convertidas em validação. | Matriz e atas verificadas antes do aceite final. |
| RNF-14 | Escape de JSON, sem execução de conteúdo em destaque; origem única, validação estrita e nenhuma credencial bancária. | Payload com marcação HTML exibida como texto. |

## 7. Critérios BDD

Cada CA corresponde ao RF de mesmo número. As tabelas, enumerações e fronteiras citadas em um CA são parametrizações obrigatórias, não exemplos opcionais.

**CA-01 — Navegação Android.** Dado o carregamento inicial sem estado de tela; Quando abrir a página; Então ver login Banestes, punch-hole, barras transparentes e botões ◁/▢/|||; Quando usar Home, Voltar no login e multitarefa; Então abrir desktop limpo ou alternar apps sem perder conta e sem barras brancas artificiais.

**CA-02 — Troca isolada.** Dadas as três contas sintéticas; Quando usar Trocar ou Alterar conta e Entrar; Então selecionar somente dentro do Banestes, mostrar a conta escolhida mascarada e carregar apenas seus consentimentos e contratos; ofertas mantêm isolamento por conta no backend, sem caixa de notificações na interface conforme CHG-21. Entrar e Trocar têm tipografia/cor/peso idênticos.

**CA-03 — Consentimento granular.** Dada primeira entrada sem preferências; Quando ver a tela única e salvar inclusive todas desmarcadas; Então apresentar exatamente sete modalidades + checkbox Pix específico, texto amigável 602/603, persistir escolha por conta e permitir continuar sem adesão.

**CA-04 — Revogação.** Dado consentimento salvo; Quando alterar uma modalidade e desabilitar Pix via Menu → Novidades → Preferências de Ofertas; Então criar nova versão, preservar anterior, mostrar orientação pós-salvamento e aplicar revogação na próxima ação, sem repetir onboarding ao entrar novamente.

**CA-05 — Home.** Dado login concluído; Quando abrir Home, alternar olho, acessar Pix/Painel/Menu e sair; Então renderizar os elementos funcionais RF-05 com dados sintéticos, ocultar saldo sem alterá-lo e retornar ao login, sem atalhos ilustrativos/favoritos/sino/lista conforme CHG-21. Ofertas autorizadas têm mensagem transitória; somente Home pós-login tem topo azul.

**CA-06 — Menu.** Dada Home; Quando abrir Menu, pesquisar e expandir Empréstimos; Então mostrar duas Novidades com selo Novo (Painel e Preferências), a categoria Empréstimos e oito opções (Todas as opções + sete produtos), sem Conta Global ou categorias ilustrativas conforme CHG-21; topo branco com seta azul em todas as telas derivadas.

**CA-07 — Identidade no Pix.** Dada conta e chave sintética; Quando consultá-la sem confirmar recebedor; Então mostrar identificação e impedir avançar ao pagamento; Quando confirmar; Então listar SALDO e listar CREDITO apenas com autorização Pix eficaz e elegibilidade; chave desconhecida retorna 404.

**CA-08 — Execução Pix controlada.** Dados recebedor confirmado e valor positivo; Quando confirmar SALDO com fundos; Então registrar débito e recebimento fictício integral uma vez; Quando não houver fundos, faltar confirmação, faltar opt-in para CREDITO ou houver Agendado/Saque/Troco com crédito; Então recusar sem débito; em CREDITO aprovado criar contrato/parcelas e evidência. Dado modo de referência, Quando transcorrer 23h59 e depois 24h do aceite, Então esconder e depois permitir crédito se elegível; em modo demo, Então sinalizar abreviação e carência efetiva 0h.

**CA-09 — Ofertas.** Dadas as sete modalidades parametrizadas e perfis; Quando disparar com opt-in ausente, revogado, vulnerabilidade ALTA ou SEM_FIT; Então retornar 403 com motivo/árvore e nenhuma notificação; Quando autorizado/seguro com fontes consentidas e disponíveis; Então retornar 200 e uma notificação; Quando faltar autorização para avaliar fontes externas, Então retornar 403 CONSENTIMENTO_OF_AUSENTE e orientar consentimento sem notificar. Os cinco botões obrigatórios ficam fora do telefone.

**CA-10 — Consentimento externo.** Dado Painel ainda não autorizado; Quando abrir, recusar ou revogar consentimento; Então não chamar Open Finance/SCR, não exibir consolidação antiga como atual e orientar novo aceite; Quando autorizar; Então iniciar três fontes e registrar versão/escopo, sem usar API bancária real.

**CA-11 — Medallion e qualidade.** Dado contrato externo sobreposto em OF e SCR; Quando consolidar; Então gravar três origens Bronze, manter chave canônica única por competência na Silver e somar contrato uma vez em Gold, preservando atraso máximo e linhagem de ambas as fontes; Quando fonte essencial falhar; Então não publicar Gold completo nem aprovar crédito, retornar 503 e manter versão anterior marcada desatualizada.

**CA-12 — Reuso semântico.** Dada mesma execução de dados e regras; Quando App, Risco e CRM consultarem capacidade e catálogo; Então obter mesmas seis métricas, unidade/fórmula/versão/dono e identificação do consumidor; consumidor desconhecido retorna 422, e catálogo estático não é interpretado como conta.

**CA-13 — Painel visual.** Dadas três contas com seis competências históricas sintéticas; Quando abrir Painel; Então apresentar totais iniciais da seção 2, série mensal, projeção identificada, composição por instituição e lista de contratos reconciliáveis com Gold; gráfico tem alternativa textual e nenhum valor duplicado.

**CA-14 — Árvore.** Dado produto de cada uma das sete modalidades; Quando avaliar oferta/crédito; Então ordenar nós 1/2/3 e pro-forma, exibir status textual/ícone, entrada, regra/versão e razão; primeira falha impede aprovação e nós não executados aparecem NAO_AVALIADO; oferta opt-out não impede crédito voluntário seguro com dados autorizados.

**CA-15 — Fronteiras de política.** Dadas fixtures com renda/parcelas exatas; Quando índice for 30%, 30,01%, 35% e >35%, residual 600 e 599,99, atraso 30 e 31 dias; Então classificar respectivamente pelos limites da seção 4 sem lacunas; MODERADA só admite Consignado/FGTS elegíveis; renda zero/ausente impede decisão; GET regras mostra parâmetros versionados em SQLite.

**CA-16 — Prospectiva.** Dado Pedro com renda 8.000 e parcela atual 320; Quando nova parcela calculada superar 2.480; Então responder 200 com aprovada=false, resultado=NEGADO e motivo PRO_FORMA_EXCEDE_CAPACIDADE, manter dívida sem alteração e mostrar antes 4%, depois >35%, residual e parcela_maxima_segura=2.480; Quando parcela for exatamente o máximo; Então não bloquear por percentual, sem dispensar outros nós. Fixture de renda 800/parcela atual 100 permite no máximo 100 por mínimo existencial.

**CA-17 — Crédito completo.** Dada Mariana com consentimento externo e produto elegível em cada modalidade; Quando simular valor seguro, confirmar ciência de custos e contratar; Então produzir contrato com cronograma, total de parcelas reconciliado, saldo/Gold atualizados e consulta das parcelas; Dado Pedro em Pessoal, Quando simular seguro, Então MEDIO_FIT informa alerta e exige ciência para contratar; produto inelegível produz SEM_FIT em uma avaliação 200/NEGADO; tentativa de efetivar uma simulação negada persistida retorna 422.

**CA-18 — Revalidação e repetição.** Dada simulação aprovada com validade 10min; Quando expirar, trocar conta, mudar regras/dados ou repetir contratação; Então rejeitar contexto inválido, reavaliar risco atual e evitar contrato duplicado; mesma Idempotency-Key/corpo retorna resultado original, chave com outro corpo retorna 409; duas contratações simultâneas não usam a mesma margem sem revalidar.

**CA-19 — Sicoob.** Dada Mariana selecionada; Quando alternar para Sicoob e contratar R$24.000 em 12 parcelas com taxa demo 0%; Então registrar parcela 2.000 na instituição externa, uma única dívida canônica exposta em OF e SCR, evidência/origem API EXTERNA e função única na tela Sicoob.

**CA-20 — Bloqueio dinâmico.** Dado seed Mariana, sem outras contratações; Quando realizar CA-19 e retornar ao Banestes; Então atualizar parcelas de 600 para 2.600, índice de 10% para 43,333…%, flag ALTA, dívida total de 9.000 para 33.000 e negar crédito novo: simulação 200/NEGADO, efetivação financeira 422; incluir eventual parcela Banestes contratada antes no cenário de apresentação, sem perder sincronismo nem duplicar dívida Sicoob.

**CA-21 — Retenção e integridade.** Dadas ações de consentir/revogar, consultar fonte/painel, oferecer/negar, simular/contratar/recusar e confirmar Pix; Quando consultar auditoria; Então encontrar cada ação com UUID/correlação/UTC/retencao_ate/SHA-256/política e reproduzir hash; UPDATE/DELETE falham; 29/02 +5 anos resulta 28/02; reset mantém registros e erros regulatórios também têm evidência.

**CA-22 — Raio-X.** Dado clique que chama API; Quando concluir com 200/201/403/422/503; Então método/URL/origem/status/tempo e JSON correspondem à chamada real, Request/Response usam cabeçalho claro e corpo #242f3f, resposta mostra retenção, Rastro tem os três cards e histórico permite selecionar eventos internos/externos; payload HTML é texto inerte.

**CA-23 — Fluxograma.** Dado painel oculto; Quando iniciar integração OF/SCR/Sicoob; Então abrir automaticamente ao lado do Raio-X dentro do quadro, destacar blocos conforme eventos reais e vincular árvore/auditoria à mesma correlação; Quando não houver motor no fluxo (mera consulta), Então marcar nós NAO_APLICAVEL; falha de fonte aparece BLOQUEADO, sem animação de sucesso falsa.

**CA-24 — Ferramentas/reset.** Dada sessão com empréstimo e auditoria; Quando abrir cada uma das seis ferramentas e resetar com confirmação de interface; Então mostrar conteúdo correto, criar nova sessão com seeds/consentimentos iniciais/login e manter evidências e dados históricos da sessão anterior acessíveis por filtro; repetir a mesma requisição não cria dois resets.

**CA-25 — Interoperabilidade.** Dados endpoints internos, três provedores simulados e erros Pydantic; Quando consumir contratos, consultar /docs e validar /openapi.json; Então encontrar envelope comum, schemas tipados OpenAPI 3.0 e correlação consistente, erros sem stack trace e adaptação de nomenclaturas sem mudar frontend; navegação local não inventa requisição.

**CA-26 — Colab.** Dado runtime limpo e URL/ref reais configurados; Quando executar quatro células principais; Então instalar versões registradas, inicializar/reabrir SQLite, servir porta 8000 via thread e abrir pela API Colab; GET / usa no-store/inline/base64 e fetch relativo, incluindo gráficos; reiniciar servidor não duplica thread, persistir/restaurar Drive conserva auditoria; opcionais túnel/testes não são necessários ao caminho padrão.

**CA-27 — Governança.** Dados matriz/atas ainda com placeholders; Quando revisar a entrega; Então EV-01…EV-06 continuam pendentes e não há alegação de “De acordo”; Quando provas reais forem fornecidas, Então ligar orientação, requisito, impacto e evidência com acesso apropriado aos avaliadores antes de declarar aceite de negócio.

**CA-28 — Rastreabilidade de teste.** Dados todos os RF/RNF/CA aprovados; Quando executar a suíte; Então cada CA tem teste(s) identificado(s), ramificações são parametrizadas para sete produtos/três perfis e casos negativos/fronteiras, e verificação visual é registrada separadamente sem substituir asserções de negócio por screenshots.

**CA-29 — Documentação contextual (CHG-02 aprovado).** Dada uma chamada interna ou externa real selecionada no Raio-X ou histórico; Quando acionar seu endpoint; Então abrir documentação da mesma operação com contratos e regras aplicáveis, distinguir a decisão capturada e permitir acesso ao OpenAPI correspondente sem executar a operação. Tratar ausência/falha do schema, templates, teclado, conteúdo inerte e proxy conforme CHG02-CA-01…04/08…10.

**CA-30 — JSON ampliado (CHG-02 aprovado).** Dado Request ou Response de uma chamada selecionada, inclusive erro e conteúdo extenso; Quando ampliar; Então exibir todos os campos e valores em modal responsivo quase em tela inteira, com contexto, foco/fechamento acessíveis, quebra visual de linhas e snapshot estável, permitindo alcançar o último campo por rolagem quando necessário. Verificar CHG02-CA-05…10; não prometer ausência de rolagem para JSON arbitrariamente grande.

**CA-31 — Redesign da página (CHG-03 aprovado).** Dada a referência local `novo-layout.png`, inspecionada em 1585×992; Quando o incremento for aprovado e a página redesenhada; Então sua composição, proporções, cores, ícones e hierarquia devem seguir CHG03-CA-01…10, preservando funções anteriores, responsividade, acessibilidade e execução inline no Colab. A aparência não pode substituir estados reais por valores da imagem. O gate deste incremento é independente das aprovações anteriores.

**CA-32 — Composição v2 (CHG-04 aprovado).** Dada a referência `novo-layout-v2.png`; Quando aprovar e aplicar o incremento; Então o fluxo deve ocupar a coluna central e o Raio-X a coluna direita mais larga, com DOM/teclado coerentes, layout adaptável e comportamentos anteriores preservados, conforme CHG04-CA-01…06. O gate desta proposta é independente dos incrementos anteriores.

**CA-33 — Etapas participantes (CHG-04 aprovado).** Dada uma ação local, HTTP, cache ou recusa; Quando atualizar o fluxo; Então mostrar somente etapas comprovadamente participantes da interação selecionada, sem placeholders, nós não avaliados ou callbacks antigos, conforme CHG04-CA-07/09.

**CA-34 — Efeito em cadeia (CHG-04 aprovado).** Dada uma sequência participante; Quando apresentá-la; Então revelar primeiro card imediatamente e seguintes a cada 120ms sem atrasar negócio, cancelar sequência anterior em nova ação e respeitar movimento reduzido, conforme CHG04-CA-08/09/10.

## 8. Condições para aprovação

### CHG-06 — RF-36/37, RNF-15 e CA-36/37 (aprovado)

Correção de nomenclatura de RF-36/T-71 confirmada pelo usuário com “exatamente”: repositórios usam nomes em português por intenção, distinguindo busca única, lista, projeção/agregação e escrita, como `buscar_conta_por_sessao_e_id` e `listar_contas_da_sessao`. Sem alteração funcional, de SQL ou de contratos; detalhamento no CHG-06.

[CHG-06](changes/CHG-06-refatoracao-modular-e-organizacao-assets.md): RF-36 separa factory, routers HTTP, schemas, serviços, repositórios, integrações e renderização; RF-37 organiza HTML/CSS/JS/imagens/fontes/vendor em diretórios próprios. RNF-15 exige equivalência verificável e isolamento por aplicação, sem alteração de DDL ou dependências. CA-36 reúne CHG06-CA-01…04/08; CA-37, CHG06-CA-05…08. Preservar todos os comportamentos aprovados, inclusive RF-35, URLs/status/envelopes/operationIds, dados, auditoria, layout v2 e inline/proxy do Colab. T-69 concluída pela autorização explícita “refatore” em 24/12/2026 antes do código; não autoriza remodelar o banco.

### CHG-05 — RF-35 / CA-35 (aprovado)

[CHG-05](changes/CHG-05-inicializacao-sem-auditoria-regulatoria.md), aprovado explicitamente por “aprovo” em 24/12/2026 antes do código: abertura/recarregamento do login e consultas técnicas de contas/regras sem evidência regulatória, inclusive nos erros dessas operações. Classificação no servidor; envelope com auditoria não aplicável/não registrada, sem excluir evidências históricas ou reclassificar demais ações de domínio. Seis BDD CHG05-CA-01…06 constituem CA-35. A correção de clareza de RF-33 solicitada por “Corrija” identifica APP como **Origem · App bancário** e mostra a ação local no título seguinte; não altera auditoria.


Revisar especialmente: política de crédito voluntário distinta de oferta ativa; limiares demonstrativos; carência Pix abreviada; persistência lógica de cinco anos; e pendências EV-01…EV-06. A aprovação desta proposta autoriza construir o escopo descrito, sem equivaler à validação regulatória final. Tarefas, DDL e APIs estão detalhados nos documentos seguintes.

## Resultado local do CHG-06

Refatoração autorizada por “refatore” e concluída conforme RF-36/37, RNF-15 e CA-36/37: 90 testes aprovados, zero falhas/pulos em 253,19s; contrato OpenAPI completo idêntico ao CHG-05 e DDL/recursos preservados. Estrutura vigente em [app/README.md](../app/README.md), substituindo caminhos internos históricos deste documento. [Evidências e limites](../validation/chg06.md). Sem commit/push; Constituição intacta.

## Aprovação registrada

Em 25/12/2026, o usuário respondeu “aprovo” ao CHG-13. Implementação local autorizada, sem commit/push. Constituição preservada.

## CHG-13 — fechamento local

T-120…T-129 concluídas após aprovação explícita. **155 testes distintos aprovados no consolidado**, incluindo53 rechecagens e12 BDD finais;64 páginas PDF A3 paisagem renderizadas/inspecionadas. [Evidências](../validation/chg13.md). Constituição/DDL preservados. Sem commit/push; Colab real e evidências das áreas não revalidados.
