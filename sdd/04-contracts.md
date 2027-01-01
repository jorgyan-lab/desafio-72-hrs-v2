# Contratos REST e interoperabilidade

## CHG-72 — Conta Corrente padrão nos contratos e 24 tabelas na topologia (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Escopo e dois BDD](changes/CHG-72-remover-tipos-contas-conta-corrente-padrao.md) · [Validação](../validation/chg72.md). Preserva os **45 caminhos / 47 operações** OpenAPI 3.0.3 com `tipo_conta: "CORRENTE"` padrão nos DTOs de conta; atualiza o schema SQLite e `GET /api/v1/observabilidade/topologia` para **24 tabelas** (sem `tipos_contas`).

## CHG-71 — Preservação dos contratos na simplificação visual da Sequência ao vivo (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Escopo e BDD](changes/CHG-71-simplificar-diagrama-apenas-apis-sem-legendas.md) · [Validação](../validation/chg71.md). Nenhuma alteração nos contratos REST (**45 caminhos / 47 operações** OpenAPI 3.0.3) nem no schema SQLite (**25 tabelas**).

## CHG-70 — Preservação dos contratos ao remover queries SQL da UI do Diagrama (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Escopo e BDD](changes/CHG-70-remover-queries-sql-do-diagrama.md) · [Validação](../validation/chg70.md). Nenhuma alteração nos contratos REST (**45 caminhos / 47 operações** OpenAPI 3.0.3) nem no schema SQLite (**25 tabelas**).

## CHG-69 — Topologia completa e trilha SQL por chamada no Trace (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Escopo e critérios de aceite](changes/CHG-69-diagrama-endpoints-banco.md) · [Validação](../validation/chg69.md). Acrescenta 1 rota técnica de observabilidade (`GET /api/v1/observabilidade/topologia` → **45 caminhos / 47 operações** OpenAPI 3.0.3) e enriquece retrocompativelmente cada evento de `GET /api/v1/observabilidade/interacoes/{interacao_id}/chamadas` com `operacoes_banco` e `tabelas_tocadas`, preservando integralmente os contratos de negócio e as **25 tabelas** SQLite.

## CHG-68 — PoC Isolada de Microsserviços por Squad (portas `8000..8005`) (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-68-poc-microsservicos-5-squads-portas-colab.md) · [Validação](../validation/chg68.md). Preservados integralmente os **44 caminhos / 46 operações** OpenAPI 3.0.3 e **25 tabelas** do simulador principal (`app/`), com contratos independentes no pacote isolado `poc_microsservicos/` (portas `8001..8005` + Gateway `:8000`).

## CHG-67 — Preservação dos contratos na seleção prévia de cliente do Simulador Web (aprovado, implementado e publicado)

[Escopo e BDD](changes/CHG-67-tela-selecao-cliente-agencia-web.md) · [Validação](../validation/chg67.md). Nenhuma alteração nos contratos REST (**44 caminhos / 46 operações** OpenAPI 3.0.3) ou banco (**25 tabelas**).

## CHG-66 — Reuso integral dos contratos existentes pelo Simulador Web (Agência) (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-66-simulador-web-tecnico-bancario.md) · [Validação](../validation/chg66.md). Nenhuma rota nova criada (**44 caminhos / 46 operações** OpenAPI 3.0.3 e **25 tabelas** SQLite preservados); o Simulador Web consome os contratos existentes com `consumidor=REDE_AGENCIAS_WEB` (Painel 601) e `canal=AGENCIA` (Orquestrador 602).

## CHG-65 — Preservação dos contratos no alinhamento às diretrizes do FastAPI 0.168 (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-65-alinhamento-boas-praticas-fastapi.md) · [Validação](../validation/chg65.md). Preserva integralmente os **44 caminhos / 46 operações** OpenAPI 3.0.3 e as **25 tabelas** SQLite, com proteção `max_body_size=1_048_576` (`HTTP 413` acima de 1 MB).

## CHG-64 — Preservação dos contratos na limpeza da Home e ajuste do selo Consolidado (aprovado, implementado e publicado)

[Escopo e BDD](changes/CHG-64-limpeza-home-e-badge-consolidado-detalhamento.md) · [Validação](../validation/chg64.md). Nenhuma alteração de rotas (**44 caminhos / 46 operações** OpenAPI 3.0.3) ou banco (**25 tabelas**).

## CHG-63 — Preservação dos contratos na correção visual dos radios do Pix (aprovado, implementado e publicado)

[Escopo e BDD](changes/CHG-63-tamanho-radio-forma-pagamento-pix.md) · [Validação](../validation/chg63.md). Nenhuma alteração de rotas (**44 caminhos / 46 operações** OpenAPI 3.0.3) ou banco (**25 tabelas**).

## CHG-62 — Catálogo enxuto em `GET /api/v1/modalidades-emprestimo` (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-62-exibir-apenas-modalidades-implementadas-em-emprestimos.md) · [Validação](../validation/chg62.md). Preserva os **44 caminhos / 46 operações** OpenAPI 3.0.3 e as **25 tabelas** SQLite, retornando em `GET /api/v1/modalidades-emprestimo` exclusivamente as 2 modalidades implementadas (`FINANCIAMENTO_VEICULOS_BENS` e `SAQUE_FGTS`).

## CHG-61 — Preservação dos contratos no ajuste visual do card Simulador (aprovado, implementado e publicado)

[Escopo e BDD](changes/CHG-61-ajuste-card-simulador-botao-renegociacao.md) · [Validação](../validation/chg61.md). Nenhuma alteração de rotas (**44 caminhos / 46 operações** OpenAPI 3.0.3) ou banco (**25 tabelas**).

## CHG-60 — Preservação dos contratos nos entregáveis executivos (CSV Google Sheets e Pitch 10 min) (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-60-entregaveis-executivos-sheets-e-pitch-10min.md) · [Validação](../validation/chg60.md). Nenhuma alteração nos contratos REST (**44 caminhos / 46 operações** OpenAPI 3.0.3) nem nas **25 tabelas** SQLite; o exportador `tools/export_google_sheets.py` consome exclusivamente os contratos públicos já validados para materializar as evidências em CSV.

## CHG-59 — Contratos de simulação e contratação de Financiamento de Veículos/Bens (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-59-modalidade-financiamento-veiculos-bens.md) · [Validação](../validation/chg59.md). Acrescentadas 2 rotas no `APIRouter` de `app/modalidades/financiamento_veiculos.py` (**44 caminhos / 46 operações** OpenAPI 3.0.3): `POST /api/v1/clientes/{id_cliente}/financiamento-veiculos/simular` e `POST /api/v1/clientes/{id_cliente}/financiamento-veiculos/contratar`.

## CHG-58 — Preservação dos contratos no ajuste visual do popup "Resetar Demo" (aprovado, implementado e publicado)

[Escopo e BDD](changes/CHG-58-largura-compacta-popup-reset.md) · [Validação](../validation/chg58.md). Nenhuma alteração de rotas (42 caminhos / 44 operações) ou banco (25 tabelas).

## CHG-57 — Contratos de consulta e devolução de Pix-Crédito com SPI/Bacen (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-57-devolucao-estorno-pix-credito-res603.md) · [Validação](../validation/chg57.md). Acrescentadas 3 rotas (**42 caminhos / 44 operações** OpenAPI 3.0.3): `POST /external/spi/v1/pix/devolucoes` (`EXTERNA_BACEN_SPI`), `GET /api/v1/clientes/{id_cliente}/pix-credito` e `POST /api/v1/pix/devolucoes`.

## CHG-56 — Contratos do Motor Orquestrador de Ofertas, Suitability, Notificações e Auditoria (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-56-orquestrador-ofertas-suitability-renegociacao-e-sino.md) · [Validação](../validation/chg56.md). Acrescentadas 4 rotas (**39 caminhos / 41 operações** OpenAPI 3.0.3): `POST /api/v1/capacidades/suitability/{id_cliente}/avaliar`, `POST /api/v1/ofertas/disparar`, `GET /api/v1/clientes/{id_cliente}/notificacoes-ofertas` e `GET /api/v1/ofertas/auditoria`.

## CHG-55 — Preservação dos contratos na documentação inline de `app/modalidades/` (aprovado, implementado e publicado)

[Escopo e BDD](changes/CHG-55-comentarios-didaticos-em-modalidades.md) · [Validação](../validation/chg55.md). Nenhuma alteração de rotas (35 caminhos / 37 operações) ou banco (22 tabelas).

## CHG-54 — Preservação dos contratos na modularização `app/modalidades/` (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-54-arquitetura-modular-modalidades-para-devs.md) · [Validação](../validation/chg54.md). Preservados integralmente os **35 caminhos / 37 operações** OpenAPI 3.0.3 e as 22 tabelas SQLite, movendo as rotas do Saque FGTS para `app/modalidades/saque_fgts.py` e preparando o registro modular via `APIRouter` para as 6 modalidades restantes.

## CHG-53 — Rotas técnicas de relógio simulado e bloqueio `CARENCIA_24H_ATIVA` (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-53-carencia-24h-pix-credito-e-relogio-simulado.md) · [Validação](../validation/chg53.md). Acrescentadas 2 rotas técnicas (**35 caminhos / 37 operações** OpenAPI 3.0.3): `GET /api/v1/demo/relogio` e `POST /api/v1/demo/relogio/avancar`, adicionados `credito_no_pix_em_carencia`/`credito_no_pix_liberado`/`carencia_ate` nos retornos de preferências e consulta Pix, e imposto `HTTP 403 CARENCIA_24H_ATIVA` antes do fim das 24h.

## CHG-52 — Preservação dos contratos com link opcional do Confluence em Opções (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-52-link-documentacao-confluence-em-opcoes.md) · [Validação](../validation/chg52.md). Preservados integralmente os **33 caminhos / 35 operações** OpenAPI 3.0.3 e as 22 tabelas; nenhuma rota nova foi adicionada e a URL do Confluence é injetada apenas em tempo de execução via `BANESTES_CONFLUENCE_URL`.

## CHG-51 — GZip e preservação dos contratos no túnel Cloudflare HTTP/2 (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-51-otimizacao-payload-html-e-http2-cloudflare.md) · [Validação](../validation/chg51.md). Preservados integralmente os **33 caminhos / 35 operações** OpenAPI 3.0.3 e as 22 tabelas, habilitando compressão HTTP padrão (`GZipMiddleware`) e `GET /` leve (`372 KB` gzip) para carregamento rápido via Cloudflare.

## CHG-50 — Preservação dos contratos na publicação Colab + Cloudflare (aprovado, implementado e publicado)

[Escopo e critérios de aceite](changes/CHG-50-publicacao-colab-e-tunel-cloudflare.md) · [Validação](../validation/chg50.md). Preservados integralmente os **33 caminhos / 35 operações** OpenAPI 3.0.3 e as 22 tabelas, expondo o aplicativo e `/docs` também via URL pública temporária Cloudflare.

## CHG-49 — Contratos de simulação, contratação e bloqueio externo do Saque FGTS (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-49-modalidade-saque-fgts-simular-e-contratar.md) · [Validação](../validation/chg49.md). Acrescentadas 3 rotas (**33 caminhos / 35 operações** OpenAPI 3.0.3): `POST /external/caixa/v1/fgts/{id}/bloquear` (`↗ EXTERNO · Caixa`), `POST /api/v1/clientes/{id}/saque-fgts/simular` e `POST /api/v1/clientes/{id}/saque-fgts/contratar`.

## CHG-48 — Simulador reutilizável de custos e comprometimento do Painel de Dívidas (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-48-simulador-custos-comprometimento-e-alertas-painel.md) · [Validação](../validation/chg48.md). Acrescentada `POST /api/v1/capacidades/painel-dividas/{id_cliente}/simular` (**30 caminhos / 32 operações** OpenAPI 3.0.3), retornando custos, comprometimento antes→depois, capacidade residual, `parcela_maxima_segura`, série `evolucao_futura` (6 meses), `alertas_risco` (Art. 7º) e `auditoria` (5 anos).

## CHG-47 — Preservação dos contratos técnicos no Raio-X com UI limpa ao cliente (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-47-linguagem-amigavel-cliente-painel-e-modais.md) · [Validação](../validation/chg47.md). Preservados integralmente os **29 caminhos / 31 operações** OpenAPI 3.0.3, as 22 tabelas e todos os campos técnicos (`arquitetura_dados`, `auditoria`, `versao_termo`, `retencao_ate`, `hash_sha256`) no Raio-X da API.

## CHG-46 — Consumo self-service da capacidade do Painel de Dívidas pela UI (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-46-tela-self-service-painel-dividas-e-graficos.md) · [Validação](../validation/chg46.md). Preservados integralmente os **29 caminhos / 31 operações** OpenAPI 3.0.3 e 22 tabelas; o app consome `GET /api/v1/capacidades/painel-dividas/{id}?consumidor=APP_PF_BANESTES`, `POST /api/v1/clientes/{id}/autorizacoes-externas` e `GET /api/v1/capacidades/painel-dividas/{id}/evolucao` sob demanda.

