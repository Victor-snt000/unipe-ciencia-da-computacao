# Página 16
# Faça um programa que receba vários números positivos (enquanto o número 0 não
# for digitado). O mesmo deverá exibir o maior número digitado;

maior = None

numero = float(input("Digite um número positivo (0 para sair): "))
while numero != 0:
    if maior is None or numero > maior:
        maior = numero
    numero = float(input("Digite um número positivo (0 para sair): "))

if maior is None:
    print("Nenhum número foi digitado")
else:
    print(f"Maior número digitado: {maior}")
