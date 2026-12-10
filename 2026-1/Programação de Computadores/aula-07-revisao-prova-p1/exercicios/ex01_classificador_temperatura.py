# Página 1
# Exercício 01 — Classificador de Temperatura
# Escreva um programa que leia a temperatura atual em graus Celsius e classifique
# o clima conforme as regras abaixo. Ao final, exiba a classificação encontrada.
#
#   - Temperatura abaixo de 10°C → exibir "Frio intenso. Agasalhe-se!"
#   - Entre 10°C e 19°C (inclusive) → exibir "Clima frio. Use um casaco."
#   - Entre 20°C e 29°C (inclusive) → exibir "Clima agradável. Aproveite o dia!"
#   - Entre 30°C e 39°C (inclusive) → exibir "Calor moderado. Hidrate-se."
#   - 40°C ou acima → exibir "Calor extremo. Evite exposição ao sol!"
#
# Exemplo — Entrada: 35 | Saída esperada: Calor moderado. Hidrate-se.

temperatura = float(input("Temperatura atual (°C): "))

if temperatura < 10:
    print("Frio intenso. Agasalhe-se!")
elif temperatura < 20:
    print("Clima frio. Use um casaco.")
elif temperatura < 30:
    print("Clima agradável. Aproveite o dia!")
elif temperatura < 40:
    print("Calor moderado. Hidrate-se.")
else:
    print("Calor extremo. Evite exposição ao sol!")