## CHG-45 — APIs externas Open Finance/SCR e capacidade reutilizável do Painel de Dívidas (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-45-painel-dividas-open-finance-scr-medallion.md) · [Validação](../validation/chg45.md). Acrescentadas 4 rotas (**29 caminhos / 31 operações** OpenAPI 3.0.3): `GET /external/open-finance/v1/obrigacoes/{id}`, `GET /external/scr/v1/carteira/{id}`, `GET /api/v1/capacidades/painel-dividas/{id}` (com `consumidor`, `modalidade`, `instituicao`, bloco `arquitetura_dados` e `auditoria`) e `GET /api/v1/capacidades/painel-dividas/{id}/evolucao`.

## CHG-44 — `GET /clientes/{id}/contas` sob demanda no popup de Minhas Contas (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-44-atalhos-home-olho-svg-painel-dividas-e-popup-contas.md) · [Validação](../validation/chg44.md). Preservados **25 caminhos / 27 operações** OpenAPI 3.0.3 e 16 tabelas; `POST /api/v1/sessao/entrar` deixou de pré-carregar `GET /api/v1/clientes/{id}/contas`, retornando `conta_selecionada` (`nullable`), e o app chama `GET /api/v1/clientes/{id}/contas` sob demanda ao abrir o popup **Minhas contas**.

## CHG-43 — Encadeamento HTTP de `/sessao/entrar` para `/preferencias-ofertas` e vigência no JSON (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-43-titulo-e-chamada-preferencias-na-entrada.md) · [Validação](../validation/chg43.md). Preservados **25 caminhos / 27 operações** OpenAPI 3.0.3 e 16 tabelas; `POST /api/v1/sessao/entrar` chama `GET /api/v1/clientes/{id}/preferencias-ofertas` via HTTP loopback real, retornando `data_referencia: "2027-07-01"` e `vigencia_resolucoes`.

## CHG-42 — Preferências de ofertas (Res. 602/603) e Pix com cartão condicional (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-42-consentimento-ofertas-602-603-e-pix-credito.md) · [Validação](../validation/chg42.md). Acrescentadas `GET/POST /api/v1/clientes/{id_cliente}/preferencias-ofertas` (**25 caminhos / 27 operações** OpenAPI 3.0.3), enriquecidas `POST /api/v1/sessao/entrar` e `POST /api/v1/pix/consultas` com sinalizadores de consentimento e adicionado `forma_pagamento` (`SALDO_CONTA` padrão | `CARTAO_CREDITO`) em `POST /api/v1/pix/transferencias` com bloqueio `HTTP 403` (`CREDITO_NO_PIX_NAO_AUTORIZADO`) sem consentimento ativo.

## CHG-41 — Autorizações externas e elegibilidade sob demanda por modalidade (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-41-autorizacao-servicos-externos-e-elegibilidade-sob-demanda.md) · [Validação](../validation/chg41.md). Substituída `GET /api/v1/clientes/{id_cliente}/modalidades-emprestimo` por `GET /api/v1/modalidades-emprestimo` e `GET /api/v1/clientes/{id_cliente}/modalidades-emprestimo/{codigo}/elegibilidade`, e adicionadas `GET/POST /api/v1/clientes/{id_cliente}/autorizacoes-externas` e `POST /api/v1/clientes/{id_cliente}/autorizacoes-externas/{servico_externo}/revogar` (**24 caminhos / 25 operações** OpenAPI 3.0.3). `/fgts` e `/restituicao-ir` retornam `HTTP 403` (`AUTORIZACAO_EXTERNA_NECESSARIA`) sem autorização ativa.

## CHG-40 — Consulta de Restituição IR (Receita Federal) e critérios de Antecipação (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-40-antecipacao-credito-salario-e-receita-ir.md) · [Validação](../validation/chg40.md). Acrescentadas `GET /api/v1/clientes/{id_cliente}/restituicao-ir` (interna) e `GET /external/receita/v1/irpf/{id_cliente}` (externa simulada, `origem_api: "EXTERNA_RECEITA_FEDERAL"`, `entidade_externa: "Receita Federal"`), totalizando **21 operações** OpenAPI 3.0.3, com detalhamento de elegibilidade de 13º e IR na modalidade `ANTECIPACAO_CREDITO`.

## CHG-39 — Consumo sob demanda de `/emprestimos` (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-39-carregar-meus-contratos-sob-demanda.md) · [Validação](../validation/chg39.md). Preserva integralmente as **19 operações** OpenAPI 3.0.3 e seus envelopes; o cliente web chama `GET /api/v1/clientes/{id_cliente}/emprestimos` sob demanda ao clicar em **Meus contratos**, em vez de pré-carregar ao abrir **Empréstimos**.

## CHG-38 — Consulta de modalidades de empréstimo por perfil (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-38-listar-modalidades-emprestimo-por-perfil.md) · [Validação](../validation/chg38.md). Acrescentada `GET /api/v1/clientes/{id_cliente}/modalidades-emprestimo` (**19 operações** no OpenAPI 3.0.3), que consulta `dados-profissionais` e `fgts` (→ `/external/caixa/v1/fgts/{id_cliente}`) via HTTP loopback e retorna `dados.itens` com as 7 modalidades e seus sinalizadores `elegivel`, `condicao_diferenciada` e `motivo_indisponibilidade`.

## CHG-37 — Rota externa simulada da Caixa (FGTS) e `meta.origem_api` (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-37-endpoint-externo-fgts-e-destaque-fluxo.md) · [Validação](../validation/chg37.md). Acrescentada `GET /external/caixa/v1/fgts/{id_cliente}` (**18 operações** no OpenAPI 3.0.3), chamada via HTTP loopback por `GET /api/v1/clientes/{id_cliente}/fgts`, com os campos técnicos `origem_api` (`INTERNA` ou `EXTERNA_*`) e `entidade_externa` (`"Caixa"`, `"Bacen"`, etc., quando externa) em `meta`.

## CHG-36 — Consultas de dados profissionais e saldo FGTS (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-36-dados-profissionais-e-saldo-fgts.md) · [Validação](../validation/chg36.md). Acrescentadas `GET /api/v1/clientes/{id_cliente}/dados-profissionais` e `GET /api/v1/clientes/{id_cliente}/fgts` (**17 operações**: 14 de negócio + 3 técnicas) e incluídos `dados_profissionais` e `saldo_fgts` (`nullable`) em `GET /api/v1/clientes/{id_cliente}`. Valores monetários em string decimal de reais com duas casas; isolamento por `X-Cliente-ID` (`403`).

## CHG-35 — Simplificação do retorno de `/api/v1/saude` (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-35-simplificar-versionamento-e-schema-extensivel.md) · [Validação](../validation/chg35.md). Mantém as **15 operações** e o envelope padrão; `GET /api/v1/saude` retorna `dados: {"status": "ok", "versao": "1.0"}` em substituição ao campo `modelo: "BASICO_1"`.

## CHG-34 — Catálogo de chaves Pix dos três usuários (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-34-chave-pix-para-os-tres-usuarios.md) · [Validação](../validation/chg34.md). Preserva as **15 operações** e os envelopes padrão. Reconhece `pedro.demo@example.invalid` (conta 4, Pedro Poupador) nas consultas/transferências Pix e na captura não mascarada de `safe_body`, viabilizando envio entre quaisquer dois dos três clientes fictícios.

## CHG-33 — Regra de mesmo titular no Pix (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-33-bloquear-pix-para-mesmo-titular.md) · [Validação](../validation/chg33.md). Preserva as **15 operações** e o envelope padrão. Retorna `HTTP 422` com `erro.codigo = "MESMO_TITULAR"` em `POST /api/v1/pix/consultas` e `POST /api/v1/pix/transferencias` sempre que a chave ou conta de destino pertencer ao mesmo `id_cliente` informado em `X-Cliente-ID` (mesma conta ou outra conta do próprio titular).

## CHG-32 — Remoção das rotas de depósito e saque (aprovado e implementado localmente)

[Escopo e critérios de aceite](changes/CHG-32-remover-saque-e-deposito.md) · [Validação](../validation/chg32.md). Retiradas do inventário fechado as rotas `POST /api/v1/contas/{id_conta}/depositos` e `POST /api/v1/contas/{id_conta}/saques` e o DTO `Movement`, reduzindo o contrato REST para **15 operações** (12 de negócio + 3 técnicas) em OpenAPI 3.0.3. Requisições às rotas removidas retornam `HTTP 404` no envelope padrão `{dados, erro, meta}`. Demais 15 rotas, envelopes e encadeamentos HTTP loopback preservados.

## CHG-31 — Perfis demonstrativos aprovados

[Dados de exemplo e critérios](changes/CHG-31-perfis-demonstrativos.md). Preservar as 17 rotas e seus formatos. As consultas existentes mostram os nomes dos três perfis, os saldos e as situações de contratos e parcelas. Para o poupador, `GET /api/v1/clientes/3/emprestimos` devolve 200 com `dados.itens: []`. Nenhuma consulta de crédito adicional na entrada.

## CHG-30 — Contratos propostos para a base simples

**Contratos aprovados explicitamente pelo usuário antes do código.** [Escopo e BDD](changes/CHG-30-nucleo-bancario-simples.md). Inventário fechado: **14 operações de negócio + três técnicas**. Sem alias de compatibilidade para os endpoints legados que saem. Não criar CRUD de endereço/agência/tipo de conta nem rotas paralelas de contexto/efetivação. As definições anteriores deste documento ficam históricas para a fase simples após aprovação.

| Método e rota | Entrada / finalidade | Saída em `dados` / sucesso |
| --- | --- | --- |
| GET `/api/v1/clientes` | Lista do seletor, sem filtro livre | `itens` de id/nome/status fictícios /200 |
| GET `/api/v1/clientes/{id_cliente}` | Consulta de cadastro fictício | Dados do cliente, incluindo endereço /200 |
| GET `/api/v1/clientes/{id_cliente}/contas` | Contas do titular, inclusive lista vazia | `itens` de contas com agência/tipo/saldo /200 |
| POST `/api/v1/sessao/entrar` | `{id_cliente, id_conta?}`; seleção demonstrativa | `{cliente, contas, id_conta_selecionada}` (nullable) /200 |
| GET `/api/v1/contas/{id_conta}` | Dados/saldo da conta selecionada | Conta com titular/agência/tipo/saldo/limite/status /200 |
| GET `/api/v1/contas/{id_conta}/extrato` | `limite=50`, inteiro de 1 a 100 | `{id_conta, saldo_atual, itens}` ordenados por data/id decrescentes /200 |
| POST `/api/v1/contas/{id_conta}/depositos` | `{valor}` | `{transacao, saldo_atual}` /201 |
| POST `/api/v1/contas/{id_conta}/saques` | `{valor}`; saldo próprio suficiente | `{transacao, saldo_atual}` /201 |
| GET `/api/v1/contas/{id_conta}/chaves-pix` | Chaves da conta selecionada | `itens` /200 |
| POST `/api/v1/pix/consultas` | `{chave_pix}`; chave sintética conhecida | `{id_chave_pix, id_conta_destino, destinatario, ativa}` /200 |
| POST `/api/v1/pix/transferencias` | `{id_conta_origem, chave_pix_destino, id_conta_destino_confirmada, valor, confirmo_destinatario:true}` | `{codigo_e2e_pix, debito, credito, saldo_origem}` /201 |
| GET `/api/v1/clientes/{id_cliente}/cartoes` | Consulta de limites, sem compra/fatura | `itens` de cartão com últimos dígitos/limites/status /200 |
| GET `/api/v1/clientes/{id_cliente}/emprestimos` | Contratos existentes do cliente | `itens`, com destino nullable e taxa /200 |
| GET `/api/v1/emprestimos/{id_emprestimo}/parcelas` | Cronograma existente do titular selecionado | `{id_emprestimo, itens}` /200 |
| GET `/api/v1/saude` | Prontidão técnica | `{status:"ok", modelo:"BASICO_1"}` /200 |
| POST `/api/v1/demo/reset` | `{confirmar:true}`; base simples já criada | `{reiniciado:true}` /200 |
| GET `/api/v1/observabilidade/interacoes/{interacao_id}/chamadas` | `apos_cursor=0`; polling técnico em memória | `{itens, proximo_cursor, finalizada}` /200 |

IDs de cadastro são inteiros positivos; interação/correlação/chamada usam UUID técnicos em memória. `X-Cliente-ID` identifica o cliente selecionado para consultas/operações e deve corresponder ao titular; entrada estabelece o novo contexto. Isso é isolamento da demo, **não autenticação de produção**. Lista de clientes e seleção não exigem conta; cliente sem conta conserva acesso a seus produtos. Descrições bancárias são geradas pelo servidor, sem campos livres para dados pessoais.

