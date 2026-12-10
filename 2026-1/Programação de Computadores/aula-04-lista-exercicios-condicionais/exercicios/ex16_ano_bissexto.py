# Página 3
# 16. Leia um ano e informe se ele é bissexto.
#     Considere que um ano bissexto é divisível por 4.

ano = int(input("Digite um ano: "))

print("Ano bissexto" if ano % 4 == 0 else "Não é bissexto")
