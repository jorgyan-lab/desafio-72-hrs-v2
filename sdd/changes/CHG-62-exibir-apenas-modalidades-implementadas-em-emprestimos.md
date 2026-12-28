# CHG-62 — Exibir em "Empréstimos" apenas as modalidades implementadas (Produtos PF obrigatórios GECRE)

**Proposta SDD em análise (`AGENTS.md` §1.4). Aguardando aprovação explícita do usuário antes de alterar `app/operations.py`, `app/modalidades/`, os testes afetados e publicar em `origin/main`.**

## 1. Objetivo e escopo

Limpar a tela **Empréstimos** (e o catálogo `GET /api/v1/modalidades-emprestimo`) para exibir **exclusivamente as modalidades de empréstimo efetivamente implementadas** no simulador (os produtos obrigatórios da GECRE com simulação e contratação completas de ponta a ponta):

1. **Catálogo de Empréstimos (`GET /api/v1/modalidades-emprestimo` → `Operations.catalog_loan_modalities`):**
   - Retornar somente as **2 modalidades de empréstimo implementadas**:
     - **`Financiamento de Veículos/Bens`** (`FINANCIAMENTO_VEICULOS_BENS`);
     - **`Saque FGTS`** (`SAQUE_FGTS`).
   - *(O 3º produto PF obrigatório da GECRE — **Crédito no Pix + Devolução SPI** — já possui sua jornada completa na área **Pix** do app.)*
2. **Preservação integral das demais capacidades regulatórias (sem regressão):**
   - A tabela `modalidades_emprestimo` no SQLite (25 tabelas) e os demais endpoints (`Painel de Dívidas` Res. 601, `Preferências de Ofertas` Res. 602/603, `Motor Orquestrador de Ofertas` Res. 602 e `Suitability`) permanecem 100% funcionais para todos os códigos de oferta/simulação já suportados (incluindo `CONSIGNADO` e `CREDITO_PESSOAL` usados para demonstrar alertas de 40%, *suitability* do Pedro Poupador e bloqueio de vulneráveis).
3. **Limpeza dos módulos não implementados em `app/modalidades/`:**
   - Manter em `app/modalidades/` apenas os 2 módulos reais implementados (`saque_fgts.py` e `financiamento_veiculos.py`), removendo os 5 arquivos vazios opcionais (`antecipacao_credito.py`, `consignado.py`, `credito_imobiliario.py`, `credito_pessoal.py`, `emprestimo_clt.py`) e `_template.py`, atualizando `app/modalidades/__init__.py`.

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Filtrar `GET /api/v1/modalidades-emprestimo` para retornar somente `FINANCIAMENTO_VEICULOS_BENS` e `SAQUE_FGTS` (tela **Empréstimos** limpa com 2 itens 100% funcionais). | Alterar **Preferência de Ofertas (602/603)**, **Painel de Dívidas (601)** ou os botões de **Disparar oferta ativa**. |
| Remover os 5 stubs vazios e `_template.py` de `app/modalidades/`, mantendo somente `saque_fgts.py` e `financiamento_veiculos.py`. | Remover tabelas do SQLite (**25 tabelas** preservadas) ou rotas REST (**44 caminhos / 46 operações** preservados). |
| Atualizar `tests/test_acceptance_sdd.py`, `tests/test_browser.py` e `tests/test_modalidades_modulares.py` para o novo catálogo enxuto de 2 modalidades implementadas. | Alterações na Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-165** · Retornar em `GET /api/v1/modalidades-emprestimo` exclusivamente as modalidades de empréstimo implementadas (`FINANCIAMENTO_VEICULOS_BENS` e `SAQUE_FGTS`), refletindo automaticamente na tela **Empréstimos** do smartphone sem exibir modalidades opcionais não implementadas.
- **RF-166** · Manter em `app/modalidades/` apenas os módulos implementados (`saque_fgts.py` e `financiamento_veiculos.py`) registrados em `app/modalidades/__init__.py`.
- **RNF-70** · Preservar 25 tabelas SQLite, 44 caminhos / 46 operações OpenAPI 3.0.3, Painel de Dívidas 601, Orquestrador de Ofertas 602, Pix-Crédito + SPI 603, exportador CSV (CHG-60) e Constituição (`sdd/01-constitution.md`).

## 3. Critérios de aceite (BDD)

1. **CA165-01 — Catálogo e tela Empréstimos exibem somente as 2 modalidades implementadas.**
   - Dado um cliente autenticado acessando `GET /api/v1/modalidades-emprestimo` ou clicando em **Empréstimos** no smartphone;
   - Quando o catálogo for carregado;
   - Então exatamente **2 modalidades** são retornadas e exibidas (`FINANCIAMENTO_VEICULOS_BENS` e `SAQUE_FGTS`), sem `CONSIGNADO`, `EMPRESTIMO_CLT`, `CREDITO_PESSOAL`, `ANTECIPACAO_CREDITO` nem `CREDITO_IMOBILIARIO`.
2. **CA166-01 — Pasta `app/modalidades/` contém apenas módulos implementados.**
   - Dado o pacote `app/modalidades/`;
   - Quando inspecionar `app.modalidades.MODULES`;
   - Então registra exclusivamente `saque_fgts` e `financiamento_veiculos`, preservando todas as rotas e testes de simulação/contratação de ambos.

## 4. Tarefas ordenadas

- [x] **T-419** — Especificar `CHG-62` (exibir apenas modalidades implementadas em Empréstimos e limpar stubs opcionais) e sincronizar os 5 documentos-base SDD.
- [ ] **T-420** — Obter aprovação explícita do usuário para `CHG-62`.
- [ ] **T-421** — Filtrar `catalog_loan_modalities()` em `app/operations.py` para `('FINANCIAMENTO_VEICULOS_BENS', 'SAQUE_FGTS')` e limpar stubs não implementados em `app/modalidades/`.
- [ ] **T-422** — Atualizar os testes (`test_acceptance_sdd.py`, `test_browser.py`, `test_modalidades_modulares.py`), rodar `pytest -v` completo, registrar `validation/chg62.md`, commitar, publicar em `origin/main` e reiniciar servidor local.
