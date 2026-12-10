# Páginas 2 e 3
# Exercício 03 — Controle de Acesso com Tentativas
# Implemente um sistema de login simples. O usuário correto é "aluno" e a senha
# correta é "python2024". O programa deve permitir no máximo 3 tentativas de
# login.
#
#   - A cada tentativa incorreta, informe ao usuário quantas tentativas ainda
#     restam.
#   - Se o usuário digitar o nome correto MAS a senha errada, exibir
#     "Senha incorreta."
#   - Se digitar o nome errado, exibir "Usuário não encontrado."
#   - Se acertar, exibir "Acesso concedido! Bem-vindo." e encerrar.
#   - Após 3 tentativas sem sucesso, exibir
#     "Acesso bloqueado. Tente novamente mais tarde."
#
# Exemplo de execução:
#   Usuário: aluno
#   Senha: 12345
#   Senha incorreta. Tentativas restantes: 2
#   Usuário: aluno
#   Senha: python2024
#   Acesso concedido! Bem-vindo.
#
# Dica: Use uma variável contadora de tentativas e o while para repetir o bloco
# de login.

USUARIO_CORRETO = "aluno"
SENHA_CORRETA = "python2024"
MAX_TENTATIVAS = 3

tentativas = 0
while tentativas < MAX_TENTATIVAS:
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuario == USUARIO_CORRETO and senha == SENHA_CORRETA:
        print("Acesso concedido! Bem-vindo.")
        break

    tentativas += 1
    motivo = (
        "Senha incorreta." if usuario == USUARIO_CORRETO else "Usuário não encontrado."
    )
    print(f"{motivo} Tentativas restantes: {MAX_TENTATIVAS - tentativas}")
else:
    print("Acesso bloqueado. Tente novamente mais tarde.")
