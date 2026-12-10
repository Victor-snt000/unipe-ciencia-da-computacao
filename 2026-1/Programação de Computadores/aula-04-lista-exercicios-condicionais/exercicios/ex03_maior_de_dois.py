# Página 1
# 3. Leia dois números e mostre qual é o maior.

a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

if a > b:
    print(f"O maior é {a}")
elif b > a:
    print(f"O maior é {b}")
else:
    print("Os números são iguais")
