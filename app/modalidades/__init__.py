"""Registro central das modalidades de empréstimo implementadas (produtos PF obrigatórios GECRE)."""
from app.modalidades import (
    financiamento_veiculos,
    saque_fgts,
)

# Modalidades de empréstimo efetivamente implementadas de ponta a ponta (CHG-49 / CHG-59 / CHG-62)
MODULES = (
    financiamento_veiculos,
    saque_fgts,
)


def register_modalidades(app, operations, transport, client_fn, changed_fn):
    """Registra o APIRouter de cada modalidade implementada no FastAPI."""
    for module in MODULES:
        app.include_router(module.build_router(operations, transport, client_fn, changed_fn))
