# Páginas 2 e 3
# Exercício 06 — Jogo: Adivinhe o Número
# Implemente um jogo interativo em que o programa escolhe internamente o número
# secreto 42 (fixo no código, sem uso de sorteio). O usuário deve tentar
# adivinhar esse número digitando seus palpites. A cada tentativa incorreta, o
# programa deve informar se o palpite foi maior ou menor do que o número
# secreto. O jogo termina somente quando o usuário acertar, e ao final deve-se
# exibir quantas tentativas foram necessárias.
#
# Exemplo de saída:
#   Tente adivinhar o número secreto!
#   Seu palpite: 20 → Muito baixo!
#   Seu palpite: 60 → Muito alto!
#   Seu palpite: 42 → Parabéns! Você acertou em 3 tentativas!

SECRETO = 42

print("Tente adivinhar o número secreto!")

tentativas = 1
palpite = int(input("Seu palpite: "))
while palpite != SECRETO:
    print("Muito baixo!" if palpite < SECRETO else "Muito alto!")
    tentativas += 1
    palpite = int(input("Seu palpite: "))

plural = "tentativa" if tentativas == 1 else "tentativas"
print(f"Parabéns! Você acertou em {tentativas} {plural}!")
