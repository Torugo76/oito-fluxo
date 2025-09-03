# =============================================================================
# FICHEIRO: src/auth/__init__.py (Corrigido)
# -----------------------------------------------------------------------------
# OBJETIVO:
# Definir o Blueprint para o nosso "departamento de autenticação".
# A única alteração foi remover o 'template_folder' para tornar a
# configuração mais explícita no ficheiro de rotas.
# =============================================================================

from flask import Blueprint

# Cria o Blueprint 'auth'.
auth_bp = Blueprint('auth', __name__)

from . import routes
