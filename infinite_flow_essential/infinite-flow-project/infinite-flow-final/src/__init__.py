# =============================================================================
# FICHEIRO: src/__init__.py (Versão Final e Completa)
# -----------------------------------------------------------------------------
# OBJETIVO:
# Adicionar o registo do "Departamento Master" para que a aplicação
# o reconheça e resolva o último erro de compilação.
# =============================================================================

import os
from flask import Flask
from flask_login import LoginManager
from models import db, User

login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Por favor, faça o login para aceder a esta página.'
login_manager.login_message_category = 'info'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def create_app():
    app = Flask(__name__, instance_relative_config=True)

    app.config.from_mapping(
        SECRET_KEY='uma_chave_secreta_muito_segura_para_o_infinite_flow',
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{os.path.join(app.instance_path, 'infinite_flow.db')}",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)

    # --- Registo de todos os Blueprints ---
    with app.app_context():
        # Importação dos Blueprints
        from auth.routes import auth_bp
        from finance.routes import finance_bp
        from management.routes import management_bp
        from master.routes import master_bp
        from main.routes import main_bp

        # Registo dos Blueprints
        app.register_blueprint(main_bp)
        app.register_blueprint(auth_bp)
        app.register_blueprint(finance_bp)
        app.register_blueprint(management_bp)
        app.register_blueprint(master_bp)
        db.create_all()

    return app