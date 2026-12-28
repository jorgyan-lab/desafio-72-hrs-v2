# Validação — CHG-63 (Tamanho dos botões radio em "Confirmar Pix → Forma de pagamento")

- **Aprovação explícita:** registrada pelo usuário (`Pode`) antes da edição de CSS.
- **Correção aplicada:** `app/static/css/style.css` — excluído `:not([type=radio])` da regra `.phone-body input` e travado `.phone-body .pay-option input[type=radio]` em `16×16px` (`min-height: 0; padding: 0`).
- **Verificação no Chromium (`CA167-01`):** `tests/test_browser.py::test_ca156_pix_credit_refund_browser_and_spi_external_card` mediu ambos os radios (`SALDO_CONTA` e `CARTAO_CREDITO`) confirmando `width <= 20` e `height <= 20`.
- **Suíte automatizada:** `.venv\Scripts\python.exe -m pytest -v` → **58 passed in 67.24s**.
- **Integridade:** nenhuma alteração em backend, 25 tabelas SQLite, 44 caminhos / 46 operações OpenAPI 3.0.3 ou Constituição.
