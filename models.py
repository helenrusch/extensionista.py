from database import db
from datetime import datetime

class Produto(db.Model):
    __tablename__ = "produtos"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    data_entrada = db.Column(db.Date, nullable=False)
    validade = db.Column(db.Date, nullable=False)

    def dias_para_vencer(self):
        return (self.validade - datetime.now().date()).days
