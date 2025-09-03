# =============================================================================
# FICHEIRO: src/finance/__init__.py
# -----------------------------------------------------------------------------
# OBJETIVO:
# Definir o Blueprint (o "departamento") para as rotas financeiras.
# =============================================================================
from flask import Blueprint

# O nome 'finance' é o que usamos para nos referirmos a este blueprint (ex: 'finance.fluxo_caixa')
finance_bp = Blueprint('finance', __name__)

# Importa as rotas deste departamento para que fiquem associadas ao blueprint.
from . import routes
