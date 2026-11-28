"""Jogos: quiz, Match the Monstars, dicas, livro de colorir e fotos."""
from flask import Blueprint

bp = Blueprint("jogos", __name__)

from app.jogos import routes  # noqa: E402,F401  (registra as rotas no blueprint)
