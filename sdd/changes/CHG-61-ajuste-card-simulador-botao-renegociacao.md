# CHG-61 — Ajuste de contenção do botão "Renegociação (sem dinheiro novo)" dentro do card Simulador

**Proposta SDD em análise (`AGENTS.md` §1.4). Aguardando aprovação explícita do usuário antes de editar `app/static/css/style.css`, validar no Chromium e publicar.**

## 1. Diagnóstico e objetivo

Na visão desktop (`min-width: 851px`), o card `.simulator` possui altura fixa `var(--panel-height)` (`656px` a `866px`) e `.simulator .phone` ainda reservava `- 176px` (calculado para 2 linhas de botões antes do `CHG-56`), enquanto o bloco `.offer-controls` adicionado no `CHG-56` passou a ter **3 linhas** (2+2+1) com `margin-top: 16px` sobrescrevendo o `8px` do bloco responsivo. Com isso, em resoluções como `1280×720`, `1366×768` e `1440×900`, a 3ª linha (**`Renegociação (sem dinheiro novo)`**) ultrapassa a borda inferior do card `.simulator`.

**Correção proposta (somente CSS em `app/static/css/style.css`):**
- No desktop (`@media (min-width: 851px)`), aplicar `flex: 1 1 0; min-height: 410px; height: auto; max-height: 604px` em `.simulator .phone`, mantendo o smartphone flexível para absorver o espaço disponível sem estourar o card;
- Garantir, após o bloco do `CHG-56`, margens e altura compactas para `.offer-controls` no desktop (`margin-top: 8px`, `gap: 6px`, botões `min-height: 30px`, `font-size: 11.5px`) para que as 3 linhas (incluindo **`Renegociação (sem dinheiro novo)`**) fiquem **100% contidas** dentro da borda inferior de `.simulator` em todas as resoluções (`1280×720`, `1366×768`, `1440×900`, `1920×1080` e mobile `390×844`).

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Ajuste localizado em `app/static/css/style.css` (sem alterar HTML, JS, backend, banco ou contratos). | Qualquer mudança nas 25 tabelas, nos 44 caminhos / 46 operações ou no texto dos botões. |
| Validação geométrica automatizada no Chromium em `tests/test_browser.py` comprovando contenção do botão dentro de `.simulator`. | Alterações na Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-164** · Garantir que o botão `Renegociação (sem dinheiro novo)` e todo o bloco `.offer-controls` permaneçam integralmente contidos dentro da área visível e das bordas do card `.simulator` em desktop (`1280×720`, `1366×768`, `1440×900`, `1920×1080`) e mobile (`390×844`).
- **RNF-69** · Preservar integralmente HTML, JavaScript, backend, 25 tabelas SQLite, 44 caminhos / 46 operações OpenAPI 3.0.3, payload leve e Constituição (`sdd/01-constitution.md`).

## 3. Critério de aceite (BDD)

1. **CA164-01 — Botão `Renegociação (sem dinheiro novo)` contido no card `.simulator` em todas as resoluções.**
   - Dado o simulador aberto no Chromium nas resoluções `1280×720`, `1366×768`, `1440×900`, `1920×1080` e `390×844`;
   - Quando medir as caixas (`bounding_box`) de `.simulator` e de `.offer-controls button.is-reneg`;
   - Então `btn.y + btn.height <= sim.y + sim.height` e `btn.x + btn.width <= sim.x + sim.width`, sem corte nem overflow horizontal (`scrollWidth <= viewportWidth + 1`).

## 4. Tarefas ordenadas

- [x] **T-416** — Especificar `CHG-61` (contenção do botão `Renegociação (sem dinheiro novo)` no card `.simulator`) e sincronizar os 5 documentos-base SDD.
- [ ] **T-417** — Obter aprovação explícita do usuário para `CHG-61`.
- [ ] **T-418** — Ajustar `app/static/css/style.css`, adicionar teste geométrico `CA164-01` em `tests/test_browser.py`, rodar `pytest -v`, registrar `validation/chg61.md`, commitar, publicar e reiniciar servidor local.
