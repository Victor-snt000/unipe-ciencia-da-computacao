# Página 43
# Faça um algoritmo que lê o salário de um funcionário, calcula e exibe o novo
# salário, sabendo que este sofreu um aumento de 25%;

AUMENTO = 0.25

salario = float(input("Digite o salário: R$ "))

print(f"Novo salário: R$ {salario * (1 + AUMENTO):.2f}")
