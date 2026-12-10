# Página 3
# 18. Leia uma temperatura e classifique:
#     - Frio (temperatura < 15)
#     - Agradável (entre 15 e 30)
#     - Quente (temperatura > 30)

temperatura = float(input("Digite a temperatura: "))

if temperatura < 15:
    print("Frio")
elif temperatura <= 30:
    print("Agradável")
else:
    print("Quente")
