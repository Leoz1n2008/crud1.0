from src.models.usuario_model import UsuarioModel
from sqlalchemy.orm import Session

session = Session()

def criar_usuario(usuario):
    usuario_db = UsuarioModel(nome=usuario.nome, email=usuario.email, senha=usuario.senha)
    usuario_db.gen_senha(usuario.senha)

    session.add(usuario_db)
    session.commit()
    return usuario_db

def listar_usuario_email(email):
    usuario_db = session.query(UsuarioModel).filter(UsuarioModel.email).first()
    return usuario_db

def listar_usuario_id(id):
    usuario_db = session.query(UsuarioModel).filter(UsuarioModel.id == id).first()
    return usuario_db

def listar_usuarios():
    usuarios_db = session.query(UsuarioModel).all()
    return usuarios_db

def excluir_usuario(id):
    usuario_db = session.query(UsuarioModel).filter(UsuarioModel.id == id).first()
    if usuario_db:
        session.delete(usuario_db)
        session.commit()
        return True
    return False

def editar_usuario(id, usuario):
    usuario_db = session.query(UsuarioModel).filter(UsuarioModel.id == id).first()
    if usuario_db:
        usuario_db.nome = usuario.nome
        usuario_db.email = usuario.email
        usuario_db.senha = usuario_db.gen_senha(usuario.senha)
        session.commit()
        return usuario
    return False




