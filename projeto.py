# import customtkinter as ctk
tarefas = [
    {
        "id": 1,
        "nome": "Tomar banho",
        "prioridade": 5,
        "categoria": "higiene",
        "concluido": False
    }
]

id_atual = 1





def adicionar_tarefa(nome: str, prioridade: int, categoria: str):
    global id_atual
    id_atual += 1
    nova_tarefa = {
        "id": id_atual,
        "nome": nome,
        "prioridade": prioridade,
        "categoria": categoria,
        "concluido": False
    }
    tarefas.append(nova_tarefa)
    print(f"Tarefa, {nome} foi adicionada com sucesso!")
    
def listar_tarefas():
    print("--- SUAS TAREFAS ---")
    for task in tarefas:
        print(f"Id: {task['id']}")
        print(f"Nome: {task['nome']}")
        print(f"Prioridade: {task['prioridade']}")
        print(f"Categoria: {task['categoria']}")
        print(f"Concluída: {task['concluido']}")
        print('-'*50)
        
def listar_tarefas_por_prioridade(prioridade: int):
    print(f"--- SUAS TAREFAS DE PRIORIDADE: {prioridade}")
    encontrou = False
    for task in tarefas:
        if task['prioridade'] == prioridade:
            print(f"Id: {task['id']}")
            print(f"Nome: {task['nome']}")
            print(f"Prioridade: {task['prioridade']}")
            print(f"Categoria: {task['categoria']}")
            print(f"Concluída: {task['concluido']}")
            print('-'*50)
            encontrou = True
    if not encontrou:
        print("Não existe uma tarefa com essa prioridade!")

# adicionar_tarefa("estudar python", 1, "programação")
# # listar_tarefas()
# listar_tarefas_por_prioridade(1)
# # print(tarefas)

while True:
    print("---SISTEMA DE ORGANIZAÇÃO DE TAREFAS---")
    print("1 - Para adicionar uma nova tarefa")
    print("2 - Para mostrar a lista de tarefas")
    print("3 - Listar tarefas por prioridade")
    print("4 - deletar tarefa")
    print("5 - Para sair do sistema")
    opcao = input("Selecione uma opção:")
    if opcao == '1':
        nome = input("Insira o nome da tarefa:")
        prioridade = int(input("Insira a prioridade da tarefa:"))
        categoria = input("Insira a categoria da tarefa:")
        adicionar_tarefa(nome, prioridade, categoria)
        print("Tarefa adicionada com sucesso!")
    elif opcao == '2':
        listar_tarefas()
    elif opcao == '3':
        prioridade = int(input("Insira o numero de prioridade da sua tarefa:"))
        listar_tarefas_por_prioridade(prioridade)
    elif opcao == '4':
        nome = input("Insira o nome da tarefa que deseja deletar: ")
        tarefa_encontrada = False
        for tarefa in tarefas:
            if tarefa['nome'] == nome:
                tarefas.remove(tarefa)
                print(f"Tarefa '{nome}' removida com sucesso!")
                tarefa_encontrada = True
                break
            if not tarefa_encontrada:
                print(f"Nenhuma tarefa com o nome '{nome}' foi encontrada.")
    elif opcao == '5':
        print("O programa será encerrado!")
        break



