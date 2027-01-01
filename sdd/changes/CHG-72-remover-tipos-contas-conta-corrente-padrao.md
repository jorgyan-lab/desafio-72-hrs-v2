# CHG-72 — Remover `tipos_contas` e adotar apenas Conta Corrente por padrão

**Status:** Aprovado explicitamente pelo usuário (`AGENTS.md` §1.4), implementado e validado (67 testes) na branch `feat/diagrama-endpoints-banco`.  
**Branch:** `feat/diagrama-endpoints-banco`.

## 1. Objetivo e escopo

Simplificar o modelo de contas do simulador para que **não exista mais tabela nem seleção de tipos de contas** (`tipos_contas` / `POUPANCA`), padronizando **100% das contas como Conta Corrente por padrão**:

1. **Banco de Dados (`app/schema.sql` e `app/database.py`):**
   - Remover a tabela **`tipos_contas`** (**24 tabelas** SQLite no total, preservando as demais 24 tabelas de core, consentimentos, fontes externas, Medallion 601 e auditoria de 5 anos);
   - Remover a coluna `id_tipo_conta` da tabela **`contas`**;
   - Seed inicial com **1 Conta Corrente por cliente** (mantendo os IDs e números existentes para compatibilidade de testes/Pix):
     - **Carlos Devedor (`id_cliente=1`):** Conta Corrente `900001-0` (`id_conta=1`, saldo `R$ 1.000,00`, removida a antiga poupança `900002-0`);
     - **Mariana Boa Pagadora (`id_cliente=2`):** Conta Corrente `900003-0` (`id_conta=3`, saldo `R$ 2.000,00`);
     - **Pedro Poupador (`id_cliente=3`):** Conta Corrente `900004-0` (`id_conta=4`, saldo `R$ 50.000,00`, convertida de poupança para conta corrente padrão).
2. **Backend e Regras de Negócio (`app/operations.py` e `app/topology.py`):**
   - `account()` deixa de fazer `JOIN tipos_contas`, retornando `'CORRENTE'` como `tipo_conta` padrão no DTO de conta (mantendo retrocompatibilidade dos contratos REST);
   - Regra de *Suitability* (Res. 601/602 — reserva financeira relevante `>= R$ 10.000,00` para alerta em Crédito Pessoal) passa a consultar o saldo total em conta ativa do cliente (`SUM(saldo_atual) FROM contas WHERE id_cliente=? AND status_conta='ATIVA'`), preservando o alerta educativo para **Pedro Poupador** (`R$ 50.000,00`);
   - `app/topology.py` remove `tipos_contas` das camadas de banco (**24 tabelas**) e das dependências de endpoints de conta/entrada.
3. **Frontend (`app/static/js/app.js`):**
   - Exibir **`Conta corrente`** por padrão nas telas de conta/modal e na visão 360º da Agência Web (sem referências a Poupança).

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Remoção de `tipos_contas` e `contas.id_tipo_conta` em `app/schema.sql`, `app/database.py`, `app/operations.py` e `app/topology.py` (**24 tabelas**). | Alteração nas rotas OpenAPI (**45 caminhos / 47 operações** preservados). |
| Seed de 1 Conta Corrente por cliente (`1`, `3` e `4`) e regra de reserva financeira baseada em saldo total em conta. | Alteração nas regras regulatórias BCB 601/602/603 ou na branch `main`. |
| Atualização dos textos de conta na UI (`app/static/js/app.js`), reconstrução do banco local da demo (`runtime/simulador.db`) e atualização dos testes (`tests/`). | Alteração na Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-184** · Remover a tabela `tipos_contas` e a coluna `contas.id_tipo_conta` do schema SQLite (**24 tabelas**), adotando **Conta Corrente** (`tipo_conta = "CORRENTE"`) como único tipo padrão para todas as contas cadastradas e no seed inicial (1 conta corrente por cliente).
- **RF-185** · Atualizar a regra de *Suitability* (Painel de Dívidas Res. 601 e Orquestrador Res. 602) para avaliar reserva financeira relevante (`>= R$ 10.000,00`) a partir do saldo ativo em conta corrente do cliente, preservando o alerta `MEDIO_FIT` para **Pedro Poupador** (`R$ 50.000,00`), e refletir **24 tabelas** sem `tipos_contas` em `GET /api/v1/observabilidade/topologia` e no **Mapa completo**.
- **RNF-80** · Preservar integralmente os **45 caminhos / 47 operações** OpenAPI 3.0.3, a guarda de 5 anos, a proteção contra corrupção de bancos legados incompatíveis e a Constituição (`sdd/01-constitution.md`).

## 3. Critérios de aceite (BDD)

1. **CA184-01 — Schema com 24 tabelas sem `tipos_contas` e todas as contas como Conta Corrente.**
   - Dado um banco inicializado pelo `Database`;
   - Então `sqlite_master` possui exatamente **24 tabelas** e **não** contém `tipos_contas`;
   - E a tabela `contas` não possui coluna `id_tipo_conta`;
   - E `GET /api/v1/clientes/{id}/contas` retorna 1 conta com `tipo_conta == "CORRENTE"` para Carlos (`R$ 1.000,00`), Mariana (`R$ 2.000,00`) e Pedro (`R$ 50.000,00`).
2. **CA185-01 — Suitability preservado por saldo em conta e Mapa completo com 24 tabelas.**
   - Dado Pedro Poupador com saldo de `R$ 50.000,00` em conta corrente;
   - Quando simular ou disparar oferta de `CREDITO_PESSOAL` (com opt-in);
   - Então o motor continua emitindo alerta educativo de *Suitability* (`MEDIO_FIT` / `ALERTAR`);
   - E `GET /api/v1/observabilidade/topologia` e a aba **`Mapa completo`** exibem **24 tabelas** sem `tipos_contas`.

## 4. Tarefas ordenadas

- [x] **T-455** — Especificar `CHG-72` (remover `tipos_contas`, conta corrente padrão) e sincronizar os 5 documentos-base SDD.
- [x] **T-456** — Obter aprovação explícita do usuário para `CHG-72`.
- [x] **T-457** — Atualizar `app/schema.sql`, `app/database.py`, `app/operations.py`, `app/topology.py` e `app/static/js/app.js`.
- [x] **T-458** — Atualizar os testes (`tests/test_acceptance_sdd.py`, `tests/test_chg31.py`, `tests/test_diagram_trace.py`, `tests/test_browser.py`), rodar `pytest -v` (67 aprovados), registrar `validation/chg72.md`, reconstruir `runtime/simulador.db` com servidor parado, commitar separadamente e reiniciar servidor local.
