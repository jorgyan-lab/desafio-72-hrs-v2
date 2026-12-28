# Roteiro Cronometrado do Pitch Executivo (10 Minutos) — Google Slides & Confluence

> **Metadados para o grupo (Google Slides / Confluence):**
> - **Tema:** Adequação Banestes às Resoluções Conjuntas BCB nº 601, 602 e 603 — Protótipo Executável + Arquitetura dos 5 Squads
> - **Duração exata:** **10:00** (10 slides cronometrados, incluindo **3:30 de demo ao vivo** no Google Colab / Cloudflare)
> - **Critérios da banca (`desafio.pdf`):** 40% Aderência Normativa & Técnica · 30% Articulação Interna (Missão de Campo) · 30% Clareza Executiva & Integração
> - **Prazos regulatórios obrigatórios:** **31/03/2027 (RC 602)** e **01/07/2027 (RCs 601 e 603)**
> - **Planilhas de apoio (Google Sheets):** importe os 5 CSVs prontos em `docs/entregaveis-sheets/` (*Arquivo → Importar → Inserir novas páginas*)

---

## Mapa de Tempo (Soma = 10:00 exatos)

| Slide | Título | Tempo | Acumulado | Foco da Banca |
| --- | --- | --- | --- | --- |
| **01** | Capa & Proposta de Valor | 0:30 | 0:30 | Clareza Executiva (30%) |
| **02** | O Desafio Regulatório e as 2 Datas-Limite | 0:45 | 1:15 | Aderência Normativa (40%) |
| **03** | Missão de Campo: Evidências das 6 Áreas | 1:15 | 2:30 | Articulação Interna (30%) |
| **04** | Arquitetura dos 5 Squads + Medallion + 5 Anos | 1:00 | 3:30 | Integração & Contratos (40%+30%) |
| **05** | Demo Ao Vivo — Parte 1: Consentimento 602/603 e Carência 24h | 1:15 | 4:45 | Squad 1 + Res. 603 |
| **06** | Demo Ao Vivo — Parte 2: Painel de Dívidas 601 (40%) e Orquestrador 602 | 1:15 | 6:00 | Squads 2, 3 e 4 |
| **07** | Demo Ao Vivo — Parte 3: 3 Produtos GECRE + Devolução SPI | 1:00 | 7:00 | Squad 5 + GECRE |
| **08** | Evidências Auditáveis no Google Sheets (12 Casos Reais + 5 Anos) | 1:00 | 8:00 | Governança & Auditoria (40%) |
| **09** | Roadmap 2026–2027: Entregas antes de 31/03/2027 e 01/07/2027 | 1:00 | 9:00 | Visão Executiva (30%) |
| **10** | Conclusão, Diferenciais e Chamada para Q&A | 1:00 | 10:00 | Fechamento (30%) |

---

## Roteiro Slide a Slide (Pronto para colar no Google Slides)

### Slide 01 — Capa & Proposta de Valor (`0:00 – 0:30` · 30s)
- **Visual sugerido:** Fundo azul Banestes (`#0052e0`), logo Banestes, título grande + QR Code ou link curto da URL pública do Colab/Cloudflare e do Google Sheets.
- **Conteúdo na tela:**
  - *Banestes • Crédito Responsável & Conformidade BCB 601, 602 e 603*
  - *De obrigação regulatória a capacidade corporativa reutilizável em 72 horas*
  - Nomes dos 12 integrantes do grupo.
- **Fala sugerida (Apresentador 1):**
  > "Bom dia, banca. Em 72 horas, nosso grupo não entregou apenas slides: validamos a norma com as áreas do banco, desenhamos contratos integrados entre 5 squads e colocamos no ar um **simulador interativo fiel ao App Banestes**, rodando no Google Colab com Raio-X da API e Fluxo em tempo real."

---

