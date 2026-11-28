"""Ponto de entrada do app.

No PC:             flask --app wsgi run --debug
No PythonAnywhere: o arquivo WSGI do site importa "app" daqui (veja o README).
"""
from app import create_app

app = create_app()
