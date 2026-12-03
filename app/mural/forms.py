from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, TextAreaField
from wtforms.validators import InputRequired, Length


class RecadoForm(FlaskForm):
    nome = StringField(
        "Seu nome",
        validators=[
            InputRequired("Escreva o seu nome."),
            Length(min=2, max=40, message="O nome deve ter de 2 a 40 letras."),
        ],
    )
    # As opções (os Looney Tunes do banco) são colocadas pela rota
    personagem = SelectField(
        "Seu Looney Tune favorito",
        validators=[InputRequired("Escolha um personagem.")],
    )
    mensagem = TextAreaField(
        "Seu recado",
        validators=[
            InputRequired("Escreva o seu recado."),
            Length(min=3, max=500, message="O recado deve ter de 3 a 500 letras."),
        ],
    )
