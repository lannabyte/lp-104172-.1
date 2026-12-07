#INSTALAR UM PROGRAMA NO TERMINAL
# pip install flask

from flask import Flask, render_template

# CRIA UMA VARIAVEL (app) COM AS FUNCINALIDADES DO FLASK.
app = Flask(__name__)

# FUNCAO PARA CHAMAR O ARQUIVO PRINCIPAL (index.html).
@app.route('/')
def index():
    return render_template('index.html')

# O ENDEREÇO DO SITE MUDOU PARA 127.0.0.1:5000/sobre
@app.route('/sobre')
def sobre():
    # CARREGA A PAGINA
    return render_template('sobre.html')

@app.route('/servicos')
def servicos():
    # CARREGA A PAGINA
    return render_template('servicos.html')

#FUNCAO PARA EXECUTAR O ARQUIVO PYTHON (app.py).
if __name__ == '__main__':
    app.run(debug=True)

