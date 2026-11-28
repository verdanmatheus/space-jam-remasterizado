from flask import render_template

from app.jogos import bp


@bp.route("/jogos")
def index():
    return render_template("jogos/index.html")


# Em construção: o quiz, o resultado e o ranking são da P3
@bp.route("/jogos/quiz", methods=["GET", "POST"])
def quiz():
    return render_template("paginas/em_construcao.html")


@bp.route("/jogos/quiz/resultado/<int:id>")
def resultado(id):
    return render_template("paginas/em_construcao.html")


@bp.route("/jogos/ranking")
def ranking():
    return render_template("paginas/em_construcao.html")
