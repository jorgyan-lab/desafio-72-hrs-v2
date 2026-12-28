# CHG-64 — Remover aviso demonstrativo da Home e corrigir sobreposição do selo "Consolidado (Open Finance + SCR)"

**Proposta SDD em análise (`AGENTS.md` §1.4). Aguardando aprovação explícita do usuário antes de editar `app/static/js/app.js`, `app/static/css/style.css`, validar no Chromium e publicar.**

## 1. Objetivo e escopo

Aplicar dois ajustes pontuais de limpeza e layout no smartphone:

1. **Home limpa (`app/static/js/app.js`):**
   - Remover o rodapé `${hint('Ambiente demonstrativo · todas as operações e os dados são fictícios.')}` da tela inicial `home()`.
2. **Selo `"Consolidado (Open Finance + SCR)"` sem sobreposição (`app/static/js/app.js` + `app/static/css/style.css`):**
   - Em `debtDetails()`, mover `<span class="badge-new">Consolidado (Open Finance + SCR)</span>` para fora do `<small>Modalidade: ...</small>` em linha própria dentro de `<article class="contract-item">`;
   - Definir `.contract-item .badge-new{display:inline-block;margin:6px 0 2px;padding:3px 8px;line-height:1.3;white-space:normal;max-width:100%}` para que o selo verde fique integralmente contido no card, sem sobrepor texto ou outro card.

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Remoção do texto demonstrativo em `home()` e correção de posicionamento de `.badge-new` em `debtDetails()`. | Alteração em backend, 25 tabelas SQLite, 44/46 rotas OpenAPI ou Constituição (`sdd/01-constitution.md`). |
| Verificação automatizada no Chromium em `tests/test_browser.py` (`CA168-01`). | Demais telas do smartphone ou Painel Raio-X. |

## 2. Requisitos

- **RF-168** · Remover o texto `"Ambiente demonstrativo · todas as operações e os dados são fictícios."` da tela **Home** e garantir que o selo `"Consolidado (Open Finance + SCR)"` em **Detalhamento e filtros** seja exibido como bloco `inline-block` próprio dentro de seu `.contract-item`, sem sobrepor textos nem cards vizinhos.
- **RNF-72** · Preservar integralmente backend, SQLite, OpenAPI, payload leve e Constituição.

## 3. Critério de aceite (BDD)

1. **CA168-01 — Home sem aviso demonstrativo e selo Consolidado contido sem sobreposição no Chromium.**
   - Dado o cliente logado na **Home**; Então o texto `"Ambiente demonstrativo · todas as operações e os dados são fictícios."` não aparece na tela.
   - Dado **Carlos Devedor** em **Painel de Dívidas → Detalhamento e filtros** com Open Finance + SCR conectados; Quando medir `bounding_box` do `.contract-item .badge-new`, de seu `.contract-item` pai e do `<p>` irmão; Então o selo está 100% contido no card pai (`badge.y >= card.y`, `badge.y + badge.height <= card.y + card.height`, `badge.x + badge.width <= card.x + card.width`) e não sobrepõe o `<p>` (`badge.y + badge.height <= p.y + 1`).

## 4. Tarefas ordenadas

- [x] **T-426** — Especificar `CHG-64` (limpeza da Home e ajuste do selo Consolidado) e sincronizar os 5 documentos-base SDD.
- [ ] **T-427** — Obter aprovação explícita do usuário para `CHG-64`.
- [ ] **T-428** — Atualizar `app/static/js/app.js`, `app/static/css/style.css` e `tests/test_browser.py` (`CA168-01`), rodar `pytest -v`, registrar `validation/chg64.md`, commitar, publicar em `origin/main` e reiniciar servidor local.
