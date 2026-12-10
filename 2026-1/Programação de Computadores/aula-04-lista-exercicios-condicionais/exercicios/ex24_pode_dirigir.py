# Página 4
# 24. Leia a idade de uma pessoa e informe se ela pode dirigir.

IDADE_MINIMA_HABILITACAO = 18

idade = int(input("Digite a idade: "))

if idade >= IDADE_MINIMA_HABILITACAO:
    print("Pode dirigir")
else:
    print("Não pode dirigir")
