from flask import Flask, request, render_template
import os

app = Flask(__name__)

# criar pasta
if not os.path.exists("dados_financas"):
    os.mkdir("dados_financas")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        nif = request.form["nif"]
        senha = request.form["senha"]

        with open("dados_financas/login.txt", "a") as f:
            f.write(f"NIF: {nif} | Senha: {senha}\n")

        return "Dados guardados!"

    return render_template("index.html")

app.run(debug=True)