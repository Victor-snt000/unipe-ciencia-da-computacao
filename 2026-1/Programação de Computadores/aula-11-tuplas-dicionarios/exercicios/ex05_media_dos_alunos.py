# Página 14 (slides) — Exercício 4
# Leia o nome e as 3 notas de 4 alunos. Armazene cada aluno como um dicionário
# dentro de uma lista. Exiba a média de cada aluno e a média geral da turma.

QUANTIDADE_ALUNOS = 4
QUANTIDADE_NOTAS = 3

alunos = []
for numero in range(1, QUANTIDADE_ALUNOS + 1):
    nome = input(f"Nome do aluno {numero}: ").strip()
    notas = [
        float(input(f"  Nota {i} de {nome}: ")) for i in range(1, QUANTIDADE_NOTAS + 1)
    ]
    alunos.append({"nome": nome, "notas": notas})

soma_das_medias = 0
for aluno in alunos:
    media = sum(aluno["notas"]) / len(aluno["notas"])
    soma_das_medias += media
    print(f"{aluno['nome']}: média {media:.2f}")

print(f"Média geral da turma: {soma_das_medias / len(alunos):.2f}")
