controle = True

while controle:
    print("\nCriança Esperança")
    print("1 - Doar 10 reais")
    print("2 - Doar 25 reais")
    print("3 - Doar 50 reais")
    print("4 - Doar outro valor")
    print("5 - Sair do sistema")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print("O valor doado foi de R$ 10,00. Muito obrigado!")

    elif opcao == "2":
        print("O valor doado foi de R$ 25,00. Muito obrigado!")

    elif opcao == "3":
        print("O valor doado foi de R$ 50,00. Muito obrigado!")

    elif opcao == "4":
        try:
            valor = float(input("Digite o valor da doação: "))

            if valor <= 0:
                print("Digite um valor maior que zero.")
            else:
                print(f"O valor doado foi de R$ {valor:.2f}. Muito obrigado!")

                if valor >= 400:
                    print("Sua contribuição foi muito importante!")

        except ValueError:
            print("Erro: digite apenas números.")

    elif opcao == "5":
        print("Obrigado pela atenção! Saindo...")
        controle = False

    else:
        print("Opção inválida.")
