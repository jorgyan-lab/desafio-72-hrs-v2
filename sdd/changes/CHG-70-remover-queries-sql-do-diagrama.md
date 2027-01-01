# CHG-70 — Remover exibição de queries SQL do painel "Diagrama: Endpoints ↔ Banco"

**Status:** Aprovado explicitamente pelo usuário (`AGENTS.md` §1.4), implementado e validado (66 testes) na branch `feat/diagrama-endpoints-banco`.  
**Branch:** `feat/diagrama-endpoints-banco`.

## 1. Objetivo e escopo

Limpar a visualização do painel **`Diagrama: Endpoints ↔ Banco`** e do seu modal de inspeção para que **não exiba queries SQL** (`SELECT ...`, `INSERT ...`, `UPDATE ...`, `DELETE ...` nem contagem de queries), mantendo o foco arquitetural no caminho completo de **ida e volta dos endpoints até as tabelas do banco**:

1. **Aba `Sequência ao vivo` (`#seq-svg`):**
   - Manter as setas de ida até a raia **`Banco SQLite`** e de volta para o endpoint, exibindo apenas a natureza do acesso e os **nomes das tabelas** (ex.: `Leitura · clientes, contas` ou `Gravação · contas, transacoes` na ida; `Retorno · 2 tabelas` ou `Gravado · 2 tabelas` na volta) — sem verbos SQL (`SELECT`/`INSERT`/`UPDATE`/`DELETE`) e sem contagem de queries.
2. **Cabeçalho, legenda, métricas e rodapé do painel (`#diagram-panel`):**
   - Legenda: `→ Leitura Banco` e `→ Gravação Banco` (no lugar de `→ SQL Leitura` / `→ SQL Escrita`);
   - Métricas: `N endpoints · M externas · K tabelas · X ms` (removendo `(Y SQL)`);
   - Rodapé e histórico: remover menções a `SQL` (ex.: `Clique em qualquer endpoint ou seta para inspecionar os detalhes`).
3. **Modal de inspeção (`#inspector-dialog`):**
   - Exibir apenas o resumo das **tabelas acessadas** (chips `tabela · Leitura` / `Gravação`), **Request (JSON enviado)** e **Response (JSON retornado)** — removendo completamente a lista `<ol class="sql-ops-list">` de comandos/queries SQL.
   - No modal de endpoint do Mapa completo, usar rótulos amigáveis (`Leitura` / `Gravação`) em vez de `SELECT` / `WRITE`.

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Remoção da exibição de queries SQL e termos SQL em `index.html` e `app.js` (e limpeza CSS não utilizada em `style.css`). | Alteração de backend, APIs (45/47 rotas) ou 25 tabelas SQLite (a instrumentação backend continua identificando as tabelas reais tocadas). |
| Atualização do teste E2E em `tests/test_browser.py` comprovando ausência de queries SQL (`SELECT * FROM`, `.sql-ops-list`) mantendo setas até o banco e volta. | Alteração na branch `main` ou na Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-182** · O painel **Diagrama: Endpoints ↔ Banco** (`Sequência ao vivo`, `Mapa completo`, legenda, métricas, histórico e modal `#inspector-dialog`) não deve exibir comandos/queries SQL nem verbos SQL (`SELECT`, `INSERT`, `UPDATE`, `DELETE`), mantendo visíveis o fluxo completo de ida e volta até o **Banco SQLite**, os nomes das tabelas acessadas (`Leitura` / `Gravação`) e os blocos de Request/Response JSON no modal.
- **RNF-78** · Preservar integralmente o backend (`app/database.py`, `app/http.py`, `app/topology.py`, `app/main.py`), as 25 tabelas SQLite, os 45 caminhos / 47 operações OpenAPI, a compatibilidade com `Mobile`/`Agência Web` e a Constituição.

## 3. Critério de aceite (BDD)

1. **CA182-01 — Diagrama e modal mostram ida e volta até as tabelas do banco sem exibir queries SQL.**
   - Dado o simulador na branch `feat/diagrama-endpoints-banco`;
   - Quando o usuário clicar em **Entrar** (ou realizar um **Pix**);
   - Então o diagrama **`Sequência ao vivo`** exibe as setas de ida até **`Banco SQLite`** (com os nomes das tabelas) e as setas de volta até o app, **sem** exibir `SELECT`, `INSERT`, `UPDATE`, `DELETE` ou contagem `SQL` na legenda, métricas ou setas;
   - E ao clicar em uma seta/endpoint para abrir o modal `#inspector-dialog`, o modal exibe os chips das tabelas acessadas + **Request JSON** + **Response JSON**, e **não** renderiza lista de queries SQL (`.sql-ops-list` ausente, sem `SELECT * FROM`).

## 4. Tarefas ordenadas

- [x] **T-449** — Especificar `CHG-70` (remover exibição de queries SQL do diagrama e do modal) e sincronizar os 5 documentos-base SDD.
- [x] **T-450** — Obter aprovação explícita do usuário para `CHG-70`.
- [x] **T-451** — Atualizar `app/templates/index.html`, `app/static/js/app.js`, `app/static/css/style.css` e `tests/test_browser.py` (`CA182-01`), rodar `pytest -v` (66 aprovados), registrar `validation/chg70.md`, commitar e reiniciar o servidor local.
