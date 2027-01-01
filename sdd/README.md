# SDD — Simulador Banestes e Raio-X da API

## CHG-72 — Remover `tipos_contas` e adotar apenas Conta Corrente por padrão (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Especificação e dois BDD](changes/CHG-72-remover-tipos-contas-conta-corrente-padrao.md) · [Validação](../validation/chg72.md). Remove a tabela `tipos_contas` e a coluna `contas.id_tipo_conta` (**24 tabelas** SQLite), padronizando 1 Conta Corrente por cliente (`CORRENTE`), preservando Suitability por saldo em conta e atualizando a topologia (**24 tabelas**). 67 testes aprovados.

## CHG-71 — Remover barra de legendas e exibir apenas chamadas de API e retornos na Sequência ao vivo (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Especificação e BDD](changes/CHG-71-simplificar-diagrama-apenas-apis-sem-legendas.md) · [Validação](../validation/chg71.md). Remove `.diagram-legend` do painel do diagrama e restringe a aba **`Sequência ao vivo`** exclusivamente às chamadas HTTP (ida) e retornos HTTP (volta) em 3 raias (`Canal ⇄ API Interna ⇄ APIs Externas`), preservando a aba **`Mapa completo`** e o modal de inspeção. 66 testes aprovados.

## CHG-70 — Remover exibição de queries SQL do painel "Diagrama: Endpoints ↔ Banco" (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Especificação e BDD](changes/CHG-70-remover-queries-sql-do-diagrama.md) · [Validação](../validation/chg70.md). Mantém as setas de ida e volta até as tabelas do **Banco SQLite** no diagrama e os chips de tabelas + JSON no modal, removendo a exibição de comandos/queries SQL (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) da UI. 66 testes aprovados.

## CHG-69 — Diagrama Ponta a Ponta (Endpoints ↔ Banco SQLite e Volta) no lugar de Fluxo e Raio-X (aprovado e implementado na branch `feat/diagrama-endpoints-banco`)

[Especificação, requisitos e quatro BDD](changes/CHG-69-diagrama-endpoints-banco.md) · [Validação](../validation/chg69.md). Na branch dedicada `feat/diagrama-endpoints-banco` (preservando `main` intacta), substitui os painéis **Fluxo em tempo real** e **Raio-X da API** por um painel unificado de **Diagrama: Endpoints ↔ Banco** com duas abas (**Sequência ao vivo** de ida e volta até o SQLite + **Mapa completo** de todos os endpoints e 25 tabelas com destaque ao vivo) e modal rápido de inspeção JSON + SQL ao clicar. 66 testes aprovados.

## CHG-68 — PoC Isolada de Microsserviços: 5 Apps FastAPI por Squad (Portas `8001..8005`) + Front (`:8000`) no Colab (aprovado, implementado e publicado)

[Arquitetura, requisitos e três BDD](changes/CHG-68-poc-microsservicos-5-squads-portas-colab.md) · [Validação](../validation/chg68.md). Aprovado explicitamente antes da implementação. Criado o pacote isolado `poc_microsservicos/` (5 FastAPIs com 5 bancos SQLite próprios nas portas `8001..8005` + Front/Gateway na porta `8000` exibindo saltos HTTP entre portas) e o notebook `colab/poc_microsservicos_squads.ipynb`, mantendo 100% intacto o simulador principal (`app/`). 63 testes aprovados.

## CHG-67 — Tela prévia de seleção de cliente no Simulador Web (Agência) (aprovado, implementado e publicado)

[Requisitos e BDD](changes/CHG-67-tela-selecao-cliente-agencia-web.md) · [Validação](../validation/chg67.md). Aprovado explicitamente antes da implementação. Ao abrir `Agência Web`, exibe primeiro a tela limpa de seleção de cliente (sem disparar APIs nem mostrar a visão 360º antecipadamente), com botão `← Trocar cliente` na ficha. 60 testes aprovados.

## CHG-66 — Simulador Web (Portal do Técnico Bancário / Agência) com Fluxo e Popup JSON (aprovado, implementado e publicado)

[Análise de viabilidade, requisitos e três BDD](changes/CHG-66-simulador-web-tecnico-bancario.md) · [Validação](../validation/chg66.md). Aprovado explicitamente antes da implementação. Adicionada alternância `Mobile` (padrão) ↔ `Agência Web` com visão geral 360º do cliente, painel direito exclusivo para `Fluxo em tempo real` e popup JSON ao clicar em qualquer endpoint — 100% sobre as APIs e 25 tabelas já existentes. 60 testes aprovados.

## CHG-65 — Alinhamento cirúrgico às diretrizes oficiais do FastAPI 0.168 (aprovado, implementado e publicado)

[Requisitos e dois BDD](changes/CHG-65-alinhamento-boas-praticas-fastapi.md) · [Validação](../validation/chg65.md). Aprovado explicitamente antes da edição. Substituído `_iter_route_paths` por `fastapi.routing.iter_route_contexts(app.routes)` em `app/http.py`, convertidas rotas puramente síncronas para `def` e configurado `max_body_size=1_048_576` em `app/main.py`. 59 testes aprovados.

## CHG-64 — Remover aviso demonstrativo da Home e corrigir selo "Consolidado (Open Finance + SCR)" (aprovado, implementado e publicado)

[Diagnóstico e BDD](changes/CHG-64-limpeza-home-e-badge-consolidado-detalhamento.md) · [Validação](../validation/chg64.md). Aprovado explicitamente antes das alterações. Removido o aviso demonstrativo da Home e isolado o selo verde `.contract-item .badge-new` em linha própria sem sobreposição em **Detalhamento e filtros**. 58 testes aprovados.

## CHG-63 — Corrigir tamanho dos botões radio em "Confirmar Pix → Forma de pagamento" (aprovado, implementado e publicado)

[Diagnóstico e BDD](changes/CHG-63-tamanho-radio-forma-pagamento-pix.md) · [Validação](../validation/chg63.md). Aprovado explicitamente antes da edição. Excluído `type="radio"` da regra `.phone-body input` em `style.css` e mantidos ambos os radios (`Saldo da conta` e `Cartão de crédito`) em `16×16px`. 58 testes aprovados.

## CHG-62 — Exibir em "Empréstimos" apenas as modalidades implementadas (aprovado, implementado e publicado)

[Requisitos e dois BDD](changes/CHG-62-exibir-apenas-modalidades-implementadas-em-emprestimos.md) · [Validação](../validation/chg62.md). Aprovado explicitamente antes da alteração. `GET /api/v1/modalidades-emprestimo` (e a tela **Empréstimos**) exibem somente `Financiamento de Veículos/Bens` e `Saque FGTS`, removidos os stubs opcionais de `app/modalidades/` sem impactar Painel 601, Ofertas 602 ou Pix 603. 58 testes aprovados.

## CHG-61 — Ajuste de contenção do botão "Renegociação (sem dinheiro novo)" dentro do card Simulador (aprovado, implementado e publicado)

[Diagnóstico e BDD](changes/CHG-61-ajuste-card-simulador-botao-renegociacao.md) · [Validação](../validation/chg61.md). Aprovado explicitamente antes da alteração. `.simulator .phone` flexível (`flex: 1 1 0`) e `.offer-controls` compacto no desktop mantendo a 3ª linha (`Renegociação (sem dinheiro novo)`) 100% contida no card em 5 resoluções no Chromium. 58 testes aprovados.

## CHG-60 — Entregáveis Executivos: Exportador CSV para Google Sheets (5 Squads) e Roteiro do Pitch de 10 Minutos (aprovado, implementado e publicado)

[Requisitos e três BDD](changes/CHG-60-entregaveis-executivos-sheets-e-pitch-10min.md) · [Validação](../validation/chg60.md). Aprovado explicitamente antes da implementação. Adicionado `tools/export_google_sheets.py` gerando 5 CSVs UTF-8 BOM em `docs/entregaveis-sheets/` (incluindo 12 casos reais auditados no Squad 4 e matrizes dos Squads 1–5) + roteiro cronometrado de 10 slides / 10 minutos em `docs/roteiro-pitch-10-minutos-google-slides.md`, preservando 25 tabelas e 44 caminhos / 46 operações. 58 testes aprovados.

