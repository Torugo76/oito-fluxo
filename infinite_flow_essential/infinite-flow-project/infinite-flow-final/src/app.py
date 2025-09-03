#!/usr/bin/env python3
# =============================================================================
# FICHEIRO: app.py (Arquivo Principal da Aplicação)
# -----------------------------------------------------------------------------
# OBJETIVO:
# Arquivo principal para executar a aplicação Flask Infinite Flow.
# Este arquivo importa a função create_app do módulo __init__ e executa
# a aplicação em modo debug.
# =============================================================================

from src.models import db, User
from flask import Flask
from flask_login import LoginManager

# Configuração do LoginManager
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Por favor, faça o login para aceder a esta página.'
login_manager.login_message_category = 'info'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def create_app():
    app = Flask(__name__)
    
    # Configurações da aplicação
    app.config['SECRET_KEY'] = 'sua_chave_secreta_aqui'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///infinite_flow.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Inicializa extensões
    db.init_app(app)
    login_manager.init_app(app)
    
    # Registra blueprints
    from src.auth import auth_bp
    from src.main import main_bp
    from src.finance import finance_bp
    from src.management import management_bp
    from src.master import master_bp
    
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(main_bp)
    app.register_blueprint(finance_bp, url_prefix='/finance')
    app.register_blueprint(management_bp, url_prefix='/management')
    app.register_blueprint(master_bp, url_prefix='/master')
    
    # Cria as tabelas do banco de dados
    with app.app_context():
        db.create_all()
        
        # Cria usuário admin se não existir
        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            admin_user = User(
                username='admin',
                email='admin@infiniteflow.com',
                is_admin=True
            )
            admin_user.set_password('admin123')
            db.session.add(admin_user)
            db.session.commit()
            print("Usuário admin criado com sucesso!")
    
    return app

# Cria a instância da aplicação Flask
app = create_app()

if __name__ == '__main__':
    # Executa a aplicação em modo debug
    # host='0.0.0.0' permite acesso externo
    # port=5011 define a porta específica
    app.run(debug=True, host='0.0.0.0', port=5011)

