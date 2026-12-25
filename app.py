import os
import secrets

from flask import Flask, redirect, render_template, request, session, url_for

from jogo import JogoDaVelha

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"


def salvar(jogo):
    session["nivel"] = jogo.nivel
    session["casas"] = jogo.tabuleiro.casas


def carregar():
    if "casas" not in session:
        salvar(JogoDaVelha.novo("facil"))
    return JogoDaVelha(session["nivel"], session["casas"])


@app.get("/")
def inicio():
    jogo = carregar()
    placar = session.get("placar", {"X": 0, "O": 0, "empate": 0})
    return render_template("index.html", jogo=jogo, placar=placar,
                           linha=jogo.tabuleiro.linha_vencedora() or ())


@app.post("/jogar/<int:posicao>")
def jogar(posicao):
    jogo = carregar()
    if jogo.jogar(posicao):
        salvar(jogo)
        if jogo.tabuleiro.terminou():
            placar = session.get("placar", {"X": 0, "O": 0, "empate": 0})
            placar[jogo.tabuleiro.vencedor() or "empate"] += 1
            session["placar"] = placar
    return redirect(url_for("inicio"))


@app.post("/novo")
def novo():
    salvar(JogoDaVelha.novo(request.form.get("nivel", "facil")))
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
