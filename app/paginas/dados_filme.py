"""Conteúdo repetitivo da página O Filme (Jam Central).

Os textos das Notas de Produção ficam no próprio template (filme.html): são texto
editorial, com fotos no meio dos parágrafos, e não se repetem. Aqui ficam as
listas que o template percorre com {% for %}: as 60 fotos e a equipe.
O campo "conhecido por" da equipe tem <i> e <b>, escritos pelo grupo (|safe).
"""

# Fotos de Bruce Talamon, em img/filme/fotos/. Cada aba: (id, título, [(arquivo, legenda)]).
FOTOS = [
    ('liveanim', 'Gente + Desenho', [
        ('liveanim1.jpg', "Pernalonga e Michael dividem uma garrafa d'água."),
        ('liveanim2.jpg', 'Pernalonga e Patolino andam escondidos pela casa de Michael Jordan.'),
        ('liveanim3.jpg', 'O Tune Squad avalia os adversários.'),
        ('liveanim4.jpg', 'Michael Jordan se recupera de uma pancada na cabeça, com um toque de animação clássica.'),
        ('liveanim5.jpg', 'Michael Jordan assiste, sem saída, a um discurso do Pernalonga.'),
        ('liveanim6.jpg', 'Pernalonga dá uma mãozinha aos filhos de Michael Jordan.'),
        ('liveanim7.jpg', 'Michael e o resto do Tune Squad encaram os adversários.'),
        ('liveanim8.jpg', 'Patolino faz um check-up rápido em Michael.'),
        ('liveanim9.jpg', 'A filha de Michael Jordan é acordada por intrusos animados.'),
        ('jordan6.jpg', 'Jordan corre pela quadra enquanto personagens animados e a torcida assistem ao jogo.'),
    ]),
    ('nba', 'Jogadores da NBA', [
        ('nba1.jpg', 'Os jogadores da NBA de Space Jam (da esquerda para a direita): Shawn Bradley, Charles Barkley, Patrick Ewing, Muggsy Bogues e Larry Johnson.'),
        ('nba2.jpg', 'Charles Barkley perde para umas crianças num jogo de rua.'),
        ('nba3.jpg', 'Os jogadores no hospital (da esquerda para a direita): Patrick Ewing, Larry Johnson, Shawn Bradley e Muggsy Bogues.'),
        ('nba4.jpg', 'Charles Barkley reza.'),
        ('nba5.jpg', 'Os jogadores da NBA de Space Jam: Larry Johnson, Patrick Ewing, Michael Jordan, Shawn Bradley, Charles Barkley e Muggsy Bogues (embaixo).'),
        ('nba6.jpg', 'Larry Bird dá a tacada inicial enquanto Michael Jordan, Bill Murray e Wayne Knight (como Stan) observam.'),
        ('nba7.jpg', 'Uma médium conduz uma sessão espírita com Patrick Ewing, Shawn Bradley, Muggsy Bogues e Larry Johnson.'),
        ('nba8.jpg', 'Jordan e Stan (Wayne Knight) se juntam a Charles Barkley, Patrick Ewing, Shawn Bradley, Muggsy Bogues e Larry Johnson.'),
        ('nba9.jpg', 'Larry Bird (à esquerda) e Bill Murray assistem a um jogo.'),
        ('jordan5.jpg', 'Michael Jordan parte para o arremesso.'),
    ]),
    ('tuneland', 'Terra dos Looney Tunes', [
        ('tuneland1.jpg', 'Pernalonga encolhido na sua cela.'),
        ('tuneland2.jpg', 'Patolino sai da banheira direto para o palco.'),
        ('tuneland3.jpg', 'Dr. Patolino tira todo mundo do caminho.'),
        ('tuneland4.jpg', 'Taz atrapalha a entrega do correio.'),
        ('tuneland5.jpg', 'Eufrazino enfrenta um Nerdluck.'),
        ('tuneland6.jpg', 'Pernalonga explica o seu ponto de vista.'),
        ('tuneland7.jpg', 'Os Looney Tunes mostram o placar.'),
        ('tuneland8.jpg', 'Pernalonga fala dentro de um ouvido.'),
        ('tuneland9.jpg', 'Dr. Patolino dá o seu selo de aprovação.'),
        ('jordan2.jpg', 'Jordan ganha uma lambida do seu cachorro.'),
    ]),
    ('tunesquad', 'Tune Squad', [
        ('tunesquad1.jpg', 'O Tune Squad e o seu jogador-técnico, Michael Jordan, se preparam para o jogo.'),
        ('tunesquad2.jpg', 'Gaguinho fica bravo.'),
        ('tunesquad3.jpg', 'Taz perde a compostura.'),
        ('tunesquad4.jpg', 'Patolino mostra que está com medo.'),
        ('tunesquad5.jpg', 'Marvin, o Marciano, é o juiz do jogo.'),
        ('tunesquad6.jpg', 'Sniffles é esmagado.'),
        ('tunesquad7.jpg', 'Eufrazino e Hortelino fazem mira.'),
        ('tunesquad8.jpg', 'Lola Bunny torce pelo time.'),
        ('tunesquad9.jpg', 'Piu-Piu morde a orelha do adversário Zilch.'),
        ('jordan3.jpg', 'Michael Jordan dá uma mãozinha na quadra.'),
    ]),
    ('monstars', 'Os Vilões', [
        ('monstar1.jpg', 'Void, o Monstar, se aquece para o jogo.'),
        ('monstar2.jpg', 'Zilch, o Monstar, leva um tomate merecido.'),
        ('monstar3.jpg', 'Void, Zilch e Null se juntam contra o Piu-Piu. Não se preocupe, tudo acaba bem.'),
        ('monstar4.jpg', 'Void, o Nerdluck, no palco.'),
        ('monstar5.jpg', 'Zilch, o Monstar, num momento tenso.'),
        ('monstar6.jpg', 'Null, o Monstar, se prepara para o jogo.'),
        ('monstar7.jpg', 'Swackhammer, o chefe dos Monstars, dá uma bronca antes do jogo.'),
        ('monstar8.jpg', 'Os Monstars (da esquerda para a direita): Null, Void, Bupkus e Zilch.'),
        ('monstar9.jpg', 'Bupkus sorri para a câmera.'),
        ('jordan1.jpg', 'Michael Jordan no banco de reservas do beisebol.'),
    ]),
    ('green', 'Tela Verde', [
        ('green1.jpg', 'Jordan dribla pela quadra de tela verde.'),
        ('green2.jpg', 'Jordan parte para a cesta numa cena de tela verde.'),
        ('green3.jpg', 'Jordan, com uniforme de beisebol, tira o boné.'),
        ('green4.jpg', 'Jordan joga contra homens vestidos de verde, que serão apagados na pós-produção e trocados por personagens animados.'),
        ('green5.jpg', 'Wayne Knight (Stan) e Michael Jordan diante da tela verde.'),
        ('green6.jpg', 'Jordan gravando cenas de tela verde.'),
        ('green7.jpg', 'Jordan joga contra homenzinhos verdes, que depois foram apagados e trocados por personagens animados.'),
        ('green8.jpg', 'Jordan reage a um personagem animado que não está ali de verdade.'),
        ('green9.jpg', 'Jordan sorri para um close diante da tela verde.'),
        ('jordan4.jpg', 'Michael Jordan e o seu carro.'),
    ]),
]

