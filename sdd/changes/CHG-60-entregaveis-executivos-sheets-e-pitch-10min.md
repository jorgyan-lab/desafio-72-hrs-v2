# CHG-60 — Entregáveis Executivos: Exportador CSV para Google Sheets (5 Squads) e Roteiro do Pitch de 10 Minutos (Google Slides)

**Proposta SDD em análise (`AGENTS.md` §1.4). Aguardando aprovação explícita do usuário antes de criar o script, gerar os CSVs, escrever o roteiro do Pitch, adicionar testes e publicar em `origin/main`.**

## 1. Objetivo e escopo

Atender integralmente ao pilar **Clareza Executiva & Integração (30% da nota)** do `desafio.pdf`, fornecendo ao grupo de 12 pessoas entregáveis prontos para importação direta no **Google Sheets**, montagem rápida no **Google Slides** e publicação no **Confluence**, gerados a partir do **backend real já validado** (100% dados fictícios, sem mutar `runtime/simulador.db`):

1. **Gerador reproduzível `tools/export_google_sheets.py` → 5 CSVs em `docs/entregaveis-sheets/` (UTF-8 com BOM `utf-8-sig` para preservação automática de acentos no Google Sheets):**
   - `01_squad1_matriz_602_603_e_log_consentimentos.csv` — Matriz regulatória RC 602 × RC 603 + log auditável real de consentimentos/revogações (`consentimentos_ofertas` e `autorizacoes_servicos_externos`) com `evidencia_id`, `correlation_id`, `retencao_ate` (+5 anos) e `hash_sha256`.
   - `02_squad2_matriz_elegibilidade_fit_vulnerabilidade.csv` — Matriz `Perfil × Produto × Vulnerabilidade × Fit` gerada via `POST /api/v1/capacidades/suitability/{id}/avaliar` para Carlos, Mariana e Pedro, evidenciando o bloqueio de dinheiro novo para vulneráveis e a **exceção de Renegociação sem dinheiro novo** (`PERMITIDO_EXCECAO_RENEGOCIACAO`).
   - `03_squad3_painel_dividas_e_alerta_40pct.csv` — Consolidação real do **Painel de Dívidas (Res. 601)** com Open Finance + SCR conectados (Medallion Bronze → Silver deduplicado → Gold) + simulações abaixo e acima do teto de **40%** (`alertas_risco`, `parcela_maxima_segura`, `BLOQUEADO_RISCO` vs. `APROVADO`).
   - `04_squad4_log_auditavel_10_casos_ofertas.csv` — **10 casos de teste reais** executados no **Motor Orquestrador de Ofertas** (`POST /api/v1/ofertas/disparar`), cobrindo RC 602 e RC 603, decisões `PERMITIR`, `ALERTAR` e `SUPRIMIR`, opt-out/revogação, carência 24h, vulnerabilidade e exceção de renegociação, lidos da tabela *append-only* `evidencias_ofertas_disparadas` com guarda de 5 anos e `hash_sha256`.
   - `05_squad5_contratos_e_devolucao_pix_credito.csv` — Evidências reais dos 3 produtos PF obrigatórios da GECRE (**Saque FGTS**, **Financiamento de Veículos/Bens** e **Crédito no Pix + Devolução/Estorno via SPI/Bacen** com recomposição de limite, tarifa `R$ 0,00` e bloqueio de duplicidade `HTTP 409 PIX_JA_DEVOLVIDO`).
2. **Roteiro cronometrado do Pitch Executivo de 10 minutos (`docs/roteiro-pitch-10-minutos-google-slides.md`):**
   - Estrutura completa em **10 slides** somando exatamente **10:00** (tempo por slide, objetivo visual, texto sugerido, quem fala e transição);
   - Coreografia da **demo ao vivo** no Google Colab / Cloudflare Tunnel cobrindo os 5 Squads, Raio-X da API, Fluxo em tempo real e `Avançar +24h (Res. 603)`;
   - Slide pronto para preenchimento das **evidências reais de campo** (30% da nota: **GECAN, GECEL, GEMEP, GECRE, Riscos e Compliance**), conectado à `matriz-evidencias-areas.csv`;
   - Roadmap regulatório destacando as duas datas obrigatórias (**31/03/2027 — RC 602** e **01/07/2027 — RCs 601 e 603**) + banco de perguntas prováveis da banca (Q&A).

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Script `tools/export_google_sheets.py` executando a aplicação real em SQLite temporário isolado. | Alteração de rotas REST (**44 caminhos / 46 operações** preservados) ou schema SQLite (**25 tabelas** preservadas). |
| 5 arquivos `.csv` (UTF-8 BOM) em `docs/entregaveis-sheets/` prontos para importar no Google Sheets. | Alteração de frontend/UI do simulador ou notebook Colab. |
| Roteiro completo de 10 minutos em `docs/roteiro-pitch-10-minutos-google-slides.md` pronto para Google Slides e Confluence. | Preenchimento fictício de nomes reais de contatos das áreas (permanecem placeholders explícitos para a equipe de campo). |
| Suíte automatizada `tests/test_executive_exports.py` validando geração, 10 casos auditados, privacidade e roteiro. | Alterações na Constituição (`sdd/01-constitution.md`). |

