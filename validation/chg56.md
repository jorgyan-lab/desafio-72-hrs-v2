# Validação CHG-56 — Motor Orquestrador de Ofertas (Squad 4), Suitability/Renegociação (Squad 2), Sino e Log de 5 Anos

- **Data:** 28/12/2026
- **Branch:** `main`
- **Escopo:** [CHG-56](../sdd/changes/CHG-56-orquestrador-ofertas-suitability-renegociacao-e-sino.md) (`RF-151`, `RF-152`, `RF-153`, `RNF-64`)
- **Aprovação prévia do usuário:** Explícita (`"Aprovo"`) antes da codificação e publicação (`AGENTS.md` §1.4).

## 1. Alterações validadas

1. **Banco SQLite (`app/schema.sql`, `app/database.py` — 24 tabelas):**
   - `evidencias_ofertas_disparadas` (*append-only* com triggers `NO UPDATE`/`NO DELETE`, `evidencia_id` UUID, `correlation_id`, `decisao`, `codigo_motivo`, `motivo`, `flag_vulnerabilidade`, `fit_produto`, `trilha_decisao_json`, `retencao_ate` +5 anos e `hash_sha256` 64 chars);
   - `notificacoes_ofertas` (notificações entregues ao sino do app apenas quando `decisao IN ('PERMITIR', 'ALERTAR')`).
2. **Backend (`app/models.py`, `app/operations.py`, `app/main.py`, `app/http.py` — 39 caminhos / 41 operações OpenAPI 3.0.3):**
   - `POST /api/v1/capacidades/suitability/{id_cliente}/avaliar` (Squad 2: `ALTO_FIT` / `MEDIO_FIT` / `SEM_FIT` + vedação de dinheiro novo para vulneráveis vs. exceção permitida de `RENEGOCIACAO_SEM_DINHEIRO_NOVO` com `valor_dinheiro_novo = "0.00"`);
   - `POST /api/v1/ofertas/disparar` (Squad 4: orquestra por HTTP real Squad 1 Consentimento + Squad 3 Painel de Dívidas + Squad 2 Suitability no mesmo `correlation_id`, decide `PERMITIR`/`ALERTAR`/`SUPRIMIR` e grava sempre o log imutável de 5 anos);
   - `GET /api/v1/clientes/{id_cliente}/notificacoes-ofertas` e `GET /api/v1/ofertas/auditoria`.
3. **Interface (`app/templates/index.html`, `app/static/css/style.css`, `app/static/js/app.js`):**
   - Painel compacto **"Disparar oferta ativa · Res. 602"** (grid responsivo 2+2+1 sem overflow no mobile `390px`) abaixo do smartphone;
   - Sino de notificações (🔔) com contador na Home + tela amigável **`Notificações`**;
   - Item **`Opções → Log de Ofertas (5 anos)`** exibindo todas as decisões (`PERMITIR` / `ALERTAR` / `SUPRIMIR`), motivo, retenção de 5 anos e `SHA-256`.

## 2. Evidência de execução da suíte completa (`pytest`)

```powershell
.venv\Scripts\python.exe -m pytest -v
```

- **50 passed, 0 failed, 0 skipped** em **57,84 s** (Python 3.12.14, pytest 8.3.4), incluindo `test_ca151_ca152`, `test_ca153` (E2E no Chromium), `test_ca88_responsive_fonts_and_inert_json` (1920/1440/1280/390) e `test_ca142` (`GET /` `< 1 MB` / `< 450 KB` gzip).
- Schema: **24 tabelas** SQLite (`ALL_TABLES`); Contratos OpenAPI 3.0.3: **39 caminhos / 41 operações**; Constituição intacta; zero arquivos privados no Git.
