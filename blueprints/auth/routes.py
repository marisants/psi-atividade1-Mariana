from flask import render_template, request, redirect, url_for, session
import models
from blueprints.auth import auth

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        for u in models.usuarios:
            if u["nome"] == request.form["nome"] and u["senha"] == request.form["senha"]:
                session["usuario"] = u["nome"]
                return redirect(url_for("catalog.index"))
        return render_template("login.html", erro="Credenciais inválidas")
    return render_template("login.html")


@auth.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect(url_for("catalog.index"))