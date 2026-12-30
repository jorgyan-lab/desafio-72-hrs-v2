# CHG-67 — Tela inicial de seleção de cliente antes da visão 360º no Simulador Web (Agência)

**Proposta SDD em análise (`AGENTS.md` §1.4). Aguardando aprovação explícita do usuário antes de editar `app/static/js/app.js`, `app/static/css/style.css` e `tests/test_browser.py`.**

## 1. Objetivo e escopo

Melhorar o fluxo de entrada do **Simulador Web (Agência Web)** para que ele **não** abra imediatamente disparando as APIs e exibindo todos os dados do primeiro cliente:

1. **Passo 1 — Tela de Seleção de Cliente (entrada padrão ao clicar em `Agência Web`):**
   - Ao clicar em **`Agência Web`**, exibir uma tela limpa de **Recepção / Seleção de Cliente** com cartões clicáveis dos clientes cadastrados (`Carlos Devedor`, `Mariana Boa Pagadora`, `Pedro Poupador` — nome, iniciais, CPF fictício e botão **`Iniciar atendimento →`**);
   - **Nenhuma consulta financeira do cliente** é disparada automaticamente antes de o técnico escolher qual cliente atender (Fluxo em tempo real permanece limpo aguardando a seleção).
2. **Passo 2 — Visão 360º sob demanda + Botão `← Trocar cliente`:**
   - Somente ao clicar em um cliente na tela de seleção, o portal carrega a **Visão 360º completa** (`clientes/{id}`, `dados-profissionais`, `contas`, `painel-dividas`, `autorizacoes-externas`, `preferencias-ofertas`), populando o **Fluxo em tempo real** ao vivo;
   - No topo da ficha do cliente, exibir botão **`← Trocar cliente`** para voltar à tela de seleção de clientes (além de `Atualizar ficha`).

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Tela prévia de seleção de cliente no `#web-simulator` (`state.web.view = 'select' | 'detail'`). | Alteração de backend, 25 tabelas SQLite ou 44/46 rotas OpenAPI. |
| Botão `← Trocar cliente` no cabeçalho da ficha 360º. | Alterações no Simulador Mobile ou na Constituição (`sdd/01-constitution.md`). |
| Atualização do teste E2E `test_ca171_ca173` no Chromium comprovando seleção prévia antes do disparo das APIs. | Novas APIs ou dependências externas. |

## 2. Requisitos

- **RF-174** · Ao ativar o modo **Agência Web**, apresentar primeiro uma tela dedicada de **seleção de cliente** sem disparar consultas financeiras automaticamente; carregar a visão 360º e disparar os endpoints no **Fluxo em tempo real** apenas após o usuário escolher um cliente, oferecendo botão `← Trocar cliente` para retornar à seleção.
- **RNF-75** · Preservar integralmente o modo Mobile padrão, o popup JSON ao clicar nos endpoints do Fluxo no modo Web, as 25 tabelas, as 44/46 rotas e a Constituição.

## 3. Critério de aceite (BDD)

1. **CA174-01 — Seleção prévia de cliente no modo Agência Web antes de exibir a visão 360º.**
   - Dado a página inicial no modo `Mobile`; Quando clicar em **`Agência Web`**;
   - Então o painel `#web-simulator` exibe a tela **Selecionar cliente para atendimento** com os 3 clientes disponíveis, **não** exibe os cards 360º ainda e **não** dispara chamadas HTTP de dados do cliente no `#flow-blocks`;
   - Quando o técnico clicar em **Carlos Devedor**; Então as 6 APIs reais disparam no `#flow-blocks`, a visão 360º é exibida e o clique em `← Trocar cliente` retorna à tela de seleção.

## 4. Tarefas ordenadas

- [x] **T-437** — Especificar `CHG-67` (tela de seleção prévia de cliente no Simulador Web) e sincronizar os 5 documentos-base SDD.
- [ ] **T-438** — Obter aprovação explícita do usuário para `CHG-67`.
- [ ] **T-439** — Implementar tela `select` + transição para `detail` + botão `← Trocar cliente` em `app/static/js/app.js` e `app/static/css/style.css`, atualizar `tests/test_browser.py`, rodar `pytest -v`, registrar `validation/chg67.md`, commitar, publicar em `origin/main` e reiniciar servidor local.
