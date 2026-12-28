# CHG-63 — Corrigir tamanho dos botões radio em "Confirmar Pix → Forma de pagamento"

**Proposta SDD em análise (`AGENTS.md` §1.4). Aguardando aprovação explícita do usuário antes de editar `app/static/css/style.css`, validar no Chromium e publicar.**

## 1. Diagnóstico e objetivo

Em `app/static/css/style.css`, a regra `.phone-body input:not([type=checkbox])` aplica `width: 100%`, `min-height: 44px` e `padding: 12px 10px` com especificidade `(0,2,1)` — superior a `.pay-option input` `(0,1,1)` — e não excluía `type="radio"`. Por isso, os dois botões radio de **Confirmar Pix → Forma de pagamento** (**Saldo da conta** e **Cartão de crédito**) ficavam gigantes.

**Correção proposta (somente CSS em `app/static/css/style.css`):**
- Excluir `type="radio"` da regra de campos de texto: `.phone-body input:not([type=checkbox]):not([type=radio])`;
- Garantir explicitamente `.phone-body .pay-option input[type=radio]{width:16px;height:16px;min-height:0;padding:0;margin:2px 0 0;flex:none;accent-color:var(--blue)}`.

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Ajuste localizado em `app/static/css/style.css` + verificação de dimensões (`<= 20×20px`) no Chromium (`tests/test_browser.py`). | Alteração em HTML, JS, backend, 25 tabelas SQLite, 44/46 rotas OpenAPI ou Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-167** · Garantir que os botões `input[type=radio]` de **Forma de pagamento** (Saldo da conta e Cartão de crédito) em **Confirmar Pix** sejam exibidos em tamanho padrão (`16×16px`, sem herdar `width: 100%` ou `min-height: 44px`).
- **RNF-71** · Preservar integralmente backend, SQLite, OpenAPI, payload leve e Constituição.

## 3. Critério de aceite (BDD)

1. **CA167-01 — Radios de Saldo da conta e Cartão de crédito com tamanho normal no Chromium.**
   - Dado a tela **Confirmar Pix** aberta no Chromium (com Saldo da conta e Cartão de crédito visíveis);
   - Quando medir `bounding_box` de todos os `input[name="pix_pay"]`;
   - Então cada radio possui `width <= 20` e `height <= 20` (sem distorção nem largura de 100%).

## 4. Tarefas ordenadas

- [x] **T-423** — Especificar `CHG-63` (tamanho dos radios em Confirmar Pix) e sincronizar os 5 documentos-base SDD.
- [ ] **T-424** — Obter aprovação explícita do usuário para `CHG-63`.
- [ ] **T-425** — Corrigir `app/static/css/style.css`, adicionar verificação geométrica `CA167-01` em `tests/test_browser.py`, rodar `pytest -v`, registrar `validation/chg63.md`, commitar, publicar em `origin/main` e reiniciar servidor local.
