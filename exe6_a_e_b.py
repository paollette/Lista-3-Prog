# FUNCIONANDO

nomes = []
medias = []

N = int(input("Digite a quantidade de candidatos: "))

for i in range(N):
    print("")
    nome = input("Digite o nome do candidato: ")
    n1 = float(input("Digite a primeira nota desse aluno: "))
    n2 = float(input("Digite a segunda nota desse aluno: "))
    n3 = float(input("Digite a terceira nota desse aluno: "))
    
    media = (n1 + n2 + n3)/3

    nomes.append(nome)
    medias.append(media)

for j in range(len(medias)-1):
    if medias[j] > medias[j+1]:
        medias[j], medias[j+1] = medias[j+1], medias[j]
        nomes[j], nomes[j+1] = nomes[j+1], nomes[j]

print("")
print("O relatório de médias ficou: ")
print("")
print("Aluno - Média")

for k in range(len(medias)):
    print(f"{nomes[k]} - {medias[k]:.2f}")
