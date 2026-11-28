"""Início."""
from flask import render_template

from app.paginas import bp

# Cards do "Comece por aqui": (foto de img/jogos/fotos/, rota, seção da página, título, área do site)
DESTAQUES = [
    ("ns2.jpg", "paginas.filme", "trailer", "Assista ao trailer", "O Filme"),
    ("ns3.jpg", "jogos.quiz", None, "Quiz dos Looney Tunes", "Jogos"),
    ("ns5.jpg", "jogos.index", "monstars", "Match the Monstars", "Jogos"),
    ("ns4.jpg", "trilha.index", "votacao", "Vote na sua música favorita", "Trilha Sonora"),
    ("ns6.jpg", "mural.index", None, "Deixe um recado no Mural dos Fãs", "Mural"),
    ("ns1.jpg", "paginas.filme", "fotos", "60 fotos do filme", "O Filme"),
]


@bp.route("/")
def inicio():
    return render_template("paginas/inicio.html", destaques=DESTAQUES)
