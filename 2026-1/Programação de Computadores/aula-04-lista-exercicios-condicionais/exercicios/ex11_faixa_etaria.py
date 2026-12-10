# Página 2
# 11. Leia a idade de uma pessoa e classifique como:
#     - Criança (até 12 anos)
#     - Adolescente (13 a 17 anos)
#     - Adulto (18 anos ou mais)

idade = int(input("Digite a idade: "))

if idade <= 12:
    print("Criança")
elif idade <= 17:
    print("Adolescente")
else:
    print("Adulto")
