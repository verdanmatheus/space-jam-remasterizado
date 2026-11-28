"""Comandos de terminal do projeto.

    flask --app wsgi criar-banco   cria as tabelas que ainda não existem
    flask --app wsgi popular       grava o conteúdo fixo (personagens, perguntas, músicas)
"""
import logging
from importlib import import_module

import click
from flask import current_app
from flask.cli import with_appcontext

from app.extensions import db

log = logging.getLogger(__name__)


def funcoes_popular():
    """As funções popular() de cada área.

    Convenção: se a área tem o módulo app/<área>/dados.py com uma função popular(), o
    comando chama. Ela atualiza o conteúdo pelo campo único (slug, ordem) e nunca apaga o
    que os visitantes criaram. Para a sua área entrar no comando, basta criar o dados.py
    com popular(): não há lista para editar.
    """
    for blueprint in current_app.blueprints.values():
        modulo = f"{blueprint.import_name}.dados"
        try:
            yield import_module(modulo).popular
        except ModuleNotFoundError as erro:
            if erro.name != modulo:
                raise              # o dados.py existe, mas importa algo que não existe
        except AttributeError:
            pass                   # tem dados.py, mas só listas (sem popular())


@click.command("criar-banco")
@with_appcontext
def criar_banco():
    """Cria as tabelas que ainda não existem (não apaga nada)."""
    db.create_all()
    log.info("Tabelas criadas")
    click.echo("Banco pronto.")


@click.command("popular")
@with_appcontext
def popular():
    """Grava ou atualiza o conteúdo fixo. Pode rodar quantas vezes precisar."""
    for popular_area in funcoes_popular():
        popular_area()
    db.session.commit()
    log.info("Banco populado")
    click.echo("Conteúdo gravado.")
