# =============================================================================
# FICHEIRO: src/main/routes.py
# -----------------------------------------------------------------------------
# OBJETIVO:
# Conter as rotas principais, como a página inicial.
# =============================================================================

from flask import render_template, redirect, url_for
from flask_login import current_user
from . import main_bp

@main_bp.route('/')
def index():
    """Rota para a página inicial."""
    if current_user.is_authenticated:
        # Esta linha causa o erro se o blueprint 'finance' não estiver registado corretamente.
        return redirect(url_for('finance.fluxo_caixa'))
    
    return render_template("index.html")
