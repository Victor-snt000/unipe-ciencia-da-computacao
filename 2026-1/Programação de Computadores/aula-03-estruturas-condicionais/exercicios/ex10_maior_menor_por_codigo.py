# Página 35
# Faça um programa que receba dois números e execute as operações listadas a
# seguir, de acordo com a escolha do usuário;
#
#   CÓDIGO            OPERAÇÃO
#   1 ou 2            Informar o maior número
#   3 ou 4            Informar o menor número
#   Outros códigos    Relatar erro de código

a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
codigo = int(input("Digite o código: "))

if codigo in (1, 2):
    print(f"Maior número: {max(a, b)}")
elif codigo in (3, 4):
    print(f"Menor número: {min(a, b)}")
else:
    print("Erro: código inválido")
