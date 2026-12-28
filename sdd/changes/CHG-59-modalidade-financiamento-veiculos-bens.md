# CHG-59 — Modalidade obrigatória GECRE: Financiamento de Veículos/Bens (Simular, Proteção de Risco e Contratar)

**Aprovado explicitamente pelo usuário antes da alteração de código e publicação (`AGENTS.md` §1.4). Implementado, validado (54 testes) e publicado em `origin/main`.**

## 1. Objetivo e escopo

Concluir o **último produto PF obrigatório da GECRE** no `desafio.pdf` (págs. 3 e 7) — **Financiamento de Veículos/Bens** — implementando-o diretamente no módulo isolado **`app/modalidades/financiamento_veiculos.py`** (validando na prática a arquitetura modular do `CHG-54`):

1. **Regras de negócio em `app/modalidades/financiamento_veiculos.py` (sem `float`, 100% centavos + `Decimal`):**
   - `valor_bem`: entre `R$ 5.000,00` e `R$ 500.000,00`;
   - `valor_entrada`: mínimo de **20% do `valor_bem`** (**LTV máximo de 80%**) e estritamente menor que `valor_bem` (`HTTP 422 ENTRADA_MINIMA_INSUFICIENTE` caso contrário);
   - `quantidade_parcelas`: entre `6` e `60` meses;
   - Taxa mensal fixa de **`1,45% a.m.`** (`0.0145`, `145` bps) na tabela Price, com garantia de *Alienação fiduciária do bem*.
2. **Integração obrigatória com o Painel de Dívidas (Res. BCB nº 601, Art. 5º):**
   - Tanto `/simular` quanto `/contratar` chamam via HTTP loopback `POST /api/v1/capacidades/painel-dividas/{id_cliente}/simular` (`codigo_modalidade: "FINANCIAMENTO_VEICULOS_BENS"`, `valor_solicitado: valor_financiado`, `consumidor: "MOTOR_CREDITO_VEICULOS"`).
   - Se `painel_sim.simulacao.recomendacao == "BLOQUEADO_RISCO"` (comprometimento ≥ 40%, renda residual < R$ 600,00, vulnerabilidade ALTA ou atraso > 30 dias):
     - `/simular` retorna `HTTP 200` com `pode_contratar = False`, `motivo_bloqueio`, alertas do Art. 7º e `parcela_maxima_segura`;
     - `/contratar` bloqueia com **`HTTP 422 RISCO_COMPROMETIMENTO_EXCEDIDO`** sem alterar saldo nem criar contrato.
3. **Contratação atômica (`POST /api/v1/clientes/{id_cliente}/financiamento-veiculos/contratar`):**
   - Exige `ciente_condicoes: true` (Res. 601 Art. 6º parágrafo único), valida conta ativa e revalida LTV + Painel de Dívidas.
   - Em única transação SQLite: insere em `emprestimos` (`codigo_modalidade = "FINANCIAMENTO_VEICULOS_BENS"`), gera as `N` parcelas mensais em `parcelas_emprestimo`, credita `valor_financiado` em `contas` e lança `EMPRESTIMO_CREDITO` em `transacoes`.
