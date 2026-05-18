# FUNCIONANDO

vetor = []
posicao = []
encontrado = False

for i in range(100):
    num = int(input("Digite um número para ser adicionado ao vetor: "))
    vetor.append(num)

print('')
busca = int(input("Digite o número a ser buscado: "))

for j in range(len(vetor)):
    if vetor[j] == busca:
        posicao.append(j)
        encontrado = True

print('')

if encontrado:
    print("O número pode ser encontrado no vetor! Os índices das posições foram: ")
    for num in posicao:
        print(num)
else:
    print("O número não pode ser encontrado :(")

