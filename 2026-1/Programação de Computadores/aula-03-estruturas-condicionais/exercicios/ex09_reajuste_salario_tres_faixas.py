# Página 34
# Faça um programa que calcula e exibe o salário reajustado de um funcionário.
# O percentual de aumento encontra-se na tabela a seguir;
#
#   SALÁRIO                                          PERCENTUAL
#   Abaixo de R$ 300,00                              45%
#   Entre R$ 300,00 e R$ 600,00 (incluindo-os)      25%
#   Acima de R$ 600,00                               15%

salario = float(input("Digite o salário: R$ "))

if salario < 300:
    percentual = 0.45
elif salario <= 600:
    percentual = 0.25
else:
    percentual = 0.15

print(f"Salário reajustado: R$ {salario * (1 + percentual):.2f}")
