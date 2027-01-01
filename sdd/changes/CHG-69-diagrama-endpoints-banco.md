# CHG-69 — Diagrama Ponta a Ponta (Endpoints ↔ Banco SQLite e Volta) no lugar de Fluxo e Raio-X

**Status:** Aprovado explicitamente pelo usuário (`AGENTS.md` §1.4), implementado e validado (66 testes) na branch `feat/diagrama-endpoints-banco`.  
**Branch dedicada:** `feat/diagrama-endpoints-banco` (preserva a `main` intacta com o layout original de Fluxo + Raio-X).

## 1. Objetivo e escopo

Substituir, nesta branch dedicada, os painéis **`Fluxo em tempo real`** (`aside.flow`) e **`Raio-X da API`** (`section.xray`) por um **painel unificado e interativo de Diagrama Ponta a Ponta** que mostra visualmente o percurso completo de **ida** (do App/Agência Web, passando por todos os endpoints internos e APIs externas, até as tabelas reais do SQLite) e de **volta** (do banco de dados retornando por cada camada até a resposta HTTP no app).

1. **Aba 1 (padrão) — `Sequência ao vivo (Ida e Volta)`:**
   - Diagrama de sequência vetorial por raias (`App / Canal` → `API Interna (/api/v1/*)` → `APIs Externas (/external/*)` → `Banco SQLite (Tabelas)`);
   - Para cada interação disparada no simulador (`Mobile` ou `Agência Web`), renderiza em ordem cronológica real:
     - **Setas de ida:** chamada HTTP raiz, subchamadas HTTP causais (internas e externas) e operações SQL reais (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) com as tabelas tocadas;
     - **Setas de volta:** retorno do SQLite (`dados`/`commit`), retorno das APIs externas e resposta HTTP final até o app (`2xx` em verde, `4xx/5xx` em vermelho, com latência em ms);
   - Resumo de métricas da interação no topo (`N endpoints · M externas · K tabelas SQLite · X ms`) e legenda visual.
2. **Aba 2 — `Mapa completo (Todos os Endpoints)`:**
   - Mapa arquitetural completo em 4 camadas conectadas por curvas SVG (`Canais` → `Endpoints Internos /api/v1/*` → `APIs Externas /external/*` → `25 Tabelas SQLite` agrupadas por domínio/Medallion/Auditoria);
   - Alimentado por catálogo real servido em `GET /api/v1/observabilidade/topologia`;
   - **Destaque ao vivo:** a cada ação no simulador, ilumina o caminho de ida e volta realmente percorrido (endpoints + externas + tabelas com selos `R`/`W`);
   - **Exploração manual:** filtro por domínio/busca e clique em qualquer endpoint ou tabela para destacar suas conexões de ida e volta até o banco.
3. **Inspeção sob demanda (Modal rápido ao clicar):**
   - Clicar em qualquer nó ou seta de endpoint (tanto na **Sequência ao vivo** quanto no **Mapa completo**) abre o modal `#inspector-dialog` mostrando:
     - Resumo da chamada (`método`, `endpoint`, `origem_api`, `status_http`, `duracao_ms`, `correlation_id`);
     - **Operações SQL reais executadas** (`SELECT`/`INSERT`/`UPDATE`/`DELETE`, tabelas tocadas e comando SQL sanitizado sem dados pessoais);
     - **Request (JSON enviado)** e **Response (JSON retornado)** da última execução daquela rota (ou metadados de contrato/tabelas quando clicado no Mapa antes de ser chamado).

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Branch dedicada `feat/diagrama-endpoints-banco` (sem alterar `main`). | Alteração nas regras regulatórias BCB 601/602/603 ou no comportamento funcional do app Banestes. |
| Captura real de SQL por requisição (`contextvars` + `sqlite3.set_trace_callback`) anexada ao `Trace` (`operacoes_banco` e `tabelas_tocadas`). | Alteração no schema SQLite (**25 tabelas** preservadas). |
| Novo endpoint técnico `GET /api/v1/observabilidade/topologia` (+1 rota técnica: **45 caminhos / 47 operações** OpenAPI 3.0.3). | Dependências externas de frontend (diagramas 100% HTML/SVG nativos, compatíveis com Google Colab inline/offline). |
| Painel único `Diagrama: Endpoints ↔ Banco` com 2 abas (`Sequência ao vivo` e `Mapa completo`) + modal de detalhe JSON/SQL em `index.html`, `style.css` e `app.js`. | Alteração na Constituição (`sdd/01-constitution.md`). |
| Atualização da suíte de testes (`tests/test_diagram_trace.py` e `tests/test_browser.py`) e registro em `validation/chg69.md`. | Publicação automática em `origin` sem pedido explícito. |

## 2. Requisitos

