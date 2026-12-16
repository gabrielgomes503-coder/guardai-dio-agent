"""
app.py — EXEMPLO VULNERÁVEL (uso só em laboratório / estudo)

Login simples com SQL Injection (CWE-89). A consulta é montada
CONCATENANDO o que o usuário digita, então a entrada vira parte do
comando SQL. Este arquivo existe para ser ANALISADO pelo GuardAI
(skill de análise de vulnerabilidades) e depois corrigido.

NÃO use este padrão em código real.
"""

import sqlite3


def criar_banco_demo():
    """Cria um banco de teste em memória com um usuário."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE usuarios (id INTEGER, usuario TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES (1, 'admin', 'senhaForte123')")
    conexao.commit()
    return conexao


def login(conexao, usuario, senha):
    cursor = conexao.cursor()

    # >>> FALHA: a entrada do usuário é concatenada direto na query.
    # Digitando  ' OR '1'='1  no usuário, a condição vira sempre verdadeira
    # e o login passa sem a senha correta.
    query = (
        "SELECT * FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    print(f"[debug] query executada: {query}")

    cursor.execute(query)
    return cursor.fetchone() is not None


if __name__ == "__main__":
    conexao = criar_banco_demo()

    # Login legítimo
    print("Login correto:", login(conexao, "admin", "senhaForte123"))

    # Ataque de SQL Injection: entra sem saber a senha
    print("Login com injection:", login(conexao, "admin' OR '1'='1", "qualquer"))
