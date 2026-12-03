from flask import render_template

from app.elenco import bp
from app.elenco.dados import ATORES, JOGADORES, VILOES
from app.elenco.models import Personagem
from app.extensions import db
from app.mural.models import Recado


@bp.route("/elenco")
def index():
    personagens = db.session.scalars(db.select(Personagem).order_by(Personagem.ordem)).all()
    # Quantos fãs escolheram cada Looney Tune no Mural (model Recado): uma consulta só,
    # agrupada por personagem. Fica {id do personagem: número de recados}.
    fas = dict(db.session.execute(
        db.select(Recado.personagem_id, db.func.count(Recado.id)).group_by(Recado.personagem_id)
    ).all())
    return render_template(
        "elenco/index.html",
        personagens=personagens,
        fas=fas,
        jogadores=JOGADORES,
        atores=ATORES,
        viloes=VILOES,
    )
