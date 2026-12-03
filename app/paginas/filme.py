"""O Filme (Jam Central)."""
from flask import render_template

from app.paginas import bp
from app.paginas.dados_filme import EQUIPE, FOTOS


@bp.route("/filme")
def filme():
    return render_template("paginas/filme.html", fotos=FOTOS, equipe=EQUIPE)
