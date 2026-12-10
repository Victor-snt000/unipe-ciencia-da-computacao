# Página 30
# Cada espectador de um cinema respondeu a um questionário no qual constava sua
# opinião em relação ao filme: ótimo – 3, bom – 2, regular – 1. Faça um programa
# que receba a opinião de 15 espectadores, calcule e mostre:
#   - A quantidade de pessoas que responderam ótimo;
#   - A quantidade de pessoas que responderam bom;
#   - A quantidade de pessoas que responderam regular;

contagem = {3: 0, 2: 0, 1: 0}

for i in range(1, 16):
    opiniao = int(input(f"Opinião do espectador {i} (3-ótimo, 2-bom, 1-regular): "))
    while opiniao not in contagem:
        opiniao = int(input("Opção inválida. Digite 3, 2 ou 1: "))
    contagem[opiniao] += 1

print(f"Ótimo: {contagem[3]}")
print(f"Bom: {contagem[2]}")
print(f"Regular: {contagem[1]}")
