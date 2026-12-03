# Space Jam (1996) Remasterizado

Aplicação web em **Flask** feita como trabalho em grupo de Introdução ao Desenvolvimento Web (Trabalho 2). Ela transforma o site do Trabalho 1, uma versão remasterizada do site oficial do filme *Space Jam* ([spacejam.com/1996](https://www.spacejam.com/1996/)), numa aplicação com banco de dados: o visitante joga o quiz valendo ranking, vota na música favorita da trilha sonora e deixa recados no Mural dos Fãs.

- **Aplicação em execução:** _[colar o link do PythonAnywhere]_
- **Código:** _[colar o link do GitHub]_

## 1. Grupo

**Nome do grupo:** _[preencher]_

| | Integrante | Parte do trabalho | Models | Forms | Rotas |
|---|---|---|---|---|---|
| P1 | _[nome]_ | Base do app, layout, menu, log, 404/500 e publicação no PythonAnywhere | `Personagem` (só a tabela) | | `/` |
| P2 | _[nome]_ | Elenco: fichas dos Looney Tunes (do banco), com quantos fãs escolheram cada um | | | `/elenco` |
| P3 | _[nome]_ | Jogos: quiz com ranking e Match the Monstars | `Pergunta`, `Alternativa`, `ResultadoQuiz` | `QuizForm` | `/jogos`, `/jogos/quiz`, `/jogos/quiz/resultado/<id>`, `/jogos/ranking` |
| P4 | _[nome]_ | Trilha Sonora (votação) e Bastidores | `Musica`, `Voto` | `VotoForm` | `/trilha`, `/trilha/votar`, `/bastidores` |
| P5 | _[nome]_ | Mural dos Fãs, página do Filme e README | `Recado` | `RecadoForm` | `/mural`, `/filme` |

O model `Personagem` foi criado na base (P1) porque duas áreas dependem dele: o Elenco (P2) guarda os dados e as páginas, e o Mural (P5) aponta para ele.

Cada pessoa escreveu, na seção 4, o guia do usuário da sua parte.

## 2. O que a aplicação tem

| Requisito do enunciado | No projeto |
|---|---|
| Flask e Jinja2 | `base.html` com blocos, `include`, macros, laços e filtros |
| Flask-WTF | 3 formulários, com validação e proteção CSRF |
| SQLAlchemy | 7 models e 3 relações de um para muitos |
| python-dotenv | `.env` com a chave secreta, o banco e o nível do log |
| 5 rotas, no mínimo | 11 rotas, mais as páginas de erro 404 e 500 |
| 3 models, no mínimo | 7 models |
| 2 forms, no mínimo | 3 forms |
| Log para debug | `logs/spacejam.log` |

### Rotas

| Rota | Métodos | O que faz |
|---|---|---|
| `/` | GET | Início: planetas em órbita e "Comece por aqui" |
| `/filme` | GET | Notas de produção, cineastas, trailer e 60 fotos |
| `/bastidores` | GET | Criação dos personagens, esboços, imagens do set e notas técnicas |
| `/elenco` | GET | Looney Tunes (do banco, com a biografia e quantos fãs escolheram cada um), jogadores, atores e vilões |
| `/jogos` | GET | Match the Monstars, dicas e livro de colorir |
| `/jogos/quiz` | GET, POST | Formulário do quiz. Corrige no servidor e salva o resultado |
| `/jogos/quiz/resultado/<id>` | GET | Resultado de uma tentativa, com a correção de cada pergunta |
| `/jogos/ranking` | GET | Os 10 melhores resultados |
| `/trilha` | GET | Músicas, votação, artistas e frases do filme |
| `/trilha/votar` | POST | Registra o voto e volta para a Trilha |
| `/mural` | GET, POST | Recados dos fãs: formulário e lista com 10 por página, e o álbum "Coisas Legais para Ver" |

### Models

| Model | Tabela | O que guarda | Relação |
|---|---|---|---|
| `Personagem` | `personagens` | Os 7 Looney Tunes: nomes, biografia e imagens | |
| `Pergunta` | `perguntas` | As 6 perguntas do quiz e a explicação de cada resposta | `pergunta.alternativas` |
| `Alternativa` | `alternativas` | As 4 opções de cada pergunta e qual é a certa | `alternativa.pergunta` |
| `ResultadoQuiz` | `resultados_quiz` | Nome, acertos, total, data e o que foi respondido | |
| `Musica` | `musicas` | As 13 faixas da trilha sonora | `musica.votos` |
| `Voto` | `votos` | Um voto numa música, com a data | `voto.musica` |
| `Recado` | `recados` | Nome, mensagem, data e o personagem favorito | `recado.personagem` |

### Forms

| Form | Campos | Validação |
|---|---|---|
| `QuizForm` | Nome e uma resposta por pergunta | Nome de 2 a 40 letras e todas as perguntas respondidas. É montado a partir das perguntas do banco |
| `VotoForm` | Música | Escolha obrigatória entre as músicas do banco. Um voto por visitante |
| `RecadoForm` | Nome, personagem favorito e mensagem | Nome de 2 a 40 letras, personagem do banco e mensagem de 3 a 500 letras |

### O que está no banco e o que não está

- **Vai para o banco** o que o visitante cria (resultados do quiz, votos, recados) e o que esses registros apontam (personagens, perguntas, músicas).
- **Fica em arquivos `dados.py`** o conteúdo fixo: jogadores, atores, vilões, fotos, dicas, frases do filme. O template percorre essas listas com `{% for %}`.

## 3. Organização da aplicação

```
space-jam-remasterizado/
├── app/
│   ├── __init__.py        create_app(): config, banco, log, blueprints, páginas de erro
│   ├── extensions.py      db = SQLAlchemy()
│   ├── navegacao.py       a lista que gera o menu do topo e o mapa do rodapé
│   ├── commands.py        comandos: flask criar-banco e flask popular (chama o popular() do dados.py de cada área)
│   ├── tempo.py           datas: o banco guarda em UTC; os filtros data e data_hora mostram em Brasília
│   ├── paginas/           Início, O Filme e Bastidores
│   │   ├── routes.py, filme.py, bastidores.py     uma rota por módulo
│   │   └── dados_filme.py, dados_bastidores.py    fotos, equipe, esboços e notas técnicas
│   ├── elenco/            Elenco
│   │   ├── routes.py      /elenco, com a contagem de fãs de cada Looney Tune
│   │   ├── models.py      Personagem
│   │   └── dados.py       Looney Tunes (vão para o banco), jogadores, atores e vilões
│   ├── jogos/             Jogos
│   │   ├── routes.py      /jogos, quiz, resultado e ranking
│   │   ├── models.py      Pergunta, Alternativa, ResultadoQuiz
│   │   ├── forms.py       QuizForm, montado a partir das perguntas
│   │   └── dados.py       perguntas (vão para o banco), dicas e desenhos
│   ├── trilha/            Trilha Sonora
│   │   ├── routes.py      /trilha e /trilha/votar
│   │   ├── models.py      Musica, Voto
│   │   ├── forms.py       VotoForm
│   │   └── dados.py       músicas (vão para o banco), artistas e frases do filme
│   ├── mural/             Mural dos Fãs
│   │   ├── routes.py      /mural, com paginação
│   │   ├── models.py      Recado
│   │   ├── forms.py       RecadoForm
│   │   └── dados.py       legendas do álbum de fotos e recados de exemplo
│   ├── templates/
│   │   ├── base.html      estrutura de todas as páginas (blocos: titulo, tema, capa, conteudo, scripts...)
│   │   ├── componentes/   menu, rodapé, lightbox, mensagens e macros (foto, imagem, campo de formulário)
│   │   ├── paginas/ elenco/ jogos/ trilha/ mural/   uma pasta por área
│   │   └── erros/         404 e 500
│   └── static/
│       ├── css/           style.css (o visual comum) e um CSS por área: inicio, filme, elenco, bastidores, trilha, jogos, mural
│       ├── js/            script.js (todas as páginas), jogos.js (Match the Monstars)
│       ├── img/           imagens, uma pasta por área (origem-das-imagens.txt diz de onde veio cada uma)
│       └── audio/         as 15 frases do filme (.wav do site de 1996)
├── instance/spacejam.db   banco SQLite, criado pelo comando (fora do Git)
├── logs/spacejam.log      log da aplicação (fora do Git)
├── config.py              lê o .env
├── wsgi.py                ponto de entrada, no PC e no PythonAnywhere
├── requirements.txt       dependências
├── .env.example           modelo do .env, sem segredos
└── .gitignore
```

### Como o código se organiza

- Cada área do site é um *blueprint* (uma pasta em `app/`) com as suas rotas, models e forms. O `create_app()` registra todos.
- O menu é definido uma vez, em `navegacao.py`. O `menu.html` e o `rodape.html` são montados a partir dessa lista, e o item da página atual é marcado pela rota. Para mudar um item do menu, mude só `navegacao.py`.
- `base.html` define a estrutura. Cada página só preenche os blocos que mudam (título, tema de cores, capa, conteúdo).
- Caminhos de arquivos estáticos sempre passam por `url_for('static', filename=...)`. O JavaScript recebe o caminho pelo HTML, num atributo `data-`.
- O texto escrito pelo grupo (com `<i>` e `<b>`) é mostrado com `|safe`. **Texto de visitante nunca**: nomes e mensagens passam pelo escape automático do Jinja.
- O comando `flask popular` descobre sozinho a função `popular()` do `dados.py` de cada área: não há lista para editar.
- Todo POST válido termina em `redirect` com uma mensagem `flash`. Recarregar a página não reenvia o formulário.
- O banco guarda só o nome do arquivo das imagens. A imagem fica em `static/img/`.
- O banco guarda as datas em UTC. Os filtros `data` e `data_hora` (app/tempo.py) mostram no horário de Brasília.
- As colunas usadas para buscar e ordenar (as chaves estrangeiras, a data dos recados e os acertos do ranking) têm índice (`index=True`).
- Cada área tem o seu CSS (`static/css/<área>.css`), carregado só nas páginas dela. O `style.css` tem o que é comum a todas.

### Log

O log vai para `logs/spacejam.log` (e para o terminal), com data, nível, módulo e mensagem. O arquivo é trocado ao passar de 1 MB, guardando os 3 anteriores. O nível vem do `.env` (`LOG_LEVEL`).

| Nível | O que registra |
|---|---|
| DEBUG | Cada requisição (método, caminho e status) e formulários inválidos, com os erros |
| INFO | App iniciado, banco populado, quiz salvo, voto registrado e recado publicado |
| WARNING | Página não encontrada (404) e voto repetido |
| ERROR | Erro 500, com o traceback |

## 4. Guia do usuário

**Menu e rodapé.** O menu do topo tem um drop-down para cada área e leva direto às seções. No celular ele vira o botão "hambúrguer". O rodapé tem o mapa do site.

**Início (P1).** Clique num planeta para explorar uma área. Os cards de "Comece por aqui" levam ao trailer, ao quiz, ao Match the Monstars, à votação, ao Mural e às fotos. _[P1: complementar]_

**O Filme (P5).** Leia as notas de produção, trocando de aba. Veja os cineastas e a equipe completa (botão "Ver a equipe completa"), assista ao trailer e clique numa das 60 fotos para ampliar. _[P5: complementar]_

**Elenco (P2).** Cada Looney Tune tem uma ficha com a biografia inteira e quantos fãs o escolheram como favorito no Mural. Mais abaixo estão os jogadores da NBA, os atores e os vilões. _[P2: complementar]_

**Bastidores (P4).** Escolha um Nerdluck para ver os esboços, uma sequência da animação (os passos aparecem numerados) e clique em qualquer imagem para ampliar. As imagens do set buscam vídeos no YouTube. _[P4: complementar]_

**Trilha Sonora (P4).** A tabela mostra as 13 músicas. Em "Vote na Sua Música Favorita", escolha uma música e clique em "Votar": o placar mostra os votos e a porcentagem de cada uma. Cada visitante vota uma vez. Nas "Frases do Filme", clique no botão ▶ para ouvir e clique de novo para parar. _[P4: complementar]_

**Jogos (P3).**
- *Quiz:* clique em "Jogar o quiz", escreva o seu nome, responda às 6 perguntas e clique em "Ver o resultado". A página seguinte mostra quantas você acertou e a correção de cada pergunta. Se algum campo ficar em branco, o formulário avisa o que falta.
- *Ranking:* mostra os 10 melhores. Em caso de empate, vence quem jogou primeiro.
- *Match the Monstars:* descubra em qual Monstar cada Nerdluck se transforma. Acertou, aparece a animação.
- *Livro de colorir:* escolha a semana, clique em "Imprimir" no desenho.

_[P3: complementar]_

**Mural dos Fãs (P5).** Escreva o nome, escolha o seu Looney Tune favorito, digite o recado (até 500 letras) e clique em "Publicar". O recado aparece no alto da lista. Os recados ficam 10 por página. No fim da página está o álbum "Coisas Legais para Ver": clique numa foto para ampliar. _[P5: complementar]_

## 5. Como executar no seu computador

Precisa do Python 3.11 ou mais novo (testado com o 3.14).

```bash
# 1. Ambiente virtual e dependências
python -m venv venv
venv\Scripts\activate          # Windows. No Mac/Linux: source venv/bin/activate
pip install -r requirements.txt

# 2. Configuração: copie o modelo e troque a SECRET_KEY
copy .env.example .env         # Mac/Linux: cp .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"      # cole o resultado no .env

# 3. Banco de dados e conteúdo
flask --app wsgi criar-banco
flask --app wsgi popular

# 4. Rodar
flask --app wsgi run --debug
```

Abra http://127.0.0.1:5000. O comando `popular` pode ser repetido quantas vezes for preciso: atualiza o conteúdo fixo e nunca apaga resultados, votos ou recados. Se o Mural, o Ranking ou o placar da Trilha estiverem vazios, ele grava alguns exemplos, para as páginas não abrirem zeradas (os exemplos só entram em tabela vazia). Se você mudar a estrutura de um model, apague `instance/spacejam.db` e rode os dois comandos de novo.

## 6. Publicar no PythonAnywhere

1. Num console Bash: `git clone <link do GitHub>` e `cd space-jam-remasterizado`.
2. Crie o ambiente virtual e instale: `mkvirtualenv spacejam --python=python3.11` (use uma versão que a conta ofereça) e `pip install -r requirements.txt`.
3. Crie o `.env` no servidor (`nano .env`) com uma `SECRET_KEY` nova, `DATABASE_URL=sqlite:///spacejam.db` e `LOG_LEVEL=INFO`.
4. Com o ambiente ativo, na pasta do projeto: `flask --app wsgi criar-banco` e `flask --app wsgi popular`.
5. Na aba **Web**: *Add a new web app*, *Manual configuration*, a mesma versão do Python.
6. Em *Virtualenv*, o caminho do ambiente (`/home/<usuário>/.virtualenvs/spacejam`).
7. Em *Static files*: URL `/static/` e diretório `/home/<usuário>/space-jam-remasterizado/app/static`.
8. No arquivo WSGI (link na aba Web), troque o conteúdo por:
   ```python
   import sys

   caminho = "/home/<usuário>/space-jam-remasterizado"
   if caminho not in sys.path:
       sys.path.insert(0, caminho)

   from wsgi import app as application
   ```
9. Clique em **Reload**. Para atualizar depois: `git pull` no console e **Reload**.

## 7. Direitos autorais

SPACE JAM, personagens, nomes, imagens, sons e elementos relacionados são marcas registradas da Warner Bros. © 1996. Trabalho acadêmico, sem fins comerciais.
