# Página 1
# Exercício 02 — Tabuada Completa
# Desenvolva um programa que leia um número inteiro informado pelo usuário e
# exiba, de forma organizada, a tabuada desse número de 1 a 10. Cada linha da
# tabuada deve ser impressa no formato: X × N = resultado.
#
# Exemplo:
#   Entrada: 7
#   Saída:
#     7 x 1 = 7
#     7 x 2 = 14
#     ...
#     7 x 10 = 70

numero = int(input("Digite um número inteiro: "))

multiplicador = 1
while multiplicador <= 10:
    print(f"{numero} x {multiplicador} = {numero * multiplicador}")
    multiplicador += 1
