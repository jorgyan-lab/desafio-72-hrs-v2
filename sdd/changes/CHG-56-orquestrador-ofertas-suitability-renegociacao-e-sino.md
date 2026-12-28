# CHG-56 — Motor Orquestrador de Ofertas (Squad 4), Suitability + Exceção de Renegociação (Squad 2), Sino no App e Log de 5 Anos (Res. 602)

**Aprovado explicitamente pelo usuário antes da codificação e publicação (`AGENTS.md` §1.4). Implementado, validado (50 testes) e publicado em `origin/main`.**

## 1. Objetivo e escopo

Concluir **100% da Resolução BCB nº 602** e atender integralmente aos desafios dos **Squads 2 e 4** do `desafio.pdf`, integrando por HTTP real as 4 capacidades de negócio em um único fluxo rastreável pelo mesmo `correlation_id`:

1. **Novas tabelas SQLite (+2 aditivas → total 24 tabelas):**
   - `evidencias_ofertas_disparadas` (*append-only* com triggers `NO UPDATE` / `NO DELETE`, `evidencia_id` UUID, `correlation_id`, `decisao` em `PERMITIR`/`ALERTAR`/`SUPRIMIR`, `codigo_motivo`, `motivo`, `flag_vulnerabilidade`, `fit_produto`, `trilha_decisao_json`, `retencao_ate` +5 anos e `hash_sha256` 64 chars) — registra **toda** tentativa de oferta (entregue ou suprimida): *quem, o quê, quando e por quê*.
   - `notificacoes_ofertas` — registra **somente** ofertas efetivamente entregues (`PERMITIR` ou `ALERTAR`) para exibição no sino da Home do smartphone (ofertas suprimidas nunca geram notificação ao cliente).
2. **Squad 2 — Capacidade reutilizável de Suitability + Exceção de Renegociação (`POST /api/v1/capacidades/suitability/{id_cliente}/avaliar`):**
   - Classifica `fit_produto` (`ALTO_FIT`, `MEDIO_FIT`, `SEM_FIT`) conforme vínculo profissional, saldo FGTS e reserva em poupança (ex.: `CREDITO_PESSOAL` para Pedro Poupador → `MEDIO_FIT`; `CONSIGNADO` para `CLT_PRIVADO` → `SEM_FIT`).
   - Aplica a regra da **Res. BCB nº 602** para clientes vulneráveis (`flag_vulnerabilidade == 'ALTA'` ou atraso ativo):
     - **Bloqueia ofertas com "dinheiro novo"** (`VEDACAO_DINHEIRO_NOVO_VULNERAVEL`);
     - **Permite exceção de Renegociação sem dinheiro novo** (`tipo_oferta == 'RENEGOCIACAO_SEM_DINHEIRO_NOVO'` com `valor_dinheiro_novo == '0.00'`, finalidade de melhoria da condição financeira/alívio de parcela).
3. **Squad 4 — Motor Orquestrador de Ofertas Ativas (`POST /api/v1/ofertas/disparar`):**
   - Encadeia 3 chamadas HTTP reais sob o mesmo `correlation_id` (visíveis como blocos no **Fluxo em tempo real**):
     1. **Squad 1 (Consentimento):** `GET /api/v1/clientes/{id_cliente}/preferencias-ofertas`;
     2. **Squad 3 (Affordability / Painel de Dívidas):** `GET /api/v1/capacidades/painel-dividas/{id_cliente}?consumidor=ORQUESTRADOR_OFERTAS_602`;
     3. **Squad 2 (Suitability):** `POST /api/v1/capacidades/suitability/{id_cliente}/avaliar`.
   - Decide entre **`PERMITIR`** (`HTTP 200`), **`ALERTAR`** (`HTTP 200` com alerta educativo) ou **`SUPRIMIR`** (`HTTP 403` com código de motivo claro e sem gerar notificação ao cliente), gravando **sempre** o registro imutável de 5 anos em `evidencias_ofertas_disparadas`.
4. **Consulta de Notificações e Log Auditável de 5 Anos:**
   - `GET /api/v1/clientes/{id_cliente}/notificacoes-ofertas` — lista as ofertas entregues no sino do app + contador `nao_lidas`;
   - `GET /api/v1/ofertas/auditoria` — consulta o log imutável de 5 anos de todas as decisões (`PERMITIR` / `ALERTAR` / `SUPRIMIR`).
