# FUNCIONANDO

lista1 = []
lista2 = []
lista3 = []

# Formando as listas
N = int(input("Digite o tamanho da primeira lista: "))
M = int(input("Digite o tamanho da segunda lista: "))

print("")
print("Primeira lista: ")
for i in range(N):
    num = int(input("Digite um número a ser adicionado na lista 1: "))
    lista1.append(num)

print("")
print("Segunda lista: ")
for j in range(M):
    num = int(input("Digite um número a ser adicionado na lista 2: "))
    lista2.append(num)

# Fazendo o embaralhamento

if len(lista1) > len(lista2):
    maior = lista1
    menor = lista2
else:
    maior = lista2
    menor = lista1

menor_tam = len(menor)

for k in range(menor_tam):
    lista3.append(menor[k])
    lista3.append(maior[k])

rest_tam = maior[menor_tam:]
for num in rest_tam:
    lista3.append(num)

# Printando os resultados

print("")
print(f"Lista 1 = {lista1}")
print(f"Lista 2 = {lista2}")
print(f"Lista 3 = {lista3}")
