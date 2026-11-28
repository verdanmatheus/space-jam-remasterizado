"""Páginas de conteúdo fixo: Início, O Filme e Bastidores.

Cada página tem o seu módulo, assim cada pessoa do grupo mexe só no seu.
"""
from flask import Blueprint

bp = Blueprint("paginas", __name__)

# Registram as rotas no blueprint ao serem importados
from app.paginas import routes, filme, bastidores  # noqa: E402,F401
