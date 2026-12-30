# CHG-69 — Simulador Completo Banestes (Mobile + Agência Web + Fluxo + Raio-X) sobre 6 Apps FastAPI + 5 SQLites por Squad (branch `feat/microsservicos-squads`)

**Aprovado explicitamente pelo usuário antes da implementação (`AGENTS.md` §1.4). Implementado, validado (66 testes) e publicado na branch `feat/microsservicos-squads` (preservando `main` 100% intacta).**

## 1. Objetivo e escopo

Conectar a **interface completa do Simulador Banestes** (Smartphone Mobile + Agência Web 360º + Fluxo em tempo real + Raio-X da API + Chart.js + Log de Ofertas 5 anos + Relógio `+24h` + Reset) a uma **arquitetura distribuída real de 6 servidores FastAPI nas portas `8000..8005` com 5 bancos SQLite fisicamente separados (padrão *Database-per-Service*)**, executável em 1 único Google Colab com túnel Cloudflare HTTP/2 e totalmente compatível com o modo monolítico existente (`app/main.py`).

### Topologia dos 6 serviços FastAPI e posse exclusiva dos 5 bancos SQLite

| Porta | Serviço (`app/microservices/`) | Banco SQLite Isolado | Tabelas Sob Posse Exclusiva | Rotas & Responsabilidades |
| --- | --- | --- | --- | --- |
| `8000` | `gateway.py` (Front + API Gateway BFF + Coletor de Trace) | *(stateless — sem banco)* | — | Serve `GET /` (UI completa Mobile + Agência Web + Fluxo + Raio-X via `render_page()`), `GET /docs`, `GET /openapi.json`, `GET /api/v1/saude` (saúde do cluster), `GET /api/v1/observabilidade/interacoes/{id}/chamadas`, recebe eventos distribuídos (`POST /internal/trace/events`), faz fan-out de `reset`/`relogio` e roteia via HTTP real (`httpx2`) cada `/api/v1/*` e `/external/*` para o Squad dono da rota. |
| `8001` | `squad1.py` (Consentimentos & Autorizações · Res. 602/603) | `squad1_consentimento.db` | `consentimentos_ofertas`, `autorizacoes_servicos_externos` (2 tabelas *append-only* 5 anos) | `GET/POST /api/v1/clientes/{id}/preferencias-ofertas`, `GET/POST /api/v1/clientes/{id}/autorizacoes-externas`, `POST .../revogar`. Valida existência do cliente via HTTP no Squad 5 (`:8005`). |
| `8002` | `squad2.py` (Suitability & Enquadramento · Res. 602) | `squad2_suitability.db` | `avaliacoes_suitability` (1 tabela de trilha de avaliações) | `POST /api/v1/capacidades/suitability/{id}/avaliar`. Consulta perfil/renda/reserva do cliente via HTTP no Squad 5 (`:8005`), avalia `ALTO_FIT`/`MEDIO_FIT`/`SEM_FIT` e exceção de **Renegociação sem dinheiro novo**, gravando a avaliação em `squad2_suitability.db`. |
| `8003` | `squad3.py` (Painel de Dívidas & Medallion · Res. 601) | `squad3_painel.db` | `obrigacoes_open_finance`, `carteira_scr`, `datalake_bronze_raw`, `datalake_silver_dividas`, `semantic_painel_dividas`, `evidencias_painel_dividas` (6 tabelas) | `GET /api/v1/capacidades/painel-dividas/{id}`, `/evolucao`, `POST /simular`, `GET /external/open-finance/v1/obrigacoes/{id}`, `GET /external/scr/v1/carteira/{id}`. Consulta autorizações via HTTP no Squad 1 (`:8001`) e obrigações Core Banestes via HTTP no Squad 5 (`:8005`). |
| `8004` | `squad4.py` (Orquestrador de Ofertas & Sino · Res. 602) | `squad4_ofertas.db` | `evidencias_ofertas_disparadas`, `notificacoes_ofertas` (2 tabelas) | `POST /api/v1/ofertas/disparar` (orquestra via HTTP real `:8001` Consentimento + `:8003` Painel 601 + `:8002` Suitability), `GET /api/v1/clientes/{id}/notificacoes-ofertas`, `GET /api/v1/ofertas/auditoria`. |
| `8005` | `squad5.py` (Core Bancário, Contratos & Pix-Crédito · Res. 603) | `squad5_core_contratos.db` | `enderecos`, `tipos_contas`, `agencias`, `clientes`, `contas`, `chaves_pix`, `transacoes`, `cartoes_credito`, `emprestimos`, `parcelas_emprestimo`, `dados_profissionais`, `saldos_fgts`, `modalidades_emprestimo`, `restituicoes_ir`, `operacoes_pix_credito` (15 tabelas) | Clientes, contas, extrato, Pix (consulta, transferência e devolução Pix-Crédito/SPI), cartões, modalidades, Saque FGTS (`/simular` e `/contratar`), Financiamento de Veículos/Bens (`/simular` e `/contratar`), Caixa FGTS e Receita IRPF. Consulta Squad 1 (`:8001`) para consentimentos/carência 24h/autorizações e Squad 3 (`:8003`) para simulação obrigatória do Painel 601. |

