from banco import criar_tabela
from tarefas import adicionar_tarefa, listar_tarefas, concluir_tarefa, deletar_tarefa

def exibir_tarefas():
    tarefas = listar_tarefas()
    if len(tarefas) == 0:
        print("\nNenhuma tarefa cadastrada.")
        return
    print("\n--- Suas tarefas ---")
    for tarefa in tarefas:
        status = "✓" if tarefa[2] == 1 else "○"
        print(f" {tarefa[0]}. [{status}] {tarefa[1]}")
    print("-----------------")

def menu():
    criar_tabela()
    while True:
        print("\nO que você quer fazer?")
        print("  1. Adicionar tarefa")
        print("  2. Listar tarefas")
        print("  3. Concluir tarefa")
        print("  4. Deletar tarefa")
        print("  5. Sair")

        opcao = input("\nDigite o número: ")    

        if opcao == "1":
            titulo = input("Nome da tarefa: ")
            adicionar_tarefa(titulo)
            print(f"Tarefa '{titulo}' adicionada.")

        elif opcao == "2":
            exibir_tarefas()      

        elif opcao == "3":
            exibir_tarefas()
            id = int(input("ID da tarefa a concluir: "))
            concluir_tarefa(id)
            print("Tarefa concluída.")

        elif opcao == "4":
            exibir_tarefas()
            id = int(input("ID da tarefa a deletar: "))
            deletar_tarefa(id)
            print("Tarefa deletada.")

        elif opcao == "5":
            print("Até logo.")
            break

        else:
            print("Opção inválida. Digite um número de 1 a 5.")

menu()      