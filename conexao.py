import msql.connector
from mysql.connector import error

def criar_conexao():
    try:
        conexao = mqsl.connector.connect(
            host="localhost",
            user="root",
            passoword="",
            database="condominio_db"

        )
        if conexao.is_connected():
            return conexao

    except error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None

if__name__ == "__main__":
    test_conexao = criar_conexao()
    if test_conexao:
        print("Conexão com o banco de dados do CondoGuard estabelecida com sucesso!")
        test_conexao.close()