### Observabilidade distribuída no Fluxo em tempo real e no Raio-X da API
- Cada microsserviço (`:8001..:8005`) anexa `squad`, `porta` e `banco_sqlite` no bloco `meta` de todas as respostas JSON e envia cada evento de chamada HTTP (`INICIADO` → `CONCLUIDO`/`FALHOU`, preservando `interacao_id`, `correlation_id`, `call_id` e `parent_call_id`) ao coletor central do Gateway (`:8000`).
- No **Fluxo em tempo real**, cada bloco exibe discretamente a tag do serviço real que respondeu (ex.: `Squad 4 · :8004`, `Squad 1 · :8001`, `Squad 3 · :8003`, `Squad 2 · :8002`, `Squad 5 · :8005`), além de manter os badges `↗ EXTERNO · ...` para Open Finance, SCR, Caixa, Receita e SPI.
- No **Raio-X da API**, a barra de origem/metadados mostra o Squad, a porta e o banco SQLite dono do endpoint selecionado, mantendo 100% do JSON Request/Response e o popup JSON no modo **Agência Web**.
- Em **Opções**, adiciona-se o item **Cluster (6 FastAPIs)** exibindo o status ao vivo de `:8000..:8005` e dos 5 arquivos `.db` (ou a indicação de modo monolítico quando rodado via `app.main:create_app`).

### Compatibilidade e Notebook Colab dedicado
- O modo monolítico original (`app/main.py`) e a PoC enxuta (`poc_microsservicos/`) continuam funcionando sem regressões (todos os 63 testes anteriores preservados).
- Novo orquestrador `app/microservices/cluster.py` (`BanestesMicroservicesCluster`) e novo notebook `colab/simulador_banestes_microsservicos.ipynb` (gerado via `tools/build_microservices_notebook.py`) clonando `--branch feat/microsservicos-squads`, subindo as 6 portas (`8000..8005`) com os 5 bancos SQLite em `/content/microsservicos/`, abrindo a porta `8000` no Colab e expondo túnel público Cloudflare HTTP/2.

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Pacote `app/microservices/` (6 apps FastAPI: `gateway.py`, `squad1.py`..`squad5.py`, `schemas.py`, `common.py`, `cluster.py`). | Qualquer commit na branch `main` (trabalho 100% isolado em `feat/microsservicos-squads`). |
| Exibição discreta de `Squad · :porta` nos cards do Fluxo, metadado de banco no Raio-X e modal `Cluster (6 FastAPIs)` em `Opções`. | Alterações em `sdd/01-constitution.md` ou `requirements.txt` (zero novas dependências). |
| Notebook `colab/simulador_banestes_microsservicos.ipynb` + script `tools/build_microservices_notebook.py`. | Remover ou quebrar `app/main.py` ou `poc_microsservicos/`. |
| Suíte `tests/test_microservices_full.py` (HTTP + banco separado + Playwright E2E no navegador). | — |

## 2. Requisitos

- **RF-178** · Distribuir todas as **44 rotas / 46 operações** do Simulador Banestes em **5 microsserviços FastAPI por Squad (`:8001..:8005`)** com **5 bancos SQLite fisicamente separados** (`squad1_consentimento.db`, `squad2_suitability.db`, `squad3_painel.db`, `squad4_ofertas.db`, `squad5_core_contratos.db`), mais o **Front/Gateway (`:8000`)** servindo a UI completa (`Mobile` + `Agência Web` + `Fluxo` + `Raio-X`).
- **RF-179** · Garantir comunicação inter-squads 100% via HTTP real (`httpx2`) com propagação de `X-Correlation-ID`, `X-Interacao-ID`, `X-Parent-Call-ID` e `X-Cliente-ID`, além de coleta distribuída de trace no Gateway `:8000` exibindo `squad`, `porta` e `banco_sqlite` no **Fluxo em tempo real** e no **Raio-X da API**, com sincronização de `reset` e `relogio/avancar` em todas as 5 instâncias.
- **RF-180** · Disponibilizar `app/microservices/cluster.py`, o item **Opções → Cluster (6 FastAPIs)** e o notebook `colab/simulador_banestes_microsservicos.ipynb` pronto para rodar no Google Colab na branch `feat/microsservicos-squads` com túnel Cloudflare HTTP/2.
- **RNF-77** · Preservar 100% do modo monolítico (`app/main.py`), dos 63 testes existentes, de `sdd/01-constitution.md`, de `requirements.txt`, das diretrizes oficiais do FastAPI 0.168 (`def` em rotas síncronas, `async def` com `await`, `max_body_size=1_048_576`) e da privacidade absoluta (dados 100% fictícios).

