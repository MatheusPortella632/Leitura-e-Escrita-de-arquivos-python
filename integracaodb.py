import sqlite3
#conectado com banco

conexao= sqlite3.connect("dados.db")

cursor=conexao.cursor()

cursor.execute("""
CREATE TABLE usuarios (
    nome TEXT,
    idade INTEGER
)
""")

conexao.commit()

cursor.execute("INSERT INTO usuarios VALUES(?,?)",
               ("Ana",25))

conexao.commit()

cursor.execute("SELECT * FROM usuarios")

dados = cursor.fetchall()

print(dados)



