from flask import Flask, render_template
from banco import criar_tabelas

app = Flask(__name__)

criar_tabelas()


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/admin")
def admin():
    return render_template("admin.html")


if __name__ == "__main__":
    app.run(debug=True)