## CHG-59 — Modalidade obrigatória GECRE: Financiamento de Veículos/Bens (aprovado, implementado e publicado)

[Requisitos e três BDD](changes/CHG-59-modalidade-financiamento-veiculos-bens.md) · [Validação](../validation/chg59.md). Aprovado explicitamente antes do código e do `git push`. Implementado **Financiamento de Veículos/Bens** diretamente no módulo isolado `app/modalidades/financiamento_veiculos.py` (entrada mín. 20% / LTV 80%, 6–60x a 1,45% a.m., encadeamento obrigatório ao Painel de Dívidas Res. 601, bloqueio `422 RISCO_COMPROMETIMENTO_EXCEDIDO` para vulneráveis/inadimplentes/40%+ e contratação atômica — **44 caminhos / 46 operações**, 25 tabelas preservadas), fechando **100% dos produtos PF obrigatórios da GECRE**. 54 testes aprovados.

## CHG-58 — Largura compacta para o popup "Resetar Demo" (aprovado, implementado e publicado)

[Escopo e BDD](changes/CHG-58-largura-compacta-popup-reset.md) · [Validação](../validation/chg58.md). Aprovado explicitamente antes do código. Limitado o modal `Resetar Demo` a `420px` via `#tool-dialog.is-compact`, mantendo `880px` para `Log de Ofertas (5 anos)`. 52 testes aprovados.

## CHG-57 — Devolução (estorno) de Pix-Crédito com SPI/Bacen e recomposição de limite (Res. 603 · Squad 5) (aprovado, implementado e publicado)

[Requisitos, DDL e três BDD](changes/CHG-57-devolucao-estorno-pix-credito-res603.md) · [Validação](../validation/chg57.md). Aprovado explicitamente antes do código e do `git push`. Concluída **100% da Res. BCB nº 603** e do **Squad 5**: criada `operacoes_pix_credito` (total 25 tabelas), adicionadas `POST /external/spi/v1/pix/devolucoes` (`↗ EXTERNO · SPI · Bacen`), `GET /api/v1/clientes/{id}/pix-credito` e `POST /api/v1/pix/devolucoes` (**42 caminhos / 44 operações**) recompondo atomicamente o limite do cartão e estornando o recebedor, com tela amigável `Meus Pix no cartão` no app. 52 testes aprovados.

## CHG-56 — Motor Orquestrador de Ofertas (Squad 4), Suitability/Renegociação (Squad 2), Sino e Log 5 anos (aprovado, implementado e publicado)

[Requisitos, DDL e três BDD](changes/CHG-56-orquestrador-ofertas-suitability-renegociacao-e-sino.md) · [Validação](../validation/chg56.md). Aprovado explicitamente antes do código e do `git push`. Concluída **100% da Res. BCB nº 602**: criadas `evidencias_ofertas_disparadas` (*append-only* 5 anos) e `notificacoes_ofertas` (total 24 tabelas), adicionadas 4 rotas (**39 caminhos / 41 operações**) orquestrando Consentimento + Painel de Dívidas + Suitability (com exceção de renegociação sem dinheiro novo para vulneráveis), sino de notificações na Home, gatilhos de disparo abaixo do celular e modal `Log de Ofertas (5 anos)` em `Opções`. 50 testes aprovados.

## CHG-55 — Comentários didáticos em `app/modalidades/` (aprovado, implementado e publicado)

[Escopo e BDD](changes/CHG-55-comentarios-didaticos-em-modalidades.md) · [Validação](../validation/chg55.md). Aprovado explicitamente antes da edição. Adicionados comentários didáticos passo a passo em português em `app/modalidades/saque_fgts.py` e nos demais módulos de `app/modalidades/` para facilitar o onboarding dos 3 devs, sem alterar lógica, banco ou contratos. 48 testes aprovados.

## CHG-54 — Arquitetura modular `app/modalidades/` e guia para 3 devs (aprovado, implementado e publicado)

[Requisitos e dois BDD](changes/CHG-54-arquitetura-modular-modalidades-para-devs.md) · [Validação](../validation/chg54.md). Aprovado explicitamente antes do código e do `git push`. Extraído **Saque FGTS** para `app/modalidades/saque_fgts.py` como referência real, criados `_template.py` + 6 arquivos isolados já plugados via `APIRouter` em `app/main.py` (com suporte a `_IncludedRouter` no trace `app/http.py`) e adicionado `docs/guia-devs-modalidades.md` pronto para o Confluence. 48 testes aprovados.

## CHG-53 — Carência real de 24h no Crédito no Pix (Res. 603) e Relógio Simulado (+24h) (aprovado, implementado e publicado)

[Requisitos e três BDD](changes/CHG-53-carencia-24h-pix-credito-e-relogio-simulado.md) · [Validação](../validation/chg53.md). Aprovado explicitamente antes do código e do `git push`. Concluída **100% da Res. BCB nº 603** com bloqueio efetivo `HTTP 403 CARENCIA_24H_ATIVA` nas 24h após autorizar `CREDITO_NO_PIX`, rotas técnicas `GET /api/v1/demo/relogio` e `POST /api/v1/demo/relogio/avancar` (**35 caminhos / 37 operações**) e botão **`Opções → Avançar +24h (Res. 603)`** atualizando ao vivo a data (`01/07/2027` → `02/07/2027`) na barra superior do smartphone. 47 testes aprovados.

## CHG-52 — Link opcional para Documentação (Confluence) no menu Opções (aprovado, implementado e publicado)

[Requisitos e dois BDD](changes/CHG-52-link-documentacao-confluence-em-opcoes.md) · [Validação](../validation/chg52.md). Aprovado explicitamente antes do código e do `git push`. Adicionado item opcional **Documentação (Confluence)** no menu **Opções** alimentado somente por variável de ambiente (`BANESTES_CONFLUENCE_URL`) ou **Colab Secrets** na Célula 3 do notebook, com validação `https://` e sem gravar nenhuma URL privada no GitHub. 47 testes aprovados.

## CHG-51 — Otimização do payload HTML inline, GZip e HTTP/2 no Cloudflare (aprovado, implementado e publicado)

[Diagnóstico, requisitos e dois BDD](changes/CHG-51-otimizacao-payload-html-e-http2-cloudflare.md) · [Validação](../validation/chg51.md). Aprovado explicitamente antes do código e do `git push`. Corrigido o timeout de `GET /` no túnel público Cloudflare reduzindo o HTML inline de `5,63 MB` para `853 KB` bruto / `372 KB` com `GZipMiddleware` (15× menor), adicionando `@lru_cache` em `render_page()` e forçando `--protocol http2` no `cloudflared`. 46 testes aprovados.

## CHG-50 — Publicação no Google Colab e túnel público Cloudflare (aprovado, implementado e publicado)

[Requisitos e dois BDD](changes/CHG-50-publicacao-colab-e-tunel-cloudflare.md) · [Validação](../validation/chg50.md). Aprovado explicitamente antes do código e do `git push`. Adicionado helper `iniciar_tunel_cloudflare` em `tools/colab_runtime.py` com captura determinística da URL `trycloudflare.com` e drenagem em segundo plano, atualizado o notebook enxuto de 4 células + túnel em `colab/simulador_banestes.ipynb` e validada a suíte completa (45 testes) com auditoria de privacidade para publicação em `origin/main`.

## CHG-49 — Modalidade #1: Saque FGTS (Simular, Bloqueio na Caixa e Contratar) (aprovado e implementado localmente)

[Requisitos e três BDD](changes/CHG-49-modalidade-saque-fgts-simular-e-contratar.md) · [Validação](../validation/chg49.md). Aprovado explicitamente antes do código. Entregue a primeira modalidade de crédito completa (**Saque FGTS**): coluna aditiva `emprestimos.codigo_modalidade`, bloqueio externo na Caixa (`POST /external/caixa/v1/fgts/{id}/bloquear`), simulação encadeada com o Painel de Dívidas (`Art. 5º`) e contratação atômica creditando a conta e gravando parcelas anuais (**33 caminhos / 35 operações**). 44 testes aprovados localmente.

## CHG-48 — Simulador de custos, comprometimento futuro e alertas no Painel de Dívidas (aprovado e implementado localmente)

