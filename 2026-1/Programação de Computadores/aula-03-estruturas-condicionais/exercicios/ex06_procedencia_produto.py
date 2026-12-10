# Página 25
# Faça um programa que leia o código de origem de um produto e mostre sua
# procedência. A procedência obedece a tabela a seguir:
#
#   Código de Origem    Procedência
#   1 ou 2              Sul
#   3 ou 4              Sudeste
#   5 ou 6              Norte
#   7 ou 8              Nordeste
#   9 ou 10             Centro-Oeste

PROCEDENCIAS = {
    1: "Sul",
    2: "Sul",
    3: "Sudeste",
    4: "Sudeste",
    5: "Norte",
    6: "Norte",
    7: "Nordeste",
    8: "Nordeste",
    9: "Centro-Oeste",
    10: "Centro-Oeste",
}

codigo = int(input("Digite o código de origem: "))

print(f"Procedência: {PROCEDENCIAS.get(codigo, 'código inválido')}")
