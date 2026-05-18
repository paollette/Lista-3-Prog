# FUNCIONANDO

# Recebendo a Lista A

A = []

tam = int(input("Digite o tamanho da lista: "))

for i in range(tam):
    num = int(input("Digite um número para adiciona-lo na lista: "))
    A.append(num)

# Invertendo os valores

cont = -1

for j in range((len(A)//2)):
    A[j], A[cont] = A[cont], A[j]
    cont -= 1

print("A lista invertida fica: ", A)