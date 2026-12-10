# Página 4
# Exercício 05 — Analisador de Notas da Turma
# Faça um programa que leia as notas de uma turma. O usuário informa quantos
# alunos há na turma e depois digita a nota de cada um (de 0 a 10). Ao final, o
# programa deve exibir:
#
#   - A média da turma com duas casas decimais.
#   - A maior nota registrada.
#   - A menor nota registrada.
#   - A quantidade de alunos aprovados (nota >= 7.0).
#   - A quantidade de alunos em recuperação (nota >= 5.0 e < 7.0).
#   - A quantidade de alunos reprovados (nota < 5.0).
#   - Se a média da turma for >= 7.0, exibir "Turma com bom desempenho!". Caso
#     contrário, "Turma precisa de atenção."
#
# Dica: Use variáveis acumuladoras para soma, maior e menor. Atualize-as a cada
# iteração do while.

quantidade = int(input("Quantidade de alunos: "))
while quantidade <= 0:
    quantidade = int(input("A turma precisa ter ao menos 1 aluno: "))

soma = 0.0
maior = None
menor = None
aprovados = recuperacao = reprovados = 0

lidos = 0
while lidos < quantidade:
    nota = float(input(f"Nota do aluno {lidos + 1}: "))
    while not 0 <= nota <= 10:
        nota = float(input("Nota inválida! Digite um valor de 0 a 10: "))

    soma += nota
    maior = nota if maior is None else max(maior, nota)
    menor = nota if menor is None else min(menor, nota)

    if nota >= 7:
        aprovados += 1
    elif nota >= 5:
        recuperacao += 1
    else:
        reprovados += 1
    lidos += 1

media = soma / quantidade

print(f"Média da turma: {media:.2f}")
print(f"Maior nota: {maior}")
print(f"Menor nota: {menor}")
print(f"Aprovados: {aprovados}")
print(f"Em recuperação: {recuperacao}")
print(f"Reprovados: {reprovados}")
print("Turma com bom desempenho!" if media >= 7 else "Turma precisa de atenção.")
