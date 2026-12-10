# Lista de exercícios (.txt) — Exercício 6 (Dicionários)
# Cadastro de Produtos
# Faça um programa que leia o nome e o preço de 4 produtos e armazene cada
# produto como um dicionário dentro de uma lista, no formato:
# produto = {'nome': nome, 'preco': preco}. Após cadastrar todos os produtos,
# percorra a lista de dicionários com for e exiba: todos os produtos com nome e
# preço formatado em R$, o produto mais caro (nome e preço), o produto mais
# barato (nome e preço) e a média de preços com 2 casas decimais. Ao final,
# pergunte ao usuário um nome de produto e informe se ele está cadastrado ou não
# usando o operador in percorrendo a lista.
#
# Exemplo de saída:
#   1. Arroz - R$ 8.50
#   2. Feijao - R$ 6.90
#   Mais caro: Oleo - R$ 12.00
#   Mais barato: Sal - R$ 2.50
#   Media: R$ 7.48
#   'Arroz' encontrado no cadastro.

from decimal import ROUND_HALF_UP, Decimal

QUANTIDADE = 4
CENTAVOS = Decimal("0.01")

produtos = []
while len(produtos) < QUANTIDADE:
    nome = input(f"Nome do produto {len(produtos) + 1}: ").strip()
    preco = Decimal(
        input("Preço: R$ ")
    )  # Decimal evita erros de arredondamento com dinheiro
    produtos.append({"nome": nome, "preco": preco})

mais_caro = mais_barato = produtos[0]
soma = Decimal(0)
for posicao, produto in enumerate(produtos, start=1):
    print(f"{posicao}. {produto['nome']} - R$ {produto['preco']:.2f}")
    soma += produto["preco"]
    if produto["preco"] > mais_caro["preco"]:
        mais_caro = produto
    if produto["preco"] < mais_barato["preco"]:
        mais_barato = produto

print(f"Mais caro: {mais_caro['nome']} - R$ {mais_caro['preco']:.2f}")
print(f"Mais barato: {mais_barato['nome']} - R$ {mais_barato['preco']:.2f}")
media = (soma / len(produtos)).quantize(CENTAVOS, rounding=ROUND_HALF_UP)
print(f"Média: R$ {media}")

busca = input("Digite o nome de um produto: ").strip()
if busca in [produto["nome"] for produto in produtos]:
    print(f"'{busca}' encontrado no cadastro.")
else:
    print(f"'{busca}' não encontrado no cadastro.")