### Slide 02 — O Desafio Regulatório e as 2 Datas-Limite (`0:30 – 1:15` · 45s)
- **Visual sugerido:** 3 colunas limpas (RC 601, RC 602, RC 603) + linha do tempo destacando **31/03/2027** e **01/07/2027**.
- **Conteúdo na tela:**
  - **Res. BCB nº 602 (prazo `31/03/2027`):** Opt-in/opt-out granular por modalidade, vedação de dinheiro novo a clientes vulneráveis/inadimplentes, exceção explícita para **Renegociação sem dinheiro novo** e log auditável de ofertas.
  - **Res. BCB nº 601 (prazo `01/07/2027`):** Painel de Dívidas Consolidadas (Core + SCR + Open Finance com consentimento), simulador obrigatório antes de contratar, alertas automáticos a partir de **40%** de comprometimento e guarda de **5 anos**.
  - **Res. BCB nº 603 (prazo `01/07/2027`):** Consentimento específico para **Crédito no Pix**, carência obrigatória de **24 horas** após aceite e **devolução/estorno via SPI** com recomposição imediata do limite sem encargo.
- **Fala sugerida:**
  > "O Banco Central atacou o superendividamento com três peças complementares e duas datas inegociáveis: **31/03/2027** para governança de ofertas (RC 602) e **01/07/2027** para o Painel de Dívidas (RC 601) e Crédito no Pix (RC 603). Toda a nossa solução foi construída em torno dessas três normas e dos 3 produtos prioritários da GECRE: **Saque FGTS**, **Crédito no Pix** e **Financiamento de Veículos/Bens**."

---

### Slide 03 — Missão de Campo: Evidências das 6 Áreas (`1:15 – 2:30` · 1m15s)
- **Visual sugerido:** Grade 2×3 com os 6 cards das áreas consultadas (preencher com os **nomes reais coletados pelo time de campo** a partir de `matriz-evidencias-areas.csv`).
- **Template para preenchimento pela equipe de campo (NUNCA inventar nomes):**
  - **GECAN (Canais Digitais):** `[Nome Real / Cargo]` — Decisão aplicada: *linguagem amigável ao cliente no app sem jargão técnico; atalho em Menu → Preferências de Ofertas.*
  - **GECEL (Produtos / Empréstimos / Consignado):** `[Nome Real / Cargo]` — Decisão aplicada: *critérios de vínculo e separação de ofertas ativas vs. solicitação espontânea.*
  - **GEMEP (Meios de Pagamento / Pix / Cartões):** `[Nome Real / Cargo]` — Decisão aplicada: *carência real de 24h no Pix-Crédito e estorno via SPI com recomposição de limite.*
  - **GECRE (Crédito PF):** `[Nome Real / Cargo]` — Decisão aplicada: *priorização dos 3 produtos obrigatórios (Saque FGTS, Crédito no Pix e Financiamento de Veículos/Bens com LTV ≤ 80%).*
  - **Riscos (Política de Crédito):** `[Nome Real / Cargo]` — Decisão aplicada: *teto prudencial de 40%, mínimo existencial R$ 600,00 e bloqueio pro-forma em `/contratar`.*
  - **Compliance / Jurídico:** `[Nome Real / Cargo]` — Decisão aplicada: *trilha append-only imutável de 5 anos (`SHA-256`, `evidencia_id`, `correlation_id`) e guarda de termos.*
- **Fala sugerida (Apresentador 2 — Campo):**
  > "Seguindo a regra do desafio de que nenhuma entrega se sustenta sem conversa real com as áreas, ouvimos **GECAN, GECEL, GEMEP, GECRE, Riscos e Compliance**. Cada ajuste do nosso simulador — da carência de 24h no Pix ao texto limpo no smartphone — nasceu diretamente dessas validações."

---

