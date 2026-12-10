# Página 13
# Faça um programa que receba três notas de um aluno, calcule sua média final e
# diga se o mesmo está aprovado ou reprovado (se sua média for maior que 5,
# estará aprovado);

MEDIA_MINIMA = 5

notas = [float(input(f"Digite a nota {i}: ")) for i in range(1, 4)]
media = sum(notas) / len(notas)

situacao = "aprovado" if media > MEDIA_MINIMA else "reprovado"
print(f"Média final: {media:.2f} - Aluno {situacao}")
