"""
app_corrigido.py — versão corrigida do lab (consulta parametrizada)

Mesma funcionalidade de app.py, mas sem concatenação de string na query.
O driver sqlite3 trata username/password como DADOS, nunca como parte
do comando SQL, o que neutraliza o SQL Injection.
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
    CORRIGIDO: usa placeholders (?) e passa os valores separadamente.
    O mesmo payload 'admin' -- não tem mais efeito nenhum aqui.
    """
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
    cur.execute(query, (username, password))
    resultado = cur.fetchone()
    conn.close()
    return resultado is not None


if __name__ == "__main__":
    setup_db()
    print("=== Lab de login corrigido (consulta parametrizada) ===")
    user = input("Usuário: ")
    pwd = input("Senha: ")
    if login(user, pwd):
        print("[OK] Login bem-sucedido.")
    else:
        print("[FALHA] Credenciais inválidas.")
