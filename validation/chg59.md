# Validação CHG-59 — Modalidade Obrigatória GECRE: Financiamento de Veículos/Bens

- **Data:** 28/12/2026
- **Branch:** `main`
- **Escopo:** [CHG-59](../sdd/changes/CHG-59-modalidade-financiamento-veiculos-bens.md) (`RF-158`, `RF-159`, `RF-160`, `RNF-67`)
- **Aprovação prévia do usuário:** Explícita (`"aprovo"`) antes da codificação e publicação (`AGENTS.md` §1.4).

## 1. Alterações validadas

1. **`app/modalidades/financiamento_veiculos.py`** *(módulo isolado via `APIRouter`, sem tocar em `app/main.py`, `app/operations.py`, `app/database.py` ou `app/schema.sql`)*:
   - `POST /api/v1/clientes/{id_cliente}/financiamento-veiculos/simular`: valida `valor_bem` (`5.000,00`–`500.000,00`), entrada mínima de **20% (`LTV <= 80%`)**, prazo `6`–`60` meses, tabela Price a **`1,45% a.m.`** (centavos + `Decimal`), encadeia `POST /api/v1/capacidades/painel-dividas/{id}/simular` (`MOTOR_CREDITO_VEICULOS`) e retorna `pode_contratar = False` quando `BLOQUEADO_RISCO` ou há alerta de severidade `ALTA`.
   - `POST /api/v1/clientes/{id_cliente}/financiamento-veiculos/contratar`: exige `ciente_condicoes: true`, bloqueia com `HTTP 422 RISCO_COMPROMETIMENTO_EXCEDIDO` quando há risco alto/inadimplência, e grava atomicamente contrato `FINANCIAMENTO_VEICULOS_BENS`, `N` parcelas mensais, crédito em conta e lançamento no extrato quando aprovável.
2. **`app/http.py`:** adicionados `/financiamento-veiculos` no roteamento de serviço do trace e `valor_bem`/`valor_entrada` em `safe_body()`.
3. **`app/static/js/app.js`:** fluxo completo no smartphone (formulário de simulação, KPIs + comprometimento antes→depois, alertas, bloqueio educativo ou ciência formal + contratação, tela `Financiamento contratado`, botão **Visualizar parcelas** e listagem em **Meus contratos**).

## 2. Evidência de execução da suíte completa (`pytest`)

```powershell
.venv\Scripts\python.exe -m pytest -v
```

- **54 passed, 0 failed, 0 skipped** em **65,66 s** (Python 3.12.14, pytest 8.3.4), incluindo `test_ca158_ca159` e `test_ca160_financiamento_veiculos_end_to_end_browser` (E2E no Chromium com Mariana contratando `R$ 24.000,00` em `48x` e conferindo as 48 parcelas e **Meus contratos**).
- Schema preservado: **25 tabelas** SQLite (`ALL_TABLES`); Contratos OpenAPI 3.0.3: **44 caminhos / 46 operações**; Constituição intacta; zero arquivos privados no Git.