[Requisitos e três BDD](changes/CHG-48-simulador-custos-comprometimento-e-alertas-painel.md) · [Validação](../validation/chg48.md). Aprovado explicitamente antes do código. Concluído o Painel de Dívidas (Res. BCB nº 601, Arts. 5º–8º) com `POST /api/v1/capacidades/painel-dividas/{id}/simular` (**30 caminhos / 32 operações**), cálculo Price em centavos/`Decimal`, projeção de 6 meses futuros, alertas automáticos (suitability, affordability, endividamento e **40%**), guarda de 5 anos e tela *self-service* com gráfico Chart.js e ciência formal. 42 testes aprovados localmente.

## CHG-47 — Linguagem amigável ao cliente no Painel de Dívidas e modais (aprovado e implementado localmente)

[Requisitos e dois BDD](changes/CHG-47-linguagem-amigavel-cliente-painel-e-modais.md) · [Validação](../validation/chg47.md). Aprovado explicitamente antes do código. Removidos jargões técnicos (`Pipeline Medallion`, `Bronze/Silver/Gold`, `TERMO_*`, `UTC`, `retenção de 5 anos`, `Core`) das telas do smartphone no Painel de Dívidas e nos modais de autorização, preservando 100% desses metadados no banco SQLite e no Raio-X da API. 41 testes aprovados localmente.

## CHG-46 — Tela self-service do Painel de Dívidas e gráficos Chart.js (aprovado e implementado localmente)

[Requisitos e três BDD](changes/CHG-46-tela-self-service-painel-dividas-e-graficos.md) · [Validação](../validation/chg46.md). Aprovado explicitamente antes do código. Ligado o banner **Painel de Dívidas** (Home e Menu) à capacidade do `CHG-45` em formato *self-service*: resumo Gold com alertas de 40%, botões sob demanda para conectar Open Finance e SCR (modal auditável), **Detalhamento com filtros** (instituição e modalidade) e **Gráficos de evolução** sob demanda (Chart.js inline). 41 testes aprovados localmente.

## CHG-45 — Capacidade reutilizável do Painel de Dívidas: Open Finance, SCR e Medallion (aprovado e implementado localmente)

[Requisitos, DDL e quatro BDD](changes/CHG-45-painel-dividas-open-finance-scr-medallion.md) · [Validação](../validation/chg45.md). Aprovado explicitamente antes do código. Adicionadas fontes externas simuladas **Open Finance** e **SCR** (`↗ EXTERNO`), pipeline **Bronze → Silver (deduplicação) → Gold** no SQLite (22 tabelas), auditoria *append-only* de 5 anos (`evidencias_painel_dividas`) e rotas sob demanda `GET /api/v1/capacidades/painel-dividas/{id}` e `/evolucao` (**29 caminhos / 31 operações**). 40 testes aprovados localmente.

## CHG-44 — Atalhos da Home, olho SVG, banner Painel de Dívidas e popup de Minhas Contas (aprovado e implementado localmente)

[Requisitos e três BDD](changes/CHG-44-atalhos-home-olho-svg-painel-dividas-e-popup-contas.md) · [Validação](../validation/chg44.md). Aprovado explicitamente antes do código. Adicionados **Preferências** e **Minhas contas** na 2ª linha de atalhos da Home, atualizado o banner para **Painel de Dívidas** (ainda não implementado), substituído o botão de saldo por SVG de olho aberto/fechado e tornada sob demanda `GET /api/v1/clientes/{id}/contas` em popup ao clicar em **Minhas contas**. 39 testes aprovados localmente.

## CHG-43 — Título "Preferência de Ofertas" e chamada HTTP causal na entrada (aprovado e implementado localmente)

[Requisitos e três BDD](changes/CHG-43-titulo-e-chamada-preferencias-na-entrada.md) · [Validação](../validation/chg43.md). Aprovado explicitamente antes do código. Alterado o título do popup para **Preferência de Ofertas**, aplicada barra de rolagem fina/suave (`5px`) no modal, encadeada `POST /api/v1/sessao/entrar` → `GET /api/v1/clientes/{id}/preferencias-ofertas` via HTTP loopback real (4 blocos causais no Fluxo) e incluídos `data_referencia` (`2027-07-01`) e `vigencia_resolucoes` no retorno JSON. 39 testes aprovados localmente.

## CHG-42 — Consentimento seletivo de ofertas (Res. 602/603) e crédito condicional no Pix (aprovado e implementado localmente)

[Requisitos, DDL e quatro BDD](changes/CHG-42-consentimento-ofertas-602-603-e-pix-credito.md) · [Validação](../validation/chg42.md). Aprovado explicitamente antes do código. Criada `consentimentos_ofertas` (*append-only* com retenção de 5 anos, `hash_sha256`, `carencia_ate` +24h na Res. 603 e triggers), adicionadas rotas `GET/POST /api/v1/clientes/{id_cliente}/preferencias-ofertas` (**25 caminhos / 27 operações**), cartão ativo para Mariana no seed, data discreta `01/07/2027`, popup seletivo inicial (sem aceite em lote), **Menu → Preferências de Ofertas** e opção/efetivação condicional de **Cartão de crédito no Pix** (Res. 603). 39 testes aprovados localmente.

## CHG-41 — Autorização explícita de serviços externos e elegibilidade sob demanda (aprovado e implementado localmente)

[Requisitos, DDL e quatro BDD](changes/CHG-41-autorizacao-servicos-externos-e-elegibilidade-sob-demanda.md) · [Validação](../validation/chg41.md). Aprovado explicitamente antes do código. Criada `autorizacoes_servicos_externos` (*append-only* com `evidencia_id`, `correlation_id`, IP, `user_agent`, termo/finalidade, retenção de 5 anos, `hash_sha256` e triggers), exigida autorização antes de Caixa (FGTS) e Receita Federal (IRPF), adicionada **Menu → Autorizações externas** com revogação, removidos FGTS/IR de **Meu perfil** e tornada sob demanda a elegibilidade das 7 modalidades em **Empréstimos** (24 caminhos / 25 operações). 37 testes aprovados localmente.

## CHG-40 — Base de Antecipação de Crédito: 13º Salário e Restituição IR (aprovado e implementado localmente)

[Requisitos, regras e quatro BDD](changes/CHG-40-antecipacao-credito-salario-e-receita-ir.md) · [Validação](../validation/chg40.md). Aprovado explicitamente antes do código. Adicionados `banco_recebimento_salario` em `dados_profissionais`, tabela `restituicoes_ir` e endpoint externo simulado `GET /external/receita/v1/irpf/{id_cliente}` (`↗ EXTERNO · Receita Federal`, `19` → `21` rotas), aplicando critérios reais de elegibilidade para 13º (vínculo, domicílio salarial, admissão/avos) e IR (`banco_destino_restituicao == 'BANESTES'` e `A_RECEBER`). 38 testes aprovados localmente.

## CHG-39 — Carregamento sob demanda de "Meus contratos" (aprovado e implementado localmente)

[Requisitos, impacto e três BDD](changes/CHG-39-carregar-meus-contratos-sob-demanda.md) · [Validação](../validation/chg39.md). Aprovado explicitamente antes do código. Removido o pré-carregamento automático de `GET /api/v1/clientes/{id_cliente}/emprestimos` ao clicar em **Empréstimos**; os contratos agora são consultados e exibidos no Fluxo em tempo real apenas ao clicar em **Meus contratos**. 37 testes aprovados localmente; sem alteração de backend, banco ou Constituição.

## CHG-38 — Listagem visual das modalidades de empréstimo (aprovado e implementado localmente)

[Requisitos, regras e três BDD](changes/CHG-38-listar-modalidades-emprestimo-por-perfil.md) · [Validação](../validation/chg38.md). Aprovado explicitamente antes do código. Catálogo `modalidades_emprestimo` (7 modalidades), rota `GET /api/v1/clientes/{id_cliente}/modalidades-emprestimo` (`18` → `19` rotas, consultando vínculo e FGTS/Caixa por HTTP loopback) e lista estilo Menu na tela **Empréstimos** diferenciando habilitadas, condição diferenciada e desabilitadas (somente visualização, sem contratação ainda). 37 testes aprovados localmente.

