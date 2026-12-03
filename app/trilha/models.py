from app.extensions import db
from app.tempo import agora


class Musica(db.Model):
    """Uma faixa da trilha sonora. É a opção da votação."""

    __tablename__ = "musicas"

    id = db.Column(db.Integer, primary_key=True)
    ordem = db.Column(db.Integer, unique=True, nullable=False)
    artista = db.Column(db.String(120), nullable=False)
    titulo = db.Column(db.String(120), nullable=False)

    votos = db.relationship("Voto", backref="musica", cascade="all, delete-orphan")


class Voto(db.Model):
    """Um voto numa música. O site não guarda quem votou, só o voto e a data."""

    __tablename__ = "votos"

    id = db.Column(db.Integer, primary_key=True)
    musica_id = db.Column(db.Integer, db.ForeignKey("musicas.id"), nullable=False, index=True)
    criado_em = db.Column(db.DateTime, nullable=False, default=agora)
