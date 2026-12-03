"""Conteúdo do Elenco.

LOONEY_TUNES vai para o banco (model Personagem) pelo comando "flask popular":
cada um tem uma ficha com a biografia inteira e pode ser escolhido como favorito no mural.
Jogadores, atores e vilões são conteúdo fixo: o template percorre estas listas.
Os textos com <i> e <b> foram escritos pelo grupo e são mostrados com |safe.
"""
from app.elenco.models import Personagem
from app.extensions import db

PASTA_LOONEY = "img/elenco/looney/"

LOONEY_TUNES = [
    {
        "slug": "pernalonga",
        "nome": "Pernalonga",
        "nome_original": "Bugs Bunny",
        "subtitulo": "No Brasil: Pernalonga",
        "imagem": PASTA_LOONEY + "c-bugs.jpg", "imagem_largura": 270, "imagem_altura": 206,
        "biografia": (
            'O astro dos Looney Tunes já foi chamado de "clássico", "uma instituição americana" e "um dos '
            'nossos heróis nacionais", sem falar em "coelho maluco". Ganhou o Oscar pelo curta '
            "<i>Knighty-Knight Bugs</i> (1958) e estrelou mais de 175 desenhos. Em <b>Space Jam</b>, ganha "
            "pela primeira vez o papel principal num longa original da Warner, ao lado de Michael Jordan."
        ),
    },
    {
        "slug": "patolino",
        "nome": "Patolino",
        "nome_original": "Daffy Duck",
        "subtitulo": "No Brasil: Patolino",
        "imagem": PASTA_LOONEY + "c-daffy.jpg", "imagem_largura": 206, "imagem_altura": 270,
        "biografia": (
            "Um dos únicos grandes astros da Warner que surgiram antes do Pernalonga. Estreou em "
            "<i>Porky's Duck Hunt</i>, de Tex Avery, como um pato que, em vez de fugir do caçador, saía "
            'pulando feito maluco pelo lago: "Hoo-hoo! Hoo-hoo!".'
        ),
    },
    {
        "slug": "gaguinho",
        "nome": "Gaguinho",
        "nome_original": "Porky Pig",
        "subtitulo": "No Brasil: Gaguinho",
        "imagem": PASTA_LOONEY + "c-porky.jpg", "imagem_largura": 270, "imagem_altura": 206,
        "biografia": (
            "O primeiro dos astros da Warner. Virou estrela em <i>I Haven't Got a Hat</i> (1935), de Friz "
            "Freleng, que se inspirou em dois colegas de infância apelidados de Piggy e Porky. "
            '"Estávamos procurando um personagem novo, e o público nos disse que era o Porky."'
        ),
    },
    {
        "slug": "taz",
        "nome": "Taz",
        "nome_original": "Taz",
        "subtitulo": "O Diabo da Tasmânia",
        "imagem": PASTA_LOONEY + "c-taz.jpg", "imagem_largura": 206, "imagem_altura": 270,
        "biografia": (
            "O mais novo e, para muitos, o mais empolgante dos personagens clássicos. Estreou em "
            "<i>Devil May Hare</i> (1954) e quase foi aposentado pelo chefe do estúdio, até que o próprio "
            "Jack Warner sentiu falta dele. Quando Mel Blanc perguntou como era a voz de um diabo da "
            'tasmânia, ouviu: "Ninguém nunca ouviu um".'
        ),
    },
    {
        "slug": "frajola-e-piu-piu",
        "nome": "Frajola e Piu-Piu",
        "nome_original": "Sylvester & Tweety",
        "subtitulo": "No Brasil: Frajola e Piu-Piu",
        "imagem": PASTA_LOONEY + "c-slytweety.jpg", "imagem_largura": 206, "imagem_altura": 270,
        "biografia": (
            "A dupla estreou em <i>Tweetie Pie</i> (1947), de Friz Freleng, que deu à Warner o seu "
            "primeiro Oscar de animação. Em 42 aventuras, o Piu-Piu provou que não hesitava em usar "
            'alfinetes, bigornas, dinamite ou canhões para se livrar do "gatinho".'
        ),
    },
    {
        "slug": "hortelino",
        "nome": "Hortelino Troca-Letras",
        "nome_original": "Elmer Fudd",
        "subtitulo": "No Brasil: Hortelino Troca-Letras",
        "imagem": PASTA_LOONEY + "c-elmer.jpg", "imagem_largura": 206, "imagem_altura": 270,
        "biografia": (
            "O caçador que apontou a espingarda para o Pernalonga em <i>A Wild Hare</i> (1940) e foi o "
            'primeiro a ouvir o famoso "O que é que há, velhinho?". Estar no lugar certo, na hora certa, '
            "fez dele o eterno trapalhão e parceiro de piadas do coelho."
        ),
    },
    {
        "slug": "coiote-e-papa-leguas",
        "nome": "Coiote e Papa-Léguas",
        "nome_original": "Wile E. Coyote & Road Runner",
        "subtitulo": "No Brasil: Coiote e Papa-Léguas",
        "imagem": PASTA_LOONEY + "c-coyoterr.jpg", "imagem_largura": 206, "imagem_altura": 270,
        "biografia": (
            "Criados no fim dos anos 1940 por Michael Maltese e Chuck Jones como uma paródia das "
            "perseguições dos desenhos, estrearam em <i>Fast and Furry-ous</i> (1949). O Coiote quer "
            "provar que é possível pegar o Papa-Léguas e, como planos simples não funcionam, inventa "
            "planos cada vez mais complicados."
        ),
    },
]

