import sqlite3
from datetime import datetime
import pandas as pd


class Usuarios:
    def __init__(self):
        self.createdAt = datetime.now()

    with sqlite3.connect("data.db") as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS usuarios (id INTEGER PRIMARY KEY AUTOINCREMENT, login TEXT, senha TEXT)")
        conexao.commit()

    def insere_usuario(self, login, senha):
        with sqlite3.connect("data.db") as conexao:
            try:
                cursor = conexao.cursor()
                query = "INSERT INTO usuarios (login, senha) VALUES (?, ?)"
                cursor.execute(query, (login, senha))
                print(f"Usuário {login} inserido com sucesso!")
                conexao.commit()
            except Exception as e:
                print("Falha ao inserir usuário no banco de dados: ", e)

    def checa_login(self, login):
        with sqlite3.connect("data.db") as conexao:
            try:
                resposta = pd.read_sql_query(
                    "SELECT * FROM usuarios WHERE login = ?", conexao, params=[login])
                if len(resposta) == 0:
                    return True
                else:
                    return False
            except Exception as e:
                print("Não foi possível checar login", e)


# menu principal
while True:
    print("------------ MENU ------------")
    print("1 - para criar um usuário novo.")
    print("2 - para login")
    print("3 - para sair")
    print("4 - Mostrar usuários cadastrados")

    resposta = input("Digite a opção desejada: ")
    if resposta == "1":
        print("Criando usuário...")
        login = input("Insira login desejado: ")
        usuario = Usuarios()
        if usuario.checa_login(login):
            senha = input("Digite a senha desejada: ")
            print("Inserindo usuário...")
            usuario.insere_usuario(login, senha)
        else:
            print("Usuário já existe")

    elif resposta == "2":
        print("Fazendo login...")
        exit()

    elif resposta == "3":
        print("Saindo...")
        exit()

    elif resposta == "4":
        with sqlite3.connect("data.db") as conexao:
            df = pd.read_sql_query("SELECT * FROM usuarios", conexao)
            print(df)

    else:
        print("Opção inválida. Tente novamente.")
