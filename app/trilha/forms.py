from flask_wtf import FlaskForm
from wtforms import SelectField
from wtforms.validators import InputRequired


class VotoForm(FlaskForm):
    # As opções (as músicas do banco) são colocadas pela rota, em montar_form()
    musica = SelectField(
        "Qual é a sua música favorita?",
        validators=[InputRequired("Escolha uma música.")],
    )
