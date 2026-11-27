"""Laboratório local de autenticação. Rode com: python lab/app.py."""
import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing
from getpass import getpass

ITERACOES = 600_000
SALT_FICTICIO = secrets.token_bytes(16)


def derivar_hash(senha, salt):
    return hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, ITERACOES)


def login(conn, usuario, senha):
    linha = conn.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()

    # Faz o mesmo trabalho de hash mesmo se a conta não existir.
    salt, esperado = linha if linha is not None else (SALT_FICTICIO, bytes(32))
    confere = hmac.compare_digest(derivar_hash(senha, salt), esperado)
    return linha is not None and confere


def main():
    usuario = input("Crie um usuário de teste: ")
    senha = getpass("Crie uma senha de teste: ")
    if not usuario.strip() or not senha:
        print("Usuário e senha são obrigatórios.")
        return

    salt = secrets.token_bytes(16)
    with closing(sqlite3.connect(":memory:")) as conn:
        conn.execute(
            "CREATE TABLE usuarios (usuario TEXT PRIMARY KEY NOT NULL, "
            "salt BLOB NOT NULL, senha_hash BLOB NOT NULL)"
        )
        conn.execute(
            "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
            (usuario, salt, derivar_hash(senha, salt)),
        )
        conn.commit()
        del senha

        if login(conn, input("Usuário: "), getpass("Senha: ")):
            print("Login realizado com sucesso!")
        else:
            print("Usuário ou senha inválidos.")


if __name__ == "__main__":
    main()
