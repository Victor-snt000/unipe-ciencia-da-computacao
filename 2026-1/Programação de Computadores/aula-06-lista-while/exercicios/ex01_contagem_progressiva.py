# Página 1
# Exercício 01 — Contagem Progressiva
# Faça um programa que solicite ao usuário um número inteiro positivo N. Em
# seguida, o programa deve exibir todos os números de 1 até N, um por linha, com
# uma mensagem formatada conforme o exemplo abaixo.
#
# Exemplo:
#   Entrada: 5
#   Saída:
#     Número 1
#     Número 2
#     Número 3
#     Número 4
#     Número 5
#     Fim da contagem!

n = int(input("Digite um número inteiro positivo: "))

numero = 1
while numero <= n:
    print(f"Número {numero}")
    numero += 1

print("Fim da contagem!")
