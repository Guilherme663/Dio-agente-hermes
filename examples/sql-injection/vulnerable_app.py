"""
EXEMPLO DIDÁTICO VULNERÁVEL — NÃO EXECUTAR COMO SERVIÇO.
Use apenas para revisão estática em laboratório.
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

    # VULNERABILIDADE: entrada do usuário concatenada diretamente no SQL.
    consulta = (
        "SELECT * FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    cursor.execute(consulta)
    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None