DTOs usam somente os atributos do modelo-fonte e suas referências de apresentação: dados de cliente/endereço; conta/agência/tipo; chave Pix; transação; cartão/limites; empréstimo e parcela. Não retornar CPF completo no resumo do seletor/destinatário. Nenhuma leitura calcula risco, cria concessão, muda limite ou altera o extrato.

Envelope novo, igual em sucesso/erro: `{dados: objeto|null, erro: {codigo,mensagem}|null, meta:{correlation_id,call_id,parent_call_id,duracao_ms}}`. Saem os blocos obrigatórios de motor, auditoria regulatória, arquitetura Medallion e comprovantes internos. `dados.itens` contém listas; dinheiro é string decimal em reais com duas casas (`"10.00"`), taxa mensal string com quatro casas (`"0.0300"`); converter para Decimal/centavos antes de operar. Rejeitar campos extras, bool como valor, negativo/zero em movimentação, excesso de casas, valor não finito e limite acima de DECIMAL(15,2).

Erros: 404 recurso/chave ausente ou inativa; 403 contexto de titular divergente; 409 estado bloqueado/inativo ou destino alterado desde a conferência; 422 pedido/valor inválido, confirmação ausente, origem igual ao destino ou saldo insuficiente; 503 falha de persistência/dependência sem movimento parcial; 500 erro inesperado com mensagem genérica. Rota retirada retorna 404 e método não oferecido em rota existente, 405; ambos no envelope. Recursos de entrega `/`, `/docs` e `/openapi.json` permanecem; OpenAPI 3.0.3 válido.

**Encadeamentos reais:** Entrar → GET cliente → GET contas do cliente (sem segunda chamada se o cadastro impedir entrada). Confirmar Pix → POST consulta da chave (revalida destino) → gravação atômica local das duas contas/lançamentos. Identificar destinatário é outra ação do usuário e não movimenta valores. Saldo, extrato, depósito e saque não fazem uma chamada HTTP para cada tabela/função; validação final do saldo ocorre dentro da transação. Dependências de dados de apresentação não justificam endpoints artificiais.

HTTP interno continua em loopback, mesma porta, com limite de tempo, correlação e parentesco. Não fazer retry automático de mutação. UI bloqueia duplo envio; o mesmo comando enviado novamente é outra operação nesta base, sem recibo/idempotência financeira durável ainda. Falha com resultado incerto orienta conferir o extrato antes de reenviar. Não criar tabela/saga genérica para antecipar esse incremento.

Trace técnico é memória temporária limitada às últimas 200 interações; consulta só lê eventos reais e informa 404 quando o histórico expirou. Reinício/reset limpa memória e a UI descarta respostas do estado antigo. Request inválido/chave fora do catálogo não persiste entrada pessoal livre; mascarar campos não conhecidos na captura e indicar que houve mascaramento. Só integrações locais com dados fictícios; nenhum acesso bancário externo.

## CHG-29 — Contratos preservados na execução simples (aprovado)

[RF-81/RNF-34 e oito BDD](changes/CHG-29-colab-quatro-celulas-simples.md). A simplificação altera a preparação do notebook, mantendo /api/v1/saude, /, /docs, demais REST/envelopes/status, serviços em HTTP loopback8000 e SQLite existentes. Não há novo endpoint ou contrato de negócio. Sucesso de inicialização só é informado após comprovar o servidor pretendido; falhas de preparação permanecem explícitas. Link Colab atual preservado; publicação depende de SHA remoto confirmado.

Aprovado por “Aprovo”, em27/12/2026 antes do código. Factory e Uvicorn em thread preservados; nenhuma alteração em app/, requirements/constraints ou Constituição. [Verificação e limites](../validation/chg29.md).

Correção CA80-01 (27/12/2026): validação de dependências do notebook tem diagnóstico global visível e bloqueio por incompatibilidades na árvore do simulador. Não modifica rotas, envelopes, status HTTP, contratos entre módulos ou dados persistidos. [Detalhes no CHG-28](changes/CHG-28-auditoria-obrigatoria-e-publicacao-colab.md).

## CHG-28 — Evidências obrigatórias e atualização Colab (aprovado)

[CHG-28: fundamentos, DDL, contratos e doze BDD](changes/CHG-28-auditoria-obrigatoria-e-publicacao-colab.md). **Aprovado explicitamente por “Aprovado.” em 26/12/2026, antes do código, incluindo o ajuste pontual de C-05. Publicação autorizada.**

RF-78/CA-78 limita a guarda aos procedimentos com fundamento identificado: escolhas/revogações, avaliações efetivas, painel/simulações/medidas e comprovações necessárias de fontes. Acessos, leituras comuns e Pix com saldo não geram cinco anos automaticamente. RF-79/CA-79 distingue criação, referência e não aplicabilidade, minimiza documentos e preserva o histórico. A autorização SCR recebe marcos de consulta efetiva, com prazo projetado desde a última consulta sem reescrever a prova original. RF-80/CA-80 inclui publicação das evoluções aprovadas em main e atualização segura do notebook/SQLite persistido. RNF-33 preserva contratos, idempotência/atomicidade, proprietários, Medallion, fontes e Fluxo HTTP causal.

Envelope mantém auditoria e acrescenta fundamentos, marco_retencao e retencao_efetiva_ate, com defaults compatíveis para legados. Sem aplicabilidade, registrada/aplicavel=false e identificadores/datas/política/hash nulos; referências a provas existentes são distintas de gravação. retencao_ate pertence ao documento original; prazo efetivo considera os marcos. Consulta de auditoria expõe vínculos sem auditar sua própria leitura. Nenhuma nova rota ou status financeiro; OpenAPI3.0.3 e60 caminhos. Cliente não determina política ou prazo. Fluxo continua apenas com HTTP real e causal. Publicação será confirmada por SHA remoto, sem declarar Colab real validado a partir apenas de testes locais.

**Implementado e validado localmente:** 276 testes distintos aprovados no consolidado, sem falhas ou pulos pendentes; inclui14 verificações novas de auditoria/Colab/UX e rechecagens dos consumidores afetados. [Evidências, execuções e limites](../validation/chg28.md). Migração6, fontes, contratos e recibos preservados; C-05 modificada somente no trecho aprovado. **Publicação pendente:** index.lock com permissão negada; a leitura do remoto foi recuperada, mas main permanece no commit antigo. Nenhum commit/push novo. CA80-02 não tem aceite remoto; Colab/Drive reais não executados nesta rodada.

## CHG-27 — Contratos preservados no popup de preferências (concluído localmente)

[Escopo e oito BDD](changes/CHG-27-popup-inicial-preferencias-de-ofertas.md). **Aprovado explicitamente por “Sim” em 26/12/2026 antes do código.** Reutilizar POST /api/v1/sessao/entrar (preferencias_pendentes) e GET/PUT /api/v1/consentimentos/ofertas/{conta_id} (versao/escolhas). Fechar o aviso não faz PUT, não autoriza, não cria evidência; Continuar abre formulário, somente Salvar registra decisão. O aviso de interface não substitui autorização da API nem muda status de crédito voluntário após uma recusa de ofertas salva. Sem rota/schema/status/tabela/migração novos; OpenAPI 3.0.3/60 caminhos, consentimentos de fontes, Pix, risco/pro-forma, Medallion, auditoria/idempotência e HTTP causal preservados. RF-76/77; RNF-32; CA-76/77; T-238…T-246; sem publicação.


89 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os oito BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg27.md). Popup/adiamento/retomada de configuração implementados; recusa salva, backend, contratos/SQLite e Constituição preservados.

## CHG-26 — Contratos preservados em Home/Menu/JSON

[Escopo e dez BDD](changes/CHG-26-atalhos-home-menu-fgts-e-json-adaptativo.md). **Aprovado explicitamente por “Aprovo” em 26/12/2026 antes do código.** Oito atalhos da Home e Menu somente com FGTS reutilizam ações e APIs existentes, com os mesmos opt-ins, autorizações de fontes, modalidades e decisões. Nenhuma modalidade é removida dos contratos. Navegação local não gera chamadas/cards/evidências artificiais; histórico/inspeção/layout não reenviam operações nem substituem o Fluxo. Mudança de altura não altera presença ou conteúdo dos corpos; GET sem corpo permanece sem Request, vazio capturado fica em uma linha. Sem nova rota, schema, status, tabela ou migração: OpenAPI 3.0.3/60 caminhos, auditoria de cinco anos, Medallion, Pix, idempotência, causalidade e banco único preservados. RF-73/74/75; RNF-31; CA-73/74/75; T-229…T-237; sem publicação.


103 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os dez BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg26.md). Fontes, Opções/Histórico e Fluxo causal preservados; campo caminho_alteracao apenas atualiza o texto do acesso às preferências.

## CHG-25 — contratos preservados em Opções

[Escopo e cinco BDD](changes/CHG-25-historico-no-menu-opcoes.md). **Aprovação explícita “sim” recebida em 26/12/2026 antes do código; implementação concluída e validada localmente.** Mudança local de apresentação: histórico/contador no menu Opções, mesmo popup/snapshot e seleção sem novo HTTP. Não confundir histórico local de até200 chamadas com auditoria persistida de cinco anos. Sem novas rotas, schemas, campos, status ou tabelas; OpenAPI3.0.3/60 caminhos, envelopes, auditoria/idempotência e eventos HTTP_CALL_V1/arestas reais preservados. Seis opções atuais conservam suas APIs; o novo item de histórico não passa pelo carregamento remoto genérico. Classes internas podem continuar .tools; rótulos visíveis/acessíveis passam a Opções. RF-71/72; RNF-30; CA-71/72; T-221…T-228; sem publicação.


244 testes distintos aprovados no consolidado integral/rechecagem, incluindo os cinco BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg25.md). Histórico/contador no menu Opções, retorno de foco visível e limpeza local após reset bem-sucedido; snapshot/Fluxo preservados.

## CHG-24 — contratos preservados na implementação visual

[Escopo/BDD](changes/CHG-24-logo-dobra-verde-e-conectores-causais.md). **Aprovado explicitamente por “aprovo”, antes do código.** Sem nova rota, schema, status, tabela ou chamada. OpenAPI3.0.3/60 caminhos e envelopes preservados. Arestas da apresentação usam somente HTTP_CALL_V1 já capturado, call_id/parent_call_id e contexto de interação/sessão/conta; correlação/ordem/tela não provam chamada causal. A chamando B e C produz A→B/A→C; duas raízes não têm aresta. Linhas/descrições locais não são gravadas como trace realizado. Marca derivada continua inline/no-store, sem recurso externo; regras/auditoria/Pix intactos. RF-69/70; RNF-29; CA-69/70; T-211…T-220.

124 testes distintos aprovados na regressão afetada, incluindo dez BDD; zero falhas/erros/pulos. [Evidências e limites](../validation/chg24.md). Dobra SVG inline e conectores causais implementados; fontes, contratos, PNGs originais e Constituição preservados.

## CHG-23 — cartão e empréstimo separados (concluído localmente)

[Plano, contratos e treze BDD](changes/CHG-23-pix-cartao-e-emprestimo-separados.md). Aprovação explícita “Sim”, em 26/12/2026, antes do código. RF-67/68; CA-67/68. Implementados owner Cartões, limite/cotação/parcelas próprios, três formas Pix, reservas de capacidade/limite, saga persistida e reconciliação201/202 após falha/reinício. Exposições chegam por HTTP a CORE_BANESTES/Medallion/Gold; reservas observadas não duplicam dívida. OpenAPI3.0.3 tem60 caminhos (17 novos); comparações incrementais conservam fixtures históricas. A categoria Cartões não retorna ao Menu. Migrações administrativas têm backup, rollback e preservação dos históricos. **229 testes distintos aprovados no consolidado da execução integral e rechecagem, sem pendências de falha/erro/pulo**; [evidências e limites](../validation/chg23.md); [guia das jornadas](../docs/pix-instrumentos.md). Execução local, sem publicação.

## CHG-22 — CNPJ e consentimento contextual no Pix (concluído localmente)

[Escopo e sete BDD](changes/CHG-22-pix-cnpj-e-clareza-credito.md). RF-65/66; CA-65/66. CNPJ sintético estável compartilhado por catálogo e JS inline, aceitando máscara/sem máscara; e-mails existentes preservados. Textos removidos, carência preservada no contrato técnico. Cada financiamento mostra seu motivo de ausência. Autorizar fontes dentro do Pix volta à mesma consulta; recusa conserva saldo e expiração exige nova identificação. Crédito legado é identificado corretamente como empréstimo. Aprovação explícita “Sim” registrada antes do código; validação concluída com229 testes distintos aprovados no consolidado integral/rechecagem; [evidências e limites](../validation/chg23.md).

