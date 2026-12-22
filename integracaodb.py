import sqlite3

# O 'with' garante o fechamento automático e o commit seguro
with sqlite3.connect("dados.db") as conexao:
    cursor = conexao.cursor()

    # Cria a tabela apenas se ela ainda não existir
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        idade INTEGER NOT NULL
    )
    """)

    # Insere um registro de exemplo
    cursor.execute(
        "INSERT INTO usuarios (nome, idade) VALUES (?, ?)",
        ("Ana", 25)
    )
    
    conexao.commit()

    # Consulta e exibe os dados cadastrados
    cursor.execute("SELECT * FROM usuarios")
    dados = cursor.fetchall()

    for usuario in dados:
        print(usuario)



