"""Trilha Sonora: músicas, artistas, votação e frases do filme."""
from flask import Blueprint

bp = Blueprint("trilha", __name__)

from app.trilha import routes  # noqa: E402,F401  (registra as rotas no blueprint)