PASTA_JOGADORES = "img/elenco/jogadores/"

# Dados da temporada 1995-96, como no site original
JOGADORES = [
    {
        "nome": "Michael Jordan", "foto": "cp-jordan.jpg",
        "time": "Chicago Bulls", "posicao": "Armador", "altura": "1,98 m",
        "nascimento": "17/02/1963, Brooklyn, Nova York", "universidade": "North Carolina", "media": "32,0",
    },
    {
        "nome": "Patrick Ewing", "foto": "cp-ewing.jpg",
        "time": "New York Knicks", "posicao": "Pivô", "altura": "2,13 m",
        "nascimento": "05/08/1962, Kingston, Jamaica", "universidade": "Georgetown", "media": "23,7",
    },
    {
        "nome": "Charles Barkley", "foto": "cp-barkley.jpg",
        "time": "Houston Rockets", "posicao": "Ala", "altura": "1,98 m",
        "nascimento": "20/02/1963, Leeds, Alabama", "universidade": "Auburn", "media": "23,3",
    },
    {
        "nome": "Larry Johnson", "foto": "cp-johnson.jpg",
        "time": "New York Knicks", "posicao": "Ala", "altura": "2,01 m",
        "nascimento": "14/03/1969, Tyler, Texas", "universidade": "UNLV (Nevada-Las Vegas)", "media": "19,6",
    },
    {
        "nome": "Muggsy Bogues", "foto": "cp-bogues.jpg",
        "time": "Charlotte Hornets", "posicao": "Armador", "altura": "1,60 m",
        "nascimento": "09/01/1965, Baltimore, Maryland", "universidade": "Wake Forest", "media": "8,4",
    },
    {
        "nome": "Shawn Bradley", "foto": "cp-bradley.jpg",
        "time": "New Jersey Nets", "posicao": "Pivô", "altura": "2,29 m",
        "nascimento": "22/03/1972, Landstuhl, Alemanha", "universidade": "Brigham Young", "media": "10,6",
    },
]

