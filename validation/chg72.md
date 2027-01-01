# Validação CHG-72 — Remover `tipos_contas` e adotar apenas Conta Corrente por padrão

- **Branch:** `feat/diagrama-endpoints-banco`
- **Aprovação prévia do usuário:** Sim (`AGENTS.md` §1.4), incluindo reconstrução do banco demonstrativo local `runtime/simulador.db`
- **Suíte executada:** `.venv\Scripts\python.exe -m pytest -v`
- **Resultado:** **67 passed in 64.86s** (0 falhas)

## Cobertura dos critérios de aceite (BDD)

- **CA184-01 (`tests/test_diagram_trace.py::test_ca184_01_no_tipos_contas_and_default_conta_corrente`, `tests/test_chg31.py`, `tests/test_acceptance_sdd.py`):** validado que `sqlite_master` possui exatamente **24 tabelas** sem `tipos_contas`, `contas` não possui `id_tipo_conta`, e cada um dos 3 clientes possui 1 única **Conta Corrente** (`tipo_conta == "CORRENTE"`: Carlos `R$ 1.000,00`, Mariana `R$ 2.000,00`, Pedro `R$ 50.000,00`).
- **CA185-01 (`tests/test_acceptance_sdd.py::test_ca151_ca152_*`, `tests/test_diagram_trace.py::test_ca179_01_*`, `tests/test_browser.py::test_ca180_ca181_*`):** validado que o alerta educativo de *Suitability* para Pedro Poupador continua disparando a partir do saldo em conta ativa (`>= R$ 10.000,00`) e que `GET /api/v1/observabilidade/topologia` + aba **`Mapa completo`** exibem **24 tabelas** sem `tipos_contas`.
