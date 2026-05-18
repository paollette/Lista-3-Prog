# FUNCIONANDO

# Criando o vetor clientes com o random

import random

clientes = []

for i in range(500):
    n = random.randint(1,54)
    clientes.append(n)

# Criando o código do exercício

loc_gratis = []

for cliente in clientes:
    locs = cliente//10
    loc_gratis.append(locs)


# Criando um código para que o cliente saiba quantas locações gratuitas ele tem direito

busca = int(input("Digite o seu índice de cliente para descobrir quantas locações gratis você tem direito (1-500): "))
print('')
print(f"O cliente número {busca} tem direito a {loc_gratis[busca]} locações gratuitas! ")
