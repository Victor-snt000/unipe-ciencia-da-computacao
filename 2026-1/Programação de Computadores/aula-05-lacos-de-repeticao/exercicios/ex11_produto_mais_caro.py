# Página 29
# Faça um programa que recebe o preço de 10 produtos e exibe o valor do produto
# mais caro;

precos = [float(input(f"Preço do produto {i}: R$ ")) for i in range(1, 11)]

print(f"Produto mais caro: R$ {max(precos):.2f}")
