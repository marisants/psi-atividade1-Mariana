from flask import Flask, render_template, request,redirect,url_for
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import models

app = Flask(__name__)

app.secret_key = 'pratica guiada 1'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/cadastro')
def cadastro():
    return "cadastrado"
