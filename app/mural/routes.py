from flask import render_template

from app.mural import bp


@bp.route("/mural", methods=["GET", "POST"])
def index():
    # Em construção: o Mural dos Fãs é da P5
    return render_template("paginas/em_construcao.html")