### Slide 04 — Arquitetura dos 5 Squads + Medallion + 5 Anos (`2:30 – 3:30` · 1m00s)
- **Visual sugerido:** Diagrama em blocos horizontais mostrando os **5 Squads** se comunicando via REST/OpenAPI 3.0.3 (`44 caminhos / 46 operações`) + camada **Bronze → Silver (deduplicação) → Gold** + tabela *append-only* de **5 anos**.
- **Conteúdo na tela:**
  - **Squad 1 (Consentimento):** Preferências granulares 602/603, carência 24h e autorizações Open Finance/SCR/Caixa.
  - **Squad 2 (Suitability):** Avaliação `ALTO_FIT / MEDIO_FIT / SEM_FIT`, vedação a vulneráveis e exceção de Renegociação sem dinheiro novo.
  - **Squad 3 (Affordability / Painel 601):** Capacidade corporativa reutilizável (**Bronze → Silver deduplicado → Gold**) consumida tanto pelo App quanto pelo Motor de Crédito e pelo Orquestrador.
  - **Squad 4 (Orquestrador de Ofertas):** Encadeia Squads 1 + 3 + 2 em chamadas HTTP reais e decide `PERMITIR / ALERTAR / SUPRIMIR`.
  - **Squad 5 (Liquidação & Contratos):** Contratação atômica com ciência formal (Saque FGTS, Veículos/Bens) e Pix-Crédito + **Devolução SPI**.
  - **Segurança & Auditoria:** 25 tabelas SQLite, triggers *append-only* bloqueando `UPDATE`/`DELETE`, retenção de **5 anos** (`BCB_5_ANOS_IMUTAVEL`) e `hash_sha256`.
- **Fala sugerida (Apresentador 3 — Tech):**
  > "Nosso diferencial técnico é tratar o **Painel de Dívidas** não como uma telinha isolada, mas como uma **capacidade corporativa reutilizável em arquitetura Medallion (Bronze, Silver com deduplicação Open Finance + SCR, e Gold)**. O mesmo endpoint abastece o App, o Motor de Crédito e o Orquestrador de Ofertas — tudo documentado em OpenAPI 3.0.3 com **55+ testes automatizados**."

---

### Slide 05 — Demo Ao Vivo (Parte 1): Consentimento 602/603 e Carência 24h (`3:30 – 4:45` · 1m15s)
- **Ação ao vivo no navegador (URL Colab/Cloudflare):**
  1. Entrar com **Mariana Boa Pagadora** → mostrar popup **Preferência de Ofertas** (sem aceite em lote; marcar `Consignado` + `Crédito no Pix` e salvar).
  2. Abrir **Pix** → tentar pagar com **Cartão de crédito** imediatamente → mostrar bloqueio real da **carência de 24h** (`HTTP 403 CARENCIA_24H_ATIVA` no Raio-X da API).
  3. Clicar em **Opções → Avançar +24h (Res. 603)** → mostrar a data na barra superior do smartphone mudar ao vivo de **`01/07/2027` → `02/07/2027`** e o cartão ser liberado no Pix!
- **Destaque para a banca:** *"Reparem no Fluxo em tempo real no centro e no JSON assinado com retenção de 5 anos à direita."*

---

### Slide 06 — Demo Ao Vivo (Parte 2): Painel de Dívidas 601 (40%) e Orquestrador 602 (`4:45 – 6:00` · 1m15s)
- **Ação ao vivo no navegador:**
  1. Trocar para **Carlos Devedor** (vulnerável `ALTA`, comprometimento 50% + atraso).
  2. Abrir **Painel de Dívidas** → conectar **Open Finance** e **SCR** sob demanda (mostrar cards `↗ EXTERNO · Open Finance` e `↗ EXTERNO · SCR · Bacen` + deduplicação Silver no Raio-X, mantendo linguagem amigável no celular).
  3. Abaixo do celular, clicar em **`Crédito Pessoal`** → mostrar **`SUPRIMIR` (`HTTP 403 VEDACAO_DINHEIRO_NOVO_VULNERAVEL`)** e o encadeamento real dos Squads 1 → 3 → 2 no Fluxo.
  4. Clicar em **`Renegociação (sem dinheiro novo)`** → mostrar **`PERMITIR` (`HTTP 200 EXCECAO_RENEGOCIACAO_VULNERAVEL`)**, o badge vermelho acender no **sino da Home** e abrir **Opções → Log de Ofertas (5 anos)**.

---

