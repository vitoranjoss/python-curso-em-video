# CODIGOS DO CURSO EM ALGORITIMO FEITO EM PYTHON

#contando tempo
import time
try:
    soma2 = 0
    t = int(input("digite quantos segundos quer contar: "))
    while soma2 <= (t):
        soma2 += 1

        time.sleep(1)
        print(f"\rcontando :{soma2}", end="")


#contando
    v = int(input("quantas vezes quer que o loop rode: "))
    for i in range (v):
        n = int(input("digite o primeiro numero: "))
        cont = int(input("digite o segundo numero: "))
        soma = n * cont

        time.sleep(0.5)

        print(f"\r {n} x {cont} = {soma}")
    #tabuada
    print("tabuada")
    cont1 = 0
    n1 = int(input("digite qual tabuada deseja ver: "))
    for i in range (10):
        cont1 = cont1 + 1
        s = n1 * cont1

        time.sleep(0.5)

        print(f"\r {n1} x {cont1} = {s}")

except KeyboardInterrupt:
    pass
except ValueError:
    pass

#conta negativo
c = 1 
totN = 0
while c <= 5:
    n = int(input("digite um numero: "))
    if n < 0:
        totN = totN + 1 
    else:
        pass

    c = c + 1
    
print(f"foram digitados {totN} valores negativos")

#fatorial
print("Fatorial")
def fatorial():
        numero = int(input("Digite um numero: ")) 
        fatorial = 1

        for conta in range(numero, 0, -1):
            fatorial = fatorial * conta
        print(f"O fatorial de {numero} é {fatorial}")

while True:    
    
    
    print("Deseja continuar com algum fatorial?")
        
    opcao = input("S/N: ").lower()
    if opcao == "s":
       fatorial() 

    elif opcao == "n":
        print("Ok! saindo.")
        break
    
    else:
        print("erro")

#numero primo
print("Numeros primos")

contdiv = 0
n = int(input("Digite um numero: "))
for c1 in range(1, n + 1):
    if n % c1 == 0:
        contdiv += 1
    
print(f" o numero {n} tem o total de {contdiv} divisores.")

if contdiv == 2:
    print(f"O valor {n} é primo")
else:
    print(f"O valor {n} não é primo")

#desafio do guanabara
n = 1
n2 = 10
while True:
    print(" ================")
    print("|    M E N U    |")
    print(" ===============")
    print("| [1] de 1 a 10 |")
    print("| [2] de 10 a 1 |")
    print("| [3] sair      |")

    def contador():
        for i in range(1, 11):
            print(i)

    def contador2():
        for i2 in range (n2, -1, -1): 
            print(i2)

    opcao = int(input("\n""digite uma opcao: "))

    if opcao == 1:
        contador()
        print("\n")
    elif opcao == 2:
        contador2()
        print("\n")
    elif opcao == 3:
        print("ok saindo...")
        break
    else:
        print("error")

#2 desafio guanabara
homens = 0
mulheres = 0
while True:
    def sexo():
        sexo = input("Qual o sexo? [M/F]: ").lower()
        return sexo
    s = sexo()
            
    def idade():
        idade = int(input("Qual a idade?: "))
        return idade
    i = idade()
    
    def cabelo():
        print("1- Preto")
        print("2- Castanho")
        print("3- Loiro")
        print("4- Ruivo")
        cbl = (input("Qual a cor do cabelo?: "))
        return cbl
    c = cabelo()       
    
    
    def sair():
        continuar = input("Deseja continuar ? [S/N]").lower()
        return continuar
    con = sair()
        
        
    m2 = ("total de homens entre 18 anos e cabelos castanhos: ")
    f2 = ("total de mulheres entre 25 e 30 anos e cabelos loiros: ")  

    def teste():
        global homens
        if (c == "castanhos" or c == "2") and s == "m" and i == 18:
            homens += 1
            print(m2, homens)

    def teste2():
        global mulheres
        if (c == "loiro" or c == "3" )and s == "f" and  25 <= i <= 35:
            mulheres += 1
            print(f2, mulheres)
    
    
        
    teste()
    teste2()    
    
    if con == "n":
        print(m2, homens , f2, mulheres)
    break
