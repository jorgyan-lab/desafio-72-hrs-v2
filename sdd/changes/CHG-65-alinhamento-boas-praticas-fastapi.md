# CHG-65 — Alinhamento cirúrgico às diretrizes oficiais do FastAPI 0.168 (`iter_route_contexts`, `def` em rotas síncronas e `max_body_size`)

**Proposta SDD em análise (`AGENTS.md` §1.4). Aguardando aprovação explícita do usuário antes de editar `app/http.py`, `app/main.py`, validar com `pytest` e publicar em `origin/main`.**

## 1. Objetivo e escopo

Aplicar os **3 ajustes cirúrgicos de baixo risco** identificados na auditoria pela skill oficial do FastAPI (`.agents/skills/fastapi/SKILL.md`), preservando 100% dos contratos REST, banco de dados e interface:

1. **Introspecção oficial de rotas em `app/http.py`:**
   - Substituir `_iter_route_paths(app.routes)` (que acessava o atributo interno `original_router.routes`) pela API pública oficial **`fastapi.routing.iter_route_contexts(app.routes)`** (`context.path`), conforme `references/upgrading.md`.
2. **Desbloqueio do *event loop* em `app/main.py` (`async def` → `def` nas rotas puramente síncronas):**
   - Converter todas as rotas que **não possuem `await`** (acessando exclusivamente SQLite síncrono/memória) de `async def` para `def` regular, permitindo que o FastAPI as execute automaticamente em seu *thread pool* sem bloquear o *event loop*, mantendo `async def` exclusivamente nas rotas que fazem `await transport.call(...)` (e nos *exception handlers* ASGI).
   - Padronizar `marcar_lidas: Annotated[bool, Query()] = False` em `offer_notifications`.
3. **Proteção de payload no aplicativo (`max_body_size`):**
   - Configurar `max_body_size=1_048_576` (1 MB) no construtor `FastAPI(...)` em `app/main.py`, protegendo o middleware `capture` antes da leitura do corpo (`HTTP 413` para payloads acima de 1 MB).

| Entra neste incremento | Fica fora deste incremento |
| --- | --- |
| `iter_route_contexts(app.routes)` em `app/http.py`. | Reescrita de `create_app()` para app global ou troca de `JSONResponse` em 44 rotas (preserva estabilidade pré-banca). |
| `def` regular nas rotas síncronas (sem `await`) e `max_body_size=1_048_576` em `app/main.py`. | Alteração de schema SQLite (**25 tabelas**), contratos REST (**44 caminhos / 46 operações** OpenAPI 3.0.3) ou UI. |
| Validação automatizada de `iter_route_contexts`, `def` vs `async def` e limite `413` em `tests/test_acceptance_sdd.py`. | Alterações na Constituição (`sdd/01-constitution.md`) ou `requirements.txt`. |

## 2. Requisitos

- **RF-169** · Utilizar `fastapi.routing.iter_route_contexts(app.routes)` em `app/http.py` para reconhecer rotas cadastradas (incluindo rotas via `APIRouter` de `app/modalidades/`), removendo acesso a atributos privados de roteadores.
- **RF-170** · Declarar como `def` regular todas as *path operations* puramente síncronas (sem `await`) em `app/main.py` e configurar `max_body_size=1_048_576` em `FastAPI(...)`, retornando `HTTP 413` para corpos acima de 1 MB.
- **RNF-73** · Preservar integralmente as 25 tabelas SQLite, os 44 caminhos / 46 operações OpenAPI 3.0.3, todos os 58 testes anteriores, a compatibilidade Colab e a Constituição (`sdd/01-constitution.md`).

## 3. Critérios de aceite (BDD)

1. **CA169-01 — Reconhecimento de rotas via `iter_route_contexts` e rotas síncronas sem bloquear o event loop.**
   - Dado o aplicativo criado por `create_app()`;
   - Quando inspecionar `app/http.py` e as rotas registradas via `iter_route_contexts(app.routes)`;
   - Então todas as rotas internas, externas e modulares (`/saque-fgts/*`, `/financiamento-veiculos/*`) são reconhecidas no trace sem `[ROTA_NAO_CADASTRADA]`, e rotas puramente síncronas como `GET /api/v1/clientes` e `POST /api/v1/pix/consultas` são funções síncronas (`not inspect.iscoroutinefunction(...)`).
2. **CA170-01 — Proteção `max_body_size` (1 MB) ativa no FastAPI.**
   - Dado uma requisição `POST` com corpo maior que `1_048_576` bytes;
   - Quando enviada para a API;
   - Então o FastAPI rejeita com `HTTP 413` antes de processar o domínio, mantendo o serviço saudável.

## 4. Tarefas ordenadas

- [x] **T-429** — Especificar `CHG-65` (alinhamento cirúrgico FastAPI 0.168) e sincronizar os 5 documentos-base SDD.
- [ ] **T-430** — Obter aprovação explícita do usuário para `CHG-65`.
- [ ] **T-431** — Aplicar `iter_route_contexts` em `app/http.py`, `def` em rotas síncronas + `max_body_size=1_048_576` em `app/main.py` e adicionar teste `CA169-01`/`CA170-01`.
- [ ] **T-432** — Executar `pytest -v` completo, registrar `validation/chg65.md`, auditar privacidade, commitar separadamente, publicar em `origin/main` e reiniciar servidor local.
