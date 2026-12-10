# Questão 3
# Um e-commerce de eletrônicos oferece diferentes tipos de garantia conforme o
# valor e a categoria do produto. O sistema de pós-venda precisa informar
# automaticamente ao cliente qual garantia se aplica à sua compra, de acordo com
# as regras abaixo:
#
#   REGRAS DE GARANTIA
#   - Produto da categoria "premium" e valor acima de R$ 2.000
#       → "Garantia estendida de 3 anos"
#   - Produto da categoria "premium" e valor até R$ 2.000
#       → "Garantia estendida de 2 anos"
#   - Qualquer outro produto → "Garantia padrão de 1 ano"
#
# Escreva um programa Python com as variáveis categoria (string) e valor (float).
# Use if, elif e o operador and para exibir a garantia correta. Teste com
# categoria = "premium" e valor = 2500.00.

categoria = "premium"
valor = 2500.00

if categoria == "premium" and valor > 2000:
    print("Garantia estendida de 3 anos")
elif categoria == "premium":
    print("Garantia estendida de 2 anos")
else:
    print("Garantia padrão de 1 ano")
