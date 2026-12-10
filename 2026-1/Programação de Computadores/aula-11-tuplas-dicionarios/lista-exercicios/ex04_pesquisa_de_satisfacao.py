# Lista de exercícios (.txt) — Exercício 4 (Listas em Python; o txt traz "5 de 5", provável engano do professor)
# Pesquisa de Satisfação
# Uma empresa realizou uma pesquisa de satisfação com seus clientes. Cada
# cliente avaliou o atendimento com uma nota: 1 (ruim), 2 (regular), 3 (bom) ou
# 4 (excelente). Faça um programa que leia as notas de 10 clientes em uma lista
# e calcule e exiba: a quantidade de clientes que avaliaram como ruim, regular,
# bom e excelente, a nota média com 2 casas decimais, a porcentagem de clientes
# satisfeitos (nota 3 ou 4) e a porcentagem de clientes insatisfeitos (nota 1
# ou 2), e uma classificação geral: se a média for maior ou igual a 3.0 exibir
# "Atendimento aprovado!", caso contrário "Atendimento precisa melhorar!".
#
# Exemplo de saída:
#   Ruim: 1 (10%)
#   Regular: 2 (20%)
#   Bom: 4 (40%)
#   Excelente: 3 (30%)
#   Média: 3.00
#   Satisfeitos: 70%
#   Insatisfeitos: 30%
#   Atendimento aprovado!

CLIENTES = 10
AVALIACOES = {1: "Ruim", 2: "Regular", 3: "Bom", 4: "Excelente"}

notas = []
while len(notas) < CLIENTES:
    nota = int(
        input(
            f"Nota do cliente {len(notas) + 1} (1-ruim, 2-regular, 3-bom, 4-excelente): "
        )
    )
    if nota in AVALIACOES:
        notas.append(nota)
    else:
        print("Nota inválida! Digite um valor de 1 a 4.")

for nota, avaliacao in AVALIACOES.items():
    quantidade = notas.count(nota)
    print(f"{avaliacao}: {quantidade} ({quantidade / CLIENTES * 100:.0f}%)")

media = sum(notas) / CLIENTES
satisfeitos = notas.count(3) + notas.count(4)
insatisfeitos = notas.count(1) + notas.count(2)

print(f"Média: {media:.2f}")
print(f"Satisfeitos: {satisfeitos / CLIENTES * 100:.0f}%")
print(f"Insatisfeitos: {insatisfeitos / CLIENTES * 100:.0f}%")
print("Atendimento aprovado!" if media >= 3.0 else "Atendimento precisa melhorar!")
