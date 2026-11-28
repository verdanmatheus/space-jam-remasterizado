from app.extensions import db


class Personagem(db.Model):
    """Um Looney Tune do Elenco. Tem uma ficha no Elenco e pode ser o favorito de um recado do mural."""

    __tablename__ = "personagens"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(40), unique=True, nullable=False)     # âncora da ficha: /elenco#pernalonga
    nome = db.Column(db.String(60), nullable=False)                  # nome no Brasil: Pernalonga
    nome_original = db.Column(db.String(60), nullable=False)         # Bugs Bunny
    subtitulo = db.Column(db.String(80), nullable=False)             # "No Brasil: Pernalonga"
    biografia = db.Column(db.Text, nullable=False)                   # HTML simples (<i>, <b>) escrito pelo grupo
    ordem = db.Column(db.Integer, nullable=False)

    # Imagens: o banco guarda só o caminho dentro de static/. Largura e altura
    # mantêm o tamanho na tela quando a imagem é trocada por uma versão ampliada.
    imagem = db.Column(db.String(120), nullable=False)
    imagem_largura = db.Column(db.Integer, nullable=False)
    imagem_altura = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<Personagem {self.slug}>"