## CHG-37 — Endpoint externo simulado da Caixa (FGTS) e destaque no Fluxo (aprovado e implementado localmente)

[Requisitos, impacto e cinco BDD](changes/CHG-37-endpoint-externo-fgts-e-destaque-fluxo.md) · [Validação](../validation/chg37.md). Aprovado explicitamente antes do código. `GET /api/v1/clientes/{id_cliente}/fgts` encadeado para `GET /external/caixa/v1/fgts/{id_cliente}` via HTTP loopback (`17` → `18` rotas), `meta.origem_api`/`entidade_externa` no trace/envelope e destaque visual reutilizável no Fluxo em tempo real (borda diferenciada + tag `↗ EXTERNO · Caixa`, pronto para futuras APIs `Bacen` como Open Finance/SCR). 35 testes aprovados localmente.

## CHG-36 — Dados profissionais e saldo FGTS (aprovado e implementado localmente)

[Requisitos, DDL e cinco BDD](changes/CHG-36-dados-profissionais-e-saldo-fgts.md) · [Validação](../validation/chg36.md). Aprovado explicitamente antes do código. Adicionadas `dados_profissionais` (`CLT_PRIVADO`, `CLT_PUBLICO`, `SERVIDOR_ESTATUTARIO`, `APOSENTADO_INSS`, `AUTONOMO` e salário mensal em centavos) e `saldos_fgts` (opcional por cliente), duas rotas REST de consulta (`15` → `17` rotas) e a tela somente leitura **Meu perfil**. 34 testes aprovados localmente; Constituição preservada e sem antecipação de modalidades de crédito.

## CHG-35 — Simplificação do versionamento e schema extensível (aprovado e implementado localmente)

[Requisitos, impacto e quatro BDD](changes/CHG-35-simplificar-versionamento-e-schema-extensivel.md) · [Validação](../validation/chg35.md). Aprovado explicitamente antes do código. Removido o rótulo artificial `BASICO_1`, DDL idempotente (`IF NOT EXISTS`), `check_schema` extensível (`TABLES.issubset(tables)`), `/api/v1/saude` simplificado para `{"status": "ok", "versao": "1.0"}` e caminhos limpos no Colab/Drive (`/content/simulador.db` e `MyDrive/SimuladorBanestes/simulador.db`). 32 testes aprovados localmente; Constituição e 15 rotas preservadas.

## CHG-34 — Chave Pix para os três usuários (aprovado e implementado localmente)

[Requisitos, impacto e quatro BDD](changes/CHG-34-chave-pix-para-os-tres-usuarios.md) · [Validação](../validation/chg34.md). Aprovado explicitamente pelo usuário antes do código. Chave `pedro.demo@example.invalid` cadastrada na conta 4 (Pedro Poupador) no seed, reconhecida na sanitização HTTP e incluída no catálogo da tela Pix para que cada um dos 3 clientes possa enviar Pix para os outros dois (mantendo bloqueio `MESMO_TITULAR`). 32 testes aprovados localmente; sem alteração de schema, Constituição ou contagem de 15 rotas.

## CHG-33 — Bloqueio de Pix para o mesmo titular (aprovado e implementado localmente)

[Requisitos, impacto e quatro BDD](changes/CHG-33-bloquear-pix-para-mesmo-titular.md) · [Validação](../validation/chg33.md). Aprovado explicitamente pelo usuário antes do código. Chaves Pix do cliente logado removidas do seletor da tela Pix e bloqueio `HTTP 422` (`MESMO_TITULAR`) aplicado em `POST /api/v1/pix/consultas` e `POST /api/v1/pix/transferencias` (inclusive entre contas distintas do próprio titular). 31 testes aprovados localmente; sem alteração de schema, Constituição ou contagem de 15 rotas.

## CHG-32 — Remoção de depósito e saque (aprovado e implementado localmente)

[Requisitos, impacto e cinco BDD](changes/CHG-32-remover-saque-e-deposito.md) · [Validação](../validation/chg32.md). Aprovado explicitamente pelo usuário antes do código, incluindo ajuste pontual em `C-03`. Removidos **Depositar** e **Sacar** da interface (Home, Menu, tela e handlers JS/HTML/CSS) e do backend FastAPI (`POST /api/v1/contas/{id_conta}/depositos`, `POST /api/v1/contas/{id_conta}/saques`, `Movement` e `Operations.movement`), reduzindo o inventário para 15 rotas e preservando as 10 tabelas `BASICO_1`. 29 testes aprovados localmente na branch `feat/chg32-remover-saque-deposito`, sem publicação remota.

## CHG-31 — Perfis demonstrativos publicados no Google Colab

[Requisitos e critérios de aceite](changes/CHG-31-perfis-demonstrativos.md) · [Validação dos perfis](../validation/chg31.md). A demonstração usa a estrutura do CHG-30 com Carlos Devedor, Mariana Boa Pagadora e Pedro Poupador. Os dados iniciais foram atualizados sem mudar as tabelas ou rotas. As seções seguintes registram o histórico.

## CHG-30 — Base simples aprovada e entregue localmente

[Escopo e 13 BDD](changes/CHG-30-nucleo-bancario-simples.md) · [DDL de dez tabelas](changes/CHG-30-modelo.sql) · [ajustes constitucionais propostos](changes/CHG-30-constituicao-proposta.md). O usuário pediu substituir banco/endpoints pelo novo modelo e evoluir uma função por vez. Este pacote implementa a primeira entrega: entrada/contas, saldo/extrato, depósito/saque/Pix com saldo e consulta de cartões/empréstimos existentes. Novas contratações e funções BCB ficam para próximos incrementos.

**Pacote aprovado explicitamente, incluindo exclusão delimitada e ajustes constitucionais.** Os seis ajustes constitucionais aprovados foram aplicados; os outros quatro princípios foram preservados. O aceite inclui o alvo local de reconstrução, a lista fechada de rotas e os seis textos constitucionais propostos. [Contratos](04-contracts.md#chg-30--contratos-propostos-para-a-base-simples); tarefas T-265…T-274. 23 testes passaram; banco simples e servidor local prontos para teste do usuário. [Evidências e print](../validation/chg30.md). Abaixo permanece o histórico das versões anteriores; não é o backlog da nova base.

## CHG-29 — Colab em quatro células simples (aprovado)

[Plano e oito BDD](changes/CHG-29-colab-quatro-celulas-simples.md). **Aprovado por “Aprovo”, em27/12/2026 antes do código.** RF-81/RNF-34: baixar/preparar → configurar SQLite → iniciar/verificar FastAPI → abrir interface. Implementação mantém banco/atualização/dependências e opcionais Drive/túnel/testes. Quatro células:59→42 linhas, com etapas principais explícitas e auxiliares dedicados ao backup/prontidão. [Validação e publicação](../validation/chg29.md).

## CHG-28 — Evidências obrigatórias e atualização Colab (aprovado)

[CHG-28: fundamentos, DDL, contratos e doze BDD](changes/CHG-28-auditoria-obrigatoria-e-publicacao-colab.md). **Aprovado explicitamente por “Aprovado.” em 26/12/2026, antes do código, incluindo o ajuste pontual de C-05. Publicação autorizada.**

RF-78/CA-78 limita a guarda aos procedimentos com fundamento identificado: escolhas/revogações, avaliações efetivas, painel/simulações/medidas e comprovações necessárias de fontes. Acessos, leituras comuns e Pix com saldo não geram cinco anos automaticamente. RF-79/CA-79 distingue criação, referência e não aplicabilidade, minimiza documentos e preserva o histórico. A autorização SCR recebe marcos de consulta efetiva, com prazo projetado desde a última consulta sem reescrever a prova original. RF-80/CA-80 inclui publicação das evoluções aprovadas em main e atualização segura do notebook/SQLite persistido. RNF-33 preserva contratos, idempotência/atomicidade, proprietários, Medallion, fontes e Fluxo HTTP causal.

Política explícita, migração6, metadados/UI e notebook implementados localmente. C-05 substituída pelo texto aprovado; demais princípios preservados. T-247…T-253 concluídas; verificação técnica concluída e publicação bloqueada pelo ambiente. O notebook aponta para jorgyan-lab/desafio-72-hrs-v2/main. Escrita de index.lock negada; a consulta final ao remoto funcionou e confirmou main no commit antigo, sem commit/push novo.

**Implementado e validado localmente:** 276 testes distintos aprovados no consolidado, sem falhas ou pulos pendentes; inclui14 verificações novas de auditoria/Colab/UX e rechecagens dos consumidores afetados. [Evidências, execuções e limites](../validation/chg28.md). Migração6, fontes, contratos e recibos preservados; C-05 modificada somente no trecho aprovado. **Publicação pendente:** index.lock com permissão negada; a leitura do remoto foi recuperada, mas main permanece no commit antigo. Nenhum commit/push novo. CA80-02 não tem aceite remoto; Colab/Drive reais não executados nesta rodada.

## CHG-27 — Popup inicial de preferências adiável (concluído localmente)

[Escopo, plano e oito BDD](changes/CHG-27-popup-inicial-preferencias-de-ofertas.md). RF-76/CA-76 substitui abertura direta do formulário por aviso dentro do smartphone, com a mensagem solicitada, Continuar e Ver depois. RF-77/CA-77 reapresenta o aviso ao iniciar crédito enquanto a versão inicial continuar pendente; adiar não autoriza, não salva nem prossegue crédito em segundo plano. Continuar abre as escolhas existentes; recusa explicitamente salva é válida e não fica pendente. RNF-32 cobre foco, teclado, contexto/Android/respostas tardias e preservação visual/inline. T-238…T-246 concluídas localmente. **Aprovado explicitamente por “Sim” em 26/12/2026 antes do código (AGENTS.md §1.4).** Sem mudança REST/SQLite, Constituição ou publicação.


89 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os oito BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg27.md). Popup/adiamento/retomada de configuração implementados; recusa salva, backend, contratos/SQLite e Constituição preservados.

