from app.extensions import db
from app.tempo import agora


class Pergunta(db.Model):
    """Uma pergunta do quiz. A resposta certa fica no banco, longe do navegador."""

    __tablename__ = "perguntas"

    id = db.Column(db.Integer, primary_key=True)
    ordem = db.Column(db.Integer, unique=True, nullable=False)
    enunciado = db.Column(db.Text, nullable=False)
    explicacao = db.Column(db.Text, nullable=False)    # mostrada na página de resultado

    alternativas = db.relationship(
        "Alternativa", backref="pergunta", order_by="Alternativa.id", cascade="all, delete-orphan"
    )

    @property
    def correta(self):
        """A alternativa certa desta pergunta."""
        return next(a for a in self.alternativas if a.correta)


class Alternativa(db.Model):
    """Uma das opções de resposta de uma pergunta."""

    __tablename__ = "alternativas"

    id = db.Column(db.Integer, primary_key=True)
    pergunta_id = db.Column(db.Integer, db.ForeignKey("perguntas.id"), nullable=False, index=True)
    texto = db.Column(db.String(200), nullable=False)
    correta = db.Column(db.Boolean, nullable=False, default=False)


class ResultadoQuiz(db.Model):
    """Uma tentativa de quiz: quem jogou, quantas acertou e o que respondeu."""

    __tablename__ = "resultados_quiz"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(40), nullable=False)
    acertos = db.Column(db.Integer, nullable=False, index=True)   # o ranking ordena por aqui
    total = db.Column(db.Integer, nullable=False)
    # {id da pergunta: id da alternativa escolhida}, para mostrar a correção depois
    respostas = db.Column(db.JSON, nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False, default=agora)
