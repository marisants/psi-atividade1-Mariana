from flask import Flask, render_template, request,redirect,url_for
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from models import livros, buscar_livro, resenhas, resenhas_do_livro

app = Flask(__name__)

app.secret_key = 'pratica guiada 1'

@app.route('/')
def index():
    return render_template('index.html', livros = livros)

@app.route('/detalhar/<int:livro_id>')
def detalhar(livro_id):
    livro = buscar_livro(livro_id)
    resenhas = resenhas_do_livro(livro_id)
    if livro is None:
        return'livro n encontrado'
    return render_template('detalhar.html', livro = livro, resenhas = resenhas)



##@app.route('/cadastro')
#def cadastro():
#    return "cadastrado"