- **RF-178** · Instrumentar `app/database.py` e `app/http.py` com captura real de operações SQL por chamada HTTP rastreada (`SELECT`, `INSERT`, `UPDATE`, `DELETE`), anexando `operacoes_banco` (sanitizado, sem literais sensíveis) e `tabelas_tocadas` (resumo de leituras/escritas por tabela) em cada evento retornado por `GET /api/v1/observabilidade/interacoes/{interacao_id}/chamadas`.
- **RF-179** · Expor o endpoint técnico `GET /api/v1/observabilidade/topologia` retornando os canais, todos os endpoints de negócio internos (`/api/v1/*`) e externos (`/external/*`) com suas dependências HTTP e tabelas SQLite de leitura/escrita, e as **25 tabelas** do schema agrupadas por camada lógica.
- **RF-180** · Substituir os painéis **Fluxo em tempo real** e **Raio-X da API** pelo painel unificado **Diagrama: Endpoints ↔ Banco** com duas abas: **`Sequência ao vivo`** (mostrando graficamente cada ida e volta `App → Endpoints → APIs Externas → Tabelas SQLite → Volta ao App`) e **`Mapa completo`** (mostrando todos os endpoints até as 25 tabelas com destaque ao vivo da interação atual e filtro/seleção interativa), mantendo funcionamento nos modos `Mobile` e `Agência Web`.
- **RF-181** · Ao clicar em qualquer endpoint, seta ou passo no diagrama (`Sequência ao vivo` ou `Mapa completo`), abrir o modal `#inspector-dialog` exibindo os detalhes da chamada (Request JSON, Response JSON e operações SQL reais / tabelas tocadas).
- **RNF-77** · Preservar integralmente as **25 tabelas SQLite**, todas as regras de negócio das Resoluções BCB 601/602/603, os dados 100% fictícios, o empacotamento HTML inline (sem CDN externa) compatível com Google Colab e a integridade da Constituição (`sdd/01-constitution.md`).

## 3. Critérios de aceite (BDD)

1. **CA178-01 — Captura real de operações SQL no trace HTTP.**
   - Dado o servidor rodando na branch `feat/diagrama-endpoints-banco`;
   - Quando uma interação executar `POST /api/v1/sessao/entrar` ou `POST /api/v1/pix/transferencias`;
   - Então `GET /api/v1/observabilidade/interacoes/{interacao_id}/chamadas` retorna cada chamada HTTP com `operacoes_banco` não vazio contendo `operacao` (`SELECT`/`INSERT`/`UPDATE`), `tabelas` reais (ex.: `clientes`, `contas`, `transacoes`) e `sql_resumido` sanitizado, além do resumo `tabelas_tocadas`.
2. **CA179-01 — Catálogo de topologia completo (endpoints até o banco).**
   - Dado uma chamada `GET /api/v1/observabilidade/topologia`;
   - Então a resposta `200 OK` lista todos os endpoints de negócio (`/api/v1/*` e `/external/*`), suas ligações causais (`chama_endpoints`) e todas as **25 tabelas** do SQLite agrupadas por camada, sem gerar ruído no fluxo de negócio do usuário.
3. **CA180-01 — Substituição de Fluxo/Raio-X pelo Diagrama com duas abas e ida/volta ao vivo.**
   - Dado a página inicial carregada no navegador Chromium;
   - Então os painéis `Fluxo em tempo real` e `Raio-X da API` **não** são exibidos e o painel **Diagrama: Endpoints ↔ Banco** aparece com as abas **`Sequência ao vivo`** (ativa) e **`Mapa completo`**;
   - Quando o usuário clicar em **Entrar** no smartphone;
   - Então a aba **`Sequência ao vivo`** renderiza setas de **ida** (`App → /api/v1/sessao/entrar → /api/v1/clientes/1 e /preferencias-ofertas → SQLite`) e setas de **volta** (`SQLite → Endpoints → App 200 OK`);
   - E ao alternar para **`Mapa completo`**, exibe todos os endpoints conectados às tabelas do banco destacando o caminho recém-percorrido.
4. **CA181-01 — Inspeção detalhada JSON + SQL ao clicar no diagrama.**
   - Dado uma interação concluída no diagrama (`Sequência ao vivo` ou `Mapa completo`);
   - Quando o usuário clicar em um bloco/seta de endpoint (ex.: `POST /api/v1/sessao/entrar`);
   - Então o modal `#inspector-dialog` abre exibindo o status HTTP, as **operações SQL executadas** (com nomes de tabelas) e os blocos **Request JSON** e **Response JSON**.

## 4. Tarefas ordenadas

- [x] **T-444** — Criar branch `feat/diagrama-endpoints-banco`, especificar `CHG-69` e sincronizar os 5 documentos-base SDD (`README.md`, `02-spec.md`, `03-plan.md`, `04-contracts.md`, `05-tasks.md`).
- [x] **T-445** — Obter aprovação explícita do usuário para `CHG-69` antes de escrever código.
- [x] **T-446** — Implementar captura SQL real por chamada HTTP em `app/database.py` + `app/http.py` e o endpoint técnico `GET /api/v1/observabilidade/topologia` em `app/main.py` (com módulo `app/topology.py`).
- [x] **T-447** — Substituir Fluxo + Raio-X pelo painel **Diagrama: Endpoints ↔ Banco** (abas `Sequência ao vivo` + `Mapa completo` com SVG ida/volta + modal de detalhe JSON/SQL) em `app/templates/index.html`, `app/static/css/style.css` e `app/static/js/app.js` (compatível com `Mobile` e `Agência Web`).
- [x] **T-448** — Criar `tests/test_diagram_trace.py`, atualizar `tests/test_browser.py` para os critérios `CA178-01`..`CA181-01`, executar `pytest -v`, registrar `validation/chg69.md`, commitar separadamente (`docs(sdd):`, `feat(api):`, `feat(ui):`, `test(sdd):`) e reiniciar o servidor local na nova branch.
