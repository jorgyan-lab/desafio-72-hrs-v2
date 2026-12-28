# Validação — CHG-60 (Exportador CSV Google Sheets + Roteiro Pitch 10 Minutos)

- **Aprovação explícita:** registrada pelo usuário (`Aprovo`) antes da implementação.
- **Execução do exportador isolado:** `.venv\Scripts\python.exe tools\export_google_sheets.py` → 5 CSVs gerados em UTF-8 BOM (`docs/entregaveis-sheets/`) sem alterar `runtime/simulador.db`:
  - `01_squad1_matriz_602_603_e_log_consentimentos.csv`
  - `02_squad2_matriz_elegibilidade_fit_vulnerabilidade.csv`
  - `03_squad3_painel_dividas_e_alerta_40pct.csv`
  - `04_squad4_log_auditavel_10_casos_ofertas.csv` (**12 casos reais auditados**: 10 RC 602 da tabela `evidencias_ofertas_disparadas` + 2 RC 603 `CREDITO_NO_PIX`, todos com `evidencia_id`, `correlation_id`, retenção 5 anos e `hash_sha256` 64 hex)
  - `05_squad5_contratos_e_devolucao_pix_credito.csv`
- **Roteiro executivo:** `docs/roteiro-pitch-10-minutos-google-slides.md` (10 slides totalizando `10:00`, 5 Squads, 3 produtos GECRE, placeholders nominais das 6 áreas de campo e datas `31/03/2027` e `01/07/2027`).
- **Suíte automatizada:** `.venv\Scripts\python.exe -m pytest -v` → **58 passed in 68.92s** (`CA161-01`, `CA162-01` e `CA163-01` aprovados).
- **Integridade:** 25 tabelas SQLite, 44 caminhos / 46 operações OpenAPI 3.0.3 e Constituição (`sdd/01-constitution.md`) preservados integralmente; zero dados pessoais reais.
