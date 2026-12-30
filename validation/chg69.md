# Validação — CHG-69 (Simulador Completo Banestes em 6 Apps FastAPI + 5 SQLites por Squad)

- **Branch isolada:** `feat/microsservicos-squads` (`main` preservada 100% intacta).
- **Aprovação explícita:** registrada pelo usuário (`Aprovo`) antes da implementação.
- **Arquivos criados/atualizados:**
  - `app/microservices/`: `schemas.py`, `common.py`, `squad1.py` (`:8001` · `squad1_consentimento.db`), `squad2.py` (`:8002` · `squad2_suitability.db`), `squad3.py` (`:8003` · `squad3_painel.db`), `squad4.py` (`:8004` · `squad4_ofertas.db`), `squad5.py` (`:8005` · `squad5_core_contratos.db`), `gateway.py` (`:8000` · Front completo + Gateway BFF + Coletor de Trace) e `cluster.py` (`BanestesMicroservicesCluster`).
  - `app/templates/index.html`, `app/static/js/app.js`, `app/static/css/style.css`: selos discretos `.flow-squad-tag` (`Squad X · :porta`) no Fluxo em tempo real, metadado `squad`/`porta`/`banco_sqlite` no Raio-X e popup JSON, e modal `Opções → Cluster (6 FastAPIs)`.
  - `tools/build_microservices_notebook.py` → `colab/simulador_banestes_microsservicos.ipynb` (clonando `--branch feat/microsservicos-squads`, subindo `:8000..:8005` e túnel Cloudflare HTTP/2).
  - `tests/test_microservices_full.py` (`CA178-01`, `CA179-01`, `CA180-01` — HTTP + 5 SQLites fisicamente separados + Chromium E2E).
- **Suíte automatizada:**
  - Regressão integral (`pytest -v`): **63/63** testes originais (monolito, PoC, browser, exportadores, Colab) aprovados sem regressões.
  - Novos testes `tests/test_microservices_full.py`: **3 passed in 10.82s** (**66 testes aprovados no total**).
- **Integridade & privacidade:** `FINAL_PRIVACY_MATCHES=0`; `sdd/01-constitution.md`, `requirements.txt`, `app/main.py` e branch `main` preservados intactos.