## CHG-21 — funções ilustrativas removidas e validadas

[CHG-21 e cinco BDD](changes/CHG-21-remover-funcoes-ilustrativas.md), aprovado por “Sim” antes do código. RF-64 / CA-64; T-177…T-182 concluídas localmente. Remoção somente da UI e consumidores exclusivos de Notificações; GET/PATCH, dados e campos de resposta permanecem no backend. Disparadores continuam mostrando mensagem e resultado real, sem chamadas adicionais para ler/marcar notificações. Pix saldo/crédito autorizado preservado. OpenAPI3.0.3/43 paths e DDL revalidados; Constituição intacta. 85 testes distintos aprovados no consolidado, incluindo cinco BDD novos. [Evidências e limites](../validation/chg21.md).

## CHG-20 — títulos simplificados implementados e validados

[CHG-20 e quatro BDD](changes/CHG-20-titulos-fluxo-sem-prefixo-app.md), aprovado explicitamente por “Aprovado.” antes do código. RF-63 / CA-63; T-171…T-176 concluídas localmente. Alteração somente de rótulo visual, sem mudar servico_origem/servico_destino, endpoint, status, duração, pais/IDs ou corpo JSON. Chamadas internas a Open Finance/SCR não recebem origem Sicoob. OpenAPI completo, DDL e recursos inline/no-store revalidados; Constituição intacta. 24 testes distintos aprovados e ensaio complementar de resposta Sicoob atrasada/retorno ao Banestes sem replay. [Evidências e limites](../validation/chg20.md).

## CHG-19 — apresentação aprovada sem alteração REST/SQLite

[Request/Response condicionais e campos do Fluxo separados](changes/CHG-19-json-condicional-e-fluxo-separado.md), aprovados por “Aprovado.” e implementados em HTML/JS/CSS. Ocultar cards não remove campos da API; presença auxiliar é estado local de apresentação, sem novo campo público obrigatório. GET sem corpo mantém Request oculto, endpoint/query continuam visíveis. JSON vazio realmente capturado mantém payload/inspeção. Badges usam método/endpoint/status/duração dos mesmos eventos HTTP, sem fabricar resposta, status, tempo ou aprovação financeira. Preservados OpenAPI3.0.3, envelopes, DDL, auditoria/idempotência, chamadas entre serviços e inline/no-store/proxy. RF-61/62; RNF-28; CA-61/62/dez BDD aprovados; regressão afetada concluída; 109 testes distintos aprovados no consolidado, incluindo dez BDD; T-162…T-170 concluídas; [evidências e limites](../validation/chg19.md).

## CHG-18 — apresentação validada, contratos preservados

[CHG-18 implementado](changes/CHG-18-altura-colunas-sem-reduzir-fontes.md), autorizado por “Continue”. Somente CSS da apresentação GET `/`; endpoints, envelopes, schemas, status, OpenAPI3.0.3/43 paths, DDL, auditoria/idempotência e fluxo HTTP preservados e revalidados na regressão afetada. Recursos continuam inline/no-store e relativos ao proxy. Request/Response completos com scroll interno, vazios de uma linha e ampliação/histórico em popup mantidos. Responsividade em três/duas/uma coluna, com fontes preservadas. RF-60; RNF-27; CA-60/oito BDD; T-155…T-161 concluídas. [Evidências e limites](../validation/chg18.md).

## CHG-17 — contratos comparados após atualização

[CHG-17 aprovado e implementado](changes/CHG-17-atualizar-fastapi-e-skill.md), “Aprovo” em 26/12/2026. OpenAPI 3.0.3 validado, 43 paths; endpoints, envelopes, status de negócio, parâmetros/defaults/required, x-demo/operationIds, modelos e exemplos preservados. Dois campos opcionais do schema genérico ValidationError (`ctx`, `input`) são aceitos pelo overlay incremental revisado; referências históricas intactas. Corpos JSON sem Content-Type application/json recebem 422; clientes do simulador/transporte já enviam o header. Contexto interno, trace, mascaramento, recibos e idempotência verificados por TCP real. Sem DDL ou nova rota/modelo de negócio. RF-58/59; RNF-26; 11 BDD; T-144…T-154 concluídas. [Evidências e limites](../validation/chg17.md).

## CHG-16 — apresentação aprovada sem mudança de contratos

Implementado e validado localmente: oito BDD e56 testes distintos no consolidado das execuções/rechecagens. Preservação dos envelopes, inspeção e ausência de replay verificadas. Evidências/limites em `validation/chg16.md`; T-138…T-143 concluídas.

[CHG-16](changes/CHG-16-json-vazio-e-historico-popup.md), aprovado explicitamente por “aprovo” em 26/12/2026. Compactar somente corpos JSON visualmente vazios, preservando o payload original para inspeção/histórico. Envelopes com `dados` vazio continuam completos. O popup lê snapshots do histórico local e seleciona chamadas sem novo HTTP. Nenhum endpoint, schema, status, dado persistido ou regra de retenção muda. RF-56/57; CA-56/57; T-138…T-143.

## CHG-15 — identificadores técnicos preservados

[CHG-15](changes/CHG-15-remover-resumo-interacao.md), aprovado por “Remova” em 26/12/2026: apenas o resumo visual e o ID abreviado deixam o painel do Fluxo. `interacao_id`, `correlation_id`, `call_id` e `parent_call_id` continuam nos contratos existentes e na inspeção das chamadas. Sem mudança de endpoints, envelopes, status HTTP, persistência ou retenção. RF-55 / CA-55; T-134…T-137.

## CHG-14 — contratos preservados na remoção do Rastro da Stack

[CHG-14](changes/CHG-14-remover-rastro-stack.md), aprovado por “remova” em 26/12/2026. Retira apenas a representação resumida em três cards do Raio-X. Os campos `auditoria`, `motor_decisao`, `arquitetura_dados`, chamadas externas e correlação continuam nos envelopes existentes. Não muda endpoint, modelo, status, retenção, persistência ou transporte HTTP. RF-54 / CA-54; T-130…T-133.

## CHG-13 — contratos implementados para documentação gráfica

[Contratos e BDD](changes/CHG-13-fluxogramas-cenarios-pdf-paisagem.md). **Contratos implementados após aprovação explícita em 25/12/2026.**

| Rota | Contrato proposto |
| --- | --- |
| GET `/api/v1/documentacao/cenarios` | Envelope JSON com catálogo/premissas/modalidades/versões e marcador de projeção didática. |
| GET `/api/v1/documentacao/cenarios/{cenario_id}/fluxograma?modalidade=...` | Envelope com modelo gráfico versionado de nós/arestas/ramos/páginas, resultados esperados e referências. |
| POST `/api/v1/documentacao/cenarios/pdf` | Seleção tipada limitada ao catálogo; sucesso200 binário `application/pdf`, attachment/no-store, A3 paisagem. Erros mantêm envelope JSON. Exceção binária explicitamente documentada para o download, sem mudar contratos financeiros. |
| POST `/api/v1/motor/cenarios/avaliar` | Contrato interno somente leitura, com fixtures controladas; decisão didática reutiliza o Motor e não pode servir de comprovante financeiro. |

Erros404 para cenário ausente,422 para seleção incompatível/vazia,409 para versão indisponível e503 para dependência/renderização. Sem Idempotency-Key financeira para exportar documentação. Não aceitar HTML/SVG/SQL/caminhos arbitrários. Não gerar evidência regulatória nem chamar efetivação/simulação financeira para produzir diagramas. Usar interação de inspeção independente: Ferramentas/download não substituem o Fluxo ativo.

O grafo identifica tipos de bloco e status **esperados**. Não inventar call_id, tempos, correlações ou evidências realizadas. RF-51…53; RNF-23…25; CA-51…53; T-120…T-129.

## CHG-12 — contratos de serviços e transporte (proposta)

[Matriz detalhada, DTOs e regras de consistência](changes/CHG-12-servicos-http-e-fluxo-de-chamadas.md), **ainda não implementados; aguardam aprovação**. Manter rotas públicas e semântica financeira CHG-11; acrescentar contratos internos tipados para avaliação de autorizações, contexto/contratos da conta, avaliação/cotação do Motor, registro de simulação e efetivação financeira de empréstimos/Pix. Sicoob permanece externo simulado e solicita gravação à API proprietária, sem acesso ao ledger por repository.

| Novo contrato principal | Finalidade |
| --- | --- |
| POST `/api/v1/consentimentos/avaliar` |200 com autorização vigente/motivos/versões; não concede consentimento. Consumidor impede operação com403 se autorização obrigatória for falsa. |
| GET `/api/v1/operacoes/contas/{conta_id}/contexto` e `/contratos` | Contexto/dados Core autorizados, com revisão e sem acesso SQL do consumidor. |
| POST `/api/v1/motor/avaliacoes` | Decisão/cotação200, inclusive NEGADO; regras próprias, DTOs/comprovantes de conta/painel/autorização válidos. |
| POST `/api/v1/operacoes/simulacoes/registrar` | Persistência interna da avaliação/cotação, sem concessão. |
| POST `/api/v1/operacoes/emprestimos/efetivar` | Commit financeiro único e recibo idempotente; comandos Banestes/Sicoob restritos ao chamador autorizado. |
| GET `/api/v1/pix/consultas/{consulta_id}/contexto` | Contexto confirmado de destinatário/valor/expiração para a coordenação; sem recursão pelo endpoint de formas. |
| POST `/api/v1/operacoes/pix/efetivar` | Pagamento/saldo/contrato/parcelas/consumo/evidência/recibo atômicos. |
| GET `/api/v1/observabilidade/interacoes/{interacao_id}/chamadas` | ChamadaDTOs reais, pais, cursores e término; sem inserir o polling no próprio Fluxo. |

Novos metadados de transporte: interação, correlação, call_id, parent_call_id, serviço chamador/destinatário, início/fim/duração, estado e status HTTP nullable sem resposta. Propagação interna por headers e contexto validado; nenhum header público concede identidade/privilégio de serviço. Cliente usa TCP em loopback configurado e prazo finito; HTTP não recebido não ganha status fictício. Novos campos/meta/trace e diferenças de OpenAPI serão documentados e testados em conjunto; referências anteriores são históricas; o contrato atual inclui os metadados e APIs do CHG-12.

Preservar auditoria append-only5anos, unidades/cálculos, status200/403/409/422/503, DDL e replays antigos. Root200/NEGADO continua sendo avaliação concluída, não concessão. Recibo financeiro201 confirmado não pode ser sobrescrito por falha de entrega:503 RESULTADO_A_CONFIRMAR orienta repetir a mesma chave. Perda antes do commit reverte efeitos; perda depois exige recuperar resultado. Rotas internas de registro/contexto exigem vínculo de coordenação e não são novas ações do smartphone.

No Fluxo, somente chamadas HTTP efetivas do simulador e seus filhos; retirar etapas internas, conservar Request/Response e detalhes no Raio-X. Seleção histórica é inspeção sem reexecução; chamadas de uma execução antiga não são reapresentadas como novas em replay. RF-46…50; RNF-19…22; CA-46…50; T-106…T-119. [Propriedade dos dados](changes/CHG-12-propriedade-tabelas.json).

CHG-11 concluído: **123 testes distintos aprovados no consolidado final**, incluindo dez BDD novos; execução integral e rechecagem descritas em [validation/chg11.md](../validation/chg11.md). Constituição preservada; sem commit/push.

Leituras auxiliares da coordenação, sem novas ações no smartphone: GET `/api/v1/operacoes/simulacoes/{simulacao_id}/contexto`, GET `/api/v1/operacoes/contratos/{contrato_id}/parcelas` e GET `/external/fontes/v1/contas/{conta_id}/historico?fonte=CORE_BANESTES`. A última lê snapshots do seu proprietário, evitando mover sua tabela para o Core. Todas exigem contexto interno autorizado. `X-Interacao-ID` é agrupamento público, não privilégio; `X-Call-ID` identifica a tentativa corrente. Replays preservam o JSON histórico e seus metadados, enquanto o header/consulta da interação mostram a nova raiz. Corpo de trace remove tickets/comprovantes e saneia entradas Pix/identificadores fora do catálogo. Erros transitórios 5xx não substituem nem congelam o recibo idempotente de uma efetivação.

## CHG-11 — contrato aprovado e validado localmente

[Contrato detalhado da revisão](changes/CHG-11-consistencia-nomenclatura-e-decisoes.md), **aprovado explicitamente por “Aprovo” em 25/12/2026**. As convenções, matriz e DTOs abaixo foram sincronizados com a implementado e validado localmente. POST `/api/v1/emprestimos/simular`: avaliação concluída → 200 com `dados.aprovada`, `dados.resultado`, `dados.motivos[{codigo,mensagem,no}]`, `erro=null` e resultado igual ao motor. Negativa precoce tem ID/expiração/pro-forma nullable; pro-forma percorrida mantém Antes/Depois e máximo seguro. Autorização ausente/revogada → 403; entrada inválida → 422; contexto → 409/404; fontes/persistência → 503. Um 200 não concede crédito.

