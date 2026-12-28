# Validação CHG-57 — Devolução (Estorno) de Pix-Crédito com SPI/Bacen e Recomposição de Limite (Res. 603 · Squad 5)

- **Data:** 28/12/2026
- **Branch:** `main`
- **Escopo:** [CHG-57](../sdd/changes/CHG-57-devolucao-estorno-pix-credito-res603.md) (`RF-154`, `RF-155`, `RF-156`, `RNF-65`)
- **Aprovação prévia do usuário:** Explícita (`"Aprovo"`) antes da codificação e publicação (`AGENTS.md` §1.4).

## 1. Alterações validadas

1. **Banco SQLite (`app/schema.sql`, `app/database.py` — 25 tabelas):**
   - Nova tabela `operacoes_pix_credito` gravando toda operação de Pix pago com cartão (`codigo_e2e_pix`, pagador, cartão, recebedor, `valor_original`, `valor_devolvido`, `status_credito`, `motivo_devolucao`, `codigo_e2e_devolucao`, `evidencia_id`, retenção **5 anos** e `hash_sha256`).
2. **Backend (`app/models.py`, `app/operations.py`, `app/main.py`, `app/http.py` — 42 caminhos / 44 operações OpenAPI 3.0.3):**
   - `POST /external/spi/v1/pix/devolucoes` (`EXTERNA_BACEN_SPI` · `↗ EXTERNO · SPI · Bacen`);
   - `GET /api/v1/clientes/{id_cliente}/pix-credito`;
   - `POST /api/v1/pix/devolucoes` encadeando liquidação no SPI, debitando atomicamente a conta do recebedor (`Devolução Pix-Crédito`), recompondo o limite do cartão do pagador sem encargos (`encargo_financeiro_cobrado = "0.00"`) e bloqueando estorno duplicado (`HTTP 409 PIX_JA_DEVOLVIDO`) ou não participante (`HTTP 403`).
3. **Interface (`app/static/js/app.js`):**
   - Botão **`Meus Pix no cartão`** na tela `Pix` e tela amigável com ação **`Solicitar devolução (estorno)`**, exibindo o card externo **`↗ EXTERNO · SPI · Bacen`** no Fluxo em tempo real e recompondo o limite do cartão imediatamente.

## 2. Evidência de execução da suíte completa (`pytest`)

```powershell
.venv\Scripts\python.exe -m pytest -v
```

- **52 passed, 0 failed, 0 skipped** em **61,34 s** (Python 3.12.14, pytest 8.3.4), incluindo `test_ca154_ca155` e `test_ca156` (E2E no Chromium validando consentimento → `+24h` → Pix no cartão → `Meus Pix no cartão` → devolução → card `↗ EXTERNO · SPI · Bacen` → limite recomposto para `R$ 3.000,00`).
- Schema: **25 tabelas** SQLite (`ALL_TABLES`); Contratos OpenAPI 3.0.3: **42 caminhos / 44 operações**; Constituição intacta; zero arquivos privados no Git.