#contagem em while e em for
s = 0
ri = int(input("Digite quantas vezes voce quer que a contagem rode: "))
for i in range(ri):
    digite = int(input("digite um numero: "))
    s = s + digite 
print(f"a somas do valores sao: {s} ")

def somando():
    dig1 = int(input("digite um numero : "))
    dig2 = int(input("digite um segundo numero : "))
    return dig1 + dig2

s1 = 0
while True:
    s1 += somando()
    
    resp = input("deseja continuar somando? S/N: ").lower()
    
    if resp in ("sim","s","ss",):
        continue
    
    elif resp in ("nao", "no", "nn", "n"):
        print(f"a soma dos valores é {s1} ")
        break

#numeros impares
par = int(input("Digite um numero: "))
for i in range(0, par +1, 2):
    print(i)

impar = int(input("digite um numero: "))
for i in range(1, impar +1 ,2):
    print(i)

#contagem negativa de pares e impares
par = int(input("Digite um numero par: "))

if par % 2 == 1:
    par -= 1
for i in range(par, 0, -2):
    print(i)

impar = int(input("digite um numero impar: "))
for i in range(impar, 0, -2):
    print(i)

#achar numeros de 0 a 10
tot010 = 0
SImp = 0
c = int(input("Digite quantas vezes quer procurar um numero dentre 0 e 10: "))

for c in range(c):
    v = int(input("Digite um valor: "))

    if v >= 0 and v <= 10:
        tot010 += 1

    elif v >= 0 and v <= v:
        if v % 2 == 1:
            SImp += v
    


print(f"ao total foram {tot010} valores encontrados entre 0 e 10 ")
print(f"Nesse intervalo, a soma de impares foi {SImp}")

#contagem
time.sleep(0.2)
for a in range(1, 4):
    for e in range(1, 4):
        time.sleep(0.2)    
        print(a,e)

#serie de fibonacci
def proximoFibonacci(A, B):
    c = A + B
    print(c)
    return B, c

p1 = 0
p2 = 1
print (p1)
print(p2)
for i in range(3, 10):
    p1, p2 = proximoFibonacci(p1, p2)
#analisador de valores
valor = 0
SImp = 0
nulos = 0
div5 = 0
for i in range(5):
    perg = int(input("digite o numero: "))

    valor += perg 

    if perg % 2 == 1:
            SImp += perg
    if perg == 0:
        nulos += 1        

    if perg % 5 == 0:
        div5 += 1

media = valor / 5

print(f"a soma entre os valores é {valor}")
print(f"a divisao entre os valores é {media}")
print(f"Nesse intervalo, a soma de impares foi {SImp}")
print(f"valores nulos {nulos}")
print(f"valores divisiveis por cinco {div5}")

#guanabara-funcao: detector de pesado
peso = 0
pesado = 0
def imprimir():
    print("\n""Detector de pesado")
    print(f"o maior peso ate agora: {peso} kg")

for i in range(5):
    imprimir()
    n = input("Digite o nome: ")
    pe = int(input(f"Digite o peso de {n}: "))

    if pe > peso:
        peso = pe
        pesado = n
    imprimir()

print(f"o maior peso ate agora: {pesado}, com {peso} kg")

#somas em Def
o =int(input("insira o valor de A: "))
os = int(input("insira o valor de B: "))
def func(A,B):
    print("\n" f"Recebi o valor de A {A}")
    print(f"Recebi o valor de B {B}")
    print(f"A soma é {A+B}")

x = o
y = os
func(x,y)

#-continuação
def soma(A,B):
    A += 1
    B += 2
    print("\n" f"Recebi o valor de A {A}")
    print(f"Recebi o valor de B {B}")
    print(f"A soma é {A+B}")

x = 4
y = 8

soma(x,y)

