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

# Fatoriais

B = []

for num in A:
    if num >= 0:
        fatorial = 1
        for k in range(1, num+1):
            fatorial *= k 
        B.append(fatorial)
    else:
        B.append(num)

print("A lista dos fatoriais fica: ", B)