4. **Experiência no Smartphone (`app/static/js/app.js`):**
   - Em **Empréstimos → Financiamento de Veículos/Bens**: formulário de simulação (*Valor do veículo/bem*, *Entrada mín. 20%*, *Parcelas 6–60*), resumo transparente com comprometimento antes → depois e alertas amigáveis, bloqueio visual quando `pode_contratar == false`, ciência formal + contratação quando aprovável, confirmação com botão **Visualizar parcelas** e listagem em **Meus contratos**.

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Implementação completa de `app/modalidades/financiamento_veiculos.py` (+2 rotas: `/simular` e `/contratar` → **44 caminhos / 46 operações** OpenAPI 3.0.3). | Novas tabelas no SQLite (**25 tabelas** preservadas integralmente). |
| Liberação de `valor_bem` e `valor_entrada` em `safe_body()` (`app/http.py`) para exibição limpa no Raio-X da API. | Demais modalidades opcionais (Antecipação, CLT, Consignado, Pessoal, Imobiliário — sob responsabilidade dos devs). |
| Fluxo completo no smartphone (`app/static/js/app.js`) em linguagem amigável ao cliente. | Alterações na Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-158** · Expor `POST /api/v1/clientes/{id_cliente}/financiamento-veiculos/simular` em `app/modalidades/financiamento_veiculos.py` validando `valor_bem` (`5.000,00`–`500.000,00`), entrada mínima `20%` (`LTV <= 80%`), prazo `6`–`60` meses, encadeando o Painel de Dívidas (`MOTOR_CREDITO_VEICULOS`) e devolvendo `pode_contratar` conforme `recomendacao`.
- **RF-159** · Expor `POST /api/v1/clientes/{id_cliente}/financiamento-veiculos/contratar` exigindo `ciente_condicoes: true`, bloqueando com `HTTP 422 RISCO_COMPROMETIMENTO_EXCEDIDO` quando `recomendacao == "BLOQUEADO_RISCO"`, e efetivando atomicamente contrato `FINANCIAMENTO_VEICULOS_BENS`, `N` parcelas mensais, crédito em conta e extrato quando aprovável.
- **RF-160** · Disponibilizar a jornada completa de simulação, ciência formal, bloqueio educativo ou contratação e visualização de parcelas em **Empréstimos → Financiamento de Veículos/Bens** no smartphone.
- **RNF-67** · Preservar 25 tabelas SQLite, payload leve (`< 1 MB` / `< 450 KB` gzip), zero `float`, linguagem amigável no smartphone, **44 caminhos / 46 operações** OpenAPI 3.0.3 e Constituição intacta.

## 3. Critérios de aceite (BDD)

1. **CA158-01 — Validação de entrada mínima (20% / LTV 80%) e bloqueio de risco para vulnerável.**
   - Dado **Mariana Boa Pagadora** simulando `valor_bem = "30000.00"` com `valor_entrada = "3000.00"` (10%); Quando chamar `/financiamento-veiculos/simular`; Então retorna `HTTP 422 ENTRADA_MINIMA_INSUFICIENTE`.
   - Dado **Carlos Devedor** (vulnerável `ALTA`, 50% + atraso) simulando `valor_bem = "30000.00"`, `valor_entrada = "6000.00"`, `48x`; Então `/simular` retorna `200 OK` com `pode_contratar == False`, e `/contratar` bloqueia com `HTTP 422 RISCO_COMPROMETIMENTO_EXCEDIDO` sem alterar saldo nem criar contrato.
2. **CA159-01 — Contratação atômica para perfil solvente e parcelas geradas.**
   - Dado **Mariana Boa Pagadora** (comprometimento 10%) simulando `valor_bem = "30000.00"`, `valor_entrada = "6000.00"` (`valor_financiado = "24000.00"`), `48x`; Quando chamar `/simular`; Então encadeia `POST /api/v1/capacidades/painel-dividas/2/simular` e retorna `pode_contratar == True`; Quando contratar com `ciente_condicoes = True` na conta `3`; Então retorna `HTTP 201`, grava contrato `FINANCIAMENTO_VEICULOS_BENS` + `48` parcelas mensais e credita `R$ 24.000,00` na conta `3` (`2.000,00 → 26.000,00`).
3. **CA160-01 — Fluxo E2E no Chromium.**
   - Dado **Mariana** logada no navegador; Quando abrir **Empréstimos → Financiamento de Veículos/Bens**, simular `30000.00` com entrada `6000.00` em `48x`, confirmar ciência formal e contratar; Então vê o Fluxo encadeando Painel de Dívidas, confirma o financiamento, visualiza as `48` parcelas e vê `Financiamento de Veículos/Bens #` em **Meus contratos**.

## 4. Tarefas ordenadas

- [x] **T-406** — Especificar `CHG-59` (Financiamento de Veículos/Bens em `app/modalidades/financiamento_veiculos.py`) e sincronizar documentos-base SDD.
- [x] **T-407** — Obter aprovação explícita do usuário para `CHG-59` e confirmação de publicação em `origin/main`.
- [x] **T-408** — Implementar rotas, modelos e cálculo Price/LTV em `app/modalidades/financiamento_veiculos.py` e liberar `valor_bem`/`valor_entrada` em `app/http.py`.
- [x] **T-409** — Implementar formulário de simulação, ciência formal, bloqueio/contratação e tela de confirmação em `app/static/js/app.js`.
- [x] **T-410** — Adicionar testes BDD e Playwright (`CA158-01`..`CA160-01`), rodar `pytest` completo (54 aprovados), registrar `validation/chg59.md`, commitar, publicar e reiniciar servidor local.