## CHG-26 — Atalhos da Home, Menu FGTS e JSON adaptativo (concluído localmente)

[Escopo, plano e dez BDD](changes/CHG-26-atalhos-home-menu-fgts-e-json-adaptativo.md). RF-73/CA-73: oito atalhos em duas linhas de quatro — Pix, seis modalidades sem FGTS e Preferências de Ofertas — com Painel de Dívidas no banner e orientação de preferências atualizada. RF-74/CA-74: FAB azul no canto inferior direito útil do smartphone, acima da navegação Android, e Menu somente com Saque FGTS. RF-75/CA-75: Request/Response dividem altura igualmente quando extensos; JSON curto usa menos e libera sobra ao outro. RNF-31 preserva fontes, navegação, responsividade, Flow causal e recursos inline. T-229…T-237 concluídas localmente. **Aprovado explicitamente por “Aprovo” antes do código, em 26/12/2026 (AGENTS.md §1.4).** Sem mudança REST/SQLite, Constituição ou publicação.


103 testes distintos aprovados no consolidado da regressão afetada/rechecagem, incluindo os dez BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg26.md). Fontes, Opções/Histórico e Fluxo causal preservados; campo caminho_alteracao apenas atualiza o texto do acesso às preferências.

## CHG-25 — Histórico no menu Opções (concluído localmente)

[Escopo, plano e cinco BDD](changes/CHG-25-historico-no-menu-opcoes.md). RF-71/CA-71 move o Histórico da sessão e seu contador para a primeira opção do menu, mantendo o popup/snapshot/inspeção sem replay. RF-72/CA-72 renomeia Ferramentas para Opções e preserva as seis ações existentes/divisor; sete itens no total. RNF-30 preserva apresentação, fontes, acessibilidade e inline. O bloco antigo sai do Raio-X; correlação e Fluxo causal ficam preservados. T-221…T-228 concluídas localmente. **Aprovação explícita “sim” recebida em 26/12/2026 antes do código**, conforme AGENTS.md §1.4. Constituição intacta, sem mudança REST/SQLite ou publicação.


244 testes distintos aprovados no consolidado integral/rechecagem, incluindo os cinco BDD novos; sem pendências de falha, erro ou pulo. [Evidências e limites](../validation/chg25.md). Histórico/contador no menu Opções, retorno de foco visível e limpeza local após reset bem-sucedido; snapshot/Fluxo preservados.

## CHG-24 — dobra verde e conexões causais (concluído localmente)

[Escopo, plano e dez BDD](changes/CHG-24-logo-dobra-verde-e-conectores-causais.md). Após conclusão dos CHGs22/23: RF-69/CA-69 aplica verde somente à dobra do “b” da marca horizontal, conforme imagem limpa inspecionada; RF-70/CA-70 conecta apenas chamadas com relação pai→filho real. Chamadas independentes ficam separadas; A chamando B e C mostra A→B/A→C, nunca B→C. RNF-29 preserva fontes, responsividade, cadência, acessibilidade e inline. T-211…T-220 concluídas localmente. **Aprovação explícita “aprovo” recebida em 26/12/2026 antes do código**, conforme AGENTS.md §1.4. Sem mudança REST/SQLite, publicação ou Constituição.

124 testes distintos aprovados na regressão afetada, incluindo dez BDD; zero falhas/erros/pulos. [Evidências e limites](../validation/chg24.md). Dobra SVG inline e conectores causais implementados; fontes, contratos, PNGs originais e Constituição preservados.

## CHG-23 — cartão e empréstimo separados (concluído localmente)

[Plano, contratos e treze BDD](changes/CHG-23-pix-cartao-e-emprestimo-separados.md). Aprovação explícita “Sim”, em 26/12/2026, antes do código. RF-67/68; CA-67/68. Implementados owner Cartões, limite/cotação/parcelas próprios, três formas Pix, reservas de capacidade/limite, saga persistida e reconciliação201/202 após falha/reinício. Exposições chegam por HTTP a CORE_BANESTES/Medallion/Gold; reservas observadas não duplicam dívida. OpenAPI3.0.3 tem60 caminhos (17 novos); comparações incrementais conservam fixtures históricas. A categoria Cartões não retorna ao Menu. Migrações administrativas têm backup, rollback e preservação dos históricos. **229 testes distintos aprovados no consolidado da execução integral e rechecagem, sem pendências de falha/erro/pulo**; [evidências e limites](../validation/chg23.md); [guia das jornadas](../docs/pix-instrumentos.md). Execução local, sem publicação.

## CHG-22 — CNPJ e consentimento contextual no Pix (concluído localmente)

[Escopo e sete BDD](changes/CHG-22-pix-cnpj-e-clareza-credito.md). RF-65/66; CA-65/66. CNPJ sintético estável compartilhado por catálogo e JS inline, aceitando máscara/sem máscara; e-mails existentes preservados. Textos removidos, carência preservada no contrato técnico. Cada financiamento mostra seu motivo de ausência. Autorizar fontes dentro do Pix volta à mesma consulta; recusa conserva saldo e expiração exige nova identificação. Crédito legado é identificado corretamente como empréstimo. Aprovação explícita “Sim” registrada antes do código; validação concluída com229 testes distintos aprovados no consolidado integral/rechecagem; [evidências e limites](../validation/chg23.md).

## CHG-21 — funções ilustrativas removidas e validadas

[CHG-21 e cinco BDD](changes/CHG-21-remover-funcoes-ilustrativas.md), aprovado por “Sim” antes do código. RF-64 / CA-64; T-177…T-182 concluídas localmente. Removidos atalhos/categorias ilustrativos, favoritos e sino/tela Notificações, além de BToken/Menu de acesso. Permanecem Pix, dívidas, preferências, empréstimos, Sicoob e ofertas com mensagem transitória. Fontes preservadas; Pix/Menu compartilham faixa sem cobrir o Painel. 85 testes distintos aprovados no consolidado, incluindo cinco BDD novos. [Evidências e limites](../validation/chg21.md).

## CHG-20 — títulos simplificados implementados e validados

[CHG-20 e quatro BDD](changes/CHG-20-titulos-fluxo-sem-prefixo-app.md), aprovado explicitamente por “Aprovado.” antes do código. RF-63 / CA-63; T-171…T-176 concluídas localmente. Chamadas iniciadas pelo Banestes mostram somente o destino; contratação externa do segundo app explicita App Sicoob → Fontes Externas · Simuladas. Chamadas entre serviços mantêm origem → destino. Fontes e contratos preservados. 24 testes distintos aprovados e ensaio complementar de resposta Sicoob atrasada/retorno ao Banestes sem replay. [Evidências e limites](../validation/chg20.md).

