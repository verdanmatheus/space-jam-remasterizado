"""O Filme (Jam Central)."""
from flask import render_template

from app.paginas import bp


@bp.route("/filme")
def filme():
    return render_template("paginas/filme.html")
