# Calculadora de juros compostos
# Criar Interace Web e usar o flask como backend

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    montante = None

    if request.method == "POST":
        principal = float(request.form["principal"])
        taxa = float(request.form["taxa"])
        tempo = float(request.form["tempo"])

        montante = principal * (1 + taxa / 100) ** tempo

    return render_template("index.html", montante=montante)

if __name__ == "__main__":
    app.run(debug=True)