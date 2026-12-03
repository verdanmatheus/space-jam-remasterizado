from flask_wtf import FlaskForm
from wtforms import RadioField, StringField
from wtforms.validators import InputRequired, Length


def criar_quiz_form(perguntas):
    """Monta o formulário do quiz a partir das perguntas que estão no banco.

    Cada pergunta vira um campo "pergunta_<id>" com as alternativas como
    opções. Assim, trocar ou acrescentar perguntas não exige mexer no código.
    """

    class QuizForm(FlaskForm):
        nome = StringField(
            "Seu nome",
            validators=[
                InputRequired("Escreva o seu nome."),
                Length(min=2, max=40, message="O nome deve ter de 2 a 40 letras."),
            ],
        )

    for pergunta in perguntas:
        campo = RadioField(
            pergunta.enunciado,
            choices=[(str(a.id), a.texto) for a in pergunta.alternativas],
            validators=[InputRequired("Escolha uma resposta.")],
            # A conferência de cada resposta é feita na rota. Assim, uma pergunta
            # sem resposta mostra só a nossa mensagem, e não "Not a valid choice".
            validate_choice=False,
        )
        setattr(QuizForm, f"pergunta_{pergunta.id}", campo)

    return QuizForm
