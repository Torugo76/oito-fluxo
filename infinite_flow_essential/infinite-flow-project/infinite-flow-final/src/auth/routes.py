# =============================================================================
# FICHEIRO: src/auth/routes.py (Versão Corrigida e Final)
# -----------------------------------------------------------------------------
# OBJETIVO:
# Conter as rotas de login, registo e logout.
# A correção chave está nas linhas `render_template`, onde especificamos
# o caminho completo para os ficheiros HTML dentro da pasta 'auth/'.
# =============================================================================

from flask import render_template, redirect, url_for, flash, request, current_app
from flask_login import login_user, logout_user, current_user
from . import auth_bp

# --- Funções Auxiliares ---
def criar_categorias_padrao(user_id):
    """Cria um conjunto de categorias padrão para um novo utilizador.""" 
    from models import db, Categoria
    categorias_iniciais = [
        Categoria(nome="Alimentação", tipo="despesa", cor="#FF5733", user_id=user_id),
        Categoria(nome="Transporte", tipo="despesa", cor="#33A8FF", user_id=user_id),
        Categoria(nome="Lazer", tipo="despesa", cor="#8E44AD", user_id=user_id),
        Categoria(nome="Salário", tipo="receita", cor="#27AE60", user_id=user_id),
        Categoria(nome="Freelance", tipo="receita", cor="#F39C12", user_id=user_id),
    ]
    
    for categoria in categorias_iniciais:
        db.session.add(categoria)
    db.session.commit()

# --- Rotas ---
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    if request.method == "POST":
        from src.models import User, db
        username = request.form.get("username")
        password = request.form.get("password")
        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            flash(f"Login bem-sucedido! Bem-vindo, {user.username}!", "success")
            return redirect(url_for("main.index"))
        else:
            flash("Nome de utilizador ou senha incorretos. Por favor, tente novamente.", "danger")

    return render_template("auth/login.html")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    if request.method == "POST":
        from src.models import User, db
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        # Validações
        if User.query.filter_by(username=username).first():
            flash("Este nome de utilizador já existe. Por favor, escolha outro.", "danger")
            return redirect(url_for("auth.register"))
        if User.query.filter_by(email=email).first():
            flash("Este email já está a ser utilizado.", "danger")
            return redirect(url_for("auth.register"))
        if password != confirm_password:
            flash("As senhas não coincidem.", "danger")
            return redirect(url_for("auth.register"))

        # Criação do novo utilizador
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        
        if User.query.count() == 0:
            new_user.is_master = True
            
        db.session.add(new_user)
        db.session.commit()
        
        criar_categorias_padrao(new_user.id)
        
        flash("Conta criada com sucesso! Por favor, faça o login.", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")

@auth_bp.route("/logout")
def logout():
    logout_user()
    flash("Sessão terminada com sucesso.", "info")
    return redirect(url_for("main.index"))
