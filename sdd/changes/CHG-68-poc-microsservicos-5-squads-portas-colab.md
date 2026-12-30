# CHG-68 — PoC Isolada de Microsserviços: 5 Apps FastAPI por Squad (Portas `8001..8005` + SQLites Próprios) + Front/Gateway (`:8000`) no Colab

**Proposta SDD em análise (`AGENTS.md` §1.4). Aguardando aprovação explícita do usuário antes de criar `poc_microsservicos/`, `colab/poc_microsservicos_squads.ipynb` e `tests/test_poc_microsservicos.py`.**

## 1. Objetivo e escopo

Criar uma **PoC enxuta e 100% isolada** (sem alterar uma única linha do Simulador Banestes principal em `app/`, mantendo intactos seus **60 testes**, **25 tabelas** e **44/46 rotas**) demonstrando na prática uma **arquitetura real de microsserviços por Squad** rodando em **1 único Google Colab** (Opção 1 — portas locais `8000..8005`, padrão *Database-per-Service* e *12-Factor App*):

| Porta | Serviço FastAPI (`poc_microsservicos/`) | Banco SQLite Isolado | Responsabilidade de Negócio |
| --- | --- | --- | --- |
| `8001` | `squad1_consentimento.py` | `squad1_consentimento.db` | Opt-in/opt-out granular (Res. 602/603), revogação imediata e trilha *append-only* 5 anos (`SHA-256`). |
| `8002` | `squad2_suitability.py` | `squad2_suitability.db` | Fit por produto (`ALTO_FIT`/`MEDIO_FIT`/`SEM_FIT`), flag de vulnerabilidade e exceção de **Renegociação sem dinheiro novo** + registro de avaliações. |
| `8003` | `squad3_painel.py` | `squad3_painel.db` | Consolidação de dívidas (Core + Open Finance + SCR deduplicado), comprometimento %, alerta de **40%** e simulação prévia (Res. 601). |
| `8004` | `squad4_ofertas.py` | `squad4_ofertas.db` | **Orquestrador real** que chama via HTTP (`httpx2`) as portas `:8001` + `:8003` + `:8002`, decide `PERMITIR` / `ALERTAR` / `SUPRIMIR` e persiste log imutável de 5 anos. |
| `8005` | `squad5_contratos.py` | `squad5_contratos.db` | Contratação com ciência formal e estorno Pix-Crédito, chamando `:8003` (Painel 601) via HTTP antes de gravar no próprio banco. |
| `8000` | `front_gateway.py` | *(stateless — BFF/Front)* | Interface web leve (HTML/CSS/JS inline) com painel de saúde das 6 portas (`:8000..:8005`), teste ao vivo dos 3 perfis fictícios, controles de consentimento (`:8001`), disparo de oferta (`:8004`) e contratação (`:8005`), exibindo **rastro de saltos por porta e banco SQLite** + JSON completo. |

### Diretrizes técnicas aplicadas
- **Alinhamento à skill oficial do FastAPI 0.168:** `def` regular nas rotas síncronas com SQLite, `async def` apenas nas rotas com `await httpx2.AsyncClient`, Pydantic v2 com `Annotated` + `ConfigDict(extra='forbid')`, `lifespan` e `max_body_size=1_048_576`.
- **Configuração externalizada (*12-Factor*):** URLs dos squads configuráveis via variáveis de ambiente (`SQUAD1_URL`..`SQUAD5_URL`), permitindo rodar em portas fixas no Colab (`8001..8005`) ou portas efêmeras nos testes automatizados.
- **Orquestrador de execução (`poc_microsservicos/runner.py`) + Notebook Colab (`colab/poc_microsservicos_squads.ipynb`):** 4 células enxutas (clonar/instalar, subir os 6 servidores Uvicorn em threads nas portas `8000..8005` com 5 bancos SQLite próprios, abrir a porta `8000` no Colab e célula opcional de túnel Cloudflare HTTP/2).
- **Zero novas dependências:** usa exclusivamente `fastapi`, `uvicorn`, `httpx2`, `pydantic` e `sqlite3` já presentes em `requirements.txt`.

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| Pacote isolado `poc_microsservicos/` (6 apps FastAPI + `runner.py` + 5 SQLites próprios). | Qualquer modificação em `app/`, `sdd/01-constitution.md`, `requirements.txt` ou `colab/simulador_banestes.ipynb`. |
| Notebook `colab/poc_microsservicos_squads.ipynb` (gerado via `tools/build_poc_notebook.py`). | Replicar todas as telas do smartphone Banestes (a PoC tem um painel web próprio focado em visualizar portas, bancos e saltos HTTP entre squads). |
| Suíte `tests/test_poc_microsservicos.py` provando orquestração HTTP real entre os 6 servidores em portas efêmeras. | Alterar os 60 testes existentes do simulador principal. |

