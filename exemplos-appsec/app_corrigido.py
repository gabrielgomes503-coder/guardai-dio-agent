"""
app_corrigido.py — VERSÃO SEGURA do app.py

A mesma lógica de login, agora com CONSULTA PARAMETRIZADA: a entrada do
usuário vai como parâmetro (os '?'), nunca concatenada na query. O banco
trata o valor como dado, não como comando — e o SQL Injection (CWE-89)
deixa de funcionar.

Use este arquivo para validar a mitigação: rode a mesma tentativa de
injection e confirme que o login falha.
"""

import sqlite3


def criar_banco_demo():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE usuarios (id INTEGER, usuario TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES (1, 'admin', 'senhaForte123')")
    conexao.commit()
    return conexao


def login(conexao, usuario, senha):
    cursor = conexao.cursor()

    # >>> CORREÇÃO: consulta parametrizada. Os valores vão separados da
    # query, como parâmetros. O que o usuário digita nunca é interpretado
    # como SQL. (Boa prática: validação de entrada + menor privilégio.)
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone() is not None


if __name__ == "__main__":
    conexao = criar_banco_demo()

    # Login legítimo continua funcionando
    print("Login correto:", login(conexao, "admin", "senhaForte123"))

    # A mesma tentativa de injection agora FALHA (retorna False)
    print("Login com injection:", login(conexao, "admin' OR '1'='1", "qualquer"))
