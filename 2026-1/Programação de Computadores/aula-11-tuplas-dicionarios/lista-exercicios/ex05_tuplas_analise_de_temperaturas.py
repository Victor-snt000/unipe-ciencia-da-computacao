# Lista de exercícios (.txt) — Exercício 5 (Tuplas)
# Análise de Temperaturas
# Crie uma tupla com as temperaturas registradas durante os 7 dias de uma semana
# (valores fixos no código, sem usar input). Em seguida, percorra a tupla usando
# for e calcule e exiba: a temperatura mais alta da semana sem usar max(), a
# temperatura mais baixa da semana sem usar min(), a média das temperaturas com
# 2 casas decimais, a quantidade de dias com temperatura acima da média e a
# quantidade de dias com temperatura abaixo da média. Lembre-se: tuplas são
# imutáveis — você não pode alterar os valores, apenas lê-los.
#
# Exemplo de saída:
#   Maior: 35.0 | Menor: 22.5 | Média: 28.64 |
#   Dias acima da média: 3 | Dias abaixo da média: 4

temperaturas = (30.0, 32.5, 25.0, 22.5, 35.0, 28.0, 27.5)

maior = menor = temperaturas[0]
soma = 0
for temperatura in temperaturas:
    maior = max(maior, temperatura)
    menor = min(menor, temperatura)
    soma += temperatura

media = soma / len(temperaturas)

acima = 0
abaixo = 0
for temperatura in temperaturas:
    if temperatura > media:
        acima += 1
    elif temperatura < media:
        abaixo += 1

print(f"Maior: {maior} | Menor: {menor} | Média: {media:.2f}")
print(f"Dias acima da média: {acima} | Dias abaixo da média: {abaixo}")