print("\n" f"Recebi o valor de X {x}")
print(f"Recebi o valor de Y {y}")

#ParOuImpar
N = 0

def ParOuImpar(V):
    if V % 2 == 0:
        print(f"O numero {V} é Par")
    else:
        print(f"O numero {V} é Impar")

N = int(input("Digite um numero: "))

#
def imparoupar(A):
    if A % 2 == 0:
        print("o numero é par")
        return "par"
    else:
        print("o numero é impar")
        return "impar"

R = int(input("digite um numero: "))
n = imparoupar(R)
print(f"o numero {R} é um valor {n}")

ParOuImpar(N)
#somafuncao 
def soma(A,B):
    s = A + B
    return s
def multi(A,B):
    s = A * B
    return s

t1 = int(input("Digite o primeiro numero: "))
t2 = int(input("Digite o segundo numero: "))
result = soma(t1,t2)
result1 = multi(t1,t2)

print(f"a soma é {result}")
print(f"a mult dos numeros {t1} e {t2} é {result1}")

#fatorial
def fatorial(V):
    R = 1
    for i in range(1, V):
        R += R * i
    return R
d = int(input("Digite um numero: "))
n = fatorial(d)

print(f"O valor de {d}! é igual á {n}")

#funcoes
site = "CursoemVideo"
comprimento = len(site)
print(comprimento)

copia = site[4:7]
print(copia)

maiusculo = site.upper()
print(maiusculo)

minusculo = site.lower()
print(minusculo)

enct = site.find("Video")
print(enct)

cod = ord("C")
print(cod)

carc = chr(67)
print(carc)
#funcoes
d = input("digite seu nome: ")
nome = len(d)
print(f"total de letras no seu nome {nome}")

nom = d.upper()
print(f"Seu nome em maiusculas é {nom}")

no = d.lower()
print(f"Seu nome em minusculas é {no}")

cop1 = d[0]
print(f"a primeira letra no seu nome é {cop1}")

cop = d[-1].upper()
print(f"a ultima letra no seu nome é {cop}")

cod = d.find("o")
print(f"Seu nome tem a letra 'o' na posição {cod}")

codi = ord("o")
print(f"o codigo da letra 'o' é {codi}")

carc = chr(111)
print(f"A letra de codigo 111 é '{carc}' ")

for i in range(len(d) - 1,-1, -1):
    print(d[i].upper(), end="")

# vetores

n = [0] * 4

n[0] = 1
n[1] = 3
n[2] = 5
n[3] = 0
print(n)


a = [0] * 6
i = 0

for i in range(6):
    a[i] = int(input(f"Digite o {i + 1}º o valor: "))

for i in range(6):
    print(f"[{a[i]}]")

else: 
    print("Error ")

#par em vetores
s = [0] * 7
totpar = 0
for w in range(7):
    s[w] = int(input(f"Digite o {w + 1}º o valor: "))

    if  s[w] % 2 == 0:
        totpar += 1

print(f"O total de pares foi {totpar}")

#continuaçao porem mostrando a posiçao dos valores s = [0] * 7
totpar = 0
for w in range(7):
    s[w] = int(input(f"Digite o {w + 1}º o valor: "))



for i in range(7):
    if  s[i] % 2 == 0:
        totpar += 1
        print(f"O valor par na posição {i+1}")

print(f"O total de pares foi {totpar}")

#lista escolar
nome = [""] * 4
n2 = [0] * 4
n1 = [0] * 4
m = [0] * 4
sm = 0
mt = 0
tot = 0
for i in range(4):
    print(f"ALUNO {i+1}")
    nome[i] = (input("Nome: "))

    n1[i]= float(input("Primeira nota: "))
    n2[i]= float(input("Segunda nota: "))

    m[i] = (n1[i] + n2[i]) /2
    sm += m[i]

print("LISTAGEM DE ALUNOS")
mt = sm/4
for i in range(4):
    print(f"{nome[i]:<15} {m[i]}")
    if m[i] > mt:
        tot += 1

