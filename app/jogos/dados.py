"""Conteúdo dos Jogos.

PERGUNTAS vai para o banco (models Pergunta e Alternativa) pelo comando
"flask popular", junto com alguns resultados de exemplo para o ranking. O resto é
conteúdo fixo: o template percorre estas listas.
"""
from datetime import timedelta

from app.extensions import db
from app.jogos.models import Alternativa, Pergunta, ResultadoQuiz
from app.tempo import agora

# "correta" é a posição da resposta certa em "opcoes" (0 = A, 1 = B, 2 = C, 3 = D).
PERGUNTAS = [
    {
        "enunciado": 'Qual rival chama o Pernalonga de "long-eared galoot" (algo como "orelhudo pateta")?',
        "opcoes": ["Coiote", "Hortelino Troca-Letras", "Eufrazino Puxa-Briga", "Bruxa Hazel"],
        "correta": 2,
        "explicacao": 'Foi o Eufrazino Puxa-Briga (Yosemite Sam) quem chamou o Pernalonga de "long-eared galoot".',
    },
    {
        "enunciado": "Quantos anos o Pernalonga completou em 1996, ano de lançamento de Space Jam?",
        "opcoes": ["56", "37", "88", "91"],
        "correta": 0,
        "explicacao": "O Pernalonga estreou em 1940, então tinha 56 anos em 1996.",
    },
    {
        "enunciado": "Quem fez a primeira voz do Pernalonga?",
        "opcoes": ["Friz Freleng", "Michael Maltese", "Mel Blanc", "Frank Oz"],
        "correta": 2,
        "explicacao": "Mel Blanc foi a primeira voz do Pernalonga e de muitos outros Looney Tunes.",
    },
    {
        "enunciado": "Qual foi o primeiro desenho do Pernalonga?",
        "opcoes": ["A Wild Hare", "Bugs Bunny Gets the Boid", "Stage Door Cartoon", "Hare Tonic"],
        "correta": 0,
        "explicacao": "A Wild Hare (1940) foi a estreia do Pernalonga.",
    },
    {
        "enunciado": "Quais dois personagens foram criados antes do Pernalonga?",
        "opcoes": [
            "Hortelino e Eufrazino",
            "Gaguinho e Patolino",
            "Frajola e Piu-Piu",
            "Papa-Léguas e Coiote",
        ],
        "correta": 1,
        "explicacao": "Gaguinho (Porky Pig) e Patolino (Daffy Duck) vieram antes do Pernalonga.",
    },
    {
        # A página com a resposta desta pergunta já estava quebrada no site original.
        # A resposta "Gênio" vem do famoso cartão "Wile E. Coyote, Genius" dos desenhos.
        "enunciado": "O que está escrito no cartão de visitas do Coiote?",
        "opcoes": [
            'Wile E. Coyote, "Caçador Extraordinário"',
            'Wile E. Coyote, "Caçador de Coelhos e Matador de Papa-Léguas"',
            "Wile, o Coiote",
            'Wile E. Coyote, "Gênio"',
        ],
        "correta": 3,
        "explicacao": 'O cartão diz "Wile E. Coyote, Genius": Wile E. Coyote, Gênio!',
    },
]

# Os Monstars do jogo "Match the Monstars": (nome, arquivo, largura, altura).
# Quem acerta qual Nerdluck vira qual Monstar é a lista RODADAS do js/jogos.js.
MONSTARS = [
    ("null", "nullstar.png", 117, 144),
    ("zilch", "zilchstar.png", 140, 144),
    ("void", "voidstar.png", 60, 144),
    ("nada", "nadastar.png", 195, 144),
    ("bupkus", "bupkustar.png", 131, 144),
]

DICAS = [
    "Sempre aqueça antes dos jogos: alongue-se e faça exercícios leves.",
    "Treine o drible com as duas mãos. Coloque 4 ou 5 cones a mais ou menos 1,2 m um do outro e drible em zigue-zague, trocando de mão a cada cone. Comece devagar e vá aumentando a velocidade.",
    "Mantenha a cabeça erguida ao driblar. Quem dribla sem olhar para a bola encontra um companheiro livre com mais facilidade.",
    "Na defesa, deslize de um lado para o outro para marcar o adversário. Não cruze as pernas.",
    "Ao driblar, mantenha a outra mão levantada: isso ajuda no equilíbrio e facilita trocar de mão.",
    "Na defesa, mantenha os joelhos e as costas levemente dobrados.",
    "Proteja a bola deixando o corpo entre ela e o defensor, com o braço livre levantado.",
    "Treine bandejas dos dois lados da cesta. Pela direita, arremesse com a mão direita e salte com o pé esquerdo; pela esquerda, faça o contrário.",
    "Na defesa, fique na ponta dos pés. Assim você reage mais rápido quando o adversário muda de direção.",
    "Na defesa, fique um passo atrás do adversário. Assim dá para ajustar a posição rapidinho.",
]

# Livro de colorir: 5 semanas com 4 desenhos (img/jogos/colorir/semana<S>-<N>.png)
SEMANAS_COLORIR = 5
DESENHOS_POR_SEMANA = 4

# Resultados de exemplo: o ranking abre com gente jogando, e não vazio.
# O "flask popular" só os grava se ninguém jogou ainda. (nome, acertos, minutos atrás)
RESULTADOS_EXEMPLO = [
    ("Lia", 6, 3000),
    ("Marcos", 5, 2200),
    ("Duda", 4, 1500),
    ("Bia", 4, 900),
    ("Théo", 3, 400),
    ("Nina", 2, 120),
]


def popular():
    """Grava ou atualiza as perguntas do quiz, achando cada uma pela ordem.

    As alternativas são atualizadas no lugar (nunca apagadas), então os
    resultados já salvos continuam apontando para as respostas certas.
    """
    for ordem, dados in enumerate(PERGUNTAS, start=1):
        pergunta = db.session.scalar(db.select(Pergunta).filter_by(ordem=ordem))
        if pergunta is None:
            pergunta = Pergunta(ordem=ordem)
            db.session.add(pergunta)
        pergunta.enunciado = dados["enunciado"]
        pergunta.explicacao = dados["explicacao"]

        for posicao, texto in enumerate(dados["opcoes"]):
            if posicao < len(pergunta.alternativas):
                alternativa = pergunta.alternativas[posicao]
            else:
                alternativa = Alternativa()
                pergunta.alternativas.append(alternativa)
            alternativa.texto = texto
            alternativa.correta = posicao == dados["correta"]

    # Se ninguém jogou ainda, grava os resultados de exemplo (nunca mexe num ranking que já tem jogadas)
    db.session.flush()   # as perguntas acabaram de ser gravadas: agora têm id
    if db.session.scalar(db.select(db.func.count(ResultadoQuiz.id))):
        return
    perguntas = db.session.scalars(db.select(Pergunta).order_by(Pergunta.ordem)).all()
    for nome, acertos, minutos in RESULTADOS_EXEMPLO:
        respostas = {}
        for posicao, pergunta in enumerate(perguntas):
            certa = posicao < acertos
            escolhida = pergunta.correta if certa else next(a for a in pergunta.alternativas if not a.correta)
            respostas[str(pergunta.id)] = escolhida.id
        db.session.add(ResultadoQuiz(
            nome=nome, acertos=acertos, total=len(perguntas), respostas=respostas,
            criado_em=agora() - timedelta(minutes=minutos),
        ))
