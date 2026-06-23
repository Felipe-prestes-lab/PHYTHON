#Felipe Prestes Ferreira - exercício 10

def adicionar_tarefa(tarefas):
    tarefa = input("Digite a tarefa: ")
    tarefas.append(tarefa)
    print("Tarefa adicionada com sucesso!")


def remover_tarefa(tarefas):
    tarefa = input("Digite o nome da tarefa a remover: ")

    if tarefa in tarefas:
        tarefas.remove(tarefa)
        print("Tarefa removida com sucesso!")
    else:
        print("Tarefa não encontrada.")


def listar_tarefas(tarefas):
    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
    else:
        print("\nTarefas Pendentes:")
        for i, tarefa in enumerate(tarefas, start=1):
            print(f"{i}. {tarefa}")


tarefas = []

while True:
    print("\menu")
    print("1 - Adicionar tarefa")
    print("2 - Remover tarefa")
    print("3 - Listar tarefas")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_tarefa(tarefas)

    elif opcao == "2":
        remover_tarefa(tarefas)

    elif opcao == "3":
        listar_tarefas(tarefas)

    elif opcao == "4":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida!")