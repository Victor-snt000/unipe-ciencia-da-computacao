# Página 3
# Exercício 04 — Caixa Registradora
# Escreva um programa que simule uma caixa registradora. O programa deve ficar em
# loop lendo o preço de produtos. A cada produto, pergunte se deseja adicionar
# mais itens (s/n).
#
#   - Acumule o total da compra enquanto o usuário responder "s".
#   - Se o preço digitado for menor ou igual a zero, exibir
#     "Preço inválido! Digite novamente." e não adicionar ao total.
#   - Ao encerrar (resposta "n"), exibir o total da compra.
#   - Se o total for maior que R$ 200,00, aplicar 10% de desconto e exibir o
#     valor com desconto.
#   - Se o total for maior que R$ 500,00, aplicar 15% de desconto.
#
# Exemplo de execução:
#   Preço do produto: 80.00
#   Adicionar mais? (s/n): s
#   Preço do produto: 150.00
#   Adicionar mais? (s/n): n
#   Total: R$ 230.00
#   Desconto de 10%: R$ 23.00
#   Total com desconto: R$ 207.00

total = 0.0

resposta = "s"
while resposta == "s":
    preco = float(input("Preço do produto: "))
    if preco <= 0:
        print("Preço inválido! Digite novamente.")
        continue

    total += preco
    resposta = input("Adicionar mais? (s/n): ").strip().lower()

print(f"Total: R$ {total:.2f}")

if total > 500:
    percentual = 15
elif total > 200:
    percentual = 10
else:
    percentual = 0

if percentual:
    desconto = total * percentual / 100
    print(f"Desconto de {percentual}%: R$ {desconto:.2f}")
    print(f"Total com desconto: R$ {total - desconto:.2f}")