## CHG-19 — Request/Response condicionais e Fluxo separado (concluído localmente)

[Escopo e dez BDD](changes/CHG-19-json-condicional-e-fluxo-separado.md), aprovado explicitamente por “Aprovado.” antes do código. RF-61 / CA-61: cards só com chamada selecionada e respectivo corpo presente; **GET sem corpo mantém Request oculto**, conforme definição do usuário; início/reset ocultos, JSON vazio efetivamente capturado conserva uma linha. RF-62 / CA-62: cards do Fluxo com título origem → destino, método/endpoint e badges de status/duração conforme a imagem privada, sem mudar chamadas reais/cadência. RNF-28: fontes e responsividade CHG-18 preservadas. Implementado localmente; dez BDD passaram, regressão afetada concluída; 109 testes distintos aprovados no consolidado, incluindo dez BDD; T-162…T-170 concluídas; [evidências e limites](../validation/chg19.md).

## CHG-18 — colunas adaptativas implementadas e validadas

[CHG-18 concluído localmente](changes/CHG-18-altura-colunas-sem-reduzir-fontes.md), autorizado por “Continue” após a proposta e as definições de resolução/responsividade. RF-60 / CA-60; RNF-27; T-155…T-161 concluídas. Fontes preservadas por comparação independente, desktop sem scroll externo a partir de 1366×740px CSS, composição de três/duas/uma coluna e conteúdo extenso acessível internamente. Referência 1920×1080/100%/100%; testes físicos de 24/20 polegadas aguardam o usuário. **99 testes distintos aprovados**, incluindo os oito BDD. [Evidências e limites](../validation/chg18.md).

## CHG-17 — FastAPI atualizado e validado localmente

[CHG-17 concluído](changes/CHG-17-atualizar-fastapi-e-skill.md), aprovado explicitamente por “Aprovo” em 26/12/2026. FastAPI 0.168.5, Starlette 1.11.2 e HTTPX2 2.18.2; revisão pela skill oficial instalada, rotas efetivas, Query/Annotated e transporte atualizados. RF-58/59; RNF-26; CA-58/59; T-144…T-154 concluídas. **174 testes aprovados em execução integral**, incluindo os 11 BDD novos; `.venv` atualizada e rechecagem 11/11 aprovada. [Evidências, diferenças e limites](../validation/chg17.md). Sem publicação ou execução Colab real; link da skill em `.agents` permanece limitado pelas permissões, com guia disponível no pacote.

## CHG-16 — JSON vazio compacto e histórico em popup (aprovado)

[CHG-16 concluído](changes/CHG-16-json-vazio-e-historico-popup.md). RF-56/57; CA-56/57; oito BDD; T-138…T-143 concluídas. Corpo JSON vazio com uma linha, preservando cabeçalho/fontes; histórico com aparência de link abrindo um popup acessível para consultar/selecionar chamadas sem replay ou alteração do Fluxo. Contratos, banco e Constituição preservados. **Aprovação explícita “aprovo”, em 26/12/2026; implementado e validado localmente.**56 testes distintos aprovados no consolidado das execuções e rechecagens. [Evidências e limites](../validation/chg16.md).

## CHG-15 — remoção aprovada do resumo da interação

[CHG-15](changes/CHG-15-remover-resumo-interacao.md): “Remova”, em 26/12/2026, aprova retirar o bloco azul “Chamadas de API desta interação / Interação: …”. RF-55 / CA-55; T-134…T-137 concluídas. Cards HTTP e identificadores técnicos preservados. Implementado e validado localmente: **36 testes aprovados** e captura inspecionada. [Evidências e limites](../validation/chg15.md).

## CHG-14 — remoção aprovada do Rastro da Stack

[CHG-14](changes/CHG-14-remover-rastro-stack.md): o usuário autorizou “remova” em 26/12/2026 após a proposta de retirar os três cards redundantes e aproveitar o espaço para o Response. RF-54 / CA-54; T-130…T-133 concluídas. Apenas apresentação; contratos e Constituição preservados. Implementado e validado localmente: 26 verificações aprovadas, Response +125px no viewport1585×992. [Evidências e limites](../validation/chg14.md).

## CHG-13 aprovado — cenários gráficos e PDF paisagem

[CHG-13 aprovado](changes/CHG-13-fluxogramas-cenarios-pdf-paisagem.md). **Aprovado explicitamente em 25/12/2026; implementado e validado localmente.** Nova opção proposta em Ferramentas, catálogo com13 jornadas fictícias, prévia gráfica ampliada e exportação de um/vários cenários em PDF vetorial A3 paisagem. As projeções didáticas são separadas do Fluxo HTTP real do CHG-12 e não executam operações financeiras. RF-51…53; RNF-23…25; CA-51…53;12 BDD; T-120…T-129. Constituição preservada.

O CHG-12 foi aprovado, implementado e validado localmente:143 testes distintos aprovados, com execução integral e29 rechecagens finais. [Evidências e limites](../validation/chg12.md). O CHG-13 acrescenta uma ferramenta somente leitura, com ReportLab 4.4.10 e fonte local incorporada. Resultados de validação estão em `validation/chg13.md`.

Implementação concluída: [CHG-12 — serviços HTTP e Fluxo de chamadas reais](changes/CHG-12-servicos-http-e-fluxo-de-chamadas.md), **aprovado em 25/12/2026; implementado e validado localmente**. Um app FastAPI, uma porta e um SQLite; comunicação entre serviços por HTTP/TCP em loopback, tabela com proprietário exclusivo e Fluxo somente das chamadas realmente iniciadas. RF-46…RF-50, RNF-19…RNF-22, CA-46…CA-50, vinte BDD e T-106…T-119. [Manifesto das 27 tabelas](changes/CHG-12-propriedade-tabelas.json).

Decisões importantes: remover Core transversal e SQL/imports cruzados; Empréstimos coordena Consentimentos, contexto da conta, Painel e Motor por API. Operações Bancárias concentra os registros financeiros para garantir commit único de contrato/parcelas/saldo/consumo/Pix/evidência/idempotência. Esse serviço não executa regras dos demais domínios. Rastrear interação, correlação e chamada/pai; mostrar início e resposta na ordem real, sem cards de processamento interno. Preservar decisões CHG-11, painel permanente/inspeção isolada e legibilidade CHG-10.

T-106…T-119 concluídas;143 testes distintos aprovados (execução integral e29 rechecagens finais), com desempenho local medido e limitações registradas em validation/chg12.md. Constituição preservada. Resultados anteriores abaixo são históricos e não validam o CHG-12. Entrega local sem commit/push.

Revisão atual: [CHG-11 — consistência de nomenclatura e decisões](changes/CHG-11-consistencia-nomenclatura-e-decisoes.md), **aprovado explicitamente por “Aprovo” em 25/12/2026; implementado e validado localmente**. Nove achados comprovados; RF-43/44/45, RNF-18, dez BDD e T-97…T-105. Corrigir nomes das camadas de empréstimos, classes/casos de uso genéricos, agrupamento de schemas, resultado tipado do motor, simulação negativa em HTTP 200, efetivação recusada em 422, UI/OpenAPI coerentes e relógio da simulação. Ofertas/consentimentos mantêm seus contratos específicos. Mudanças de status são deliberadamente incompatíveis com expectativas antigas; atualizar consumidores e testes em conjunto. Constituição preservada; entrega local sem commit/push.

O gate do AGENTS.md §1.4 foi cumprido antes do código: T-97/98 concluídas, mapa exato de nomes registrado em [JSON](changes/CHG-11-mapa-nomes.json); T-99…T-105 concluídas, com 123 testes distintos aprovados no consolidado final. [Evidências e limites](../validation/chg11.md). Os resultados de testes abaixo são históricos e não validam esta proposta.

