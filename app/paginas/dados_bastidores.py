"""Conteúdo dos Bastidores (Behind the Jam).

Tudo aqui é conteúdo fixo: o template percorre estas listas com {% for %}.
Os textos com <b> e <i> foram escritos pelo grupo e são mostrados com |safe.
As imagens ficam em static/img/bastidores/.
"""

# ---------- Criação dos personagens: 4 esboços de cada Nerdluck ----------
NERDLUCKS = ["Bupkus", "Nada", "Null", "Void", "Zilch"]
ESBOCOS_POR_NERDLUCK = 4   # img/bastidores/personagens/<nome><1-4>big.png

# ---------- Esboços da animação: uma aba por sequência ----------
# tipo "passos": lista numerada, cada item com um texto.
# tipo "grade":  só as imagens. "desenho" mostra o desenho inteiro, sem recorte.
SEQUENCIAS = [
    {
        "id": "golfe", "aba": "Bolas de golfe", "tipo": "passos",
        "legenda": (
            "<b>Michael se recupera de uma queda feia.</b> Veja, passo a passo, como foi feita a cena das "
            "bolas de golfe girando em volta da cabeça dele. Clique para ampliar."
        ),
        "itens": [
            ("anim1.png", "Passo 1: Jordan diante da tela verde",
             "Michael é filmado diante de uma tela verde, que depois é trocada por um cenário. Os pontos atrás da cabeça servem de referência para os artistas de computação."),
            ("anim2.png", "Passo 2: rascunho das bolas de golfe",
             "Os animadores desenham um rascunho das bolas de golfe voando."),
            ("anim3.png", "Passo 3: rascunho das sombras",
             "Também são feitos rascunhos das sombras das bolas, para dar volume a elas."),
            ("anim4.png", "Passo 4: bolas de golfe com traço final",
             'As bolas ganham o traço final ("clean-up")...'),
            ("anim5.png", "Passo 5: sombras com traço final", "...e as sombras também."),
            ("anim6.jpg", "Passo 6: a cena final",
             "Os desenhos são pintados no computador e combinados com o cenário e a filmagem de Michael."),
        ],
    },
    {
        "id": "samfudd", "aba": "Hortelino e Eufrazino", "tipo": "passos",
        "legenda": (
            "<b>Hortelino e Eufrazino, ou seriam Jules e Vincent?</b> Durante o grande jogo, os dois fazem "
            "uma rápida homenagem a Quentin Tarantino (<i>Pulp Fiction</i>). Clique para ampliar."
        ),
        "itens": [
            ("samfudd1.png", "Passo 1: Eufrazino olha para Hortelino", "Eufrazino olha para Hortelino..."),
            ("samfudd2.png", "Passo 2: Hortelino olha para Eufrazino", "...Hortelino olha de volta para Eufrazino."),
            ("samfudd3.png", "Passo 3: Eufrazino mira o alvo", "Eufrazino mira o alvo..."),
            ("samfudd4.png", "Passo 4: Hortelino mira o alvo", "...e Hortelino faz o mesmo."),
            ("samfudd5.png", "Passo 5: desenho dos canos das armas",
             "A visão em grande angular dos canos das armas é desenhada separadamente."),
            ("samfudd6.jpg", "Passo 6: a cena final",
             "Os desenhos são combinados com a quadra de basquete feita no computador."),
        ],
    },
    {
        "id": "cenarios", "aba": "Cenários", "tipo": "grade", "desenho": False,
        "legenda": (
            "<b>Cenários pintados e feitos no computador.</b> Com toda a atenção nos personagens, é fácil "
            "esquecer os belos cenários das sequências animadas. Clique para ampliar."
        ),
        "itens": [(f"scene{i}.jpg", f"Cenário do filme ({i} de 6)") for i in range(1, 7)],
    },
    {
        "id": "lola", "aba": "Lola Bunny", "tipo": "grade", "desenho": True,
        "legenda": (
            "<b>O visual da Lola Bunny.</b> Alguns dos muitos esboços e desenhos que deram forma à Lola. "
            "Clique para ampliar."
        ),
        "itens": [(f"lola{i}.jpg", f"Esboço da Lola Bunny ({i} de 6)") for i in range(1, 7)],
    },
]

