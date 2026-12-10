# Página 15
# Faça um programa que leia três valores inteiros A, B e C e diga se a soma de
# A + B é menor que C;

a = int(input("Digite o valor de A: "))
b = int(input("Digite o valor de B: "))
c = int(input("Digite o valor de C: "))

if a + b < c:
    print(f"A + B ({a + b}) é menor que C ({c})")
else:
    print(f"A + B ({a + b}) não é menor que C ({c})")
