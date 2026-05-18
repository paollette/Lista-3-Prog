#FUNCIONANDO
# Recebendo a Lista

vetor = []
soma = 0

for i in range(10):
    num = float(input("Digite o número a ser adicionado na lista: "))
    vetor.append(num)
    soma += num

media = soma/(len(vetor))
nprox = min(vetor, key=lambda x: abs(x - media))


print('')
print(f"Vetor = {vetor}")
print(f"Média = {media}")
print(f"Valor mais próximo da média = {nprox}")
        

