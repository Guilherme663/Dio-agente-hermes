"""
EXEMPLO CORRIGIDO: parâmetros vinculados separam dados da instrução SQL.
Pode ser usado em testes locais com dados fictícios.
"""
import sqlite3

def autenticar(usuario: str, senha: str) -> bool:
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (usuario TEXT, senha TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios VALUES (?, ?)",
        ("aluno", "senha-de-exemplo")
    )

    # CORREÇÃO: os valores são enviados como parâmetros, não concatenados.
    cursor.execute(
        "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
        (usuario, senha)
    )
    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None
