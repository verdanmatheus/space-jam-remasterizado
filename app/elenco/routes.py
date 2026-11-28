from flask import render_template

from app.elenco import bp


@bp.route("/elenco")
def index():
    return render_template("elenco/index.html")