5. **Interface (Painel de Disparo + Sino na Home + Modal de Auditoria em `Opções`):**
   - **Abaixo do smartphone (fora da tela do cliente):** barra compacta **Simular disparo de oferta ativa (Res. 602)** com 5 gatilhos: `Consignado`, `Crédito Pessoal`, `Veículos/Bens`, `Saque FGTS` e **`Renegociação (sem dinheiro novo)`**.
   - **Na Home do smartphone:** sino de notificações (🔔) com badge de ofertas recebidas, abrindo a tela amigável **`Notificações`** (topo branco, sem jargão técnico).
   - **No menu `Opções`:** item **`Log de Ofertas (5 anos)`** exibindo a trilha auditável de decisões (`PERMITIR` / `ALERTAR` / `SUPRIMIR`).

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| 2 tabelas SQLite aditivas (`evidencias_ofertas_disparadas` *append-only* + `notificacoes_ofertas`, total 24 tabelas). | Evento de devolução de Pix-Crédito (Squad 5 / Res. 603 — ficará no próximo incremento `CHG-57`). |
| 4 novas rotas REST (**39 caminhos / 41 operações** OpenAPI 3.0.3): `/capacidades/suitability/{id}/avaliar`, `/ofertas/disparar`, `/clientes/{id}/notificacoes-ofertas`, `/ofertas/auditoria`. | Implementação das 6 modalidades de crédito em `app/modalidades/` (trabalho dos 3 devs). |
| Gatilhos externos de disparo abaixo do smartphone, sino de notificações na Home e modal `Log de Ofertas (5 anos)` em `Opções`. | Alterações na Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-151** · Expor `POST /api/v1/capacidades/suitability/{id_cliente}/avaliar` classificando `fit_produto` (`ALTO_FIT` / `MEDIO_FIT` / `SEM_FIT`) e distinguindo vedação de dinheiro novo para vulneráveis vs. exceção permitida de `RENEGOCIACAO_SEM_DINHEIRO_NOVO` (`valor_dinheiro_novo == "0.00"`).
- **RF-152** · Expor `POST /api/v1/ofertas/disparar` orquestrando por HTTP real Squad 1 (Consentimento) + Squad 3 (Painel de Dívidas) + Squad 2 (Suitability), decidindo `PERMITIR` (`200`), `ALERTAR` (`200`) ou `SUPRIMIR` (`403`), gravando sempre evidência imutável de 5 anos (`evidencias_ofertas_disparadas`, `hash_sha256`, triggers *append-only*) e gerando notificação em `notificacoes_ofertas` apenas quando não suprimida.
- **RF-153** · Expor `GET /api/v1/clientes/{id_cliente}/notificacoes-ofertas` e `GET /api/v1/ofertas/auditoria`, além de exibir na UI os botões de disparo abaixo do smartphone, o sino com badge + tela `Notificações` no celular (linguagem amigável) e o modal `Log de Ofertas (5 anos)` em `Opções`.
- **RNF-64** · Preservar triggers *append-only*, payload leve (`< 1 MB` / `< 450 KB` gzip), zero jargões técnicos na tela do cliente, **24 tabelas**, **39 caminhos / 41 operações** OpenAPI 3.0.3 e Constituição intacta.

## 3. Critérios de aceite (BDD)

1. **CA151-01 — Bloqueio por opt-out, vedação de dinheiro novo e exceção de renegociação sem dinheiro novo.**
   - Dado **Carlos Devedor** (vulnerável `ALTA`, comprometimento 50% + atraso) com `CREDITO_PESSOAL` autorizado; Quando disparar `CREDITO_PESSOAL` (`valor_dinheiro_novo: "5000.00"`); Então o Orquestrador encadeia os 3 serviços por HTTP, retorna `HTTP 403` (`SUPRIMIR`, `VEDACAO_DINHEIRO_NOVO_VULNERAVEL`), grava evidência imutável de 5 anos com `hash_sha256` e **não** cria notificação no celular.
   - Quando disparar `RENEGOCIACAO_SEM_DINHEIRO_NOVO` (`valor_dinheiro_novo: "0.00"`) para Carlos; Então retorna `HTTP 200` (`PERMITIR`, `EXCECAO_RENEGOCIACAO_VULNERAVEL`), grava evidência de 5 anos e entrega notificação de alívio de parcela no sino.
2. **CA152-01 — Decisões `PERMITIR`, `ALERTAR` e `SUPRIMIR` (opt-out / sem fit) + imutabilidade 5 anos.**
   - Dado **Mariana Boa Pagadora** sem autorização de `CONSIGNADO`; Quando disparar `CONSIGNADO`; Então retorna `HTTP 403` (`SUPRIMIR`, `OPT_OUT_OU_NAO_AUTORIZADO`); após autorizar `CONSIGNADO`, retorna `HTTP 200` (`PERMITIR`) e gera notificação.
   - Dado **Pedro Poupador** com `CREDITO_PESSOAL` autorizado (poupança R$ 50.000,00); Quando disparar `CREDITO_PESSOAL`; Então retorna `HTTP 200` com `decisao == "ALERTAR"` (`MEDIO_FIT`).
   - Tentar `UPDATE` ou `DELETE` em `evidencias_ofertas_disparadas` falha com `sqlite3.IntegrityError`.
3. **CA153-01 — Fluxo E2E no Chromium (4 blocos dos Squads, sino na Home e Log de Ofertas 5 anos).**
   - Dado **Carlos** logado no navegador; Quando clicar no gatilho `Crédito Pessoal`; Então o Fluxo em tempo real mostra os 4 blocos causais (Orquestrador → Consentimento → Painel de Dívidas → Suitability), a oferta é suprimida (`403`) e o badge do sino permanece `0`; Quando clicar em `Renegociação (sem dinheiro novo)`; Então o badge do sino sobe para `1`, clicar no sino abre a tela `Notificações` com linguagem amigável, e `Opções → Log de Ofertas (5 anos)` lista ambas as decisões auditadas.

## 4. Tarefas ordenadas

- [x] **T-393** — Especificar `CHG-56` (Orquestrador Squad 4 + Suitability/Renegociação Squad 2 + Sino + Log 5 anos) e sincronizar os documentos-base SDD.
- [x] **T-394** — Obter aprovação explícita do usuário para `CHG-56` e confirmação de publicação em `origin/main`.
- [x] **T-395** — Criar tabelas `evidencias_ofertas_disparadas` (append-only) e `notificacoes_ofertas` em `app/schema.sql`/`app/database.py`, modelos Pydantic e lógica/rotas em `app/models.py`, `app/operations.py`, `app/main.py` e `app/http.py`.
- [x] **T-396** — Implementar barra de disparo de ofertas (Res. 602), sino + tela `Notificações` no smartphone e modal `Log de Ofertas (5 anos)` em `app/templates/index.html`, `app/static/css/style.css` e `app/static/js/app.js`.
- [x] **T-397** — Adicionar testes BDD e Playwright (`CA151-01`..`CA153-01`), rodar `pytest` completo (50 aprovados), registrar `validation/chg56.md`, commitar, publicar e reiniciar servidor local.
