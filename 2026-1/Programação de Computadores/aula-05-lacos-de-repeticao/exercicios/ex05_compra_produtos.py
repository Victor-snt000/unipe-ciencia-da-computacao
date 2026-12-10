# Página 15
# Faça um programa que repita as seguintes tarefas, até que o código 0 seja
# digitado:
#   - Leia o código do produto;
#   - Leia a quantidade adquirida;
#   - Se o código for 1, escreva 'Caderno – R$ 12.00'; Se for 2, escreva
#     'Régua – R$ 2.50'; Se for 3, escreva 'Borracha – R$ 0.25'; Se for 4,
#     escreva 'Mochila – R$ 50.00';
#   - Calcule e exiba o total a ser pago (valor * quantidade);

PRODUTOS = {
    1: ("Caderno", 12.00),
    2: ("Régua", 2.50),
    3: ("Borracha", 0.25),
    4: ("Mochila", 50.00),
}

codigo = int(input("Código do produto (0 para sair): "))
while codigo != 0:
    quantidade = int(input("Quantidade adquirida: "))

    if codigo in PRODUTOS:
        nome, valor = PRODUTOS[codigo]
        print(f"{nome} – R$ {valor:.2f}")
        print(f"Total a pagar: R$ {valor * quantidade:.2f}")
    else:
        print("Código de produto inválido")

    codigo = int(input("Código do produto (0 para sair): "))
