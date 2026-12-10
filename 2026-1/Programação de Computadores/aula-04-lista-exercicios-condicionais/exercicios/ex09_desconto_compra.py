# Página 2
# 9. Leia o valor de uma compra.
#    Se o valor for maior que 100, aplique 10% de desconto e mostre o valor final.

DESCONTO = 0.10

valor = float(input("Digite o valor da compra: R$ "))

if valor > 100:
    valor *= 1 - DESCONTO

print(f"Valor final: R$ {valor:.2f}")
