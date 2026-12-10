# Página 4
# Exercício 07 — Removendo Duplicatas
# Leia números inteiros do usuário usando while até digitar 0. Armazene em uma
# lista, mas não permita duplicatas: se o número já estiver na lista, exibir
# 'Número já cadastrado!' e não adicionar. Ao final, exibir a lista sem
# duplicatas e o total de elementos únicos.
#
# Exemplo de execução:
#   Digite (0 para sair): 5
#   Digite (0 para sair): 3
#   Digite (0 para sair): 5
#   Número já cadastrado!
#   Digite (0 para sair): 0
#   Lista: [5, 3] | Total de únicos: 2

numeros = []

numero = int(input("Digite (0 para sair): "))
while numero != 0:
    if numero in numeros:
        print("Número já cadastrado!")
    else:
        numeros.append(numero)
    numero = int(input("Digite (0 para sair): "))

print(f"Lista: {numeros} | Total de únicos: {len(numeros)}")