print(f"ao todo temos ({tot}) alunos acima da media da turma que é {mt:.2f}")
# :."qualquer numero"f   mostra o tanto de casas decimais
# :<15 → ocupa 15 caracteres, alinhados à esquerda.
# :>15 → ocupa 15 caracteres, alinhados à direita.
# :^15 → centraliza em 15 caracteres

#só 'C'
soC = [0] * 10
tot = 0 

for c in range(10):
    nome = input("digite seu nome: ")
    if nome.upper().startswith("C"):
        soC[tot] = nome
        tot += 1

print("listagem final")
for c in range(tot):
    print(soC[c])
#Correção dos vetores
vet = [0] * 4
j = 0 
aux = 0
for c in range(4):
    vet[c] = int(input("Digite um valor: "))

for c in range(3):
    for j in range(c +1, 4):
        if(vet[c] > vet[j]):
            aux = vet[c] 
            vet[c] = vet[j]
            vet[j] = aux

for c in range(4):
    print(f"{vet[c]}")

# 1 exercicio time de futbol 3 times nao podem jogar com eles mesmos
times = [""] * 3
j = 0
aux = [""]

for i in range(3):
    times[i] = input("digite o time: ")

for i in range(3):
    for j in range(i + 1, 3):
        print(f"{times[i]} [] x [] {times[j]}") 

# 2 correcao de provas, questoes com notas finais
ques = [""] * 5
nome = [""] * 3
p = [[""] * 5 for i in range(3)]
nota = [0] * 3

print("PASSO 1 - Cadastro de notas")

for i in range(5):
    ques[i] = input(f"Digite a letra das questões! (Certas) {i+1}: ").upper()
    while len(ques[i]) != 1:
        ques[i] = input("Digite apenas uma letra: ").upper()

for i in range(3):
    print(f"\nAluno {i+1}")
    nome[i] = input(f"Digite o nome do aluno: ")
    
    for j in range(5):
        p[i][j] = input(f"Respostas da questão {j+1}:").upper()
        
        while len(p[i][j]) != 1:
            p[i][j] = input("Digite apenas uma letra: ").upper()


for i in range(3):
    acertos = 0

    for j in range(5):
        if p[i][j] == ques[j]:
            acertos += 1

    nota[i] = acertos * 2

print("RESULTADO FINAL")        
for i in range(3):
    print(f"Aluno: {nome[i]} | nota: {nota[i]}")            

    # 3 fileira de cinema reservando espacos dentro do cinema mostrar as fileiras


cadeiras = ["B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10"]
controle = True
while controle:
    print(cadeiras)

    reserva = input("reserve o assento").upper()

    if reserva in cadeiras:
        cadeiras.remove(reserva)

        print(f"assento {reserva} reservado!")        

    else:
        print("INVALIDO OU INDISPONIVEL!")

    
    continuar = input("Deseja continuar ? S/N: ")

    if continuar == "n":
        break

# matriz
mat = [[0 for c in range(2)] for l in range (3)]

for l in range(3):
    for c in range(2):
        mat[l][c] = int(input(f"Introduza o valor para [{l+1}, {c+1}]"))

for l in range(3):
    for c in range(2):
        print(f"[{mat[l][c]}]", end="")
    print()
#continuaçao
mat = [[0 for c in range(3)] for l in range (3)]

for l in range(3):
    for c in range(3):
        mat[l][c] = int(input(f"Introduza o valor para [{l+1}, {c+1}]"))
totpar = 0
for l in range(3):
    for c in range(3):
        if mat[l][c] % 2 == 0:
            print(f"{{{mat[l][c]:.2f}}}", end="")
            totpar += 1
        else:    
            print(f"[{mat[l][c]}]", end="")
            
    print()
print(f"Ao todo foram digitados {totpar} valores PARES") 

# Matriz identidade
mid = [[0 for c in range(3)] for i in range(3)]

