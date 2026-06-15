from flask import Flask, render_template, request, redirect, url_for
import pymysql
import os
from dotenv import load_dotenv

# Carrega as senhas ocultas do arquivo .env
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

# Função que cria a ponte entre o seu código e o Railway
def conectar_banco():
    return pymysql.connect(
        host=os.getenv('DB_HOST'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME'),
        port=int(os.getenv('DB_PORT')),
        cursorclass=pymysql.cursors.DictCursor
    )

# ---------------------------------------------------
# ÁREA DAS ROTAS (PÁGINAS DO SITE)
# ---------------------------------------------------

# Rota principal (Tela de Login)
@app.route('/')
def home():
    return render_template('login.html')

# Rota de Cadastro (Apenas exibe a tela)
@app.route('/cadastro')
def cadastro():
    return render_template('cadastro.html')

# Rota que recebe os dados do cadastro e salva no banco
@app.route('/cadastrar', methods=['POST'])
def salvar_cadastro():
    nome = request.form.get('nome')
    email = request.form.get('email')
    senha = request.form.get('senha')
    
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()
        comando_sql = "INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)"
        cursor.execute(comando_sql, (nome, email, senha))
        conexao.commit()
        return f"<h1>Sucesso máximo, capitão! 🚀</h1><p>O usuário <b>{nome}</b> foi salvo com sucesso no Railway!</p><a href='/'>Voltar para o Login</a>"
    except Exception as erro:
        return f"<h1>Ops! Deu erro no cadastro:</h1><p>{erro}</p>"
    finally:
        conexao.close()

# Rota que valida o Login de verdade no banco de dados
@app.route('/login', methods=['POST'])
def validar_login():
    email = request.form.get('email')
    senha = request.form.get('senha')
    
    try:
        conexao = conectar_banco()
        cursor = conexao.cursor()
        
        # Procura por um usuário que tenha o mesmo email E a mesma senha
        comando_sql = "SELECT * FROM usuarios WHERE email = %s AND senha = %s"
        cursor.execute(comando_sql, (email, senha))
        
        # Busca o resultado
        usuario = cursor.fetchone()
        
        if usuario:
            # Se achou o usuário, abre a tela de Dashboard passando o nome dele
            return render_template('dashboard.html', nome=usuario['nome'])
        else:
            # Se não achou, avisa que os dados estão incorretos
            return "<h1>Erro de Autenticação ❌</h1><p>E-mail ou senha incorretos!</p><a href='/'>Tentar novamente</a>"
            
    except Exception as erro:
        return f"<h1>Ops! Deu erro no login:</h1><p>{erro}</p>"
    finally:
        conexao.close()

# ---------------------------------------------------

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)