
print("=======Bem-vindo ao sistema de contatos=======")

contato = []
while True:
    print("1 - adicionar contato")
    print("2 - Buscar contato")
    print("3 - Listar contatos")
    print("4 - sair")
    
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        nome = input("Digite o nome do contato: ")
        telefone = int(input("digite o telefone do contato: "))
        email = input("Digite o email do contato : ")
        contato.append({"Nome": nome, "Telefone": telefone, "Email": email})
    elif opcao == 2:
        nomebusca = input("Digite o nome do contato que deseja buscar: ")
        for c in contato:
            if c["Nome"] == nomebusca:
                print("Contato encontrado: ")
                print(f"Nome: {c['Nome']}")
                print(f"Telefone: {c['Telefone']}")
                print(f"Email: {c['Email']}")
                break
        else:
            print("Contato não encontrado. ")
    elif opcao == 3:
        print("Lista de contatos: ")
        for c in contato:
            print(f"Nome: {c['Nome']}")
            print(f"Telefone: {c['Telefone']}")
            print(f"Email: {c['Email']}")
    elif opcao == 4:
        print("Saindo do sistema de contatos")
        break   
else:
    print("Opcao errada tente novamente")