### Slide 07 — Demo Ao Vivo (Parte 3): 3 Produtos GECRE + Devolução SPI (`6:00 – 7:00` · 1m00s)
- **Ação ao vivo no navegador:**
  1. **Produto GECRE #1 — Crédito no Pix + Devolução SPI (Mariana):** efetivar Pix no cartão de `R$ 50,00`, abrir **Pix → Meus Pix no cartão → Solicitar devolução (estorno)** → mostrar card `↗ EXTERNO · SPI · Bacen`, tarifa `R$ 0,00` e recomposição imediata do limite do cartão!
  2. **Produto GECRE #2 — Financiamento de Veículos/Bens (Mariana):** em **Empréstimos → Financiamento de Veículos/Bens**, simular `R$ 30.000` com entrada `R$ 6.000` (LTV 80%) em `48x` → mostrar chamada obrigatória ao Painel de Dívidas (`Art. 5º`), marcar ciência formal e contratar (48 parcelas criadas).
  3. **Produto GECRE #3 — Saque FGTS (já integrado com bloqueio externo na Caixa):** citar/mostrar brevemente em **Empréstimos → Saque FGTS** com chamada `↗ EXTERNO · Caixa`.

---

### Slide 08 — Evidências Auditáveis no Google Sheets (12 Casos Reais + 5 Anos) (`7:00 – 8:00` · 1m00s)
- **Visual sugerido:** Print limpo das 5 abas importadas no Google Sheets a partir de `docs/entregaveis-sheets/`.
- **Conteúdo na tela:**
  - Aba 1 (`Squad 1`): Matriz 602×603 + log real de consentimentos, revogações e autorizações externas.
  - Aba 2 (`Squad 2`): Matriz `Perfil × Produto × Vulnerabilidade × Fit` (18 combinações reais).
  - Aba 3 (`Squad 3`): Simulações Painel 601 comparando cenários `< 40%` (`APROVAVEL`) e `≥ 40%` (`BLOQUEADO_RISCO`).
  - Aba 4 (`Squad 4`): **12 casos reais auditados** (10 RC 602 + 2 RC 603) com `PERMITIR`, `ALERTAR`, `SUPRIMIR`, `evidencia_id`, `retencao_ate` (+5 anos) e `hash_sha256`.
  - Aba 5 (`Squad 5`): Contratos GECRE (Saque FGTS, Veículos/Bens) + Devolução SPI + bloqueio `HTTP 409` de estorno duplicado.
- **Fala sugerida:**
  > "Todas as planilhas do nosso Google Sheets foram geradas automaticamente pela API real — zero dado inventado manualmente e zero dado pessoal real. Cada linha carrega `evidencia_id`, `correlation_id`, retenção de 5 anos e `SHA-256`."

---

### Slide 09 — Roadmap 2026–2027: Entregas antes das Datas-Limite (`8:00 – 9:00` · 1m00s)
- **Visual sugerido:** Linha do tempo em 3 ondas com marcos vermelhos em **`31/03/2027`** e **`01/07/2027`**.
- **Conteúdo na tela:**
  - **Onda 1 (Q3–Q4/2026 — Fundações & RC 602):** Hub de Consentimento (Squad 1), Motor de Suitability + Exceção de Renegociação (Squad 2), Orquestrador de Ofertas (Squad 4) e trilha WORM/imutável de 5 anos → **Go-Live antecipado antes de `31/03/2027`**.
  - **Onda 2 (Q1–Q2/2027 — RCs 601 e 603):** Pipeline Medallion produtivo (Core + SCR mensal + Open Finance sob consentimento), Simulador obrigatório do Painel de Dívidas com alertas de 40%, Carência 24h + Devolução SPI no Crédito no Pix → **Go-Live antes de `01/07/2027`**.
  - **Onda 3 (Pós-Jul/2027 — Escala Corporativa):** Expansão modular das demais modalidades de crédito PF (`app/modalidades/`) e integração com CRM/Agências usando os mesmos contratos `/api/v1/*`.

---

