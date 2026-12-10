# Página 2
# Exercício 04 — Par ou Ímpar em Sequência
# Escreva um programa que leia um número inteiro positivo N e percorra todos os
# números de 1 até N. Para cada número, o programa deve informar se ele é par ou
# ímpar. Ao final, exiba também a quantidade total de números pares e a
# quantidade de números ímpares encontrados no intervalo.
#
# Exemplo:
#   Entrada: 6
#   Saída:
#     1 → ímpar
#     2 → par
#     3 → ímpar
#     4 → par
#     5 → ímpar
#     6 → par
#     Total de pares: 3 | Total de ímpares: 3

n = int(input("Digite um número inteiro positivo: "))

pares = 0
impares = 0

numero = 1
while numero <= n:
    if numero % 2 == 0:
        print(f"{numero} → par")
        pares += 1
    else:
        print(f"{numero} → ímpar")
        impares += 1
    numero += 1

print(f"Total de pares: {pares} | Total de ímpares: {impares}")
