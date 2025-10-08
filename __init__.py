from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

# Cria a instância do Flask
app = Flask(__name__)
app.secret_key = 'dev-secret'

# Caminho do banco
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, 'app_database.db')

# Configurações do SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_PATH}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Instância do banco
db = SQLAlchemy(app)

# Importa as rotas (evita import circular)
from app import routes

# Cria as tabelas
with app.app_context():
    from app import models
    db.create_all()