Reversão concluída localmente: **26 testes distintos afetados aprovados**, com comparação independente de fontes/medidas, menu/Fluxo preservados e JS/HTML idênticos ao CHG-09. [Evidências e limites](../validation/chg10.md). Sem commit/push; Constituição preservada.

Reversão atual: [CHG-10 — restaurar dimensões anteriores](changes/CHG-10-restaurar-dimensoes-anteriores.md), explicitamente solicitada por “volte como estava antes”, RF-42/CA-42 e T-93…T-96. Restaurar fontes, smartphone e espaçamentos anteriores ao CHG-07; a página pode voltar a rolar. Revoga o encaixe forçado de RF-38/RNF-16 e preserva menu/Fluxo CHG-08/09. Autorização da reversão registrada antes do código; execução local sem commit/push, sem alterar a Constituição.

Incremento concluído: [CHG-09 — Fluxo exclusivo do simulador e sempre visível](changes/CHG-09-fluxo-exclusivo-simulador.md), RF-40/41, RNF-17, CA-40/41 e T-87…T-92. Ferramentas/inspeção/histórico preservam o Fluxo da interação do simulador; opção Mostrar/Ocultar e × removidos, com cinco opções no menu e painel visível. Oito BDD incluem concorrência e reset confirmado com contexto neutro de nova sessão. **Aprovado explicitamente por “aprovo” em 24/12/2026 antes do código; implementado e validado localmente com 110 testes aprovados**, zero falhas/erros/pulos. [Evidências](../validation/chg09.md). Resultados anteriores são históricos; sem commit/push, alteração da Constituição ou reexecução no Colab/Drive reais.

Incremento adicional concluído: [CHG-08 — subopções de Ferramentas](changes/CHG-08-subopcoes-ferramentas.md), RF-39/CA-39 e T-83…T-86. Referência privada `novas-subopcoes.png` inspecionada: menu branco com ícones azuis, seis ações existentes e divisor antes de Resetar Demo. Quatro BDD; preserva o encaixe do CHG-07. **Aprovado explicitamente por “Aprovo o CHG-08” em 24/12/2026 antes do código do menu**. CHG-07/08 concluídos localmente com **102 testes aprovados**, sem falhas/pulos; [evidências](../validation/chg07-08.md).

Incremento concluído: [CHG-07 — tela inicial sem scroll](changes/CHG-07-tela-inicial-sem-scroll.md), RF-38/RNF-16/CA-38 e T-77…T-82. Dimensões ajustadas à área útil do navegador a partir de 1280×640, mantendo Simulador → Fluxo → Raio-X e controles iniciais visíveis; conteúdo extenso com rolagem interna. Oito BDD e matriz de oito viewports desktop, com fallback acessível em telas menores. **Aprovado explicitamente por “aprovo” em 24/12/2026 antes do código; implementado e validado localmente.** Entrega sem commit/push; Constituição preservada; Colab/Drive reais não repetidos.

Versão: 1.0 · Data: 24/12/2026 · Estado: **SDD aprovado explicitamente; implementação local em andamento**. Ver [aprovação](aprovacao.md) e [execução](../validation/README.md).

## Como ler e apresentar

SDD (*Spec-Driven Development*) transforma a necessidade em especificação verificável antes de construir a aplicação. A sequência deste projeto é Constituição → Especificação → Plano → Contratos → Tarefas → Implementação aprovada → Evidências de aceite. Os exemplos SQL e JSON destes documentos são especificações; nenhum serviço, banco ou notebook foi implementado nesta etapa.

| Ordem | Artefato | Pergunta respondida |
| --- | --- | --- |
| 1 | [01-constitution.md](01-constitution.md) | Quais compromissos do produto são inegociáveis? |
| 2 | [02-spec.md](02-spec.md) | O que o cliente e o apresentador conseguem fazer, e como aceitar? |
| 3 | [03-plan.md](03-plan.md) | Como organizar Colab, interface, dados, cálculos e persistência? |
| 4 | [04-contracts.md](04-contracts.md) | Como APIs, consumidores e squads interoperam? |
| 5 | [05-tasks.md](05-tasks.md) | Em que ordem executar e comprovar cada requisito? |

`RF-xx` identifica comportamento; `RNF-xx`, qualidade/restrição; `CA-xx`, cenário BDD; `T-xx`, tarefa; `EV-xx`, evidência de área. A matriz em `05-tasks.md` liga esses identificadores. Todos os cenários terão cobertura em `tests/test_acceptance_sdd.py`, com verificações visuais complementares.

## Fontes integralmente lidas e referências inspecionadas

As diretrizes locais foram lidas integralmente em `AGENTS.md` (arquivo privado, não versionar). Também foram lidos integralmente os cinco documentos de apoio da raiz:

- [Especificação da apresentação](../especificacao-apresentacao-bcb-601-602-603.md).
- [Fundamentação regulatória e Q&A](../fundamentacao-regulatoria-e-qa-banca.md).
- [Stack e metodologias](../stack-e-metodologias-apresentacao.md).
- [Matriz de evidências](../matriz-evidencias-areas.csv).
- [Modelo de ata](../modelo-ata-evidencia-areas.md).

Inspeção visual local concluída: `mockup-app-raio-x-api.jpg`; capturas `0 - login-v2.jpg`, `1 - home.jpg`, `2 - menu.jpg`, `3 - submenu-emprestimos.jpg`; e os sete arquivos de imagem restantes em `material-apoio/`: `fundo-app-menina.png`, `fundo-desktop.jpg`, `fundo-home.jpg`, `logo-app-banestes.png`, `logo-app.png`, `logo-sicoob.png`, `walpaper.jpg`. Somente composição, cores e navegação das capturas foram usadas. Nenhum dado bancário pessoal foi transcrito para o SDD.

As cinco imagens autorizadas para futura cópia a `app/static/` são `fundo-desktop.jpg`, `fundo-app-menina.png`, `logo-app.png`, `logo-app-banestes.png` e `logo-sicoob.png`. As demais continuam apenas como referência local. Nenhuma imagem foi copiada nesta etapa.

## Decisões de conciliação das fontes

| Divergência | Decisão da proposta |
| --- | --- |
| Apoio abre no desktop; diretriz atual abre no login | Abrir no login Banestes; desktop via Home/Voltar. |
| Apoio adia cálculo real e decide por perfil | Implementar cálculo determinístico, Medallion, árvore e avaliação prospectiva; perfil nunca substitui métricas. |
| Mockup mostra iPhone, banco genérico, DuckDB e Google Sheets/Docs | Preservar quadro, proporções, seta, cards e linguagem visual; usar Android, Banestes, SQLite e cards exigidos. |
| Apoio chama banco externo de Banco B | Identificar Banco Sicoob; mesma conta fictícia acompanha a alternância. |
| Apoio menciona `CHG-02`, sem artefatos existentes | Incorporar motor nesta especificação inicial; não inventar histórico de alterações aprovadas. |
| 30%, 35% e atraso >30 dias apresentados como referências regulatórias | Preservar como política configurável da demo; não atribuir corte universal às Resoluções 601/602. |
| Material simplifica carência Pix | Modo demonstrativo com carência efetiva 0h, referência 24h e indicação explícita de simplificação; decisão para aprovação com EV-01/EV-03. |
| Guarda imutável em Colab | Append-only e retenção lógica; persistência/backup são necessários e SQLite não equivale a WORM. Reset preserva auditoria. |

## Delimitação regulatória e validação com áreas

