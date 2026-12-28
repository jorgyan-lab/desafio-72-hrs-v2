# CHG-57 — Devolução (Estorno) de Pix-Crédito com Propagação SPI/Bacen e Recomposição de Limite (Res. 603 · Squad 5)

**Aprovado explicitamente pelo usuário antes da codificação e publicação (`AGENTS.md` §1.4). Implementado, validado (52 testes) e publicado em `origin/main`.**

## 1. Objetivo e escopo

Concluir **100% da Resolução BCB nº 603** e atender integralmente ao desafio do **Squad 5** (`desafio.pdf`, págs. 2, 3 e 10: *"tratamento de devolução"*, *"devolução Pix-Crédito"*, *"propagação do evento de devolução de Pix Parcelado"*):

1. **Nova tabela SQLite (+1 aditiva → total 25 tabelas):**
   - `operacoes_pix_credito`: registra cada Pix pago com cartão/crédito (`codigo_e2e_pix` único, pagador, conta origem, cartão, recebedor, conta destino, `valor_original`, `valor_devolvido`, `status_credito` em `ATIVO`/`ESTORNADO_PARCIAL`/`ESTORNADO_TOTAL`, `motivo_devolucao`, `codigo_e2e_devolucao`, `criado_em`, `devolvido_em`, `evidencia_id`, `retencao_ate` +5 anos e `hash_sha256`).
2. **3 novas rotas REST (42 caminhos / 44 operações OpenAPI 3.0.3):**
   - `POST /external/spi/v1/pix/devolucoes` (**API externa simulada · tag `↗ EXTERNO · SPI · Bacen` no Fluxo**): simula a liquidação da devolução/estorno (voluntária ou MED) no SPI do Banco Central, emitindo `codigo_e2e_devolucao`.
   - `GET /api/v1/clientes/{id_cliente}/pix-credito`: consulta as operações de Pix-Crédito do cliente (status, valor original, valor devolvido, cartão e E2E).
   - `POST /api/v1/pix/devolucoes`: recebe `codigo_e2e_pix`, `valor` (opcional — padrão devolução total do saldo remanescente) e `motivo` (`DEVOLUCAO_VOLUNTARIA`, `MED_FRAUDE`, `FALHA_OPERACIONAL`); chama `POST /external/spi/v1/pix/devolucoes` via HTTP real; em **transação atômica** debita a conta do recebedor (gravando `PIX_DEVOLUCAO_ENVIADA` no extrato), **recompõe o `limite_disponivel` do cartão do pagador** (propagação ao legado de crédito sem cobrança indevida) e atualiza `operacoes_pix_credito` (`ESTORNADO_TOTAL` / `ESTORNADO_PARCIAL`). Bloqueia duplicidade com `HTTP 409 PIX_JA_DEVOLVIDO`.
3. **Experiência no Smartphone:**
   - Na tela **`Pix`** (ao lado de *Minhas chaves Pix*) e na confirmação de **Pix no cartão**: botão **`Meus Pix no cartão`** listando as operações com ação **`Solicitar devolução (estorno)`** em linguagem amigável ao cliente.
   - Ao estornar, exibe o card externo **`↗ EXTERNO · SPI · Bacen`** no Fluxo em tempo real e confirma a recomposição imediata do limite do cartão!

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Tabela `operacoes_pix_credito` (25 tabelas no total) e gravação automática em `POST /api/v1/pix/transferencias` quando `forma_pagamento == "CARTAO_CREDITO"`. | Alteração de regras de Pix com saldo da conta (`SALDO_CONTA`). |
| 3 novas rotas (`POST /external/spi/v1/pix/devolucoes`, `GET /api/v1/clientes/{id}/pix-credito`, `POST /api/v1/pix/devolucoes` → 42 caminhos / 44 operações). | Implementação de `Financiamento de Veículos/Bens` (última modalidade obrigatória GECRE — próximo passo). |
| Tela amigável `Meus Pix no cartão` + botão `Solicitar devolução (estorno)` no smartphone e destaque `↗ EXTERNO · SPI · Bacen`. | Alterações na Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-154** · Persistir em `operacoes_pix_credito` (com `evidencia_id`, retenção 5 anos e `hash_sha256`) toda transferência Pix efetivada com `forma_pagamento = "CARTAO_CREDITO"`, expondo consulta em `GET /api/v1/clientes/{id_cliente}/pix-credito`.
- **RF-155** · Expor `POST /external/spi/v1/pix/devolucoes` (`EXTERNA_BACEN_SPI` · `SPI · Bacen`) e `POST /api/v1/pix/devolucoes` encadeando a liquidação no SPI, debitando atomicamente a conta do recebedor (`PIX_DEVOLUCAO_ENVIADA`), recompondo o `limite_disponivel` do cartão do pagador e bloqueando devoluções repetidas (`HTTP 409 PIX_JA_DEVOLVIDO`) ou acima do saldo remanescente (`HTTP 422`).
- **RF-156** · Disponibilizar no smartphone a tela `Meus Pix no cartão` e o botão `Solicitar devolução (estorno)` em linguagem amigável, exibindo `↗ EXTERNO · SPI · Bacen` no Fluxo em tempo real.
- **RNF-65** · Preservar atomicidade/rollback no SQLite, retenção de 5 anos, payload leve (`< 1 MB` / `< 450 KB` gzip), **25 tabelas**, **42 caminhos / 44 operações** OpenAPI 3.0.3 e Constituição intacta.

