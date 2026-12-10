# Página 3
# Exercício 08 — Caixa Eletrônico
# Simule o funcionamento de um caixa eletrônico simplificado. O programa deve
# iniciar com um saldo de R$ 1.000,00 e apresentar ao usuário um menu de opções
# em loop. O menu deve oferecer as seguintes operações:
#   1 — Consultar saldo
#   2 — Realizar saque
#   3 — Realizar depósito
#   0 — Encerrar sessão
#
# Regras do sistema:
#   - No saque, o valor solicitado não pode ser maior que o saldo disponível e
#     não pode ser menor ou igual a zero.
#   - No depósito, o valor deve ser maior que zero.
#   - Qualquer opção diferente de 0, 1, 2 ou 3 deve exibir uma mensagem de opção
#     inválida.
#   - Ao encerrar, exibir o saldo final da sessão.

MENU = """
1 - Consultar saldo
2 - Realizar saque
3 - Realizar depósito
0 - Encerrar sessão"""

saldo = 1000.00

opcao = None
while opcao != 0:
    print(MENU)
    opcao = int(input("Escolha uma opção: "))

    match opcao:
        case 1:
            print(f"Saldo atual: R$ {saldo:.2f}")
        case 2:
            valor = float(input("Valor do saque: R$ "))
            if valor <= 0:
                print("Valor inválido: o saque deve ser maior que zero.")
            elif valor > saldo:
                print("Saldo insuficiente.")
            else:
                saldo -= valor
                print(f"Saque realizado. Saldo atual: R$ {saldo:.2f}")
        case 3:
            valor = float(input("Valor do depósito: R$ "))
            if valor <= 0:
                print("Valor inválido: o depósito deve ser maior que zero.")
            else:
                saldo += valor
                print(f"Depósito realizado. Saldo atual: R$ {saldo:.2f}")
        case 0:
            print(f"Sessão encerrada. Saldo final: R$ {saldo:.2f}")
        case _:
            print("Opção inválida!")