O produto demonstra jornadas associadas às Resoluções 601/602/603; o SDD não declara certificação de conformidade. A consulta complementar a fontes oficiais em 24/12/2026 encontrou diferenças relevantes: alerta de 40% e integração externa gradual na comunicação do BCB; a trava da demo de 35% é política própria. Bloquear também crédito solicitado pelo cliente é política prudencial do protótipo, distinta da restrição normativa de oferta ativa. A carência de referência no Pix é 24h. [Comunicação oficial do BCB](https://bcb.gov.br/detalhenoticia/21310/noticia).

Links de referência para conferência artigo a artigo pelas áreas: [Resolução 601](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=601), [Resolução 602](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=602), [Resolução 603](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=603). As páginas de texto integral dependeram de JavaScript na consulta; a íntegra não foi recuperada por esse mecanismo. Datas e interpretações do apoio devem receber validação EV-01 antes da apresentação como obrigação legal.

O valor inicial de R$600 toma como referência o [Decreto 11.567/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/d11567.htm). O uso de 35% no motor é uma adaptação prudencial: a [Lei 10.820/2003](https://www.planalto.gov.br/ccivil_03/leis/2003/l10.820.htm) trata de descontos consignados em contextos específicos e não estabelece esse teto para toda dívida PF. Não foi comprovada nas fontes consultadas a atribuição de um corte universal de 30% ao caderno do BCB.

Todos os registros EV-01 a EV-06 encontrados estão **pendentes**, com campos de modelo. Aprovar SDD autoriza a implementação, mas não substitui o “De acordo” das áreas. Nenhuma entrega será declarada validada sem evidência real de conversa com as áreas. Links de evidências com dados pessoais devem ficar em repositório corporativo restrito, com acesso apropriado aos avaliadores; não serão copiados para o app nem para o Git público.

## Resumo para apresentação

1. Cliente escolhe uma das três contas no login, define sete preferências e opt-in específico de crédito no Pix.
2. Apresentador dispara ofertas; smartphone, HTTP/JSON e árvore explicam autorização ou bloqueio. Para demonstrar uma oferta permitida com avaliação consolidada, autorizar previamente as fontes no Painel; sem dados autorizados, não remeter oferta como se o risco estivesse avaliado.
3. Painel pede consentimento e consolida Core + Open Finance + SCR: Bronze → deduplicação Silver → métricas Gold reutilizadas por App, Risco e CRM.
4. Mariana simula, contrata e consulta parcelas; Sicoob gera dívida externa, muda métricas e bloqueia crédito novo no Banestes.
5. Carlos demonstra vulnerabilidade; Pedro demonstra alerta de adequação e negação por parcela futura excessiva.
6. Toda decisão aponta evidência, correlação, versão de regras e retenção de cinco anos. Tudo roda em uma sessão Colab.

## Revisão, aprovação e evolução

O gate de revisão e aprovação explícita exigido por `AGENTS.md`, seção 1.3, foi atendido em 24/12/2026, conforme [aprovacao.md](aprovacao.md). O estado atual de implementação e validação está em [validation/README.md](../validation/README.md). A autorização para criar a Constituição inicial foi dada no pedido da etapa documental; futuras alterações nela exigem solicitação/aprovação explícita.

Após a aprovação, novas funções ou mudanças de escopo exigem `sdd/changes/CHG-XX-<nome>.md`, com objetivo, RF/RNF, BDD, impactos em contratos/banco e tarefas, sincronização dos documentos-base e nova aprovação antes do código. Esta regra operacional fica neste guia, não na Constituição.

### Registro de incrementos

Revisão local concluída: [CHG-06 — refatoração modular e organização dos assets](changes/CHG-06-refatoracao-modular-e-organizacao-assets.md), **autorizado explicitamente por “refatore” em 24/12/2026 antes do código**. RF-36/37, RNF-15, CA-36/37, oito BDD e T-68…T-76. Inclui os pedidos de separar arquivos da interface e responsabilidades de main; preserva contratos, banco, visual e execução local/Colab. CHG-05 concluído com 84 testes; CHG-06 concluído com **90 testes aprovados**, sem falhas/pulos. [Evidências](../validation/chg06.md) e [guia da estrutura](../app/README.md). Entrega local, sem commit/push.

Revisão local atual: correção de rótulos de RF-33 autorizada por “Corrija”, registrada no CHG-04; [CHG-05 — inicialização sem auditoria regulatória](changes/CHG-05-inicializacao-sem-auditoria-regulatoria.md) **aprovado explicitamente por “aprovo” em 24/12/2026 antes do código**. RF-35/CA-35 e T-62…T-67; implementado e validado com 84 testes antes do CHG-06. Nenhum commit/push solicitado nesta rodada local.

| Incremento | Estado e escopo |
| --- | --- |
| [CHG-04](changes/CHG-04-ordem-paineis-layout-v2.md) | **Aprovado explicitamente em 24/12/2026 (“aprovo”)**: referência `novo-layout-v2.png` inspecionada em 1585×992; Simulador → Fluxo ao centro → Raio-X largo à direita, somente cards participantes da interação atual e revelação em cadeia de 120ms. RF-32/33/34, CA-32/33/34, dez BDD e T-55…T-61 concluídas; 78 testes aprovados localmente e push em main confirmado; [evidências](../validation/chg04.md). Constituição preservada. |
| [CHG-01](changes/CHG-01-fluxo-em-todas-interacoes.md) | Aprovado e implementado: fluxo visível desde o login e acompanhamento das interações locais/internas/externas. |
| [CHG-02](changes/CHG-02-documentacao-endpoint-json-ampliado.md) | **Aprovado explicitamente em 24/12/2026**: endpoint clicável abre documentação da operação e regras; Request/Response têm visualização ampliada com JSON integral. RF-29/30, dez critérios BDD e T-41…T-47; sem alteração da Constituição ou migração de banco. |
| [CHG-03](changes/CHG-03-redesign-novo-layout.md) | **Aprovado explicitamente em 24/12/2026 (“sim, aprovo”)**: redesign conforme `material-apoio/novo-layout.png`, inspecionada em 1585×992. Cabeçalho azul Banestes, três cards independentes e timeline vertical; mantém CHG-01/02 e jornadas. RF-31, CA-31 e dez BDD; T-48…T-54 concluídas, 68 testes aprovados localmente e push em main confirmado; [evidências](../validation/chg03.md). |

No CHG-03 aprovado, a nova referência substitui a composição externa do mockup anterior (moldura macOS e seta curva), conforme o pedido mais recente do usuário. A proposta mantém smartphone Android, dados fictícios, capacidades e funcionalidades já aprovadas. O PNG continua privado em `material-apoio/`; não será copiado/publicado. Detalhes, critérios geométricos e gate estão no artefato incremental.

Na etapa documental inicial não havia repositório Git. Após aprovação, Git foi inicializado em main; o usuário autorizou o remoto `https://github.com/jorgyan-lab/desafio-72-hrs-v2.git`. O perfil padrão mantém `.git` somente leitura e rede restrita. A execução elevada aprovada pelo aplicativo comprovou escrita e acesso ao GitHub/PyPI; `tools/publish.ps1` instala dependências, exige testes sem falhas/pulos e separa commits documentais da implementação antes do push normal. Estado efetivo em `validation/README.md`.

## Verificação desta entrega documental

Os seis arquivos foram conferidos quanto a links locais, codificação UTF-8, blocos Markdown e exemplos JSON. Há 28 RF, 14 RNF, 28 critérios BDD e 35 tarefas sem lacunas nas matrizes de rastreabilidade; quatro exemplos JSON foram parseados com sucesso. O DDL foi executado exclusivamente em SQLite `:memory:` para conferir sintaxe, integridade estrutural e foreign keys: 27 tabelas, integridade `ok`, sem inconsistências de FK; tentativas de UPDATE e DELETE na evidência foram bloqueadas pelos triggers, preservando a linha de validação em memória. Isso verifica o schema proposto, não implementa nem valida o comportamento futuro da aplicação.

Na etapa documental inicial, apenas os seis artefatos foram criados. Os resultados posteriores de implementação e testes estão em [validation/README.md](../validation/README.md). A verificação documental inicial não equivale ao aceite integrado da aplicação nem às evidências das áreas.

Correção de nomenclatura de RF-36/T-71 concluída após “exatamente”: 68 funções de repositório por intenção em português, usos atualizados e AST equivalente; 90 testes aprovados. [Evidências](../validation/repository-names.md). Entrega local sem commit/push.

## Aprovação registrada

Em 25/12/2026, o usuário respondeu “aprovo” ao CHG-13. Implementação local autorizada, sem commit/push. Constituição preservada.

## CHG-13 — fechamento local

T-120…T-129 concluídas após aprovação explícita. **155 testes distintos aprovados no consolidado**, incluindo53 rechecagens e12 BDD finais;64 páginas PDF A3 paisagem renderizadas/inspecionadas. [Evidências](../validation/chg13.md). Constituição/DDL preservados. Sem commit/push; Colab real e evidências das áreas não revalidados.