### Slide 10 — Conclusão, Diferenciais e Q&A (`9:00 – 10:00` · 1m00s)
- **Conteúdo na tela (4 pilares):**
  1. **100% aderente às RCs 601, 602 e 603** + 3 produtos PF obrigatórios da GECRE funcionando de ponta a ponta.
  2. **Arquitetura pronta para escalar:** 5 Squads desacoplados, OpenAPI 3.0.3, Medallion Bronze/Silver/Gold e módulos isolados para trabalho paralelo de devs.
  3. **Governança real:** 6 áreas internas consultadas (GECAN, GECEL, GEMEP, GECRE, Riscos e Compliance) + guarda de 5 anos verificável.
  4. **Transparência total:** Protótipo ao vivo no Colab/Cloudflare + 5 abas auditáveis no Google Sheets + documentação no Confluence.
- **Fala de encerramento:**
  > "Com isso, o Banestes transforma três resoluções complexas do Banco Central em proteção real para o cliente e agilidade para os squads. Estamos à disposição para perguntas da banca!"

---

## Banco Rápido de Q&A (Perguntas Prováveis da Banca)

1. **"Por que o Painel de Dívidas usa arquitetura Medallion (Bronze → Silver → Gold)?"**
   - Porque a mesma dívida pode chegar duplicada pelo **Open Finance** (posição de hoje) e pelo **SCR** (posição do último dia do mês anterior). A camada **Bronze** preserva a prova bruta para auditoria de 5 anos; a **Silver** deduplica por chave canônica priorizando Open Finance; a **Gold** expõe a métrica única (*Single Source of Truth*) consumida pelo App, pelo Motor de Crédito e pelo Orquestrador de Ofertas.
2. **"Como vocês garantem que um cliente vulnerável não receba ofertas agressivas, mas consiga renegociar?"**
   - O **Orquestrador (Squad 4)** consulta Consentimento (Squad 1), Painel de Dívidas (Squad 3) e Suitability (Squad 2). Qualquer oferta com dinheiro novo para cliente vulnerável/inadimplente é suprimida (`HTTP 403 VEDACAO_DINHEIRO_NOVO_VULNERAVEL`), enquanto **`RENEGOCIACAO_SEM_DINHEIRO_NOVO`** (`valor_dinheiro_novo = 0.00`) aciona a exceção explícita da Res. 602 (`PERMITIR`).
3. **"Por que o botão 'Avançar +24h' existe no simulador?"**
   - A Res. 603 obriga uma carência de 24 horas entre o consentimento do Crédito no Pix e sua disponibilização. Para provar o bloqueio real (`HTTP 403 CARENCIA_24H_ATIVA`) e a liberação após 24h na mesma demo de 10 minutos, usamos um relógio de negócio simulado (preservando sempre o relógio UTC real na auditoria de 5 anos).
4. **"Como vocês garantem a guarda de 5 anos exigida pelo Banco Central?"**
   - Todas as tabelas de evidência (`consentimentos_ofertas`, `autorizacoes_servicos_externos`, `evidencias_painel_dividas`, `evidencias_ofertas_disparadas`) são protegidas por triggers *append-only* (proibindo `UPDATE` e `DELETE`), recebem `evidencia_id`, `correlation_id`, `retencao_ate` (+5 anos) e `hash_sha256`. Em produção, isso evolui para armazenamento WORM/Object Lock corporativo.

---

## Checklist Pré-Apresentação (15 minutos antes da banca)

- [ ] Abrir `colab/simulador_banestes.ipynb` no Google Colab, rodar Células 1 a 5 e testar a URL pública Cloudflare (`Ctrl+Shift+R`).
- [ ] Conferir se a Secret `BANESTES_CONFLUENCE_URL` está habilitada no Colab (se quiser abrir o Confluence pelo menu `Opções`).
- [ ] Clicar em **Opções → Resetar Demo** logo antes de começar para garantir data `01/07/2027` e saldos iniciais limpos.
- [ ] Deixar o **Google Sheets** (com as 5 abas importadas de `docs/entregaveis-sheets/`) e o **Google Slides** abertos em abas vizinhas.
- [ ] Confirmar que o Slide 03 está preenchido com os **nomes reais** dos contatos de **GECAN, GECEL, GEMEP, GECRE, Riscos e Compliance** validados pela equipe de campo.
