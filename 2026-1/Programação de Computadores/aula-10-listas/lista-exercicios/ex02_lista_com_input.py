# Página 2
# Exercício 02 — Construindo uma Lista com Input
# Faça um programa que leia 5 números inteiros do usuário usando while e
# armazene-os em uma lista. Ao final, exiba todos os elementos da lista e a soma
# de todos os valores.
#
# Dica: Crie a lista vazia com numeros = [] antes do while e use .append() para
# adicionar cada número lido.
#
# Exemplo — Entradas: 4, 7, 2, 9, 1 | Saída:
#   Números digitados: [4, 7, 2, 9, 1]
#   Soma total: 23

QUANTIDADE = 5

numeros = []
while len(numeros) < QUANTIDADE:
    numeros.append(int(input(f"Digite o número {len(numeros) + 1}: ")))

print(f"Números digitados: {numeros}")
print(f"Soma total: {sum(numeros)}")
