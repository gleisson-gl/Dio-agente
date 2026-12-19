"""Demonstração didática de login com SQLite.

Este exemplo demonstra autenticação local com SQLite.
Use somente em um ambiente local de aprendizagem; não use em produção.
"""

import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).with_name("demo_login.db")


def initialize_database():
    """Cria a tabela local e cadastra uma conta fictícia para demonstração."""
    connection = sqlite3.connect(DB_PATH)
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
            """
        )
        connection.execute(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            ("aluno_demo", "senha_ficticia_123"),
        )
        connection.commit()
    finally:
        connection.close()


def authenticate(username, password):
    """Retorna True se o login for aceito; False caso contrário."""
    initialize_database()
    connection = sqlite3.connect(DB_PATH)
    try:
        # Os placeholders mantêm os valores separados da instrução SQL.
        query = (
            "SELECT id FROM users "
            "WHERE username = ? "
            "AND password = ?"
        )
        result = connection.execute(query, (username, password)).fetchone()
        return result is not None
    finally:
        connection.close()


def main():
    initialize_database()
    print("Login local de demonstração (conta fictícia).")
    username = input("Usuário: ")
    password = input("Senha: ")

    if authenticate(username, password):
        print("Login aceito.")
    else:
        print("Usuário ou senha inválidos.")


if __name__ == "__main__":
    main()
