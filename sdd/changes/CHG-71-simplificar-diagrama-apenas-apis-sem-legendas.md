# CHG-71 — Remover barra de legendas e exibir apenas chamadas de API e retornos na Sequência ao vivo

**Status:** Aprovado explicitamente pelo usuário (`AGENTS.md` §1.4), implementado e validado (66 testes) na branch `feat/diagrama-endpoints-banco`.  
**Branch:** `feat/diagrama-endpoints-banco`.

## 1. Objetivo e escopo

Deixar o painel **`Diagrama: Endpoints ↔ Banco`** ainda mais limpo e direto ao ponto:

1. **Remover a barra de legendas (`.diagram-legend`):**
   - Excluir completamente os 6 badges de legenda (`→ Ida HTTP`, `→ API Externa`, `→ Leitura Banco`/`SQL Leitura`, `→ Gravação Banco`/`SQL Escrita`, `⇠ Volta OK`, `⇠ Volta Erro`) do cabeçalho do painel.
2. **Aba `Sequência ao vivo` (`#seq-svg`) — somente chamadas de API e retornos:**
   - Remover as setas intermediárias de leitura/gravação de banco e a 4ª raia `Banco SQLite` da aba **`Sequência ao vivo`**, exibindo **3 raias limpas**:
     `Canal (App Banestes / Agência Web)` ⇄ `API Interna (/api/v1/*)` ⇄ `APIs Externas (/external/*)`
   - Cada interação desenha exclusivamente as **chamadas de API (ida)** e os **retornos HTTP (volta)** em ordem cronológica, mantendo o clique em qualquer seta para abrir o modal com **Request JSON**, **Response JSON** e resumo das tabelas acessadas.
   - Atualizar o contador de métricas para mostrar apenas `N endpoints · M externas · X ms`.
3. **Aba `Mapa completo` preservada:**
   - Continua exibindo o mapa arquitetural completo dos canais, todos os endpoints (internos + externos) e as 25 tabelas do SQLite com destaque ao vivo de ida e volta.

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Remoção de `.diagram-legend` em `app/templates/index.html` e simplificação da aba `Sequência ao vivo` para 3 raias (somente chamadas HTTP e retornos HTTP) em `app/static/js/app.js`. | Alteração de backend (`app/database.py`, `app/http.py`, `app/topology.py`, `app/main.py`), 25 tabelas SQLite ou 45/47 rotas OpenAPI. |
| Atualização de `tests/test_browser.py` (`CA183-01`) comprovando ausência de `.diagram-legend` e presença exclusiva de chamadas de API e retornos na Sequência ao vivo. | Remoção da aba `Mapa completo`, alteração na branch `main` ou na Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-183** · Remover completamente a barra `.diagram-legend` do painel **Diagrama: Endpoints ↔ Banco** e restringir a aba **`Sequência ao vivo`** exclusivamente às **chamadas de API (ida)** e aos **retornos HTTP (volta)** nas 3 raias (`Canal` ⇄ `API Interna` ⇄ `APIs Externas`), preservando a aba **`Mapa completo`** e o modal de inspeção ao clicar.
- **RNF-79** · Preservar integralmente backend, 25 tabelas SQLite, 45/47 rotas OpenAPI, compatibilidade `Mobile`/`Agência Web`, Google Colab inline e a Constituição (`sdd/01-constitution.md`).

## 3. Critério de aceite (BDD)

1. **CA183-01 — Sem legendas e Sequência ao vivo exibindo apenas chamadas de API e retornos.**
   - Dado o simulador na branch `feat/diagrama-endpoints-banco`;
   - Quando o usuário carregar a página e clicar em **Entrar**;
   - Então o elemento `.diagram-legend` **não** existe no DOM;
   - E o diagrama `#seq-svg` renderiza apenas passos de chamada HTTP (`req` / `ext`) e retorno HTTP (`ret-ok` / `ret-err`), **sem** setas `sql-r` ou `sql-w` (3 chamadas de ida + 3 retornos de volta = 6 passos no login);
   - E clicar em qualquer seta continua abrindo `#inspector-dialog` com Request/Response JSON, e a aba **`Mapa completo`** continua listando todos os endpoints e as 25 tabelas.

## 4. Tarefas ordenadas

- [x] **T-452** — Especificar `CHG-71` (remover legendas e exibir apenas chamadas de API e retornos na Sequência ao vivo) e sincronizar os 5 documentos-base SDD.
- [x] **T-453** — Obter aprovação explícita do usuário para `CHG-71`.
- [x] **T-454** — Atualizar `app/templates/index.html`, `app/static/js/app.js`, `app/static/css/style.css` e `tests/test_browser.py` (`CA183-01`), rodar `pytest -v` (66 aprovados), registrar `validation/chg71.md`, commitar e reiniciar servidor local.