## 2. Requisitos

- **RF-161** · Disponibilizar script executável `tools/export_google_sheets.py` que executa a aplicação FastAPI em banco SQLite temporário isolado (sem alterar `runtime/simulador.db`) e gera os 5 CSVs (`01` a `05`) em `docs/entregaveis-sheets/` com codificação UTF-8 BOM (`utf-8-sig`) e dados 100% fictícios.
- **RF-162** · Garantir que `04_squad4_log_auditavel_10_casos_ofertas.csv` contenha no mínimo **10 casos de teste reais** originados da tabela `evidencias_ofertas_disparadas`, abrangendo as decisões `PERMITIR`, `ALERTAR` e `SUPRIMIR`, RC 602 e RC 603, exceção de renegociação sem dinheiro novo, `retencao_ate` (+5 anos) e `hash_sha256` válido (64 caracteres hexadecimais).
- **RF-163** · Disponibilizar `docs/roteiro-pitch-10-minutos-google-slides.md` estruturado em 10 slides somando 10 minutos exatos, contendo coreografia da demo ao vivo, integração dos 5 Squads, cobertura dos 3 produtos obrigatórios da GECRE, template de evidências das 6 áreas (GECAN, GECEL, GEMEP, GECRE, Riscos, Compliance), datas-limite `31/03/2027` e `01/07/2027` e guia rápido de Q&A.
- **RNF-68** · Preservar integralmente as 25 tabelas SQLite, os 44 caminhos / 46 operações OpenAPI 3.0.3, a suíte existente (54 testes), a Constituição (`sdd/01-constitution.md`) e privacidade absoluta (zero dados pessoais reais em qualquer CSV ou documento).

## 3. Critérios de aceite (BDD)

1. **CA161-01 — Geração isolada e reproduzível dos 5 CSVs para Google Sheets.**
   - Dado o repositório em estado limpo e o banco `runtime/simulador.db` opcionalmente presente;
   - Quando executar `tools/export_google_sheets.py --output-dir <tmp_dir>`;
   - Então são criados os 5 arquivos CSV (`01` a `05`) em UTF-8 BOM, todos com cabeçalho válido e linhas de dados reais geradas pelo backend, sem modificar `runtime/simulador.db` nem expor termos privados.
2. **CA162-01 — Evidência auditável dos 10 casos reais de ofertas (Squad 4 · RC 602/603).**
   - Dado o arquivo `04_squad4_log_auditavel_10_casos_ofertas.csv` gerado;
   - Quando inspecionar suas linhas;
   - Então existem pelo menos **10 casos de teste**, contendo ao menos um `PERMITIR`, um `ALERTAR` e um `SUPRIMIR`, cobertura de `RENEGOCIACAO_SEM_DINHEIRO_NOVO` e `CREDITO_NO_PIX`, além de `evidencia_id`, `correlation_id`, `retencao_ate` (+5 anos) e `hash_sha256` (64 hex) preenchidos em 100% das linhas.
3. **CA163-01 — Roteiro executivo completo de 10 minutos para Google Slides.**
   - Dado `docs/roteiro-pitch-10-minutos-google-slides.md`;
   - Quando validar sua estrutura;
   - Então apresenta 10 slides cronometrados totalizando `10:00`, menciona os 5 Squads, os 3 produtos GECRE (Saque FGTS, Crédito no Pix + Devolução SPI, Financiamento de Veículos/Bens), as 6 áreas de campo (GECAN, GECEL, GEMEP, GECRE, Riscos, Compliance), a guarda de 5 anos e as datas-limite `31/03/2027` e `01/07/2027`.

## 4. Tarefas ordenadas

- [x] **T-411** — Especificar `CHG-60` (Exportador CSV Google Sheets + Roteiro Pitch 10 min Google Slides) e sincronizar os 5 documentos-base SDD.
- [ ] **T-412** — Obter aprovação explícita do usuário para `CHG-60` antes de criar o script, os CSVs e o roteiro.
- [ ] **T-413** — Implementar `tools/export_google_sheets.py` e gerar os 5 CSVs em `docs/entregaveis-sheets/`.
- [ ] **T-414** — Redigir `docs/roteiro-pitch-10-minutos-google-slides.md` pronto para Google Slides e Confluence.
- [ ] **T-415** — Criar `tests/test_executive_exports.py`, executar `pytest -v` completo, registrar `validation/chg60.md`, auditar privacidade, commitar separadamente e publicar em `origin/main`.
