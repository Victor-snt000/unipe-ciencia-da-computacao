# Lista de exercícios (.txt) — Exercício 1 (Listas em Python)
# Temperatura da Semana
# Faça um programa que leia as temperaturas registradas durante 7 dias da semana
# em uma lista. Após a leitura, percorra a lista e exiba apenas os dias em que a
# temperatura foi acima de 30°C, informando o número do dia e a temperatura. Ao
# final, exiba também a temperatura média da semana com 2 casas decimais.
#
# Exemplo de saída:
#   Dia 2: 32.5°C (acima de 30)
#   Dia 5: 35.0°C (acima de 30)
#   Média da semana: 28.64°C

DIAS = 7
LIMITE = 30

temperaturas = [
    float(input(f"Temperatura do dia {dia}: ")) for dia in range(1, DIAS + 1)
]

for dia, temperatura in enumerate(temperaturas, start=1):
    if temperatura > LIMITE:
        print(f"Dia {dia}: {temperatura:.1f}°C (acima de {LIMITE})")

print(f"Média da semana: {sum(temperaturas) / len(temperaturas):.2f}°C")
