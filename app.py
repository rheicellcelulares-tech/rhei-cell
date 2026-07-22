from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/sobre")
def sobre():
    return render_template("sobre.html")


@app.route("/servicos")
def servicos():
    return render_template("servicos.html")


@app.route("/contato")
def contato():
    return render_template("contato.html")


@app.route("/painel")
def painel():
    return render_template("painel.html")


@app.route("/acessorios")
def acessorios():
    return render_template("acessorios.html")


if __name__ == "__main__":
    app.run(debug=True)

