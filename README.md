1- na esrutura do meu código as camadas estão definidas em:
    - Model: models.py
    - Controller: app.py
    - View: dentro da pasta templates com os arquivos html
caso a lógica desses acessos fossem escritas direto nas rotas e fosse preciso fazer uma refatoração isso se tornaria mais difícil visto que na maioria das refatorações precisamos apenas rever uma dessas camadas. Assim essa divisão serve para organização do código e otimização do trabalho e tempo.

2- usamos url_for para deixar a aplicação mais dinâmica e garantir que possamos navegar pelas rotas evitando a circularidade do código.
com o url_for conseguimos linkar as rotas entre si redirecionando de uma rota pra outra e não de uma página html pra outra, o que seria muito estático.

3- o banco de dados. Para realizar qualquer requisição dentro da aplicação que envolva dados, precisamos verificar o banco para garantir login, por exemplo. Para as resenhas (cadastrar uma resenha) precisa-se que o usuário esteja logado, para garantir isso verificamos no banco se existe usuario na session, também é necessário identificar em qual livro o usuário deseja fazer a resenha, dessa forma é necessária mais uma consulta no banco.