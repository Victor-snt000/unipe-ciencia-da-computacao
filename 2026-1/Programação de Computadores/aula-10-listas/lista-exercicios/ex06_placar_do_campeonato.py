# Página 4
# Exercício 06 — Placar do Campeonato
# Leia os nomes e pontuações de 5 times usando while. Armazene os nomes em uma
# lista e as pontuações em outra lista na mesma posição. Ao final exiba o placar
# completo formatado, o time campeão (maior pontuação) e o time lanterna (menor
# pontuação).
#
# Dica: Use duas listas paralelas: times[i] e pontos[i] sempre correspondem ao
# mesmo time. Para encontrar o campeão, guarde o índice do maior valor.

QUANTIDADE = 5

times = []
pontos = []
while len(times) < QUANTIDADE:
    posicao = len(times) + 1
    times.append(input(f"Nome do time {posicao}: ").strip())
    pontos.append(int(input(f"Pontos do time {posicao}: ")))

print("\n=== PLACAR ===")
for i in range(QUANTIDADE):
    print(f"{times[i]:<20} {pontos[i]:>3} pts")

indice_campeao = pontos.index(max(pontos))
indice_lanterna = pontos.index(min(pontos))
print(f"\nCampeão: {times[indice_campeao]} ({pontos[indice_campeao]} pts)")
print(f"Lanterna: {times[indice_lanterna]} ({pontos[indice_lanterna]} pts)")