## 3. Critérios de aceite (BDD)

1. **CA178-01 — 6 servidores FastAPI saudáveis, 5 bancos SQLite fisicamente separados e paridade funcional completa.**
   - Dado o cluster completo iniciado via `BanestesMicroservicesCluster` em diretório temporário e 6 portas efêmeras;
   - Quando consultar `GET /api/v1/saude` no Gateway;
   - Então responde `HTTP 200` com `modo == 'MICROSSERVICOS'`, listando os 5 squads (`squad1`..`squad5`) online e comprovando em disco a existência dos 5 arquivos `.db` distintos (cada um contendo exclusivamente suas próprias tabelas).
2. **CA179-01 — Orquestração HTTP real entre portas com trace distribuído, carência 24h sincronizada e reset global.**
   - Dado Carlos Devedor e Mariana Boa Pagadora no cluster distribuído;
   - Quando disparar `POST /api/v1/ofertas/disparar` (`CREDITO_PESSOAL` e `RENEGOCIACAO_SEM_DINHEIRO_NOVO`), contratar `FINANCIAMENTO_VEICULOS_BENS`, autorizar `CREDITO_NO_PIX` + avançar `+24h` + efetuar Pix no cartão + devolver Pix-Crédito, e consultar `/api/v1/observabilidade/interacoes/{id}/chamadas`;
   - Então todas as jornadas respondem com os mesmos códigos HTTP e regras regulatórias BCB 601/602/603, o trace distribuído contém os saltos reais com `squad`, `porta` e `banco_sqlite` distintos (`:8001`..`:8005`), e `POST /api/v1/demo/reset` restaura de forma sincronizada os 5 bancos e relógios.
3. **CA180-01 — UI completa (Mobile + Agência Web + Fluxo + Raio-X) operando no Chromium sobre o cluster de 6 portas e notebook Colab válido.**
   - Dado o navegador Chromium aberto no Gateway (`GET /`) conectado aos 5 squads;
   - Quando entrar com Carlos/Mariana no Mobile, disparar uma oferta ativa e alternar para `Agência Web` abrindo o popup JSON de um card do Fluxo;
   - Então o Fluxo em tempo real exibe os badges `Squad X · :porta`, o Raio-X / popup JSON exibe `meta.squad`, `meta.porta` e `meta.banco_sqlite`, o modal `Opções → Cluster (6 FastAPIs)` lista os 6 serviços ativos, e `colab/simulador_banestes_microsservicos.ipynb` é um JSON de notebook válido apontando para `feat/microsservicos-squads`.

## 4. Tarefas ordenadas

- [x] **T-444** — Criar a branch isolada `feat/microsservicos-squads`, especificar `CHG-69` e sincronizar os 5 documentos-base SDD (`README.md`, `02-spec.md`, `03-plan.md`, `04-contracts.md`, `05-tasks.md`).
- [x] **T-445** — Obter aprovação explícita do usuário para `CHG-69`.
- [x] **T-446** — Implementar `app/microservices/` (`schemas.py`, `common.py`, `squad1.py`..`squad5.py`, `gateway.py`, `cluster.py`) com 5 bancos SQLite separados, roteamento HTTP real e coleta de trace distribuído.
- [x] **T-447** — Atualizar `app/static/js/app.js`, `app/static/css/style.css` e `app/templates/index.html` com badge discreto `Squad · :porta` no Fluxo/Raio-X e modal `Opções → Cluster (6 FastAPIs)`, preservando 100% do modo monolítico.
- [x] **T-448** — Criar `tools/build_microservices_notebook.py` → `colab/simulador_banestes_microsservicos.ipynb` e a suíte `tests/test_microservices_full.py` (HTTP + E2E Chromium), rodar `pytest -v` completo (63 existentes + 3 novos = 66 aprovados), registrar `validation/chg69.md`, auditar privacidade, commitar separadamente e publicar a branch `feat/microsservicos-squads`.
