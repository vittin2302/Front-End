usuarios = {}
dica = {}

while True:
    print("1 - Cadastrar")
    print("2 - Login")
    print("3 - Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        login = input("Login: ").strip()
        if login in usuarios or login == "":
            print("Login inválido ou já existe.")
            continue
        senha = input("Senha: ").strip()
        usuarios[login] = senha
        chave = input("forneça uma palavra chave: ")
        dica[login] = chave
        print("Usuário cadastrado!")

    elif opcao == "2":
        login = input("Login: ").strip()
        senha = input("Senha: ").strip()
        if login in usuarios and usuarios[login] == senha:
            print("Login realizado!")
        else:
            EsqSenha = input("Esqueceu sua senha? (s/n): ").lower()
            if EsqSenha == "s":
                chave = input ("Forneça a palavra chave: ")
                if login in usuarios and dica[login] == chave:
                    print("Login realizado!")
                else:
                    print("Palavra chave incorreta!")
    elif opcao == "3":
        break

    print(usuarios)
    print(dica)