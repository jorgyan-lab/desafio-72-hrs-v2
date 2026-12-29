# Validação — CHG-65 (Alinhamento cirúrgico às diretrizes oficiais do FastAPI 0.168)

- **Aprovação explícita:** registrada pelo usuário (`Aplique`) antes da alteração de código.
- **Alterações aplicadas (seguindo `.agents/skills/fastapi/SKILL.md`):**
  - `app/http.py`: substituído `_iter_route_paths()` (atributo privado `original_router`) por `fastapi.routing.iter_route_contexts(app.routes)` + propagação explícita de `HTTPException` no middleware `capture` (preservando `HTTP 413`).
  - `app/main.py`: adicionado `max_body_size=1_048_576` (1 MiB) em `FastAPI(...)`, convertidas todas as rotas puramente síncronas (sem `await`) de `async def` para `def` (thread pool do FastAPI sem bloquear o event loop) e padronizado `marcar_lidas: Annotated[bool, Query()] = False`.
- **Suíte automatizada:** `.venv\Scripts\python.exe -m pytest -v` → **59 passed in 68.71s** (`CA169-01` e `CA170-01` aprovados, incluindo rejeição `HTTP 413` para corpo > 1 MiB).
- **Integridade:** 25 tabelas SQLite, 44 caminhos / 46 operações OpenAPI 3.0.3, `requirements.txt` e Constituição (`sdd/01-constitution.md`) preservados integralmente.
