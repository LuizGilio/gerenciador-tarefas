import sqlite3

def conectar():
    conexao = sqlite3.connect("tarefas.db")
    return conexao
    
def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            concluida INTEGER DEFAULT 0 
        )
    """)
    conexao.commit()
    conexao.close()