## 3. Critérios de aceite (BDD)

1. **CA154-01 — Registro de operação Pix-Crédito e devolução total com propagação ao cartão e SPI.** Dado um Pix no cartão de `R$ 50,00` (após consentimento e `+24h` de carência) debitando limite do cartão `3.000,00 → 2.950,00` e creditando destinatário `2.000,00 → 2.050,00`; Quando consultar `GET /api/v1/clientes/1/pix-credito`; Então aparece `ATIVO` com `valor_original = "50.00"`; Quando chamar `POST /api/v1/pix/devolucoes` com `codigo_e2e_pix` e `motivo = "DEVOLUCAO_VOLUNTARIA"`; Então encadeia `POST /external/spi/v1/pix/devolucoes` (`EXTERNA_BACEN_SPI`), devolve `R$ 50,00` do saldo do destinatário (`2.050,00 → 2.000,00`), recompõe o limite do cartão (`2.950,00 → 3.000,00`) e marca `ESTORNADO_TOTAL`.
2. **CA155-01 — Proteção contra devolução duplicada e isolamento por titular.** Dado uma operação já `ESTORNADO_TOTAL`; Quando repetir `POST /api/v1/pix/devolucoes`; Então retorna `HTTP 409 PIX_JA_DEVOLVIDO` sem alterar saldo nem limite; cliente não participante da operação recebe `HTTP 403`.
3. **CA156-01 — Fluxo E2E no Chromium (devolução no app + tag `↗ EXTERNO · SPI · Bacen`).** Dado um Pix no cartão concluído no navegador; Quando abrir `Meus Pix no cartão` e clicar em `Solicitar devolução (estorno)`; Então o Fluxo em tempo real exibe o card externo `↗ EXTERNO · SPI · Bacen`, o status muda para `Estornado (total)` e o limite do cartão volta a `R$ 3.000,00`.

## 4. Tarefas ordenadas

- [x] **T-398** — Especificar `CHG-57` (devolução/estorno de Pix-Crédito com propagação SPI/Bacen e recomposição de limite) e sincronizar documentos-base SDD.
- [x] **T-399** — Obter aprovação explícita do usuário para `CHG-57` e confirmação de publicação em `origin/main`.
- [x] **T-400** — Criar tabela `operacoes_pix_credito` em `app/schema.sql`/`app/database.py` e implementar `POST /external/spi/v1/pix/devolucoes`, `GET /api/v1/clientes/{id}/pix-credito` e `POST /api/v1/pix/devolucoes` em `app/models.py`, `app/operations.py`, `app/main.py` e `app/http.py`.
- [x] **T-401** — Implementar tela `Meus Pix no cartão` e ação `Solicitar devolução (estorno)` em `app/static/js/app.js`.
- [x] **T-402** — Adicionar testes BDD e Playwright (`CA154-01`..`CA156-01`), rodar `pytest` completo (52 aprovados), registrar `validation/chg57.md`, commitar, publicar e reiniciar servidor local.
