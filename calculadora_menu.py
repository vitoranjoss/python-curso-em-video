while True:
    print("\nCalculadora")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Divisão")
    print("4 - Multiplicação")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "5":
        print("Saindo...")
        break

    if opcao not in ("1", "2", "3", "4"):
        print("Opção inválida.")
        continue

    try:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))

        if opcao == "1":
            resultado = n1 + n2
            operacao = "adição"
        elif opcao == "2":
            resultado = n1 - n2
            operacao = "subtração"
        elif opcao == "3":
            if n2 == 0:
                print("Não é possível dividir por zero.")
                continue
            resultado = n1 / n2
            operacao = "divisão"
        else:
            resultado = n1 * n2
            operacao = "multiplicação"

        print(f"Resultado da {operacao}: {resultado}")

    except ValueError:
        print("Digite valores numéricos válidos.")
