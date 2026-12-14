def busca_binaria(lista, alvo):
    esquerda = 0
    direita = len(lista) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2

        if lista[meio] == alvo:
            return meio
        elif lista[meio] < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1

    return -1


lista = list(range(1, 5001))
print("Lista com 5000 números de 1 a 5000")

numero = int(input("Digite um número para buscar: "))
posicao = busca_binaria(lista, numero)

if posicao >= 0:
    print(f"Número {numero} encontrado na posição {posicao}.")
else:
    print(f"Número {numero} não encontrado.")