ATORES = [
    {
        "nome": "Michael Jordan", "foto": "jordan.jpg", "papel": "Ele mesmo",
        "texto": (
            "Estreia no cinema com <b>Space Jam</b>. Considerado o maior jogador de basquete da "
            "história: ouro olímpico em 1984 e 1992, eleito quatro vezes o melhor jogador (MVP) da NBA "
            "e MVP das finais em todos os títulos do Bulls (1991 a 1993 e 1996). Em 1993, largou o "
            "basquete para jogar beisebol, mas voltou ao Bulls e foi campeão de novo em 1995-96."
        ),
    },
    {
        "nome": "Pernalonga (Bugs Bunny)", "foto": "bugs.jpg", "papel": "Ele mesmo",
        "texto": (
            "Ganhou o Oscar pelo curta <i>Knighty-Knight Bugs</i> (1958) e foi indicado outras três "
            "vezes. Estrela de mais de 175 desenhos, é a prova de que, para sobreviver no mundo de "
            "hoje, é preciso ser esperto e manter a calma. O superastro dos Looney Tunes é o par "
            "perfeito para o superastro Michael Jordan."
        ),
    },
    {
        "nome": "Wayne Knight", "foto": "knight.jpg", "papel": "Stan Podolak",
        "texto": (
            "Famoso por <i>Jurassic Park</i> e pelo papel de Newman, o carteiro vizinho de Jerry na "
            "série <i>Seinfeld</i>. No cinema, também esteve em <i>Dirty Dancing</i>, <i>JFK</i> e "
            "<i>Instinto Selvagem</i>."
        ),
    },
    {
        "nome": "Theresa Randle", "foto": "randle.jpg", "papel": "Juanita Jordan",
        "texto": (
            "Atuou em <i>Bad Boys</i>, <i>Um Tira da Pesada III</i> e em três filmes de Spike Lee: "
            "<i>Febre da Selva</i>, <i>Malcolm X</i> e <i>Garota 6</i>. Na TV, participou de "
            "<i>A Different World</i>."
        ),
    },
    {
        "nome": "Danny DeVito", "foto": "devito.jpg", "papel": "Voz de Swackhammer",
        "texto": (
            "Ator, diretor e produtor. Ficou famoso na série <i>Taxi</i> e atuou em <i>Um Estranho no "
            "Ninho</i>, <i>Irmãos Gêmeos</i> e <i>Matilda</i>, que também dirigiu. É sócio da "
            "produtora Jersey Films, de <i>Pulp Fiction</i>."
        ),
    },
]

# Cada vilão aparece duas vezes: como Nerdluck e, depois de roubar o talento
# dos jogadores, como Monstar. A descrição é dos esboços de produção.
VILOES = [
    {"nome": "Null", "descricao": "nervoso, preocupado",
     "nerdluck": ("nullbig.png", 208, 344), "monstar": ("nullstarbig.png", 360, 453)},
    {"nome": "Zilch", "descricao": "curvado, peito para dentro",
     "nerdluck": ("zilchbig.png", 357, 345), "monstar": ("zilchstarbig.png", 324, 327)},
    {"nome": "Void", "descricao": "desengonçado, postura boba",
     "nerdluck": ("voidbig.png", 209, 362), "monstar": ("voidstarbig.png", 158, 438)},
    {"nome": "Nada", "descricao": "esperto e animado",
     "nerdluck": ("nadabig.png", 203, 283), "monstar": ("nadastarbig.png", 396, 293)},
    {"nome": "Bupkus", "descricao": "risadinha incontrolável; movimentos rápidos e bruscos",
     "nerdluck": ("bupkusbig.png", 262, 339), "monstar": ("bupkusstarbig.png", 374, 404)},
]


def popular():
    """Grava ou atualiza os Looney Tunes, usando o slug para achar cada um."""
    for ordem, dados in enumerate(LOONEY_TUNES, start=1):
        personagem = db.session.scalar(db.select(Personagem).filter_by(slug=dados["slug"]))
        if personagem is None:
            personagem = Personagem()
            db.session.add(personagem)
        for campo, valor in dados.items():
            setattr(personagem, campo, valor)
        personagem.ordem = ordem
