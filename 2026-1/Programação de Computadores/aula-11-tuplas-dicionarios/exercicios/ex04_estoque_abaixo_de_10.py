# Página 14 (slides) — Exercício 3
# Crie um dicionário com o estoque de 4 produtos. Percorra o dicionário e exiba
# os produtos com estoque abaixo de 10 unidades com a mensagem 'Repor!'.

ESTOQUE_MINIMO = 10

estoque = {"Arroz": 5, "Feijão": 30, "Óleo": 8, "Açúcar": 25}

for produto, quantidade in estoque.items():
    if quantidade < ESTOQUE_MINIMO:
        print(f"{produto}: {quantidade} unidades - Repor!")
