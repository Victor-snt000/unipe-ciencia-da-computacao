# Página 14 (slides) — Exercício 1
# Crie uma tupla com as notas de 5 disciplinas. Exiba a maior e a menor nota sem
# usar max() e min(), usando for para percorrer a tupla.

notas = (7.5, 9.0, 6.0, 8.5, 5.5)

maior = menor = notas[0]
for nota in notas:
    maior = max(maior, nota)
    menor = min(menor, nota)

print(f"Notas: {notas}")
print(f"Maior nota: {maior}")
print(f"Menor nota: {menor}")
