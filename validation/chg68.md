# Validação — CHG-68 (PoC Isolada de Microsserviços: 5 Apps por Squad + Front no Colab)

- **Aprovação explícita:** registrada pelo usuário (`Sim` / `Faça`) antes da implementação.
- **Arquivos criados (100% isolados de `app/`):**
  - `poc_microsservicos/`: `common.py`, `squad1_consentimento.py` (`:8001`), `squad2_suitability.py` (`:8002`), `squad3_painel.py` (`:8003`), `squad4_ofertas.py` (`:8004`), `squad5_contratos.py` (`:8005`), `front_gateway.py` (`:8000`) e `runner.py`.
  - `tools/build_poc_notebook.py` → `colab/poc_microsservicos_squads.ipynb` (4 células Colab + túnel Cloudflare opcional na porta `8000`).
  - `tests/test_poc_microsservicos.py` (`CA175-01`, `CA176-01`, `CA177-01`).
- **Suíte automatizada:** `.venv\Scripts\python.exe -m pytest -v` → **63 passed in 79.94s** (3 novos testes da PoC subindo 6 servidores FastAPI reais em portas efêmeras com 5 arquivos `.db` distintos + 60 testes originais do simulador principal).
- **Integridade:** `app/`, `runtime/simulador.db` (25 tabelas), 44 caminhos / 46 operações OpenAPI 3.0.3, `requirements.txt` e Constituição (`sdd/01-constitution.md`) preservados 100% intocados.
