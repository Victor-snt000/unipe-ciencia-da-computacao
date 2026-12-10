# Página 4
# 23. Leia um número e informe se ele é múltiplo de 2 ou de 3.

numero = int(input("Digite um número inteiro: "))

if numero % 2 == 0 or numero % 3 == 0:
    print("É múltiplo de 2 ou de 3")
else:
    print("Não é múltiplo de 2 nem de 3")
