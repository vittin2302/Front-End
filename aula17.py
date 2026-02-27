# Lista que vai armazenar os alunos
alunos = []

def cadastrar_aluno():
    print("\n=== Cadastro de Aluno ===")
    nome = input("Nome: ")
    rg = input("RG: ")
    cpf = input("CPF: ")
    idade = input("Idade: ")

    aluno = {
        "nome": nome,
        "rg": rg,
        "cpf": cpf,
        "idade": idade
    }

    alunos.append(aluno)
    print("Aluno cadastrado com sucesso!")

def buscar_aluno():
    print("\n=== Buscar Aluno ===")
    cpf = input("Digite o CPF do aluno: ")

    for aluno in alunos:
        if aluno["cpf"] == cpf:
            print("\nAluno encontrado:")
            print(aluno)
            return

    print("Aluno não encontrado.")

def editar_aluno():
    print("\n=== Editar Aluno ===")
    cpf = input("Digite o CPF do aluno: ")

    for aluno in alunos:
        if aluno["cpf"] == cpf:
            print("Aluno encontrado. Digite os novos dados:")
            aluno["nome"] = input("Novo nome: ")
            aluno["rg"] = input("Novo RG: ")
            aluno["idade"] = input("Nova idade: ")
            print("Dados atualizados com sucesso!")
            return

    print("Aluno não encontrado.")

def excluir_aluno():
    print("\n=== Excluir Aluno ===")
    cpf = input("Digite o CPF do aluno: ")

    for aluno in alunos:
        if aluno["cpf"] == cpf:
            alunos.remove(aluno)
            print("Aluno excluído com sucesso!")
            return

    print("Aluno não encontrado.")

def menu():
    while True:
        print("\n===== MENU =====")
        print("1 - Cadastrar aluno")
        print("2 - Buscar aluno")
        print("3 - Editar aluno")
        print("4 - Excluir aluno")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            buscar_aluno()
        elif opcao == "3":
            editar_aluno()
        elif opcao == "4":
            excluir_aluno()
        elif opcao == "5":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida!")

# Iniciar o programa
menu()

input("\nPressione ENTER para sair...")