for l in range(3):
    for c in range(3):
        if l == c:
            mid[l][c] = 1
        else:
            mid[l][c] = 0


for l in range(3):
    for c in range(3):
        print(f"{mid[l][c]:.2f}", end="  ")   
    print()

m = [[0 for c in range(4)] for i in range(4)]

sdp = 0
p2l = 1
mai3C = 0
for l in range(4):
    for c in range(4):
        m[l][c] = int(input(f"Introduza o valor para [{l+1}, {c+1}]"))
        if l == c:
            sdp += m[l][c]

for l in range(4):
    for c in range(4):
        print(f"{m[l][c]:.2f}", end= "  ")
    print()

for c in range(4):
    p2l + p2l * m[2][c]

for l in range(4):
    if m[l][3] > mai3C:
        mai3C = m[l][3]


print(f"A soma dos valores da Diagonal principao é: {sdp}")
print(f"o produto dos valores da segunda linha é {p2l}")
print(f"O maior valor da terceira coluna é {mai3C}")

# guanabara matriz 4 por 4
m = [[0 for c in range(4)] for i in range(4)]
for l in range(4):
    for c in range(4):
        m[l][c] = int(input(f"Introduza o valor para [{l+1}, {c+1}]"))

while True:
    print("Menu")
    print("[1] Mostrar a Matriz")
    print("[2] Diagonal Principal")
    print("[3] Triangulo Superior")
    print("[4] Triangulo inferior")
    print("[5] Sair")

    opcao = input("Opção: ")


    if opcao == "1":
        for l in range(4):
            for c in range(4):
                print(f"{m[l][c]:4}", end="")
            print()

    elif opcao == "2":
        sdp = 0
        for l in range(4):
            for c in range(4):
                if l == c:
                    sdp += m[l][c]
                    print(m[l][c], end=" ")
        print()
        print(f"A soma da diagonal principal é {sdp}")

    elif opcao == "3":
        pl = 1
        for l in range(4):
            for c in range(4):
                if c > l:
                    pl *= m[l][c]
                    print(m[l][c], end=" ")
        print()
        print(f"O produto do triângulo superior é: {pl}")

    elif opcao == "4":
        pl1 = 1
        for l in range(4):
            for c in range(4):
                if l > c:
                    pl1 *= m[l][c]
                    print(m[l][c], end=" ")
        print()    
        print(f"O produto do triangulo negativo é {pl1}")
    
    elif opcao == "5":
        print("Ok... Saindo!")
        break

    else:
        print("Error:")


tab = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"]
]

jogador = "x"
vencedor = None

for rodada in range(9):
    for l in range(3):
        for c in range(3):
            print(f"[{tab[l][c]}]", end="")
        print()

    print(f"\nVez do Jogador {jogador}")

    while True:
        escolha = int(input("Digite o número da casa (1 a 9): "))

        if 1 <= escolha <= 9:
            linha = (escolha - 1) // 3
            coluna = (escolha - 1) % 3

            if tab[linha][coluna] not in ["x", "o"]:
                tab[linha][coluna] = jogador
                break
            else:
                print("Essa casa já foi escolhida! Tente outro número.")
        else:
            print("Digite apenas números de 1 a 9.")

    for i in range(3):
        if tab[i][0] == tab[i][1] == tab[i][2] == jogador:
            vencedor = jogador
        if tab[0][i] == tab[1][i] == tab[2][i] == jogador:
            vencedor = jogador

    if tab[0][0] == tab[1][1] == tab[2][2] == jogador:
        vencedor = jogador
    if tab[0][2] == tab[1][1] == tab[2][0] == jogador:
        vencedor = jogador

    if vencedor:
        for l in range(3):
            for c in range(3):
                print(f"[{tab[l][c]}]", end="")
            print()
        print(f"\nParabéns! O jogador '{vencedor}' venceu!")
        break

    jogador = "o" if jogador == "x" else "x"

if not vencedor:
    print("\nDeu velha! O jogo empatou.")

# observacao nesses dois ultimos desafios usei ia.