POST `/api/v1/emprestimos/contratar` e confirmação Pix com crédito: recusa financeira de efetivação → 422, sem movimentação, preservando 403 de consentimento e 409 de conflito. Sucesso mantém 201. Ofertas ativas preservam 403 para opt-out/risco/fit e 422 por pro-forma; consulta de formas Pix mantém 200 com crédito omitido quando inelegível. Raio-X usa descrição HTTP real; smartphone/Fluxo mostram a decisão de negócio separadamente. Negativa avaliada em 200 continua auditada com status real e motor NEGADO.

Mudança deliberada do contrato da demo em desenvolvimento, não retrocompatível para quem depende dos status anteriores. Manter caminho `/api/v1` e versão atual do envelope nesta revisão pré-produção; atualizar UI, DTO/OpenAPI/exemplos/testes em conjunto e explicitar as diferenças permitidas de snapshot. Schemas públicos existentes, operationIds e outras rotas preservados. Nenhum DDL ou reescrita de evidências/replays históricos; replay devolve o status/corpo originalmente gravado. Renomeações internas e separação de schemas não alteram o restante dos contratos. RF-43/44/45, RNF-18, CA-43/44/45, T-97…T-105.

Reversão concluída localmente: **26 testes distintos afetados aprovados**, com comparação independente de fontes/medidas, menu/Fluxo preservados e JS/HTML idênticos ao CHG-09. [Evidências e limites](../validation/chg10.md). Sem commit/push; Constituição preservada.

**CHG-10 — reversão visual explicitamente solicitada:** [dimensões anteriores](changes/CHG-10-restaurar-dimensoes-anteriores.md), RF-42/CA-42. Reverte apenas CSS de dimensionamento do CHG-07, com rolagem vertical permitida; preserva HTML/JS, cinco opções de Ferramentas, Fluxo exclusivo do simulador e painel permanente. Nenhuma alteração em método/rota/schema/status/header/envelope/DDL ou auditoria. Inline/no-store e prefixo relativo permanecem; sem publicação ou mudança na Constituição.

**CHG-09 implementado e validado localmente:** 110 testes aprovados, zero falhas/erros/pulos, com comparação integral de OpenAPI/DDL e política de auditoria preservada. Origem da apresentação separa ferramentas/inspeção do Fluxo do simulador; menu com cinco opções e painel sempre presente, sem controles de ocultação. [Evidências e limites](../validation/chg09.md). Constituição preservada; sem commit/push.

**CHG-09 aprovado explicitamente por “aprovo” em 24/12/2026 antes do código:** [Fluxo exclusivo do simulador](changes/CHG-09-fluxo-exclusivo-simulador.md), RF-40/41, RNF-17, CA-40/41. Contrato de interface: Ferramentas passa a cinco itens, sem Mostrar/Ocultar; Fluxo visível sem × e reservado à interação do smartphone/disparadores. Inspeções/histórico preservam o fluxo atual, exibindo resultados/snapshots no Raio-X. Não alterar métodos, rotas, schemas, headers, status, evidências ou DDL; origem de apresentação é controle interno do frontend, nunca dispensa de auditoria no servidor. Recursos inline/no-store e prefixo relativo permanecem. Reset confirmado preserva sua semântica e limpa contexto antigo para estado neutro. T-88 concluída; implementação local autorizada.

**CHG-07/08 implementados e validados localmente:** 102 testes aprovados; comparação integral de OpenAPI/DDL e integridade dos recursos aprovada. Mudanças restritas à apresentação e ao clique de abertura do seletor Ferramentas, que preserva a visibilidade do Fluxo. Nenhum contrato REST/dado/auditoria mudou. [Evidências](../validation/chg07-08.md). Sem commit/push; Constituição preservada.

**CHG-08 aprovado por “Aprovo o CHG-08” em 24/12/2026 antes do código do menu:** [subopções de Ferramentas](changes/CHG-08-subopcoes-ferramentas.md), RF-39/CA-39. Mudança somente visual de menu/SVG em GET `/`; nenhuma alteração em rotas, contratos, schemas, auditoria, DDL ou comportamento das ferramentas. Preservar `data-tool`, confirmação do reset, link relativo `docs` com nova aba/noopener e recursos inline/no-store. Abrir o menu não dispara HTTP/evidências. T-84 concluída, independente do CHG-07 já aprovado.

**CHG-07 aprovado explicitamente por “aprovo” em 24/12/2026 antes do código:** [tela inicial sem scroll](changes/CHG-07-tela-inicial-sem-scroll.md), RF-38/RNF-16/CA-38. Alteração de apresentação do HTML de GET `/` para caber no viewport desktop a partir de 1280×640; conteúdo extenso continua integralmente acessível por regiões internas e modais. Nenhum método/rota/schema/operationId/status/envelope, contrato entre squads, regra de auditoria ou DDL muda. Preservar no-store, recursos inline, caminhos relativos e compatibilidade do proxy Colab. T-78 concluída; T-81 verifica contratos completos e regressão.

**CHG-06 autorizado explicitamente por “refatore” em 24/12/2026:** [refatoração modular](changes/CHG-06-refatoracao-modular-e-organizacao-assets.md). A distribuição das 29 operações documentadas em APIRouters não muda método/rota, schemas/operationIds, status, headers, unidades, envelope, tags/origens simuladas ou contratos entre squads. Serviços/repositórios compartilham a unidade de trabalho atual; preservar atomicidade/idempotência/correlação e classificação técnica do CHG-05, incluindo exceções. GET `/` mantém no-store/recursos inline; docs/openapi/fetch preservam prefixo relativo. DDL e registros históricos não mudam. Imports internos e caminhos físicos serão atualizados conforme T-70…T-74 após T-69 registrada antes do código; verificar CHG06-CA-01…08.

Incremento **aprovado explicitamente em 24/12/2026**: [CHG-02](changes/CHG-02-documentacao-endpoint-json-ampliado.md). A seção 9 especifica enriquecimento documental compatível e navegação contextual; caminhos, DTOs e envelope público 1.0.0 não mudam.

Incremento aprovado em 24/12/2026: [CHG-01](changes/CHG-01-fluxo-em-todas-interacoes.md), aprovado explicitamente pelo usuário. Endpoints, schemas e envelope 1.0.0 permanecem iguais. A visualização de navegação local usa somente memória do navegador, sem chamadas HTTP, evidências regulatórias ou payloads externos inventados.

Versão de contrato `1.0.0` · Aprovado para implementação em 24/12/2026 · Base interna `/api/v1`; provedores simulados `/external/*`.

## 1. Convenções de transporte e tipos

JSON UTF-8; datas UTC ISO-8601 com `Z`; vencimentos `YYYY-MM-DD`, competência `YYYY-MM`. IDs de evidências, sessões, execução, simulação e contrato são UUID; conta usa enum ACC-01/02/03. Cabeçalhos `X-Correlation-ID` e `X-Demo-Session-ID` acompanham chamadas de domínio; UI envia `X-Conta-ID` para ações de conta. Path/body/header devem concordar. Cabeçalho inválido recebe 422; correlação ausente é gerada e retornada. Contexto de sessão não é autenticação real, RBAC ou autorização de produção.

`Idempotency-Key` obrigatório para contratar Banestes, contratar Sicoob, confirmar Pix e reset. Repetição exata retorna status/corpo originais e `Idempotency-Replayed: true`; corpo/contexto divergente com a mesma chave retorna 409. Fingerprint inclui método, rota, conta e corpo. A correlação original permanece no replay; header de replay explica por que o trace aponta ação anterior. Atualizações de preferência usam `versao_esperada` para evitar sobrescrita por aba antiga.

Requests/erros/trace só preservam dados sintéticos do catálogo e campos permitidos. Chave Pix fora da lista fictícia recebe 404 e aparece como `[CHAVE_NAO_CADASTRADA]` no histórico/auditoria; não registrar literalmente texto livre desconhecido nem valores de campos extras rejeitados. IDs/cabeçalhos inválidos são saneados antes de evidenciar. Esta regra mantém a demo fictícia mesmo diante de entrada acidental de chave real.

| Tipo lógico Pydantic | Restrição e representação |
| --- | --- |
| MoneyBRL | Número JSON finito, ≥0, máximo duas casas, ≤1.000.000.000; converter a Decimal exato/centavos antes de calcular. Entradas de valor de crédito/Pix são >0 e limitadas pelo produto. Serializer explícito garante número JSON, sem depender do default Decimal→string. |
| TaxaPct | Número JSON decimal; campo contém unidade (`taxa_mensal_pct`), sem confundir 3 com 0,03. |
| Produto | Enum das sete modalidades da Spec §4. Valores desconhecidos e campos extras retornam 422. |
| Consumidor | `APP_PF_BANESTES`, `MOTOR_CREDITO_RISCO`, `CRM_OFERTAS_602`. Expansão futura exige registro de contrato/SDD. |
| OrigemAPI | `INTERNA`, `EXTERNA_OPEN_FINANCE`, `EXTERNA_SCR`, `EXTERNA_BANCO_SICOOB`. Rótulo visual API INTERNA/API EXTERNA deriva deste enum. |
| Status nó | `PASSOU`, `ALERTA`, `BLOQUEADO`, `NAO_AVALIADO`, `NAO_APLICAVEL`. |
| Envelope[T] | Campos obrigatórios meta/dados/erro/auditoria/motor_decisao/arquitetura_dados/chamadas_externas/trace; dados é T ou null, erro é objeto ou null. |

Rotas de domínio com contexto inexistente retornam 404; sessão encerrada/versão concorrente, 409; autorização/consentimento ausente, 403; entrada inválida ou efetivação financeiramente inviável, 422; fonte/auditoria indisponível, 503. Simular uma avaliação concluída retorna 200, inclusive NEGADO, sempre explícito em dados.aprovada/resultado/motivos e erro=null. Ofertas ativas preservam 403 para opt-out/risco/fit e 422 por pro-forma. Não esconder recusa financeira em uma aprovação. HTTP 500 apenas para falha inesperada, com mensagem genérica e correlação. Handlers Pydantic/HTTP/unhandled preservam o envelope; não retornar o `detail` padrão isolado.

Para o proxy Colab, consumidor browser resolve rotas relativas ao prefixo da página, sem assumir host/raiz absoluta. URLs abaixo são os caminhos lógicos do servidor. `Cache-Control: no-store` nas respostas de domínio e GET /.

## 2. Envelope comum

| Bloco | Campos obrigatórios |
| --- | --- |
| meta | `versao_contrato`, `correlation_id`, `sessao_id` (nullable), `conta_id` (nullable), `origem_api`, `timestamp_utc`, `duracao_ms` inteiro ≥0, `consumidor` nullable, `modo`, `simplificacoes` lista de códigos. |
| dados | DTO específico; erros de decisão podem conter DTO de simulação/Antes-Depois para explicar recusa. |
| erro | null no sucesso; `{codigo, mensagem, detalhes, recuperavel}` no erro. `detalhes` contém somente dados sintéticos saneados. |
| auditoria | `registrada`, `aplicavel`, `evidencia_id`, `correlation_id`, `timestamp_utc`, `retencao_ate`, `politica_retencao`, `hash_sha256`, `evidencias_relacionadas`; campos de evidência nullable somente quando não registrada/aplicável. |
| motor_decisao | `aplicavel`, `resultado`, `regras_versao`, `fit_versao`, `produto_versao`, `canal`, `flag_vulnerabilidade`, `fit_produto`, `trilha_arvore`, `prospectiva`. Sem decisão: aplicavel=false, resultado=NAO_APLICAVEL, versões/flag/fit nullable, listas vazias. |
| arquitetura_dados | `aplicavel`, `capacidade`, `execucao_id`, `semantica_versao`, `revisao_dados`, `completude`, `atualizado_em`, `fontes`, `bronze`, `silver`, `gold`, `qualidade`; quando não aplicável, IDs nullable e listas vazias. |
| chamadas_externas | Lista de chamadas reais: `{evento_id, correlation_id, origem_api, metodo, endpoint, status_http, duracao_ms, evidencia_id}`; request/response completos ficam no trace paginado. |
| trace | `{correlation_id, ultimo_cursor, eventos_url}`. Eventos são lidos por rota técnica para animação/histórico. |

`trilha_arvore[]` contém `{ordem, no, nome, status, regra_chave, regra_versao, entrada, limite, motivo}`. Nós N1_GOVERNANCA/N2_VULNERABILIDADE/N3_FIT sempre aparecem; etapa PRO_FORMA aparece nas operações com proposta financeira, em seguida aos nós, ou NAO_APLICAVEL quando não existe nova parcela. Em falha precoce, os demais são NAO_AVALIADO.

