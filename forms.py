from wtforms import Form, StringField, IntegerField, DateField
from wtforms.validators import InputRequired

class ProdutoForm(Form):
    nome = StringField("Nome", validators=[InputRequired()])
    quantidade = IntegerField("Quantidade", validators=[InputRequired()])
    data_entrada = DateField("Data de Entrada", format='%Y-%m-%d')
    validade = DateField("Validade", format='%Y-%m-%d')
