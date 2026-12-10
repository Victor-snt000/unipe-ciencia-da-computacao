# Página 14
# Faça um programa que repita as seguintes tarefas, até que a palavra 'nao' seja
# digitada:
#   - Leia a distância percorrida por um atleta;
#   - Leia o tempo que o atleta levou para percorrer a distância;
#   - Calcule e exiba sua velocidade média:
#       - Velocidade = distancia / tempo;
#   - Pergunte ao usuário se o mesmo quer continuar a executar o programa
#     (o usuário responderá 'sim' ou 'nao');

continuar = "sim"
while continuar != "nao":
    distancia = float(input("Distância percorrida: "))
    tempo = float(input("Tempo gasto: "))

    if tempo > 0:
        print(f"Velocidade média: {distancia / tempo:.2f}")
    else:
        print("Erro: o tempo deve ser maior que zero")

    continuar = input("Deseja continuar? (sim/nao): ").strip().lower()