# ---------- Imagens do set: os .mov de 1996 não existem mais, então cada card busca no YouTube ----------
# (imagem, texto alternativo, título, busca)
IMAGENS_DO_SET = [
    ("broll1.png", "Vídeo do set 1", "Imagens do set 1", "Space Jam 1996 behind the scenes green screen"),
    ("broll2.png", "Vídeo do set 2", "Imagens do set 2", "Space Jam 1996 Michael Jordan behind the scenes basketball"),
    ("featurette.png", "Making of de Space Jam", "Making of", "Space Jam 1996 making of featurette"),
    ("jordan.png", "Ivan Reitman fala sobre Michael Jordan", "Reitman fala sobre Jordan", "Ivan Reitman Michael Jordan Space Jam interview"),
    ("genre.png", "Ivan Reitman fala sobre o gênero do filme", "Reitman fala sobre o filme", "Ivan Reitman Space Jam film genre interview"),
]

# ---------- Notas técnicas: cards. "imagem" é (arquivo, texto alternativo, largura, altura) ou None ----------
TECNICA = [
    {
        "titulo": "Vida real no mundo dos desenhos",
        "imagem": ("tech2.jpg", "Michael Jordan", 96, 144),
        "texto": (
            "Misturar gente de verdade e desenhos é quase tão antigo quanto a animação: passou por "
            "<i>Gertie, o Dinossauro</i>, pelas comédias da Alice de Walt Disney e por <i>Mary Poppins</i> "
            "(1964). Mas só <i>Uma Cilada para Roger Rabbit</i> (1988) fez isso do começo ao fim de um "
            "longa. <b>Space Jam</b> quis ir além."
        ),
    },
    {
        "titulo": "A tecnologia molda a arte",
        "imagem": ("tech3.jpg", "Pernalonga", 144, 87),
        "texto": (
            "Logo no começo do filme, a câmera sobe de um telhado em miniatura para um céu feito no "
            "computador, entra no planeta dos Nerdlucks e termina numa cena de animação clássica, em 2D. "
            "Tudo no que parece um único movimento de câmera."
        ),
    },
    {
        "titulo": "Ser verde",
        "imagem": ("tech4.jpg", "Michael contra os homens de verde", 115, 180),
        "texto": (
            "É quase impossível um ator olhar para um espaço vazio onde depois vai aparecer um pato "
            "falante. A solução: paredes verdes, chão verde e atores do grupo de improviso Groundlings "
            "vestidos de verde dos pés à cabeça, fazendo o papel dos personagens."
        ),
    },
    {
        "titulo": "Para Sherman Oaks e além",
        "imagem": ("tech5.jpg", "Michael com o Tune Squad", 180, 108),
        "texto": (
            "Além das equipes da Warner em Sherman Oaks (Califórnia) e em Londres, estúdios de animação do "
            "mundo todo participaram. Os desenhos eram escaneados, pintados no programa Animo e enviados "
            "por fibra ótica para a Cinesite."
        ),
    },
    {
        "titulo": "Na Cinesite",
        "imagem": ("tech6.jpg", "Michael e Pernalonga", 180, 109),
        "texto": (
            'Com o sistema Cineon, da Kodak, os artistas da Cinesite juntavam desenhos e filmagens. Em '
            'cada cena, uma "hero shot" definia o visual. Ela era aprovada por Ivan Reitman antes de ser '
            "aplicada às outras tomadas."
        ),
    },
    {
        "titulo": "Na quadra de basquete",
        "imagem": ("tech7.jpg", "Frajola e Vovó", 180, 109),
        "texto": (
            "Nos desenhos clássicos, a perspectiva de um movimento de câmera tinha que ser desenhada à mão, "
            "trabalho de artista e de matemático. Em <b>Space Jam</b>, as paredes e o piso do ginásio foram "
            "criados inteiramente no computador, o que permitiu os movimentos de câmera de Joe Pytka."
        ),
    },
    {
        "titulo": "Enchendo a arquibancada",
        "imagem": ("tech8.jpg", "Hortelino, Gaguinho e Eufrazino", 180, 108),
        "texto": (
            "A torcida do jogo tinha que ser toda de desenhos: 25 mil personagens! Como animar todos era "
            "impossível, a Cinesite duplicou personagens no computador e filmou pessoas reais fantasiadas, "
            'tratadas para parecerem "meio desenhadas".'
        ),
    },
]
