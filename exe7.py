# FUNCIONANDO MAS DPS REVISAR AQUELA PARADINHA

telefones = []

for i in range(100):
    resp = input("Gostaria de adicionar um telefone para a lista? (s/n) ")
    if resp == "n":
        print(f"A lista de telefones ficou: {telefones}")
        break
    else:
        num = int(input("Digite o número que gostaria de adicionar a lista: "))
        telefones.append(num)
        for j in range(len(telefones)-1):
            if telefones[j] > telefones[j-1]:
                telefones[j], telefones[j-1] = telefones[j-1], telefones[j]

    print(f"A lista de telefones ficou: {telefones}")
    print("")