`prospectiva` contém `{aplicavel, antes, depois, parcela_nova_brl, parcela_maxima_segura, aprovado, motivos}`. `antes/depois` contêm renda_mensal_brl, parcela_mensal_consolidada_brl, indice_comprometimento_renda_pct e renda_livre_brl. Não converter a renda disponível em saldo da conta.

Exemplo sintético **ilustrativo**, não uma evidência produzida: índices arredondados só para exibição, hashes zero são placeholders de 64 caracteres; a implementação deve retornar hashes reais do documento preservado.

```json
{
  "meta": {
    "versao_contrato": "1.0.0",
    "correlation_id": "10000000-0000-4000-8000-000000000001",
    "sessao_id": "20000000-0000-4000-8000-000000000001",
    "conta_id": "ACC-02",
    "origem_api": "INTERNA",
    "timestamp_utc": "2026-12-24T15:00:00Z",
    "duracao_ms": 34,
    "consumidor": "APP_PF_BANESTES",
    "modo": "DEMONSTRACAO",
    "simplificacoes": ["DADOS_FICTICIOS", "INTEGRACOES_SIMULADAS", "CARENCIA_PIX_ABREVIADA"]
  },
  "dados": {
    "conta_id": "ACC-02",
    "divida_total_consolidada_brl": 9000.00,
    "parcela_mensal_consolidada_brl": 600.00,
    "indice_comprometimento_renda_pct": 10.00,
    "exposicao_externa_pct": 33.33,
    "margem_segura_disponivel_brl": 1500.00,
    "flag_vulnerabilidade_semantica": "BAIXA",
    "renda_mensal_brl": 6000.00,
    "renda_livre_brl": 5400.00,
    "maior_atraso_scr_dias": 0,
    "contratos": [],
    "evolucao_mensal": [],
    "por_instituicao": []
  },
  "erro": null,
  "auditoria": {
    "registrada": true,
    "aplicavel": true,
    "evidencia_id": "30000000-0000-4000-8000-000000000001",
    "correlation_id": "10000000-0000-4000-8000-000000000001",
    "timestamp_utc": "2026-12-24T15:00:00Z",
    "retencao_ate": "2031-12-24T15:00:00Z",
    "politica_retencao": "BCB_5_ANOS_IMUTAVEL",
    "hash_sha256": "0000000000000000000000000000000000000000000000000000000000000000",
    "evidencias_relacionadas": [
      "30000000-0000-4000-8000-000000000002",
      "30000000-0000-4000-8000-000000000003"
    ]
  },
  "motor_decisao": {
    "aplicavel": false,
    "resultado": "NAO_APLICAVEL",
    "regras_versao": null,
    "fit_versao": null,
    "produto_versao": null,
    "canal": null,
    "flag_vulnerabilidade": null,
    "fit_produto": null,
    "trilha_arvore": [],
    "prospectiva": {"aplicavel": false}
  },
  "arquitetura_dados": {
    "aplicavel": true,
    "capacidade": "PAINEL_DIVIDAS",
    "execucao_id": "40000000-0000-4000-8000-000000000001",
    "semantica_versao": "SEM-1",
    "revisao_dados": 1,
    "completude": "COMPLETA",
    "atualizado_em": "2026-12-24T15:00:00Z",
    "fontes": ["CORE_BANESTES", "OPEN_FINANCE", "SCR_BACEN"],
    "bronze": {"registros": 3},
    "silver": {"registros_historicos_e_atuais": 12, "contratos_atuais_unicos": 2, "duplicatas_atuais_removidas": 1},
    "gold": {"registros": 1, "catalogo_versao": "SEM-1"},
    "qualidade": {"completa": true, "conflitos": [], "rejeitados": 0}
  },
  "chamadas_externas": [
    {
      "evento_id": "50000000-0000-4000-8000-000000000001",
      "correlation_id": "10000000-0000-4000-8000-000000000001",
      "origem_api": "EXTERNA_OPEN_FINANCE",
      "metodo": "GET",
      "endpoint": "/external/open-finance/v1/contas/ACC-02/contratos",
      "status_http": 200,
      "duracao_ms": 4,
      "evidencia_id": "30000000-0000-4000-8000-000000000002"
    },
    {
      "evento_id": "50000000-0000-4000-8000-000000000002",
      "correlation_id": "10000000-0000-4000-8000-000000000001",
      "origem_api": "EXTERNA_SCR",
      "metodo": "GET",
      "endpoint": "/external/scr/v1/clientes/ACC-02/operacoes",
      "status_http": 200,
      "duracao_ms": 3,
      "evidencia_id": "30000000-0000-4000-8000-000000000003"
    }
  ],
  "trace": {
    "correlation_id": "10000000-0000-4000-8000-000000000001",
    "ultimo_cursor": 12,
    "eventos_url": "api/v1/observabilidade/eventos?correlation_id=10000000-0000-4000-8000-000000000001"
  }
}
```

Os arrays de contratos/gráficos foram abreviados no exemplo para destacar o envelope. A resposta efetiva de painel inclui os dois contratos e seis competências, não arrays vazios para uma conta com dívida.

## 3. Catálogo de endpoints internos

Todos os retornos de domínio usam Envelope[T]. “Erros” lista códigos HTTP esperados além de validação comum 404/409/422; 500/503 seguem regras gerais. Operações de domínio geram evidência, inclusive recusas; saúde/bootstrap/polling são técnicos e têm `auditoria.aplicavel=false`.

| Método e rota | Entrada | dados / sucesso | Erros principais |
| --- | --- | --- | --- |
| GET `/api/v1/saude` | Sem sessão | `{status:"ok", schema_versao, contrato_versao}` /200 | 503 DB indisponível |
| GET `/api/v1/demo/estado` | Sem sessão; usado no bootstrap | `{sessao_id, modo, seed_versao, revisao_dados, conta_padrao:"ACC-01", simplificacoes, ultimo_backup_em, backup_status}` /200 | 503 |
| GET `/api/v1/contas` | Sessão | `{itens:[ContaResumo ×3]}` /200 | 409 sessão encerrada |
| POST `/api/v1/sessao/entrar` | `{conta_id}` | `{conta:ContaResumo, preferencias_pendentes:boolean}` /200 | 404 conta |
| GET `/api/v1/consentimentos/ofertas/{conta_id}` | Sessão/conta | ConsentimentoOfertasDTO, `versao=0`/tudo false se ausente /200 | 404 |
| PUT `/api/v1/consentimentos/ofertas/{conta_id}` | ConsentimentoOfertasInput | Snapshot completo com nova versão, horários e caminho de alteração /200 | 409 versão esperada |
| GET `/api/v1/consentimentos/open-finance/{conta_id}` | Sessão/conta | `{status:"NAO_INFORMADO" ou estado, versao, consentimento_id, escopo, criado_em}` /200 | 404 |
| POST `/api/v1/consentimentos/open-finance/{conta_id}` | `{autorizar:boolean, texto_versao:"OF-1", versao_esperada:int}` | Novo snapshot AUTORIZADO ou RECUSADO /200 | 409 versão |
| DELETE `/api/v1/consentimentos/open-finance/{conta_id}` | Query `versao_esperada` inteiro | Snapshot REVOGADO e leitura corrente invalidada /200 | 409 versão |
| GET `/api/v1/capacidades/painel-dividas/catalogo/semantico` | Query `versao=SEM-1` opcional | `{versao, proprietario, granularidade, metricas:[MetricaSemantica ×6], deduplicacao, atualizacao}` /200 | 404 versão |
| GET `/api/v1/capacidades/painel-dividas/{conta_id}` | Query `consumidor` obrigatório; `reprocessar=false` opcional | PainelDividasDTO, execução Gold e linhagem /200 | 403 sem consentimento; 503 fonte/qualidade |
| GET `/api/v1/motor/regras` | Query `versao` opcional | `{versao, parametros, produtos, matriz_fit, carencia_pix_referencia_horas, carencia_pix_efetiva_horas, simplificacoes}` /200 | 404 versão |
| POST `/api/v1/ofertas/disparar` | `{conta_id, modalidade, valor_brl?:Money, prazo_meses?:int}`; valor/prazo juntos | `{oferta_id, permitida:true, notificacao:NotificacaoDTO}` /200 | 403 opt-out/risco/fit; 422 prospectiva |
| GET `/api/v1/notificacoes/{conta_id}` | Query `limite=20` máximo100 | `{itens:[NotificacaoDTO]}` somente permitidas /200 | 404 |
| PATCH `/api/v1/notificacoes/{conta_id}/{oferta_id}/lida` | Sem body | `{oferta_id,lida_em}` /200; operação repetível | 404 de outra conta |
| POST `/api/v1/pix/destinatarios/consultar` | `{conta_id, chave_pix, valor_brl}` | `{consulta_id, destinatario, valor_brl, confirmado:false, expira_em}` /200 | 404 chave; 422 valor |
| POST `/api/v1/pix/destinatarios/confirmar` | `{conta_id,consulta_id,confirmo_destinatario:true}` | `{consulta_id,confirmado:true}` /200 | 409 expirada; 422 false |
| GET `/api/v1/pix/{consulta_id}/formas-pagamento` | Sessão/conta e consulta confirmada | FormasPixDTO /200 | 409 não confirmada/expirada |
| POST `/api/v1/pix/confirmar` | ConfirmacaoPixInput + idempotência | `{pix_id,valor_brl,valor_recebido_brl,forma_pagamento,novo_saldo_brl,contrato_id?}` /201 | 403 sem opt-in/consentimento; 409 usado; 422 saldo/risco/fit/pro-forma |
| POST `/api/v1/emprestimos/simular` | SimulacaoInput | RespostaSimulacao /200, inclusive NEGADO e MEDIO_FIT seguro | 403 autorização/consentimento; 422 entrada inválida; 409 contexto; 503 fontes/persistência |
| POST `/api/v1/emprestimos/contratar` | ContratacaoInput + idempotência | ContratoDTO + parcelas /201 | 403 autorização/consentimento; 409 expiração/consumida; 422 simulação negada/risco/fit/ciência/pro-forma |
| GET `/api/v1/emprestimos/{conta_id}` | Query `instituicao=TODAS ou BANESTES ou SICOOB` | `{itens:[ContratoDTO]}` /200 | 404 |
| GET `/api/v1/emprestimos/contratos/{contrato_id}/parcelas` | Sessão/conta | `{contrato_id, parcelas:[ParcelaDTO], custo_total_simulado_brl}` /200 | 404 fora de escopo |
| GET `/api/v1/auditoria/evidencias` | Filtros sessao_id/conta_id/correlation_id/acao; `apos_sequencia=0`, `limite=20` máximo100 | `{itens:[EvidenciaDTO], proximo_cursor, watermark}` /200 | 422 filtros |
| GET `/api/v1/observabilidade/eventos` | Sessão, correlation_id UUID, `apos_sequencia=0`, `limite=100` máximo500 | `{itens:[TraceEventoDTO],proximo_cursor,finalizado}` /200 | 404 correlação de outra sessão |
| POST `/api/v1/demo/reset` | `{confirmar:true}` + idempotência | `{sessao_anterior_id,nova_sessao_id,preservou_evidencias:true}` /200 | 422 confirmar false; 409 sessão |

Registrar rota literal `catalogo/semantico` antes de `/{conta_id}`. Rotas de contrato/parcelas têm segmentos suficientes para não colidir com `/emprestimos/{conta_id}`; declarar estáticas antes de dinâmicas e testar OpenAPI. Dados de sessões históricas são somente leitura via auditoria e histórico; nenhum comando altera sessão encerrada. Consulta de auditoria pode filtrar sessões anteriores para ferramenta do apresentador. Não expor documentação nem rotas de arquivos privados por static mount amplo.

## 4. DTOs de domínio

### Contas e consentimentos

`ContaResumo`: `{conta_id, nome_ficticio, iniciais, perfil, agencia_mascarada, conta_mascarada, saldo_brl, reserva_brl, renda_mensal_brl}`. Detalhes são todos sintéticos. As máscaras não são derivadas de capturas reais.

ConsentimentoOfertasInput exige todas as chaves abaixo; não interpretar campo omitido como autorização. `versao_esperada=0` cria primeira resposta; atualizações exigem versão corrente. Se Pix já estava true e continua true, preservar habilitado_em/eficaz_em; false→true reinicia carência. Qualquer revogação produz nova versão e evidência.

```json
{
  "versao_esperada": 0,
  "texto_versao": "OFERTAS-1",
  "modalidades": {
    "CONSIGNADO": true,
    "EMPRESTIMO_CLT": false,
    "CREDITO_PESSOAL": true,
    "ANTECIPACAO_CREDITO": false,
    "CREDITO_IMOBILIARIO": false,
    "FINANCIAMENTO_VEICULOS_BENS": false,
    "SAQUE_FGTS": false
  },
  "ofertas_credito_pix": false
}
```

