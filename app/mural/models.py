from app.elenco.models import Personagem
from app.extensions import db
from app.tempo import agora


class Recado(db.Model):
    """Um recado deixado por um visitante no mural, com o seu Looney Tune favorito."""

    __tablename__ = "recados"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(40), nullable=False)
    mensagem = db.Column(db.String(500), nullable=False)
    personagem_id = db.Column(db.Integer, db.ForeignKey("personagens.id"), nullable=False, index=True)
    criado_em = db.Column(db.DateTime, nullable=False, default=agora, index=True)   # o mural ordena por aqui

    personagem = db.relationship(Personagem)
