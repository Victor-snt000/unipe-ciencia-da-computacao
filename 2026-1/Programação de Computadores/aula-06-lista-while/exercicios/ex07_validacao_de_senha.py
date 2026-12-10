# Página 3
# Exercício 07 — Validação de Senha
# Crie um programa de cadastro de senha. O sistema deve solicitar ao usuário que
# crie uma senha e só aceitá-la quando ela atender a todos os critérios abaixo
# simultaneamente:
#   - Possuir mais de 6 caracteres de comprimento.
#   - Não ser igual à sequência proibida "123456".
#   - Não ser igual à sequência proibida "abcdef".
#
# Enquanto a senha não atender a todos os critérios, o programa deve continuar
# solicitando uma nova tentativa, informando ao usuário qual critério não foi
# satisfeito. Quando a senha for válida, exiba a mensagem de confirmação.

TAMANHO_MINIMO = 6
PROIBIDAS = ("123456", "abcdef")


def criterios_violados(senha):
    violados = []
    if len(senha) <= TAMANHO_MINIMO:
        violados.append(f"A senha deve ter mais de {TAMANHO_MINIMO} caracteres.")
    if senha in PROIBIDAS:
        violados.append(f'A senha não pode ser "{senha}" (sequência proibida).')
    return violados


senha = input("Crie uma senha: ")
violados = criterios_violados(senha)
while violados:
    print(*violados, sep="\n")
    senha = input("Tente novamente: ")
    violados = criterios_violados(senha)

print("Senha cadastrada com sucesso!")
