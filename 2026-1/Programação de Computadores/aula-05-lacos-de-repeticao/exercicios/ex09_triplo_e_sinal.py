# Página 27
# Faça um programa que lê 10 números, calcula e exibe:
#   - O triplo de cada número;
#   - A mensagem "É positivo", caso o número digitado seja positivo, ou
#     "É negativo", caso seja negativo;

for _ in range(10):
    numero = float(input("Digite um número: "))

    print(f"Triplo: {numero * 3}")
    if numero > 0:
        print("É positivo")
    elif numero < 0:
        print("É negativo")
    else:
        print("É zero")
