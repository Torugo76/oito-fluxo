# =============================================================================
# FICHEIRO: src/main/__init__.py
# -----------------------------------------------------------------------------
# OBJETIVO:
# Definir o Blueprint (o "departamento") para as rotas principais do site,
# como a página inicial.
# =============================================================================

from flask import Blueprint

# Cria uma instância do Blueprint.
# 'main': é o nome do nosso Blueprint.
# __name__: ajuda o Flask a localizar a pasta de templates e ficheiros estáticos.
main_bp = Blueprint('main', __name__)

# Importamos as rotas no final para evitar problemas de importação circular.
# Isto garante que o 'main_bp' já existe antes de as rotas tentarem usá-lo.
from . import routes
