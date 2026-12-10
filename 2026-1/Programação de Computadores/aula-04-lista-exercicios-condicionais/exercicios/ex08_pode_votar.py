# Página 2
# 8. Leia a idade de uma pessoa e informe se ela pode votar.

IDADE_MINIMA_VOTO = 16  # voto facultativo a partir dos 16 anos

idade = int(input("Digite a idade: "))

if idade >= IDADE_MINIMA_VOTO:
    print("Pode votar")
else:
    print("Não pode votar")
