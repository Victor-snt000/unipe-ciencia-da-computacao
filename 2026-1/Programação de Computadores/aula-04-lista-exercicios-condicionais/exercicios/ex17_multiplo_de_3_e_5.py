# Página 3
# 17. Leia um número e informe se ele é múltiplo de 3 e de 5 ao mesmo tempo.

numero = int(input("Digite um número inteiro: "))

if numero % 3 == 0 and numero % 5 == 0:
    print("É múltiplo de 3 e de 5")
else:
    print("Não é múltiplo de 3 e de 5 ao mesmo tempo")
