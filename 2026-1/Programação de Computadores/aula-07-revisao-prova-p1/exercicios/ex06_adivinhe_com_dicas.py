# Páginas 4 e 5
# Exercício 06 (⭐ bônus) — Jogo: Adivinhe o Número com Dicas Inteligentes
# Implemente um jogo completo. O número secreto é 73 (fixo no código). O jogador
# tem no máximo 5 tentativas para adivinhar.
#
#   - A cada tentativa, informe se o palpite foi maior ou menor que o secreto.
#   - Se o palpite estiver entre 5 unidades do número secreto (acima ou abaixo),
#     exibir "Quente! Muito perto!"
#   - Se estiver entre 6 e 20 unidades de diferença, exibir "Morno..."
#   - Se a diferença for maior que 20, exibir "Frio! Muito longe."
#   - Se acertar, exibir "Parabéns! Você acertou em X tentativa(s)!" e encerrar.
#   - Se esgotar as 5 tentativas, exibir "Game over! O número era 73."
#   - Ao final (acerto ou derrota), exibir o total de tentativas usadas.
#
# Exemplo de execução (trecho):
#   Tentativa 1: 50
#   Frio! Muito longe. O número é maior.
#   Tentativa 2: 70
#   Quente! Muito perto! O número é maior.
#   Tentativa 3: 73
#   Parabéns! Você acertou em 3 tentativa(s)!
#   Total de tentativas usadas: 3
#
# Dica: Para calcular a diferença, use abs(palpite - secreto). abs() retorna o
# valor absoluto (sempre positivo).

SECRETO = 73
MAX_TENTATIVAS = 5

tentativas = 0
while tentativas < MAX_TENTATIVAS:
    tentativas += 1
    palpite = int(input(f"Tentativa {tentativas}: "))

    if palpite == SECRETO:
        print(f"Parabéns! Você acertou em {tentativas} tentativa(s)!")
        break

    diferenca = abs(palpite - SECRETO)
    if diferenca <= 5:
        dica = "Quente! Muito perto!"
    elif diferenca <= 20:
        dica = "Morno..."
    else:
        dica = "Frio! Muito longe."

    direcao = "maior" if palpite < SECRETO else "menor"
    print(f"{dica} O número é {direcao}.")
else:
    print(f"Game over! O número era {SECRETO}.")

print(f"Total de tentativas usadas: {tentativas}")
