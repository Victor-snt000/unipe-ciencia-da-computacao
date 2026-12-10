# Página 12
# Faça um programa que lê diversos números positivos e escreve o dobro de cada
# um. Quando um número negativo for digitado, o algoritmo deverá parar de ler
# números.

numero = float(input("Digite um número: "))
while numero >= 0:
    print(f"Dobro: {numero * 2}")
    numero = float(input("Digite um número: "))
