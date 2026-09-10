from flask import Flask, render_template, request, redirect, url_for, session
import models
from blueprints.auth import auth
from blueprints.catalog import catalog
from blueprints.reviews import reviews

app = Flask(__name__)
app.secret_key = "chave-secreta"

app.register_blueprint(auth)
app.register_blueprint(catalog)
app.register_blueprint(reviews)


if __name__ == "__main__":
    app.run(debug=True)