# Restante da equipe: (nome, função, "você talvez conheça por...")
EQUIPE = [
    ('Joe Medjuck', 'Produtor', 'Parceiro de longa data de Reitman; produziu <i>Beethoven</i> e <i>Beethoven 2</i>'),
    ('Daniel Goldberg', 'Produtor', 'Roteirista de <i>Almôndegas</i> e <i>Recrutas da Pesada</i>'),
    ('David Falk', 'Produtor executivo', 'Advogado e empresário de Michael Jordan'),
    ('Ken Ross', 'Produtor executivo', 'Criou a série de vídeos campeões de venda de Michael Jordan'),
    ('Geoffrey Kirkland', 'Design de produção', 'Indicado ao Oscar por <i>Os Eleitos</i>'),
    ('Michael Chapman', 'Diretor de fotografia', 'Indicado ao Oscar por <i>Touro Indomável</i> e <i>O Fugitivo</i>'),
    ('Sheldon Kahn', 'Montador e coprodutor', 'Indicado ao Oscar por <i>Um Estranho no Ninho</i> e <i>Entre Dois Amores</i>'),
    ('Gordon Webb', 'Coprodutor', 'Trabalhou em <i>Dave</i>, <i>Irmãos Gêmeos</i> e <i>Os Caça-Fantasmas II</i>'),
    ('Curtis Polk', 'Coprodutor', 'Negociou quatro dos cinco maiores contratos da NBA até 1996'),
    ('James Newton Howard', 'Música', 'Indicado ao Oscar por <i>O Príncipe das Marés</i> e <i>O Fugitivo</i>'),
    ('Bruce Smith', 'Codiretor de animação', 'Animador de <i>Uma Cilada para Roger Rabbit</i>'),
    ('Tony Cervone', 'Codiretor de animação', 'Animador de <i>Tiny Toon Adventures</i> e <i>Animaniacs</i>'),
    ('Ron Tippe', 'Produtor de animação', 'Produziu o curta do Mickey <i>Runaway Brain</i>, indicado ao Oscar'),
    ('Bill Perkins', 'Diretor de arte da animação', 'Diretor de arte de <i>Aladdin</i>'),
    ('Ed Jones', 'Efeitos visuais', 'Ganhou o Oscar por <i>Uma Cilada para Roger Rabbit</i>; fundou a Cinesite'),
]
