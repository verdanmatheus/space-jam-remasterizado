from flask import render_template

from app.elenco import bp
from app.elenco.dados import ATORES, JOGADORES, VILOES
from app.elenco.models import Personagem
from app.extensions import db


@bp.route("/elenco")
def index():
    personagens = db.session.scalars(db.select(Personagem).order_by(Personagem.ordem)).all()
    return render_template(
        "elenco/index.html",
        personagens=personagens,
        jogadores=JOGADORES,
        atores=ATORES,
        viloes=VILOES,
    )
