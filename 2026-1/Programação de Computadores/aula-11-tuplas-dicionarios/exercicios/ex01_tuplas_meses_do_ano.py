# Página 6 (slides)
# Exercício — Tuplas
#   1. Crie uma tupla com os meses do ano (12 elementos).
#   2. Exiba o primeiro e o último mês usando índices.
#   3. Exiba os meses do segundo semestre usando fatiamento.
#   4. Conte quantas vezes a letra 'o' aparece no mês 'outubro'.
#   5. Crie uma tupla com nome, idade e cidade de uma pessoa;
#      desempacote-a em três variáveis e exiba cada uma.

# 1
meses = (
    "Janeiro",
    "Fevereiro",
    "Março",
    "Abril",
    "Maio",
    "Junho",
    "Julho",
    "Agosto",
    "Setembro",
    "Outubro",
    "Novembro",
    "Dezembro",
)

# 2
print(f"Primeiro mês: {meses[0]}")
print(f"Último mês: {meses[-1]}")

# 3
print(f"Segundo semestre: {meses[6:]}")

# 4
outubro = meses[9]
print(f"A letra 'o' aparece {outubro.lower().count('o')} vezes em '{outubro.lower()}'")

# 5
pessoa = ("Ana", 21, "João Pessoa")
nome, idade, cidade = pessoa
print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Cidade: {cidade}")
