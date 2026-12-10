# Página 1
# Exercício 01 — Minha Primeira Lista
# Crie uma lista com os nomes de 5 frutas diretamente no código (sem usar
# input). Em seguida, exiba cada fruta numerada a partir de 1, o total de frutas
# e a primeira e a última fruta da lista.
#
# Saída esperada:
#   1. Maçã
#   2. Banana
#   3. Laranja
#   4. Uva
#   5. Manga
#   Total de frutas: 5
#   Primeira: Maçã | Última: Manga

frutas = ["Maçã", "Banana", "Laranja", "Uva", "Manga"]

for posicao, fruta in enumerate(frutas, start=1):
    print(f"{posicao}. {fruta}")

print(f"Total de frutas: {len(frutas)}")
print(f"Primeira: {frutas[0]} | Última: {frutas[-1]}")
