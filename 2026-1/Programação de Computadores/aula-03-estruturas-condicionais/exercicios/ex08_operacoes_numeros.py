# Página 33
# Faça um programa que receba dois números e execute as operações listadas a
# seguir, de acordo com a escolha do usuário;
#
#   CÓDIGO    OPERAÇÃO
#   1         Média entre os números digitados
#   2         Diferença do maior pelo menor
#   3         Produto entre os números digitados
#   4         Divisão do primeiro pelo segundo

a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
codigo = int(input("Operação (1-Média, 2-Diferença, 3-Produto, 4-Divisão): "))

match codigo:
    case 1:
        print(f"Média: {(a + b) / 2:.2f}")
    case 2:
        print(f"Diferença do maior pelo menor: {max(a, b) - min(a, b):.2f}")
    case 3:
        print(f"Produto: {a * b:.2f}")
    case 4:
        if b == 0:
            print("Erro: divisão por zero")
        else:
            print(f"Divisão: {a / b:.2f}")
    case _:
        print("Código de operação inválido")
