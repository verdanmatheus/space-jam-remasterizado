import logging

from flask import flash, redirect, render_template, request, url_for

from app.elenco.models import Personagem
from app.extensions import db
from app.mural import bp
from app.mural.dados import FOTOS_ALBUM
from app.mural.forms import RecadoForm
from app.mural.models import Recado

log = logging.getLogger(__name__)

RECADOS_POR_PAGINA = 10


@bp.route("/mural", methods=["GET", "POST"])
def index():
    form = RecadoForm()
    personagens = db.session.scalars(db.select(Personagem).order_by(Personagem.ordem)).all()
    form.personagem.choices = [("", "Escolha um personagem...")] + [(str(p.id), p.nome) for p in personagens]

    if form.validate_on_submit():
        personagem = db.get_or_404(Personagem, int(form.personagem.data))
        recado = Recado(
            nome=form.nome.data.strip(),
            mensagem=form.mensagem.data.strip(),
            personagem=personagem,
        )
        db.session.add(recado)
        db.session.commit()
        log.info("Recado publicado por %s (favorito: %s)", recado.nome, personagem.slug)
        flash("Recado publicado no mural. Obrigado!", "success")
        return redirect(url_for("mural.index"))

    if form.errors:
        log.debug("Recado inválido: %s", form.errors)

    # Os mais novos primeiro, 10 por página. Número de página inválido mostra a última página válida.
    recados = db.paginate(
        db.select(Recado).order_by(Recado.criado_em.desc(), Recado.id.desc()),
        page=request.args.get("pagina", 1, type=int),
        per_page=RECADOS_POR_PAGINA,
        error_out=False,
    )
    return render_template("mural/index.html", form=form, recados=recados, fotos_album=FOTOS_ALBUM)
