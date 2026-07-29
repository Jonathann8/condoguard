import mysql.connector
from mysql.connector import Error

def criar_conexao():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",  
            database="condominio_db"
        )
        if conexao.is_connected():
            return conexao

    except Error as e: 
        print(f"Erro ao conectar ao MySQL: {e}")
        return None

if __name__ == "__main__":
    test_conexao = criar_conexao()
    if test_conexao:
        print("Conexão com o banco de dados do CondoGuard estabelecida com sucesso!")
        test_conexao.close()