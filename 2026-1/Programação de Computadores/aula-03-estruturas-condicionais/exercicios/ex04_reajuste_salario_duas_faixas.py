# Página 16
# Faça um programa que calcula e exibe o salário reajustado de um funcionário.
# O percentual de aumento encontra-se na tabela a seguir;
#
#   SALÁRIO               PERCENTUAL
#   Até R$ 300,00         35%
#   Acima de R$ 300,00    15%

salario = float(input("Digite o salário: R$ "))

percentual = 0.35 if salario <= 300 else 0.15

print(f"Salário reajustado: R$ {salario * (1 + percentual):.2f}")
