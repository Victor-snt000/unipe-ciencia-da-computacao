# Página 14
# Faça um programa que verifica a validade de uma senha fornecida pelo usuário.
# Se o usuário digitar a senha '123456', escrever a mensagem 'Acesso liberado'.
# Caso contrário, escrever 'Acesso negado';

SENHA_CORRETA = "123456"

senha = input("Digite a senha: ")

print("Acesso liberado" if senha == SENHA_CORRETA else "Acesso negado")
