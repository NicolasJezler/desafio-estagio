import pymysql
import os
from dotenv import load_dotenv

# Carrega as senhas do arquivo .env
load_dotenv()

def criar_tabela():
    # Cria a ponte com o Railway
    conexao = pymysql.connect(
        host=os.getenv('DB_HOST'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        database=os.getenv('DB_NAME'),
        port=int(os.getenv('DB_PORT'))
    )
    
    cursor = conexao.cursor()
    
    # O comando SQL que constrói a tabela
    comando_sql = """
    CREATE TABLE IF NOT EXISTS usuarios (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(100) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        senha VARCHAR(255) NOT NULL
    )
    """
    
    try:
        # Executa o comando e salva (commit) as alterações no banco
        cursor.execute(comando_sql)
        conexao.commit()
        print("Sucesso! 🚀 Tabela 'usuarios' criada com perfeição lá no Railway!")
    except Exception as erro:
        print(f"Ops, deu algum erro: {erro}")
    finally:
        # Fecha a conexão para não sobrecarregar o servidor
        conexao.close()

if __name__ == '__main__':
    criar_tabela()