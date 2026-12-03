"""Bastidores (Behind the Jam)."""
from flask import render_template

from app.paginas import bp
from app.paginas.dados_bastidores import (
    ESBOCOS_POR_NERDLUCK,
    IMAGENS_DO_SET,
    NERDLUCKS,
    SEQUENCIAS,
    TECNICA,
)


@bp.route("/bastidores")
def bastidores():
    return render_template(
        "paginas/bastidores.html",
        nerdlucks=NERDLUCKS,
        esbocos=range(1, ESBOCOS_POR_NERDLUCK + 1),
        sequencias=SEQUENCIAS,
        imagens_do_set=IMAGENS_DO_SET,
        tecnica=TECNICA,
    )
