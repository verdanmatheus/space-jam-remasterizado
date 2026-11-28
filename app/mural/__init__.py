"""Mural dos Fãs: recados dos visitantes, cada um com um Looney Tune favorito."""
from flask import Blueprint

bp = Blueprint("mural", __name__)

from app.mural import routes  # noqa: E402,F401  (registra as rotas no blueprint)
