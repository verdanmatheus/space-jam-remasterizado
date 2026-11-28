"""Elenco: Looney Tunes, jogadores da NBA, atores e vilões."""
from flask import Blueprint

bp = Blueprint("elenco", __name__)

# O model Personagem está na base porque outra área (o Mural) aponta para ele.
# Importar aqui garante que a tabela exista, qualquer que seja a área que a use.
from app.elenco import models, routes  # noqa: E402,F401  (registram o model e as rotas)
