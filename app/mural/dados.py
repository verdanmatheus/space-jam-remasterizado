"""Conteúdo do Mural.

FOTOS_ALBUM: as legendas do álbum "Coisas Legais para Ver" (img/jogos/fotos/ns<N>.jpg, fotos de
Bruce Talamon). A legenda é também o texto alternativo da foto.
RECADOS_EXEMPLO: recados de exemplo. O comando "flask popular" só os grava se o mural estiver
vazio, para a página não abrir zerada. Nunca mexe num mural que já tem recados.
"""
from datetime import timedelta

from app.elenco.models import Personagem
from app.extensions import db
from app.mural.models import Recado
from app.tempo import agora

FOTOS_ALBUM = [
    "Piu-Piu dança twist com Void, o Monstar.",
    "Pernalonga acena de dentro do ouvido de Michael Jordan.",
    "Patolino dá o seu selo de aprovação.",
    "Um Monstar leva um banho de tinta.",
    "Os ameaçadores Monstars.",
    "Void coça as costas.",
    "Bupkus, o Monstar.",
    "Zilch, o Nerdluck, encara o Eufrazino.",
    "Um Monstar na quadra.",
    "Piu-Piu ajuda o Tune Squad.",
]

# (nome, slug do Looney Tune favorito, mensagem, minutos atrás)
RECADOS_EXEMPLO = [
    ("Ana", "pernalonga", "Assisti de novo ontem e o jogo final continua sendo o melhor!", 55),
    ("Bruno", "taz", "O Taz desmaiando é a melhor cena.\nSem discussão.", 480),
    ("Carla", "patolino", "Cresci com esse filme. A cena do Patolino na quadra é clássica!", 1500),
    ("Diego", "coiote-e-papa-leguas", "Trilha sonora perfeita: I Believe I Can Fly arrepia até hoje.", 3000),
    ("Elisa", "frajola-e-piu-piu", "O Piu-Piu ajudando o Tune Squad foi o ponto alto para mim.", 4300),
]


def popular():
    """Grava os recados de exemplo se o mural estiver vazio."""
    if db.session.scalar(db.select(db.func.count(Recado.id))):
        return
    for nome, slug, mensagem, minutos in RECADOS_EXEMPLO:
        personagem = db.session.scalar(db.select(Personagem).filter_by(slug=slug))
        if personagem is not None:   # sem o Elenco gravado não há favorito: sem recado
            db.session.add(Recado(
                nome=nome, mensagem=mensagem, personagem=personagem, criado_em=agora() - timedelta(minutes=minutos),
            ))
