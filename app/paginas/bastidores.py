"""Bastidores (Behind the Jam)."""
from flask import render_template

from app.paginas import bp


@bp.route("/bastidores")
def bastidores():
    return render_template("paginas/bastidores.html")
