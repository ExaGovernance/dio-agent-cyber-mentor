"""
LABORATÓRIO - CÓDIGO PROPOSITALMENTE VULNERÁVEL.
Use apenas na sua máquina, para estudo. Não publique este app.

Rodar:  python lab/app.py
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'admin123')")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('maria', 'm4r1a!')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    cur = conn.cursor()
    # VULNERÁVEL: o texto digitado entra direto no comando SQL
    sql = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    print(f"[debug] SQL executado: {sql}")
    cur.execute(sql)
    return cur.fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    u = input("Usuário: ")
    s = input("Senha: ")
    if login(conn, u, s):
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha inválidos.")
