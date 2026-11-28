"""Cria e configura o app Flask (padrão "application factory")."""
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from flask import Flask, render_template, request

from app.extensions import db
from config import Config


def create_app(config=Config):
    app = Flask(__name__)
    app.config.from_object(config)

    if not app.config.get("SECRET_KEY"):
        raise RuntimeError("SECRET_KEY não definida. Copie o .env.example para .env e preencha.")

    configurar_log(app)

    Path(app.instance_path).mkdir(exist_ok=True)
    db.init_app(app)

    registrar_blueprints(app)
    registrar_paginas_de_erro(app)
    registrar_menu(app)
    registrar_filtros(app)
    registrar_comandos(app)

    app.logger.info("App iniciado (log em nível %s)", app.config["LOG_LEVEL"])
    return app


def configurar_log(app):
    """Log em arquivo (logs/spacejam.log) e no terminal.

    Cada módulo usa logging.getLogger(__name__). Como os módulos ficam dentro
    do pacote "app", as mensagens chegam ao logger do app e vão para este arquivo.
    """
    pasta = Path(app.config["PASTA_LOGS"])
    pasta.mkdir(exist_ok=True)

    arquivo = RotatingFileHandler(
        pasta / "spacejam.log", maxBytes=1_000_000, backupCount=3, encoding="utf-8"
    )
    arquivo.setFormatter(logging.Formatter("%(asctime)s %(levelname)s [%(name)s] %(message)s"))
    app.logger.addHandler(arquivo)
    app.logger.setLevel(app.config["LOG_LEVEL"])

    @app.after_request
    def registrar_requisicao(resposta):
        if not request.path.startswith("/static/"):
            app.logger.debug("%s %s -> %s", request.method, request.path, resposta.status_code)
        return resposta


def registrar_blueprints(app):
    from app.elenco import bp as elenco
    from app.jogos import bp as jogos
    from app.mural import bp as mural
    from app.paginas import bp as paginas
    from app.trilha import bp as trilha

    for blueprint in (paginas, elenco, jogos, trilha, mural):
        app.register_blueprint(blueprint)


def registrar_paginas_de_erro(app):
    @app.errorhandler(404)
    def pagina_nao_encontrada(erro):
        app.logger.warning("Página não encontrada: %s", request.path)
        return render_template("erros/404.html"), 404

    @app.errorhandler(500)
    def erro_interno(erro):
        # O Flask já gravou o traceback no log antes de chamar esta função.
        return render_template("erros/500.html"), 500


def registrar_menu(app):
    """Deixa o menu disponível em todos os templates (menu do topo e rodapé)."""
    from app.navegacao import MENU, item_ativo

    @app.context_processor
    def menu_do_site():
        return {"menu": MENU, "item_ativo": item_ativo}



def registrar_filtros(app):
    """Filtros dos templates para mostrar datas no horário de Brasília (app/tempo.py)."""
    from app.tempo import data, data_hora

    app.add_template_filter(data)
    app.add_template_filter(data_hora)


def registrar_comandos(app):
    from app.commands import criar_banco, popular

    app.cli.add_command(criar_banco)
    app.cli.add_command(popular)
