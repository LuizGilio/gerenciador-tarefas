from banco import conectar

def adicionar_tarefa(titulo):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO tarefas (titulo) VALUES (?)", (titulo,))
    conexao.commit()
    conexao.close()

def listar_tarefas():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT id, titulo, concluida FROM tarefas")
    tarefas = cursor.fetchall()
    conexao.close()
    return tarefas

def concluir_tarefa(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("UPDATE tarefas SET concluida = 1 WHERE id = ?", (id,))
    conexao.commit()
    conexao.close()

def deletar_tarefa(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM tarefas WHERE id = ?", (id,))
    conexao.commit()
    conexao.close()            