# Lista de exercícios (.txt) — Exercício 2 (Listas em Python)
# Votação de Candidatos
# Em uma eleição com 3 candidatos, cada eleitor vota digitando 1, 2 ou 3. Faça
# um programa que leia os votos de 8 eleitores em uma lista e, ao final, calcule
# e exiba: a quantidade de votos de cada candidato, o candidato com mais votos
# (vencedor) e o percentual de votos de cada candidato em relação ao total.
#
# Exemplo de saída:
#   Candidato 1: 3 votos (37.5%)
#   Candidato 2: 2 votos (25.0%)
#   Candidato 3: 3 votos (37.5%)
#   Empate entre candidato 1 e 3

ELEITORES = 8
CANDIDATOS = (1, 2, 3)

votos = []
while len(votos) < ELEITORES:
    voto = int(input(f"Voto do eleitor {len(votos) + 1} (1, 2 ou 3): "))
    if voto in CANDIDATOS:
        votos.append(voto)
    else:
        print("Voto inválido! Digite 1, 2 ou 3.")

contagem = [votos.count(candidato) for candidato in CANDIDATOS]

for candidato, quantidade in zip(CANDIDATOS, contagem, strict=True):
    percentual = quantidade / len(votos) * 100
    unidade = "voto" if quantidade == 1 else "votos"
    print(f"Candidato {candidato}: {quantidade} {unidade} ({percentual:.1f}%)")

mais_votos = max(contagem)
vencedores = [
    str(c) for c, quantidade in zip(CANDIDATOS, contagem, strict=True) if quantidade == mais_votos
]

if len(vencedores) == 1:
    print(f"Vencedor: candidato {vencedores[0]}")
else:
    *outros, ultimo = vencedores
    print(f"Empate entre candidato {', '.join(outros)} e {ultimo}")
