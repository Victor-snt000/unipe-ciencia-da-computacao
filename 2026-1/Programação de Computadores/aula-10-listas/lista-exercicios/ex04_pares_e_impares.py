# Página 3
# Exercício 04 — Filtrando Pares e Ímpares
# Leia 8 números inteiros do usuário usando while e armazene em uma lista. Em
# seguida, crie duas listas separadas: uma com os números pares e outra com os
# ímpares. Exiba as três listas ao final.
#
# Exemplo — Entradas: 1,2,3,4,5,6,7,8 | Saída:
#   Lista completa: [1, 2, 3, 4, 5, 6, 7, 8]
#   Pares:   [2, 4, 6, 8]
#   Ímpares: [1, 3, 5, 7]

QUANTIDADE = 8

numeros = []
while len(numeros) < QUANTIDADE:
    numeros.append(int(input(f"Digite o número {len(numeros) + 1}: ")))

pares = []
impares = []
for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

print(f"Lista completa: {numeros}")
print(f"Pares:   {pares}")
print(f"Ímpares: {impares}")
