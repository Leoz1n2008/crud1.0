from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base


# config sqlite
SQLALCHEMY_DATABASE_URI = 'sqlite:///controle_usuario.db'

# teste de conexao
try:
    engine = create_engine(SQLALCHEMY_DATABASE_URI)
    conntion = engine.connect()
    print('Banco conectado!')
except Exception as e:
    print(f'Falha ao conectar com o banco: {e}')

Base = declarative_base()

Base.metadata.create_all(engine)