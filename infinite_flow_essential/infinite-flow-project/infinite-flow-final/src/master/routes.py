# =============================================================================
# FICHEIRO: src/master/routes.py (Corrigido)
# -----------------------------------------------------------------------------
# OBJETIVO:
# Conter as rotas exclusivas para o utilizador master, garantindo que os
# caminhos para os templates são explícitos.
# =============================================================================

from flask import render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from models import User, Categoria, FluxoCaixa, CartaoCredito, Investimento
from . import master_bp
from sqlalchemy import desc
from functools import wraps

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash("Você não tem permissão para acessar esta página.", "danger")
            return redirect(url_for("main.home"))
        return f(*args, **kwargs)
    return decorated_function

# --- Decorador de Função Auxiliar ---
def master_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_master:
            flash("Acesso negado. Apenas administradores podem aceder a esta página.", "danger")
            return redirect(url_for("main.index"))
        return f(*args, **kwargs)
    return decorated_function
# --- Rotas do Blueprint 'master' ---

@master_bp.route("/master/dashboard")
@admin_required
def master_dashboard():
    """Rota para o dashboard principal do administrador."""
    
    total_usuarios = User.query.count()
    total_categorias = Categoria.query.count()
    total_lancamentos = FluxoCaixa.query.count()
    total_cartoes = CartaoCredito.query.count()
    total_investimentos = Investimento.query.count()
    usuarios = User.query.all()
    
    return render_template(
        "master/master_dashboard.html", 
        total_usuarios=total_usuarios,
        total_categorias=total_categorias,
        total_lancamentos=total_lancamentos,
        total_cartoes=total_cartoes,
        total_investimentos=total_investimentos,
        usuarios=usuarios
    )

@master_bp.route("/master/usuario/<int:user_id>")
@admin_required
def master_ver_usuario(user_id):
    """Rota para ver os detalhes de um utilizador específico."""
    
    usuario = User.query.get_or_404(user_id)
    
    categorias_count = Categoria.query.filter_by(user_id=user_id).count()
    lancamentos_count = FluxoCaixa.query.filter_by(user_id=user_id).count()
    cartoes_count = CartaoCredito.query.filter_by(user_id=user_id).count()
    investimentos_count = Investimento.query.filter_by(user_id=user_id).count()
    ultimos_lancamentos = FluxoCaixa.query.filter_by(user_id=user_id).order_by(desc(FluxoCaixa.data)).limit(10).all()
    
    return render_template(
        "master/master_usuario.html",
        usuario=usuario,
        categorias=categorias_count,
        lancamentos=lancamentos_count,
        cartoes=cartoes_count,
        investimentos=investimentos_count,
        ultimos_lancamentos=ultimos_lancamentos
    )