ConsentimentoOfertasDTO adiciona `{consentimento_id,conta_id,versao,criado_em,pix_habilitado_em,pix_eficaz_em,carencia_referencia_horas:24,carencia_efetiva_horas,caminho_alteracao:"Menu → Novidades → Preferências de Ofertas"}`. No estado ausente, IDs/horários nullable. Consentimento OF tem escopo fixo demonstrativo `DIVIDAS_OPEN_FINANCE` e `CONSULTA_SCR_SIMULADA`; o segundo não é apresentado como autorização jurídica real ao SCR.

### Capacidade e catálogo

PainelDividasDTO contém conta_id, seis métricas canônicas, renda_mensal_brl, renda_livre_brl, maior_atraso_scr_dias, atualizado_em, execucao_id, semantica_versao e:

- `contratos[]`: `{chave_canonica,instituicao_id,instituicao_nome,contrato_origem_id,modalidade,saldo_devedor_brl,parcela_mensal_brl,atraso_dias,fontes,contrato_id}`. contrato_id é ID fictício conhecido nos ledgers dos mocks; não consultar contrato de outra conta.
- `evolucao_mensal[]`: `{competencia,tipo,divida_total_brl,parcela_mensal_brl}`; tipo HISTORICO_FICTICIO/ATUAL/PROJECAO.
- `por_instituicao[]`: `{instituicao_id,nome,divida_total_brl,parcela_mensal_brl,participacao_pct}`.

MetricaSemantica: `{nome,descricao,formula,unidade,tipo,granularidade,fontes,proprietario,versao,politica_nulos}`. As fórmulas e nulidade são as do Plano §5; não copiar algoritmo divergente no squad consumidor. Linhagem detalhada referencia bronze_id/silver_id/caminhos e conflitos em arquitetura_dados.qualidade; payloads brutos podem ser vistos pelos eventos de fontes no histórico.

### Crédito

```json
{
  "conta_id": "ACC-03",
  "modalidade": "CREDITO_PESSOAL",
  "valor_brl": 100000.00,
  "prazo_meses": 12,
  "canal": "SOLICITACAO_CLIENTE"
}
```

SimulacaoInput: campos acima; `canal` SOLICITACAO_CLIENTE ou PIX; `consulta_pix_id` obrigatório exclusivamente em PIX e vinculado ao mesmo recebedor/valor confirmado. Não aceitar taxa, parcela ou flag de vulnerabilidade vindas do frontend.

SimulacaoDTO: `{simulacao_id,conta_id,modalidade,valor_brl,prazo_meses,taxa_mensal_pct,parcela_brl,parcela_pro_forma_brl,custo_total_simulado_brl,total_juros_brl,exclusoes_custo:["IOF","SEGUROS","TARIFAS"],expira_em,aprovada,resultado,motivos:[{codigo,mensagem,no}],exige_ciencia_alerta,cronograma,antes,depois,parcela_maxima_segura}`. DTO concreto: SimulacaoResposta, envelope RespostaSimulacao, validados na emissão antes do commit. Árvore/versões ficam também no envelope. Avaliação concluída retorna 200 e erro=null, incluindo NEGADO. Na recusa precoce, simulacao_id/expira_em/antes/depois/parcela_maxima_segura são null e cronograma é vazio; não há registro financeiro de simulação. Proposta negada prospectiva mantém simulacao_id persistido para rastreio, antes/depois e máximo; nunca permite contratação. Criação e expiração partem do mesmo relógio de negócio; auditoria usa UTC real.

ContratacaoInput: `{conta_id,simulacao_id,aceito_condicoes:true,ciencia_alerta:boolean}`. `ciencia_alerta=true` obrigatório em MEDIO_FIT; para ALTO_FIT aceita false. Não permitir usar simulação PIX na rota de empréstimo comum: consumir pelo endpoint de confirmação Pix, atomicamente. Falha de revalidação pode retornar nova decisão Antes/Depois sem consumir a simulação, mas não aprovar silenciosamente mudando condições financeiras.

ContratoDTO: `{contrato_id,instituicao_id,conta_id,modalidade,principal_brl,saldo_devedor_brl,taxa_mensal_pct,prazo_meses,parcela_mensal_brl,custo_total_simulado_brl,contratado_em,status,parcelas_url}`. ParcelaDTO: `{numero,vencimento,valor_brl,amortizacao_brl,juros_brl,saldo_apos_brl,status}`. Não implementa pagamento de parcelas; listagem é a função requerida.

### Pix, notificações e evidências

FormasPixDTO: `{consulta_id,destinatario_confirmado:true,formas:[{tipo:"SALDO",disponivel,saldo_brl}, {tipo:"CREDITO",disponivel:true,exige_simulacao:true}],credito_omitido_motivo,carencia_efetiva_horas,carencia_referencia_horas,modo}`. O item CREDITO é **omitido** quando sem autorização/inelegível; o motivo pode explicar indisponibilidade sem oferecer atalho de contratação. A resposta de formas não concede crédito antecipadamente.

ConfirmacaoPixInput: `{conta_id,consulta_id,forma_pagamento:"SALDO"|"CREDITO",tipo_pix:"IMEDIATO",simulacao_id?,aceito_condicoes?,ciencia_alerta?}`. SALDO não aceita simulacao_id; CREDITO exige simulação PIX aprovada e ciências necessárias. Consulta expira em 10min; mudar valor ou destinatário exige nova consulta/confirmação.

NotificacaoDTO: `{oferta_id,modalidade,titulo,mensagem,criada_em,lida_em}`. Somente ofertas PERMITIDA entram no sino; mensagem não promete pré-aprovação sem simulação.

EvidenciaDTO: `{sequencia,evidencia_id,sessao_id,conta_id,correlation_id,acao,origem_api,timestamp_utc,retencao_ate,politica_retencao,http_status,documento_canonico_json,hash_sha256}`. Hash é recalculável conforme Plano §8. Endpoint de auditoria não permite edição/exclusão.

TraceEventoDTO: `{evento_id,correlation_id,sequencia,etapa,estado,origem_api,timestamp_utc,duracao_ms,detalhes}`. Para HTTP, detalhes inclui `{metodo,endpoint,status_http,request,response,evidencia_id}`; etapas de dados incluem contagens/linhagem, e de motor incluem nó/regra/status. A UI usa somente dados retornados, com escaping.

## 5. APIs externas simuladas

Mesmo envelope e propagação de correlação/sessão; `meta.origem_api` é sempre externa correspondente. Chamadas OF/SCR recebem `X-Consentimento-ID`, conferem consentimento atual da conta e registram evidência própria. Não aceitar consulta externa sem autorização só porque o usuário conhece a URL. Não há tráfego para servidores reais do BCB/Open Finance/Sicoob.

| Método/rota | Request | dados / resultado |
| --- | --- | --- |
| GET `/external/open-finance/v1/contas/{conta_id}/contratos` | Headers sessão/correlação/consentimento; query competencia opcional YYYY-MM | `{provider:"OPEN_FINANCE",revisao_dados,atualizado_em,contratos:[ContratoOF],historico:[SnapshotOF]}` /200; 403 consentimento, 404 conta, 503 fixture de falha. |
| GET `/external/scr/v1/clientes/{conta_id}/operacoes` | Mesmo contexto e filtro | `{provider:"SCR_BACEN",revisao_dados,data_base,operacoes:[OperacaoSCR],historico:[SnapshotSCR]}` /200; 403/404/503. |
| POST `/external/banco-externo/v1/emprestimos/contratar` | `{conta_id,valor_brl,prazo_meses}` + idempotência; parâmetros técnicos 100…1.000.000 e 1…24 meses | `{contrato:ContratoDTO,parcela_mensal_brl,revisao_dados,refletido_em:["OPEN_FINANCE","SCR_BACEN"],politica:"SIMULADOR_EXTERNO_SEM_MOTOR_BANESTES"}` /201; 409 replay conflitante/sessão, 422 entrada. |

ContratoOF: `{institutionId,contractId,productCode,outstandingBalance,monthlyInstallment,currency:"BRL",updatedAt}`. Identidade inicial Sicoob sintética: `institutionId="SICOOB"`, `contractId="EXT-ACC-02-001"`, saldo 3000 e parcela 200. Adapter usa institutionId+contractId para chave. Histórico inclui competence, saldo/parcela, sem incluir empréstimo novo antes de sua contratação.

OperacaoSCR: `{instituicao_id,numero_contrato,modalidade,saldo_devedor_centavos,prestacao_mensal_centavos,dias_atraso,data_atualizacao}`. Mesmo contrato inicial acima, saldo 300000 centavos/parcela 20000, atraso 0 (45 no seed Carlos). Mapper faz centavos→BRL uma única vez; SCR não é somado novamente a OF. Os schemas distintos existem para demonstrar adapter e dedupe, não para imitar contratos oficiais reais.

`arquitetura_dados` da chamada externa isolada descreve `aplicavel=false` enquanto não houver pipeline; resposta Sicoob informa revisão nova e invalidação, sem fingir Gold já recalculada. A consulta Banestes subsequente integra as fontes e fornece arquitetura completa. `motor_decisao.aplicavel=false` em Sicoob, que é mecanismo narrativo para mostrar risco adquirido fora do Banestes; não representa um crédito aprovado por risco real.

## 6. Erros de domínio e exemplos de decisão

| HTTP | Código | Condição / ação do cliente |
| --- | --- | --- |
| 403 | OFERTA_NAO_AUTORIZADA | Sem opt-in da modalidade/Pix; orientar preferências sem alterar automaticamente. |
| 403 | CONSENTIMENTO_OF_AUSENTE ou REVOGADO | Não consultar fontes; solicitar escolha explícita. |
| 200 na simulação / 403 na oferta / 422 na efetivação | VULNERABILIDADE_ALTA | Dinheiro novo vedado por política demo; orientar Painel/educação. |
| 200 na simulação / 403 na oferta / 422 na efetivação | MODALIDADE_INCOMPATIVEL_RISCO | MODERADA com produto fora de Consignado/FGTS. |
| 200 na simulação / 403 na oferta / 422 na efetivação | PRODUTO_SEM_FIT | Falta elegibilidade/adequação; explicar qual requisito sintético. |
| 404 | RECURSO_NAO_ENCONTRADO | Conta/contrato/chave/versão inexistente ou fora do escopo. |
| 409 | SIMULACAO_EXPIRADA, SIMULACAO_CONSUMIDA, CONTEXTO_DIVERGENTE | Refazer fluxo na conta correta; não reaproveitar condições vencidas. |
| 409 | VERSAO_CONCORRENTE, IDEMPOTENCIA_CONFLITANTE, SESSAO_ENCERRADA | Atualizar estado ou usar chave de nova intenção. |
| 422 | VALIDACAO, DESTINATARIO_NAO_CONFIRMADO, CIENCIA_NECESSARIA | Corrigir payload/confirmar conscientemente. |
| 200 na simulação / 422 na oferta ou efetivação | PRO_FORMA_EXCEDE_CAPACIDADE | Reduzir valor/parcela usando parcela_maxima_segura. |
| 422 | SALDO_INSUFICIENTE, TIPO_PIX_NAO_SUPORTADO | Não debitar; não habilitar crédito automaticamente. |
| 503 | FONTE_INDISPONIVEL, DADOS_INSUFICIENTES | Não aprovar nem publicar consolidação parcial como completa. |
| 503 | AUDITORIA_INDISPONIVEL | Rollback; auditoria.registrada=false; permitir tentar novamente. |
| 500 | ERRO_INTERNO | Mensagem genérica; correlação para diagnóstico, sem stack trace. |

Exemplo parcial de recusa de EFETIVAÇÃO 422 (o envelope completo da seção 2 continua obrigatório). Na SIMULAÇÃO concluída, esse mesmo motivo vai em dados.motivos com HTTP 200 e erro=null:

