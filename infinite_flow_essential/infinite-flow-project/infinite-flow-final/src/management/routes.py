# =============================================================================
# FICHEIRO: src/management/routes.py
# -----------------------------------------------------------------------------
# OBJETIVO:
# Conter as "páginas" (rotas) relacionadas à gestão, como a de
# categorias e a de relatórios.
# =============================================================================

from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db, Categoria, FluxoCaixa
from . import management_bp
from sqlalchemy import desc

# --- Rotas do Blueprint 'management' ---

@management_bp.route("/categorias", methods=['GET', 'POST'])
@login_required
def categorias():
    """Rota para a página de gestão de categorias."""
    if request.method == 'POST':
        try:
            nova_categoria = Categoria(
                nome=request.form['nome'],
                tipo=request.form['tipo'],
                cor=request.form['cor'],
                user_id=current_user.id
            )
            db.session.add(nova_categoria)
            db.session.commit()
            flash('Categoria adicionada com sucesso!', 'success')
            return redirect(url_for('management.categorias'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao adicionar categoria: {str(e)}', 'danger')

    categorias_user = Categoria.query.filter_by(user_id=current_user.id).order_by(Categoria.tipo, Categoria.nome).all()
    return render_template('management/categorias.html', categorias=categorias_user)


@management_bp.route("/relatorio")
@login_required
def relatorio_fluxo_caixa():
    """Rota para a página de relatórios."""
    lancamentos = FluxoCaixa.query.filter_by(user_id=current_user.id).order_by(desc(FluxoCaixa.data)).all()
    return render_template("management/relatorio_fluxo_caixa.html", lancamentos=lancamentos)

# Adicione aqui outras rotas de gestão no futuro...
