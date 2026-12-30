# CHG-66 — Simulador Web (Portal do Técnico Bancário / Rede de Agências) com Fluxo em Tempo Real e Popup JSON

**Proposta SDD em análise (`AGENTS.md` §1.4). Aguardando aprovação explícita do usuário antes de editar `app/templates/index.html`, `app/static/css/style.css`, `app/static/js/app.js` e `tests/test_browser.py`.**

## 1. Análise de Viabilidade (100% possível — ZERO API nova e ZERO tabela nova)

O backend atual (`44 caminhos / 46 operações` OpenAPI 3.0.3 e `25 tabelas` SQLite) já expõe todas as capacidades necessárias para montar a visão 360º do técnico bancário na agência sem alterar uma única linha de backend ou schema:

| Bloco na Tela do Técnico Bancário (Web) | API já existente reutilizada |
| --- | --- |
| Lista de clientes cadastrados para seleção | `GET /api/v1/clientes` |
| Dados pessoais (nome, CPF fictício, e-mail, nascimento, status) | `GET /api/v1/clientes/{id_cliente}` |
| Perfil profissional (Servidor/CLT, cargo, empregador, salário, domicílio salarial) | `GET /api/v1/clientes/{id_cliente}/dados-profissionais` |
| Contas e saldos (corrente/poupança, agência, número, saldo) | `GET /api/v1/clientes/{id_cliente}/contas` |
| Situação de endividamento (Res. 601), vulnerabilidade, alertas 40%, Open Finance e SCR habilitados | `GET /api/v1/capacidades/painel-dividas/{id_cliente}?consumidor=REDE_AGENCIAS_WEB` |
| Status das autorizações externas (Open Finance, SCR, Caixa FGTS, Receita) | `GET /api/v1/clientes/{id_cliente}/autorizacoes-externas` |
| Preferências de ofertas (Res. 602/603) e carência 24h no Crédito no Pix | `GET /api/v1/clientes/{id_cliente}/preferencias-ofertas` |
| Consultas sob demanda na agência (Cartões, Empréstimos/Contratos, Pix no cartão) | `GET /api/v1/clientes/{id_cliente}/cartoes`, `/emprestimos`, `/pix-credito` |
| Simulação assistida de custos/comprometimento (Res. 601 · paridade GECEL) | `POST /api/v1/capacidades/painel-dividas/{id_cliente}/simular` (`consumidor="REDE_AGENCIAS_WEB"`) |
| Verificação de oferta assistida na agência (Res. 602 · trava vulnerável) | `POST /api/v1/ofertas/disparar` (`canal="AGENCIA"`) |

## 2. Escopo e experiência

1. **Alternância Mobile ↔ Web (padrão Mobile preservado):**
   - Ao abrir a página, carrega **por padrão no Simulador Mobile** (layout de 3 painéis 100% preservado, sem regressão nos 59 testes atuais).
   - No cabeçalho superior (`.workspace-header`), adicionar um botão de alternância limpo (`Mobile` / `Agência Web`) com `aria-pressed` para alternar instantaneamente entre os dois simuladores.
2. **Layout do Modo Web (`workspace.is-web-mode`):**
   - **Lado esquerdo (amplo):** painel **`Simulador Web — Atendimento Bancário (Rede de Agências)`**, ocultando o smartphone e o painel lateral fixo do Raio-X da API;
   - **Lado direito:** **somente a barra `Fluxo em tempo real`** (`#flow`, ocupando a coluna lateral inteira com rolagem independente);
   - **Popup JSON ao clicar em qualquer endpoint do Fluxo (no modo Web):** clicar em qualquer card do `#flow-blocks` abre o modal `#inspector-dialog` exibindo o cabeçalho da chamada (método, endpoint, HTTP status, origem `INTERNA`/`EXTERNA`, `correlation_id`) + **Request JSON** (quando existir) e **Response JSON** completo com *syntax highlighting* (fechamento por botão `×` ou `Escape`).
