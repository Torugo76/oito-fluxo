from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
import bcrypt

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    is_master = db.Column(db.Boolean, default=False)
    is_admin = db.Column(db.Boolean, default=False)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    
    categorias = db.relationship("Categoria", backref="usuario", lazy=True, cascade="all, delete-orphan")
    subcategorias = db.relationship("SubCategoria", backref="usuario", lazy=True, cascade="all, delete-orphan")
    fluxos = db.relationship("FluxoCaixa", backref="usuario", lazy=True, cascade="all, delete-orphan")
    cartoes = db.relationship("CartaoCredito", backref="usuario", lazy=True, cascade="all, delete-orphan")
    investimentos = db.relationship("Investimento", backref="usuario", lazy=True, cascade="all, delete-orphan")
    caixinhas = db.relationship("Caixinha", backref="usuario", lazy=True, cascade="all, delete-orphan")
    corretoras = db.relationship("Corretora", backref="usuario", lazy=True, cascade="all, delete-orphan")

    def set_password(self, password):
        self.password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    
    def check_password(self, password):
        return bcrypt.checkpw(password.encode("utf-8"), self.password_hash.encode("utf-8"))

class Categoria(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(20), nullable=False) # 'receita' ou 'despesa'
    cor = db.Column(db.String(7), default="#808080")
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    subcategorias = db.relationship("SubCategoria", backref="categoria", lazy=True, cascade="all, delete-orphan")

class SubCategoria(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categoria.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

class FluxoCaixa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(200), nullable=False)
    valor = db.Column(db.Float, nullable=False)
    tipo = db.Column(db.String(20), nullable=False) # 'receita', 'despesa', 'reserva_entrada', 'reserva_saida', 'caixinha'
    data = db.Column(db.Date, nullable=False)
    banco = db.Column(db.String(100), nullable=True)
    is_cartao = db.Column(db.Boolean, default=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categoria.id"), nullable=True)
    subcategoria_id = db.Column(db.Integer, db.ForeignKey("sub_categoria.id"), nullable=True)
    compra_cartao_id = db.Column(db.Integer, db.ForeignKey("compra_cartao.id"), nullable=True)
    caixinha_id = db.Column(db.Integer, db.ForeignKey("caixinha.id"), nullable=True)
    recorrencia = db.Column(db.String(50), nullable=True) # Ex: 'mensal', 'anual', 'trimestral'

class CartaoCredito(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    limite = db.Column(db.Float, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    compras = db.relationship("CompraCartao", backref="cartao", lazy=True, cascade="all, delete-orphan")

class CompraCartao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(200), nullable=False)
    valor_total = db.Column(db.Float, nullable=False)
    parcelas = db.Column(db.Integer, nullable=False)
    data_compra = db.Column(db.Date, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    cartao_id = db.Column(db.Integer, db.ForeignKey("cartao_credito.id"), nullable=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categoria.id"), nullable=True)
    subcategoria_id = db.Column(db.Integer, db.ForeignKey("sub_categoria.id"), nullable=True)
    lancamentos = db.relationship("FluxoCaixa", backref="compra_origem", lazy=True, cascade="all, delete-orphan")

class Corretora(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(50), nullable=False) # 'brasileira' ou 'exterior'
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    investimentos = db.relationship("Investimento", backref="corretora_obj", lazy=True, cascade="all, delete-orphan")

class Investimento(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ticker = db.Column(db.String(10), nullable=False)
    nome = db.Column(db.String(100), nullable=True) # Nome da ação/ativo
    quantidade = db.Column(db.Float, nullable=False)
    preco_medio = db.Column(db.Float, nullable=False)
    tipo_operacao = db.Column(db.String(20), nullable=False) # 'compra' ou 'venda'
    data_operacao = db.Column(db.Date, nullable=False)
    corretora_id = db.Column(db.Integer, db.ForeignKey("corretora.id"), nullable=False)
    tipo = db.Column(db.String(50), nullable=False) # 'brasileira' ou 'exterior'
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

class Caixinha(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    meta_valor = db.Column(db.Float, default=0.0)
    valor_atual = db.Column(db.Float, default=0.0)
    data_meta = db.Column(db.Date, nullable=True)
    cor = db.Column(db.String(20), default="info")
    descricao = db.Column(db.Text, nullable=True)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    recorrencia = db.Column(db.String(50), nullable=True) # Ex: 'mensal', 'anual', 'trimestral'
    expectativa_retorno = db.Column(db.Float, nullable=True)
    
    lancamentos = db.relationship("FluxoCaixa", backref="caixinha_origem", lazy=True)


