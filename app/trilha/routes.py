from flask import redirect, render_template, url_for

from app.trilha import bp


@bp.route("/trilha")
def index():
    return render_template("trilha/index.html")


@bp.route("/trilha/votar", methods=["POST"])
def votar():
    # Em construção: a votação é da P4
    return redirect(url_for("trilha.index"))
