# Página 2
# Exercício 05 — Maior, Menor e Média
# Faça um programa que leia exatamente 6 números inteiros digitados pelo
# usuário, um de cada vez. Ao final da leitura, o programa deve exibir o maior
# valor encontrado, o menor valor encontrado e a média aritmética dos seis
# números, com duas casas decimais.
#
# Dica: Para comparar o maior e o menor, utilize uma variável auxiliar
# inicializada com o primeiro número lido e atualize-a a cada iteração
# utilizando if.

QUANTIDADE = 6

primeiro = int(input("Digite o número 1: "))
maior = menor = soma = primeiro

lidos = 1
while lidos < QUANTIDADE:
    numero = int(input(f"Digite o número {lidos + 1}: "))
    maior = max(maior, numero)
    menor = min(menor, numero)
    soma += numero
    lidos += 1

print(f"Maior: {maior}")
print(f"Menor: {menor}")
print(f"Média: {soma / QUANTIDADE:.2f}")