## 2. Requisitos

- **RF-175** · Implementar 5 microsserviços FastAPI independentes em `poc_microsservicos/` (`squad1_consentimento.py`..`squad5_contratos.py`), cada um criando e gerenciando seu próprio arquivo SQLite isolado (`squad1..squad5.db`), expondo `/saude` (com nome do banco e contagem de registros) e seus contratos de negócio.
- **RF-176** · Implementar o **Orquestrador (`squad4_ofertas.py`)** consumindo via HTTP real `SQUAD1_URL`, `SQUAD3_URL` e `SQUAD2_URL` (propagando `X-Correlation-ID`), o **Squad 5 (`squad5_contratos.py`)** consumindo `SQUAD3_URL`, e o **Front/Gateway (`front_gateway.py`)** na porta `8000` orquestrando todos e exibindo o rastro de saltos (`porta`, `serviço`, `banco`, `HTTP status`, `ms` e JSON).
- **RF-177** · Disponibilizar `poc_microsservicos/runner.py` e o notebook `colab/poc_microsservicos_squads.ipynb` subindo os 6 servidores simultaneamente no Google Colab com 1 único ponto de entrada na porta `8000` (e opção Cloudflare HTTP/2).
- **RNF-76** · Manter 100% intocado o simulador principal (`app/`), seus 60 testes, `requirements.txt`, `sdd/01-constitution.md` e privacidade absoluta (dados 100% fictícios).

## 3. Critérios de aceite (BDD)

1. **CA175-01 — 5 bancos SQLite fisicamente separados e 6 servidores FastAPI saudáveis.**
   - Dado o cluster da PoC iniciado via `poc_microsservicos/runner.py` em diretório temporário e 6 portas efêmeras;
   - Quando consultar `GET /api/gateway/status` no Front/Gateway;
   - Então todos os 5 squads respondem `HTTP 200`, cada um apontando para seu arquivo `.db` distinto (`squad1_consentimento.db`..`squad5_contratos.db`) existente em disco.
2. **CA176-01 — Orquestração HTTP real entre portas (`Gateway → Squad 4 → Squad 1 + Squad 3 + Squad 2` e `Gateway → Squad 5 → Squad 3`).**
   - Dado Carlos Devedor (vulnerável ALTA) com opt-in em `CREDITO_PESSOAL` gravado no Squad 1;
   - Quando disparar `CREDITO_PESSOAL` via Gateway → Squad 4; Então o Squad 4 consulta `:Squad1`, `:Squad3` e `:Squad2` via HTTP real, devolve `SUPRIMIR` (`HTTP 403`) com rastro explícito das portas chamadas e grava evidência imutável em `squad4_ofertas.db`;
   - Quando disparar `RENEGOCIACAO_SEM_DINHEIRO_NOVO` (`0.00`) para Carlos; Então devolve `PERMITIR` (`HTTP 200`);
   - Quando Mariana contratar `FINANCIAMENTO_VEICULOS_BENS` via Gateway → Squad 5; Então o Squad 5 consulta o Squad 3 via HTTP real e grava contrato em `squad5_contratos.db`, enquanto Carlos é bloqueado (`HTTP 422`).
3. **CA177-01 — Front inline servido na porta `8000` e notebook Colab válido.**
   - Dado `GET /` no `front_gateway.py` e `colab/poc_microsservicos_squads.ipynb`;
   - Então `GET /` retorna HTML `200 OK` com `Cache-Control: no-store` e o notebook possui JSON válido com as células de clone, boot das 6 portas, abertura da porta `8000` e túnel Cloudflare opcional.

## 4. Tarefas ordenadas

- [x] **T-440** — Especificar `CHG-68` (PoC isolada de microsserviços 5 Squads + Front no Colab) e sincronizar os 5 documentos-base SDD.
- [ ] **T-441** — Obter aprovação explícita do usuário para `CHG-68`.
- [ ] **T-442** — Implementar `poc_microsservicos/` (`common.py`, `squad1_consentimento.py`..`squad5_contratos.py`, `front_gateway.py`, `runner.py`) e `tools/build_poc_notebook.py` → `colab/poc_microsservicos_squads.ipynb`.
- [ ] **T-443** — Implementar `tests/test_poc_microsservicos.py`, rodar a suíte completa (`pytest -v`), registrar `validation/chg68.md`, auditar privacidade, commitar separadamente e publicar em `origin/main`.
