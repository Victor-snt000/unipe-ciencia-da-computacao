# Página 13
# Faça um programa que lê a idade de várias pessoas, até que uma idade negativa
# seja digitada. O algoritmo deverá calcular e exibir a quantidade de pessoas,
# de acordo com as faixas etárias apresentadas na tabela abaixo:
#
#   FAIXA ETÁRIA    IDADE
#   1ª              <= 15 anos
#   2ª              Acima de 15 anos

ate_15 = 0
acima_15 = 0

idade = int(input("Digite a idade: "))
while idade >= 0:
    if idade <= 15:
        ate_15 += 1
    else:
        acima_15 += 1
    idade = int(input("Digite a idade: "))

print(f"1ª faixa (até 15 anos): {ate_15} pessoa(s)")
print(f"2ª faixa (acima de 15 anos): {acima_15} pessoa(s)")
