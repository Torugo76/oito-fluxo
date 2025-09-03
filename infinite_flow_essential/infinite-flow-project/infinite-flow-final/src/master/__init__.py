# =============================================================================
# FICHEIRO: src/master/__init__.py (Corrigido)
# -----------------------------------------------------------------------------
# OBJETIVO:
# Definir o Blueprint (o "departamento") para as rotas do painel de
# administrador (master). A única alteração foi remover o 'template_folder'
# para tornar a configuração mais explícita e consistente.
# =============================================================================

from flask import Blueprint

# Cria uma instância do Blueprint.
# 'master' é o nome que usaremos para nos referirmos a este departamento
# (ex: 'master.master_dashboard').
master_bp = Blueprint('master', __name__)

# Importamos as rotas no final para garantir que o 'master_bp' já existe
# antes de o ficheiro de rotas tentar usá-lo.
from . import routes
