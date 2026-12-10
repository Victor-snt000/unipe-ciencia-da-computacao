# Página 28
# Faça um programa que lê a resposta de 15 usuários para a seguinte pergunta:
# "Você gosta de beterraba? Digite 1 para SIM e 2 para NÃO". Após a coleta da
# resposta de cada usuário, o algoritmo deverá exibir a quantidade de respostas
# para cada opção;

sim = 0
nao = 0

for _ in range(15):
    resposta = int(input("Você gosta de beterraba? Digite 1 para SIM e 2 para NÃO: "))
    while resposta not in (1, 2):
        resposta = int(input("Opção inválida. Digite 1 para SIM e 2 para NÃO: "))

    if resposta == 1:
        sim += 1
    else:
        nao += 1

print(f"Responderam SIM: {sim}")
print(f"Responderam NÃO: {nao}")
