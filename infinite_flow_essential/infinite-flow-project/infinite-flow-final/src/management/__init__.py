# =============================================================================
# FICHEIRO: src/management/__init__.py
# -----------------------------------------------------------------------------
# OBJETIVO:
# Definir o Blueprint (o "departamento") para as rotas de gestão,
# como a página de categorias e de relatórios.
# =============================================================================

from flask import Blueprint

# Cria uma instância do Blueprint.
# 'management': é o nome do nosso Blueprint.
# O template_folder indica que os ficheiros HTML deste departamento
# estão na subpasta 'templates/management/'.
management_bp = Blueprint('management', __name__, template_folder='templates')

# Importamos as rotas no final para evitar problemas de importação circular.
from . import routes
