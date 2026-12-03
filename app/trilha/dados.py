"""Conteúdo da Trilha Sonora.

MUSICAS vai para o banco (model Musica) pelo comando "flask popular": são as
opções da votação. O comando também grava alguns votos de exemplo, para o placar
não abrir zerado. Artistas em destaque e frases do filme são conteúdo fixo.
"""
from datetime import timedelta

from app.extensions import db
from app.tempo import agora
from app.trilha.models import Musica, Voto

# (artista, título), na ordem da trilha sonora
MUSICAS = [
    ("Seal", "Fly Like An Eagle"),
    ("Coolio", "The Winner"),
    ("Quad City DJ's", "Space Jam"),
    ("R. Kelly", "I Believe I Can Fly"),
    ("B. Real, Busta Rhymes, Coolio, LL Cool J & Method Man", "Hit 'Em High (The Monstars' Anthem)"),
    ("D'Angelo", "I've Found My Smile Again"),
    ("Monica", "For You I Will"),
    ("Salt-N-Pepa", "Upside Down"),
    ("Robin S.", "Givin' U All That I've Got"),
    ("Barry White & Chris Rock", "Basketball Jones"),
    ("All-4-One", "I Turn To You"),
    ("R. Kelly & Changing Faces feat. Jay-Z", "All Of My Days"),
    ("Pernalonga (Billy West)", "Buggin'"),
]

ARTISTAS = [
    {
        "nome": "Seal", "musica": "Fly Like An Eagle", "capa": "sealcover.jpg",
        "alt": "Capa do single de Seal",
        "texto": (
            "Depois do sucesso de \"Kiss From a Rose\" na trilha de <i>Batman Eternamente</i> (1995), Seal "
            "regravou o clássico da Steve Miller Band. Ele mesmo produziu a faixa, com D'Angelo nos "
            "teclados."
        ),
    },
    {
        "nome": "Quad City DJ's", "musica": "Space Jam", "capa": "quadcover.jpg",
        "alt": "Capa do single de Quad City DJ's",
        "texto": (
            "A dupla Nathaniel \"C.C. Lemonhead\" Orange e Johnny \"Jay Ski\" McGowan, dos sucessos "
            "\"Whoot (There It Is)\" e \"C'mon N' Ride It (The Train)\", fez a música-tema do filme."
        ),
    },
    {
        "nome": "R. Kelly", "musica": "I Believe I Can Fly", "capa": "rkellycover.jpg",
        "alt": "Capa do single de R. Kelly",
        "texto": (
            "Convidado pessoalmente por Michael Jordan para criar o primeiro single da trilha, que virou "
            "a música mais lembrada do filme."
        ),
    },
    {
        "nome": "All-4-One", "musica": "I Turn To You", "capa": "all4one.jpg",
        "alt": "Capa do single de All-4-One",
        "texto": (
            "Composta por Diane Warren e produzida por Jimmy Jam &amp; Terry Lewis. O grupo estourou em "
            "1994 com \"I Swear\", o single mais vendido daquele ano."
        ),
    },
]

# Sons do site de 1996: (arquivo em audio/, frase em inglês, tradução, quem fala).
# Sem tradução, a frase é uma descrição do som.
FRASES = [
    ("updoc.wav", "What's up, Doc?", "O que é que há, velhinho?", "Pernalonga"),
    ("care.wav", "What do we care?", "E a gente com isso?", "Pernalonga"),
    ("easter.wav", "You were expecting maybe the Easter Bunny?", "Estava esperando o Coelhinho da Páscoa?", "Pernalonga"),
    ("explanation.wav", "Pernalonga explica a situação", None, "Pernalonga"),
    ("weneed.wav", "We need your HEEEEELP!", "Precisamos da sua AJUUUUDA!", "Pernalonga"),
    ("huge.wav", "They're HUGE!", "Eles são ENORMES!", "Pernalonga"),
    ("looney.wav", "Correction! We're Looney Tunes!...", "Correção! Nós somos Looney Tunes!...", "Looney Tunes"),
    ("nuts.wav", "You guys are nuts.", "Vocês são malucos.", "Michael Jordan"),
    ("goingon.wav", "What's going on here?", "O que está acontecendo aqui?", "Michael Jordan"),
    ("smile.wav", "Smile, okay?", "Sorria, tá?", "Stan Podolak"),
    ("taking.wav", "We are taking you to our theme park in outer space...", "Vamos levar vocês para o nosso parque no espaço...", "Nerdlucks"),
    ("slaves.wav", "You will be our slaves.", "Vocês serão nossos escravos.", "Nerdlucks"),
    ("muscle.wav", "Don't move a muscle!", "Ninguém se mexe!", "Nerdlucks"),
    ("lookingat.wav", "What are you lookin' at?", "Tá olhando o quê?", "Monstars"),
    ("growl.wav", "Rugido dos Monstars", None, "Monstars"),
]


# Votos de exemplo: o placar abre com a disputa em andamento. O "flask popular" só os grava
# se ninguém votou ainda. (posição da música na trilha, número de votos)
VOTOS_EXEMPLO = [(4, 7), (3, 5), (1, 3), (5, 2), (2, 1)]


def popular():
    """Grava ou atualiza as músicas, achando cada uma pela ordem na trilha.

    Os votos já dados não são apagados: cada música mantém o mesmo id.
    """
    for ordem, (artista, titulo) in enumerate(MUSICAS, start=1):
        musica = db.session.scalar(db.select(Musica).filter_by(ordem=ordem))
        if musica is None:
            musica = Musica(ordem=ordem)
            db.session.add(musica)
        musica.artista = artista
        musica.titulo = titulo

    # Se ninguém votou ainda, grava os votos de exemplo (nunca mexe num placar que já tem votos)
    db.session.flush()   # as músicas acabaram de ser gravadas: agora têm id
    if db.session.scalar(db.select(db.func.count(Voto.id))):
        return
    for ordem, quantos in VOTOS_EXEMPLO:
        musica = db.session.scalar(db.select(Musica).filter_by(ordem=ordem))
        for i in range(quantos):
            db.session.add(Voto(musica=musica, criado_em=agora() - timedelta(hours=3 * ordem + i)))
