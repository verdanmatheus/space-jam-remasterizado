import logging

from flask import flash, redirect, render_template, session, url_for
from sqlalchemy import func

from app.extensions import db
from app.trilha import bp
from app.trilha.dados import ARTISTAS, FRASES
from app.trilha.forms import VotoForm
from app.trilha.models import Musica, Voto

log = logging.getLogger(__name__)

CHAVE_SESSAO = "voto_musica_id"   # guarda o voto do visitante, para não votar duas vezes


def montar_form():
    """O formulário de voto, com as músicas do banco como opções."""
    form = VotoForm()
    musicas = db.session.scalars(db.select(Musica).order_by(Musica.ordem)).all()
    form.musica.choices = [("", "Escolha uma música...")] + [(str(m.id), m.titulo) for m in musicas]
    return form, musicas


def placar():
    """Cada música com o número de votos e a porcentagem, da mais votada para a menos."""
    votos = func.count(Voto.id)
    linhas = db.session.execute(
        db.select(Musica, votos)
        .select_from(Musica)
        .outerjoin(Voto, Voto.musica_id == Musica.id)
        .group_by(Musica.id)
        .order_by(votos.desc(), Musica.ordem)
    ).all()
    total = sum(n for _, n in linhas)
    return [(musica, n, n * 100 / total if total else 0) for musica, n in linhas], total


def pagina(form, musicas):
    linhas, total = placar()
    return render_template(
        "trilha/index.html",
        form=form,
        musicas=musicas,
        placar=linhas,
        total_votos=total,
        voto_do_visitante=session.get(CHAVE_SESSAO),
        artistas=ARTISTAS,
        frases=FRASES,
    )


@bp.route("/trilha")
def index():
    form, musicas = montar_form()
    return pagina(form, musicas)


@bp.route("/trilha/votar", methods=["POST"])
def votar():
    form, musicas = montar_form()

    if CHAVE_SESSAO in session:
        log.warning("Voto repetido ignorado (já votou na música %s)", session[CHAVE_SESSAO])
        flash("Você já votou. Obrigado!", "warning")
        return redirect(url_for("trilha.index", _anchor="votacao"))

    if form.validate_on_submit():
        musica = db.get_or_404(Musica, int(form.musica.data))
        db.session.add(Voto(musica=musica))
        db.session.commit()
        session[CHAVE_SESSAO] = musica.id
        log.info("Voto registrado em %r", musica.titulo)
        flash(f"Voto registrado em “{musica.titulo}”. Obrigado!", "success")
        return redirect(url_for("trilha.index", _anchor="votacao"))

    log.debug("Voto inválido: %s", form.errors)
    return pagina(form, musicas)
