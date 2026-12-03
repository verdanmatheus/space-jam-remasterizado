import logging

from flask import redirect, render_template, url_for
from sqlalchemy.orm import selectinload

from app.extensions import db
from app.jogos import bp
from app.jogos.dados import (
    DESENHOS_POR_SEMANA,
    DICAS,
    MONSTARS,
    SEMANAS_COLORIR,
)
from app.jogos.forms import criar_quiz_form
from app.jogos.models import Pergunta, ResultadoQuiz

log = logging.getLogger(__name__)

LETRAS = "abcd"   # imagens a.png, b.png... em img/jogos/quiz/


@bp.route("/jogos")
def index():
    return render_template(
        "jogos/index.html",
        monstars=MONSTARS,
        dicas=DICAS,
        semanas=range(1, SEMANAS_COLORIR + 1),
        desenhos=range(1, DESENHOS_POR_SEMANA + 1),
    )


def buscar_perguntas():
    """As perguntas em ordem, já com as alternativas (selectinload: uma consulta para todas)."""
    return db.session.scalars(
        db.select(Pergunta).options(selectinload(Pergunta.alternativas)).order_by(Pergunta.ordem)
    ).all()


@bp.route("/jogos/quiz", methods=["GET", "POST"])
def quiz():
    perguntas = buscar_perguntas()
    form = criar_quiz_form(perguntas)()

    if form.validate_on_submit():
        # A correção é feita aqui, no servidor: o navegador nunca recebe o gabarito.
        respostas = {p.id: form[f"pergunta_{p.id}"].data for p in perguntas}
        acertos = sum(1 for p in perguntas if respostas[p.id] == str(p.correta.id))

        resultado = ResultadoQuiz(
            nome=form.nome.data.strip(),
            acertos=acertos,
            total=len(perguntas),
            respostas={str(pid): int(aid) for pid, aid in respostas.items()},
        )
        db.session.add(resultado)
        db.session.commit()
        log.info("Quiz salvo: %s acertou %d de %d", resultado.nome, acertos, len(perguntas))
        return redirect(url_for("jogos.resultado", id=resultado.id))

    if form.errors:
        log.debug("Quiz inválido: %s", form.errors)
    return render_template("jogos/quiz.html", form=form, perguntas=perguntas, letras=LETRAS)


@bp.route("/jogos/quiz/resultado/<int:id>")
def resultado(id):
    resultado = db.get_or_404(ResultadoQuiz, id)
    perguntas = buscar_perguntas()
    return render_template("jogos/resultado.html", resultado=resultado, perguntas=perguntas, letras=LETRAS)


@bp.route("/jogos/ranking")
def ranking():
    melhores = db.session.scalars(
        db.select(ResultadoQuiz)
        .order_by(ResultadoQuiz.acertos.desc(), ResultadoQuiz.criado_em, ResultadoQuiz.id)
        .limit(10)
    ).all()
    return render_template("jogos/ranking.html", melhores=melhores)