```json
{
  "erro": {
    "codigo": "PRO_FORMA_EXCEDE_CAPACIDADE",
    "mensagem": "A nova parcela ultrapassa sua capacidade segura na simulação.",
    "detalhes": {"parcela_maxima_segura": 2480.00},
    "recuperavel": true
  },
  "motor_decisao": {
    "aplicavel": true,
    "resultado": "NEGADO",
    "regras_versao": "POL-DEMO-1",
    "fit_versao": "FIT-DEMO-1",
    "produto_versao": "PROD-1",
    "canal": "SOLICITACAO_CLIENTE",
    "flag_vulnerabilidade": "BAIXA",
    "fit_produto": "MEDIO_FIT",
    "trilha_arvore": [
      {"ordem": 1, "no": "N1_GOVERNANCA", "nome": "Governança", "status": "PASSOU", "regra_chave": "canal_voluntario", "regra_versao": "POL-DEMO-1", "entrada": "SOLICITACAO_CLIENTE", "limite": null, "motivo": "Solicitação do cliente, com dados autorizados"},
      {"ordem": 2, "no": "N2_VULNERABILIDADE", "nome": "Vulnerabilidade", "status": "PASSOU", "regra_chave": "limite_vulneravel_pct", "regra_versao": "POL-DEMO-1", "entrada": 4.00, "limite": 35.00, "motivo": "Situação atual BAIXA"},
      {"ordem": 3, "no": "N3_FIT", "nome": "Adequação", "status": "ALERTA", "regra_chave": "fit_poupador_pessoal", "regra_versao": "FIT-DEMO-1", "entrada": "POUPADOR", "limite": null, "motivo": "Compare o custo do crédito com sua reserva"},
      {"ordem": 4, "no": "PRO_FORMA", "nome": "Antes e Depois", "status": "BLOQUEADO", "regra_chave": "parcela_maxima_segura", "regra_versao": "POL-DEMO-1", "entrada": 3000.00, "limite": 2480.00, "motivo": "Comprometimento futuro acima de 35%"}
    ],
    "prospectiva": {
      "aplicavel": true,
      "antes": {"renda_mensal_brl": 8000.00, "parcela_mensal_consolidada_brl": 320.00, "indice_comprometimento_renda_pct": 4.00, "renda_livre_brl": 7680.00},
      "depois": {"renda_mensal_brl": 8000.00, "parcela_mensal_consolidada_brl": 3320.00, "indice_comprometimento_renda_pct": 41.50, "renda_livre_brl": 4680.00},
      "parcela_nova_brl": 3000.00,
      "parcela_maxima_segura": 2480.00,
      "aprovado": false,
      "motivos": ["COMPROMETIMENTO_FUTURO_ACIMA_LIMITE"]
    }
  }
}
```

Os R$3.000 do exemplo são saída ilustrativa do cálculo, nunca parcela aceita como entrada do cliente. Testes de endpoint devem gerar valor/prazo correspondente por cálculo do produto e reconciliar o cronograma.

## 7. Matriz de interoperabilidade entre squads

| Produtor → consumidor | Contrato/rota | Invariantes / evidência de alinhamento |
| --- | --- | --- |
| Canais/App → Consentimentos | GET/PUT ofertas; POST/DELETE OF | Opt-in granular, versão concorrente e UTC; EV-01/EV-06. |
| CRM → Motor/Ofertas | POST ofertas/disparar | Sem envio após opt-out, sem dinheiro novo ALTA; identidade da modalidade; EV-04/EV-02. |
| Dados → App PF | GET capacidade, consumidor APP_PF_BANESTES | Gold e catálogo únicos, gráficos reconciliados; EV-05/EV-06. |
| Dados → Risco | GET capacidade, consumidor MOTOR_CREDITO_RISCO | Mesma execução/semântica, revisão atual e origem de limiares; EV-02/EV-05. |
| Dados → CRM | GET capacidade, consumidor CRM_OFERTAS_602 | Flag e qualidade idênticas às do App; EV-04/EV-05. |
| Integração → Dados | OF + SCR /external/* | Correlation-ID, consentimento, identidade canônica e moedas/unidades; EV-05. |
| Crédito → Core | Simular/contratar/parcelas | Pro-forma, atomicidade, revalidação e idempotência; EV-02/EV-03. |
| Pix → Crédito/Consentimentos | Consultar/confirmar/formas/Pix + simulação | Identidade antes de pagamento, opt-in específico, carência sinalizada; EV-01/EV-03. |
| Sicoob simulado → OF/SCR → Dados | POST empréstimo externo e duas leituras | Revisão incrementada, mesmo contrato nas duas fontes e uma parcela consolidada; EV-05/EV-02. |
| Todos → Auditoria | Serviço evidência + GET evidencias | Documento canônico, cinco anos, UTC e append-only; EV-01/EV-05. |
| Todos → Apresentação | Trace/eventos/envelope | Request/response reais, origem externa explícita e sequência única; EV-05/EV-06. |

Adapters são fronteiras de tradução, sem reimplementar política de decisão. Evoluções compatíveis podem adicionar campo opcional com nova versão minor; renomear/remover campo ou mudar unidade/semântica exige major e rota `/api/v2`, alinhamento entre squads e alteração SDD aprovada. Consumers não dependem do nome físico de coluna SQLite.

## 8. OpenAPI e verificação de contratos

Definir modelos Request/Response/Envelope e exemplos para todos os status da tabela, enums e validação estrita de extras. GET `/docs` oferece navegação; GET `/openapi.json` publica 3.0.3 validado, com origem externa em tags `Externa — Open Finance`, `Externa — SCR`, `Externa — Banco Sicoob`. Rotas internas usam tags por capacidade. Docs expõem endpoints simulados, sem credenciais. Schema de auditoria deve refletir os casos registrado/não aplicável/falha e não prometer UUID inexistente.

Verificar: schema/versão real, literais antes de parâmetros, exemplos JSON válidos, 200/201/403/409/422/503 reais, identidade/correlação propagada, campos externos traduzidos e dedupe, mesmos resultados para consumidores, documentação sob prefixo Colab. A matriz é proposta de contrato; não representa aceite já recebido dos squads.

## 9. CHG-02 — contrato documental aprovado

RF-29/30 e CHG02-CA-01…10 receberam aprovação explícita em 24/12/2026. Não se cria rota de negócio ou de execução de API pelo modal. GET `openapi.json` continua retornando diretamente o documento OpenAPI 3.0.3 existente; GET `docs` continua oferecendo a documentação geral. Ambos são resolvidos relativamente ao prefixo da página.

Cada operação de `/api/v1/*` e `/external/*` deverá oferecer `operationId` único e estável, `summary`, `description`, tags e seus parâmetros/requestBody/responses reais. Os tipos/restrições são derivados dos schemas existentes, sem uma segunda especificação manual divergente. Documentação descreve os erros implementados por operação. Tags/operação da resposta do schema determinam o fragmento de navegação no Swagger; não usar caminho concreto/UUID como identificador de operação.

Metadados opcionais por operação, sem alterar o envelope de negócio:

| Campo de `x-demo` | Tipo e finalidade |
| --- | --- |
| `origem_api` | Valor do enum OrigemAPI existente; identifica operação interna ou provedor local simulado. |
| `regras_aplicaveis` | Lista de objetos `{chave, descricao, referencia}` com strings controladas pelo servidor. Explica validações/consentimentos/políticas já implementados; referência é identificador/texto e não URL executável. |
| `etapas_dados` | Lista de strings explicando as etapas de dados aplicáveis à operação, ou lista vazia se não aplicável. |
| `auditoria` | String que descreve se/como a operação produz evidência; não contém UUID fabricado nem substitui a auditoria real da chamada. |

Não colocar parâmetros numéricos independentes ou uma política paralela em `x-demo`; remeter às regras existentes e identificar que são da demonstração. Motor, versões, limites, pro-forma, linhagem e IDs efetivamente usados vêm exclusivamente do response selecionado ao mostrar “Resultado desta chamada”. Respostas antigas não são reinterpretadas com versões atuais.

O consumidor documental identifica método/template, preserva query/caminho concreto como contexto e resolve somente referências locais `#/components/schemas/...`, com controle de ciclos. Não buscar `$ref` remotos nem executar conteúdo HTML/links recebidos. Sem schema/matching, apresentar estado indisponível e acesso geral a `docs`; antes da primeira chamada, o controle contextual permanece indisponível.

Abrir documentação ou ampliar JSON não repete GET de negócio/POST, não altera contratos/saldos/consentimentos e não cria evidência regulatória. Consulta ao schema é documental e não sobrescreve o Raio-X/histórico da chamada que motivou a abertura. Snapshots para os modais são locais em memória. Nenhum impacto no DDL, na política de retenção ou na versão pública 1.0.0.

## 10. CHG-03 — apresentação visual proposta, sem mudança de API

O [CHG-03](changes/CHG-03-redesign-novo-layout.md), RF-31/CA-31, recebeu aprovação explícita em 24/12/2026: “sim, aprovo”. A mudança proposta reorganiza o HTML/CSS e a apresentação da timeline conforme `novo-layout.png`; não altera rotas, métodos, status HTTP, modelos Pydantic, envelopes, versão OpenAPI, semântica de dados ou contratos entre squads. Nenhuma migração SQLite é necessária.

Os dados exibidos continuam derivados da chamada/evento selecionados: origem interna/externa, endpoint, status, duração, request, response, stack, correlação, árvore e auditoria. Círculos verdes, neutros, alertas e bloqueios apenas representam os estados já existentes; não constituem nova regra de decisão. UUIDs, contagens, tempos e respostas presentes na imagem de referência não serão copiados como valores fixos.

Documentação por método/template, snapshots dos modais Request/Response e histórico mantêm o contrato do CHG-02. Interações locais mantêm a distinção de ausência de HTTP/auditoria do CHG-01. A tela pode manter a última chamada no Raio-X enquanto o fluxo descreve navegação local, desde que os contextos sejam identificados claramente.

GET / continua retornando HTML no-store com assets inline/embutidos; fetch, `openapi.json` e `docs` conservam o prefixo relativo do Colab. O navegador não recebe a referência privada nem depende de novas CDNs/fontes remotas. Verificações: CHG03-CA-04…10, além da regressão dos contratos aprovados.

## 11. CHG-04 — apresentação contextual em cadeia (proposta)

Correção de clareza autorizada por “Corrija”: APP passa a **Origem · App bancário** e LOCAL exibe o nome da ação no título. Mudança textual de RF-33, sem alteração de contrato.

**CHG-05 aprovado explicitamente por “aprovo” em 24/12/2026:** `GET /api/v1/contas` e `GET /api/v1/motor/regras` são consultas técnicas sem evidência, inclusive nos erros; preservar método/rota/modelo/dados/status apropriado e correlação, com `auditoria.registrada=false`, `aplicavel=false`, campos de evidência/retencao/política/hash nulos e lista relacionada vazia. Atualizar OpenAPI/x-demo. Classificação exclusivamente no servidor, sem opt-out de auditoria pelo cliente. Demais ações de domínio e evidências históricas permanecem conforme contratos vigentes. Sem DDL. Detalhes e seis BDD em [CHG-05](changes/CHG-05-inicializacao-sem-auditoria-regulatoria.md); T-63 registrada antes do código.

O [CHG-04](changes/CHG-04-ordem-paineis-layout-v2.md), RF-32/33/34, recebeu aprovação explícita “aprovo” em 24/12/2026. Propõe mudar a ordem dos painéis e a projeção/animação de etapas existentes, sem acrescentar rotas, campos, parâmetros, DTOs ou schema de banco.

Fontes de verdade continuam sendo a interação local observada, os eventos de `GET api/v1/observabilidade/eventos` filtrados pela correlação e os resultados reais do envelope, incluindo motor_decisao, arquitetura_dados, auditoria e origem. A sequência existente do trace e a ordem dos nós avaliados fundamentam o caminho mostrado. Lista de capacidades possíveis não comprova execução: não incluir fonte não consultada, nova Bronze/Silver/Gold ao usar cache ou nó não avaliado após bloqueio. Uma contratação externa direta não inventa uma passagem pela API interna. Na indisponibilidade de eventos, não preencher um caminho por suposição.

O frontend mantém em memória identidade de interação e fila de apresentação, com primeiro card imediato, demais a cada 120ms e cancelamento ao trocar de ação. Isso não muda tempo medido da API, timestamps, correlação, evidências ou respostas; não introduz espera no backend nem bloqueia retorno HTTP. Polling atualiza estados sem reiniciar/duplicar a sequência. Respostas tardias de outra interação não substituem o fluxo selecionado. Histórico conserva chamadas reais e seleção explícita pode reconstruir seu fluxo com contexto histórico.

Navegação local não gera HTTP financeiro ou evidência; mostra somente App → Ação local → Interface atualizada. A lista de etapas não aplicáveis pode continuar existindo no envelope/JSON documental, mas não produz cards no fluxo. Modais documentais, snapshots e visualizadores completos mantêm os contratos CHG-02. Movimento reduzido elimina espera/transição visual. Recursos permanecem inline, no-store e relativos ao proxy Colab. Verificações: CHG04-CA-01…10 e regressão dos contratos vigentes.

## Resultado local do CHG-06

A revisão de nomes de repositórios confirmada por “exatamente” altera somente identificadores Python internos e seus usos; métodos/URLs HTTP, operationIds, schemas, envelope e demais contratos públicos permanecem iguais.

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


Compatibilidade CHG-23 validada: PixPayment admite simulacao_cartao_id somente em CARTAO; em SALDO/CREDITO, o campo novo omitido/null não é acrescentado ao payload canônico de execução. Preservam-se os sete campos anteriores e a impressão digital de idempotência dos recibos legados. Cartão mantém payload próprio e reconciliação201/202 documentada no CHG aprovado.
