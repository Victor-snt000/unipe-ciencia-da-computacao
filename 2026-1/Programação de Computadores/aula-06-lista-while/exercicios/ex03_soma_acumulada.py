# Páginas 1 e 2
# Exercício 03 — Soma Acumulada
# Crie um programa que solicite ao usuário a quantidade de números que deseja
# somar (valor N). Em seguida, leia N valores inteiros um a um e, ao final,
# exiba a soma total de todos os números digitados.
#
# Exemplo:
#   Entrada: N = 4 | Números: 10, 5, 3, 8
#   Saída: A soma total é: 26

n = int(input("Quantos números deseja somar? "))

soma = 0
lidos = 0
while lidos < n:
    soma += int(input(f"Digite o número {lidos + 1}: "))
    lidos += 1

print(f"A soma total é: {soma}")
