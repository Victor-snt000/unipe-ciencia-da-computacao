# Página 1
# 4. Leia três números e informe qual é o maior.

numeros = [float(input(f"Digite o número {i}: ")) for i in range(1, 4)]

print(f"O maior é {max(numeros)}")
