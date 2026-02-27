# Sistema simples de cadastro

estoque = {}

while True:
    print("\n===== MENU =====")
    print("1 - Cadastrar produto")
    print("2 - Mostrar estoque")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    # Cadastrar produto
    if opcao == "1":
        nome = input("Nome do produto: ").lower()

        if nome in estoque:
            print("Produto já cadastrado!")
        else:
            quantidade = int(input("Quantidade: "))
            preco = float(input("Preço: "))
            estoque[nome] = [quantidade, preco]
            print("Produto cadastrado com sucesso!")

    # Mostrar estoque
    elif opcao == "2":
        print("\n--- ESTOQUE ---")
        for nome, dados in estoque.items():
            print("Produto:", nome)
            print("Quantidade:", dados[0])
            print("Preço:", dados[1])
            print("------")

    # Sair
    elif opcao == "0":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida!")
        