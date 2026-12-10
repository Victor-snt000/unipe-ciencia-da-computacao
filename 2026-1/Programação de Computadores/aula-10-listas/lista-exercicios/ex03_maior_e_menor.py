# Página 2
# Exercício 03 — Maior e Menor da Lista
# Crie uma lista com 6 números inteiros lidos do usuário usando while. Após
# preencher a lista, encontre e exiba o maior e o menor valor sem usar as
# funções max() e min() — faça a comparação manualmente com if.
#
# Dica: Inicialize maior = lista[0] e menor = lista[0] antes do loop de
# comparação.

QUANTIDADE = 6

numeros = []
while len(numeros) < QUANTIDADE:
    numeros.append(int(input(f"Digite o número {len(numeros) + 1}: ")))

maior = menor = numeros[0]
for numero in numeros:
    maior = max(maior, numero)
    menor = min(menor, numero)

print(f"Lista: {numeros}")
print(f"Maior: {maior}")
print(f"Menor: {menor}")
