# Lista de exercícios (.txt) — Exercício 3 (Listas em Python)
# Estoque de Produtos
# Faça um programa que leia o nome e a quantidade em estoque de 5 produtos,
# armazenando os nomes em uma lista e as quantidades em outra lista paralela.
# Após a leitura, exiba: todos os produtos com estoque abaixo de 10 unidades com
# a mensagem "Repor estoque!", todos os produtos com estoque entre 10 e 50
# unidades com a mensagem "Estoque regular.", e todos os produtos com estoque
# acima de 50 unidades com a mensagem "Estoque OK.". Ao final, exiba o nome do
# produto com maior quantidade em estoque.
#
# Exemplo de saída:
#   Arroz - 5 unidades: Repor estoque!
#   Feijao - 30 unidades: Estoque regular.
#   Oleo - 80 unidades: Estoque OK.
#   Produto com mais estoque: Oleo.

QUANTIDADE = 5

produtos = []
estoques = []
while len(produtos) < QUANTIDADE:
    produtos.append(input(f"Nome do produto {len(produtos) + 1}: ").strip())
    estoques.append(int(input("Quantidade em estoque: ")))

for produto, estoque in zip(produtos, estoques, strict=True):
    if estoque < 10:
        situacao = "Repor estoque!"
    elif estoque <= 50:
        situacao = "Estoque regular."
    else:
        situacao = "Estoque OK."
    print(f"{produto} - {estoque} unidades: {situacao}")

print(f"Produto com mais estoque: {produtos[estoques.index(max(estoques))]}.")