3. **Visão Geral 360º do Cliente no Simulador Web:**
   - Barra superior de atendimento com **seletor dos 3 clientes cadastrados** (`Carlos Devedor`, `Mariana Boa Pagadora`, `Pedro Poupador`), botão **Atualizar visão** e badge da data de referência (`01/07/2027` ou após `+24h`).
   - Ao selecionar/abrir um cliente, o portal executa as consultas reais sob uma única interação no **Fluxo em tempo real** e renderiza um dashboard executivo limpo em cards:
     - **Card 1 — Dados Pessoais & Cadastro:** nome, CPF fictício, e-mail, data de nascimento, status cadastral.
     - **Card 2 — Perfil Profissional & Renda:** vínculo (`CLT Privado`, `CLT Público`, `Servidor Público Estatutário`), cargo, empregador, salário mensal e banco de recebimento de salário.
     - **Card 3 — Contas & Saldo:** lista de contas ativas com agência, número, tipo e saldo consolidado.
     - **Card 4 — Situação de Endividamento (Res. 601) & Fontes Externas:** comprometimento % (com indicador visual de 40%), flag de vulnerabilidade (`BAIXA`/`MODERADA`/`ALTA`), dívida total, parcela mensal, capacidade residual, alertas automáticos Art. 7º e selos explícitos mostrando se **Open Finance** e **SCR (Bacen)** (além de **Caixa FGTS** e **Receita**) estão **Habilitados** ou **Não autorizados** pelo cliente.
     - **Card 5 — Governança de Ofertas (Res. 602/603):** resumo das modalidades autorizadas/recusadas/revogadas + status do **Crédito no Pix** (autorizado, em carência 24h ou liberado).
     - **Ações sob demanda do Técnico Bancário (em abas/botões limpos):**
       - *Ver Cartões*, *Ver Empréstimos/Contratos* e *Ver Pix no Cartão*;
       - *Simular Crédito (Res. 601 · Agência)* usando `POST /api/v1/capacidades/painel-dividas/{id}/simular`;
       - *Testar Oferta Assistida na Agência (Res. 602)* usando `POST /api/v1/ofertas/disparar` com `canal: "AGENCIA"` (provando a mesma trava de vulnerabilidade e exceção de Renegociação sem dinheiro novo no canal Agência!).

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Alternador `Mobile` / `Agência Web` no cabeçalho (padrão: `Mobile`). | Qualquer nova rota REST (**44 caminhos / 46 operações** intactos). |
| Tela Web completa do Técnico Bancário (visão 360º + ações assistidas sob demanda) usando 100% APIs existentes. | Qualquer nova tabela ou coluna SQLite (**25 tabelas** intactas). |
| Modo Web com 2 colunas (`Simulador Web` à esquerda + `Fluxo em tempo real` à direita) e popup JSON (`#inspector-dialog`) ao clicar nos cards do Fluxo. | Alteração de backend (`app/main.py`, `app/operations.py`, `app/database.py`, `app/models.py`) ou Constituição (`sdd/01-constitution.md`). |
| Testes E2E no Chromium (`tests/test_browser.py`) cobrindo alternância, visão 360º, ocultação do Raio-X lateral e popup JSON no clique do Fluxo. | Novas dependências externas (CSS/JS continuam 100% inline e leves `< 1 MB`). |

## 3. Requisitos

- **RF-171** · Disponibilizar botão de alternância `Mobile` / `Agência Web` mantendo o **Simulador Mobile** como visualização padrão inicial.
- **RF-172** · No modo **Agência Web**, exibir à esquerda o painel do Técnico Bancário com visão geral 360º do cliente selecionado (dados pessoais, contas/saldos, perfil CLT/Servidor/renda, endividamento 601, status de habilitação Open Finance/SCR/Caixa/Receita, preferências 602/603 e consultas/simulação/oferta assistida sob demanda) consumindo exclusivamente endpoints já existentes, e à direita **somente** o painel `Fluxo em tempo real` (ocultando o painel lateral `Raio-X da API`).
- **RF-173** · No modo **Agência Web**, ao clicar em qualquer endpoint/card no `Fluxo em tempo real`, abrir popup modal (`#inspector-dialog`) exibindo metadados, Request (quando houver) e Response JSON formatado e colorido.
- **RNF-74** · Preservar integralmente backend, **25 tabelas** SQLite, **44 caminhos / 46 operações** OpenAPI 3.0.3, payload inline leve (`< 1 MB` / `< 450 KB` gzip), zero regressão nos 59 testes anteriores e Constituição (`sdd/01-constitution.md`).

## 4. Critérios de aceite (BDD)

1. **CA171-01 — Padrão Mobile preservado e troca para Agência Web com layout 2 colunas.**
   - Dado a página inicial carregada no Chromium; Então o modo ativo é `Mobile` (smartphone + Fluxo + Raio-X visíveis);
   - Quando clicar no botão `Agência Web`; Então o painel `#web-simulator` fica visível à esquerda, `#flow` fica visível à direita, e `.simulator` (smartphone) e `.xray` (Raio-X lateral) ficam ocultos.
2. **CA172-01 — Visão 360º do cliente usando apenas APIs existentes (incluindo status Open Finance/SCR e canal Agência).**
   - Dado o técnico no modo `Agência Web` selecionando **Carlos Devedor** e depois **Mariana Boa Pagadora**;
   - Quando o atendimento carregar;
   - Então exibe dados pessoais, vínculo profissional (`Empregado CLT (Privado)` / `Empregado Público (CLT)`), salário, saldo, comprometimento/vulnerabilidade do Painel de Dívidas (`consumidor=REDE_AGENCIAS_WEB`), status de habilitação de Open Finance e SCR, e preferências 602/603 — registrando todas as chamadas reais no `#flow-blocks`.
3. **CA173-01 — Clique no endpoint do Fluxo no modo Web abre popup com JSON.**
   - Dado o modo `Agência Web` com chamadas listadas no `#flow-blocks`;
   - Quando clicar em um card de endpoint no Fluxo;
   - Então o popup `#inspector-dialog` abre exibindo método, endpoint, status HTTP e o JSON formatado da chamada, fechando corretamente ao clicar em fechar ou pressionar `Escape`.

## 5. Tarefas ordenadas

- [x] **T-433** — Analisar viabilidade (zero novas APIs/tabelas), especificar `CHG-66` e sincronizar os 5 documentos-base SDD.
- [ ] **T-434** — Obter aprovação explícita do usuário para `CHG-66`.
- [ ] **T-435** — Implementar o alternador `Mobile`/`Agência Web`, o container `#web-simulator`, o layout 2 colunas (Web + Fluxo) e o popup JSON no clique do Fluxo em `app/templates/index.html`, `app/static/css/style.css` e `app/static/js/app.js`.
- [ ] **T-436** — Adicionar testes E2E (`CA171-01`..`CA173-01`) em `tests/test_browser.py`, rodar `pytest -v` completo (incluindo teste de tamanho de payload Colab), registrar `validation/chg66.md`, commitar, publicar em `origin/main` e reiniciar servidor local.
