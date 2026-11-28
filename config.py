"""Configuração do app, lida do arquivo .env (veja o .env.example)."""
import os
from pathlib import Path

from dotenv import load_dotenv

PASTA_PROJETO = Path(__file__).resolve().parent

# Caminho absoluto: funciona igual no PC e no PythonAnywhere,
# seja qual for a pasta de onde o app foi iniciado.
load_dotenv(PASTA_PROJETO / ".env")


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY")

    # Caminho relativo do SQLite: o Flask-SQLAlchemy cria o arquivo em instance/
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///spacejam.db")

    LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()
    PASTA_LOGS = PASTA_PROJETO / "logs"
