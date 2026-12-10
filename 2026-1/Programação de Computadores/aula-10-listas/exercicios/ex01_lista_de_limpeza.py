# Página 10 (slides)
# Exercício
# 1. Criar uma lista contendo os seguintes elementos: Detergente, Desinfetante,
#    Água Sanitária, Sabão em pó, Luvas, Papel toalha.
# 2. Imprimir a lista
# 3. Mude o primeiro elemento da lista para Sabão em barra
# 4. Printe o tamanho da lista
# 5. Printe o último elemento da lista
# 6. Delete o Desinfetante
# 7. Criar uma segunda lista contendo: Esponja, Vassoura, Espanador
# 8. Concatene esse lista à primeira

# 1 e 2
produtos = [
    "Detergente",
    "Desinfetante",
    "Água Sanitária",
    "Sabão em pó",
    "Luvas",
    "Papel toalha",
]
print(produtos)

# 3
produtos[0] = "Sabão em barra"

# 4
print(f"Tamanho da lista: {len(produtos)}")

# 5
print(f"Último elemento: {produtos[-1]}")

# 6
produtos.remove("Desinfetante")

# 7
utensilios = ["Esponja", "Vassoura", "Espanador"]

# 8
produtos += utensilios
print(produtos)
