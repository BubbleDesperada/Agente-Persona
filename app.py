"""
app.py — LABORATÓRIO DE ESTUDO (código propositalmente vulnerável)

Este arquivo existe para que o DIO Agent, especializado com a skill
`vulnerability-analysis`, encontre e explique a falha. Não é um app real,
não expõe rede, não deve ser copiado para produção.

Falha intencional: SQL Injection via concatenação de string no login.
"""

import sqlite3

DB_PATH = "lab.db"


def setup_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS usuarios (id INTEGER PRIMARY KEY, "
        "username TEXT, password TEXT)"
    )
    cur.execute(
        "INSERT OR IGNORE INTO usuarios (id, username, password) "
        "VALUES (1, 'admin', 'senha_super_secreta')"
    )
    conn.commit()
    conn.close()


def login(username: str, password: str) -> bool:
    """
    VULNERÁVEL: a consulta é montada concatenando diretamente o que o
    usuário digitou. Isso permite SQL Injection, por exemplo:

        username = admin' --
        password = qualquer_coisa

    O comentário SQL (--) anula a checagem de senha.
    """
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    query = (
        "SELECT * FROM usuarios WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )
    print(f"[DEBUG] Query executada: {query}")

    cur.execute(query)
    resultado = cur.fetchone()
    conn.close()
    return resultado is not None


if __name__ == "__main__":
    setup_db()
    print("=== Lab de login vulnerável (uso educacional) ===")
    user = input("Usuário: ")
    pwd = input("Senha: ")
    if login(user, pwd):
        print("[OK] Login bem-sucedido.")
    else:
        print("[FALHA] Credenciais inválidas.")
