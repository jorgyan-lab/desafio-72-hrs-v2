# CHG-58 — Largura compacta para o popup "Resetar Demo" (`#tool-dialog.is-compact`)

**Aprovado explicitamente pelo usuário antes da alteração de código (`AGENTS.md` §1.4). Implementado, validado (52 testes) e publicado em `origin/main`.**

## 1. Objetivo e escopo

Corrigir a proporção visual do popup **`Resetar Demo`** (`#tool-dialog`), que hoje herda `max-width: 880px; width: 90vw` de `dialog` (adequado ao `Log de Ofertas (5 anos)`, mas excessivamente largo para uma confirmação curta de 1 frase e 1 botão):

1. Em `app/static/css/style.css`: adicionar `#tool-dialog.is-compact { max-width: 420px; width: min(90vw, 420px); }`.
2. Em `app/static/js/app.js`: aplicar `classList.add('is-compact')` em `#tool-dialog` ao abrir **`Resetar Demo`** e `classList.remove('is-compact')` ao abrir **`Log de Ofertas (5 anos)`**.

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Classe `.is-compact` (`max-width: 420px`) aplicada somente ao popup `Resetar Demo`. | Alteração no `Log de Ofertas (5 anos)`, backend, SQLite (25 tabelas), OpenAPI (42/44) ou Constituição. |

## 2. Requisitos

- **RF-157** · Exibir o popup `Resetar Demo` com largura compacta (`<= 420px`), mantendo `Log de Ofertas (5 anos)` com largura ampliada (`880px`).
- **RNF-66** · Preservar todos os 52 testes existentes, responsividade (1920/1440/1280/390), payload leve e Constituição intacta.

## 3. Critérios de aceite (BDD)

1. **CA157-01 — Popup `Resetar Demo` compacto.** Quando abrir `Opções → Resetar Demo`; Então `#tool-dialog` possui a classe `is-compact` e largura renderizada `<= 420px`; Quando abrir `Opções → Log de Ofertas (5 anos)`; Então `is-compact` é removida.

## 4. Tarefas ordenadas

- [x] **T-403** — Especificar `CHG-58` (largura compacta no popup `Resetar Demo`) e sincronizar documentos-base SDD.
- [x] **T-404** — Obter aprovação explícita do usuário para `CHG-58`.
- [x] **T-405** — Aplicar `.is-compact` em `app/static/css/style.css` e `app/static/js/app.js`, validar `pytest` (52 aprovados), registrar `validation/chg58.md`, commitar, publicar e reiniciar servidor local.
