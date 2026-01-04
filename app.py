from flask import Flask, render_template, redirect, request
from database import db
from models import Produto
from forms import ProdutoForm
from utils import is_proximo_vencimento

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///estoque.db"
app.config["SECRET_KEY"] = "dev"

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def index():
    produtos = Produto.query.order_by(Produto.validade).all()
    alertas = [p for p in produtos if is_proximo_vencimento(p.validade)]
    return render_template("index.html", produtos=produtos, alertas=alertas)


@app.route("/novo", methods=["GET", "POST"])
def novo_produto():
    form = ProdutoForm(request.form)
    if request.method == "POST" and form.validate():
        produto = Produto(
            nome=form.nome.data,
            quantidade=form.quantidade.data,
            data_entrada=form.data_entrada.data,
            validade=form.validade.data
        )
        db.session.add(produto)
        db.session.commit()
        return redirect("/")
    return render_template("novo_produto.html", form=form)


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar_produto(id):
    produto = Produto.query.get(id)
    form = ProdutoForm(request.form, obj=produto)
    if request.method == "POST" and form.validate():
            form.populate_obj(produto)
            db.session.commit()
            return redirect("/")
    return render_template("editar_produto.html", form=form, produto=produto)


@app.route("/excluir/<int:id>")
def excluir_produto(id):
    produto = Produto.query.get(id)
    db.session.delete(produto)
    db.session.commit()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
