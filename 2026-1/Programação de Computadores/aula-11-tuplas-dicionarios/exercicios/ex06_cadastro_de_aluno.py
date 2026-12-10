# Página 13 (slides) — Exercício Proposto: Cadastro de Aluno
# Faça um programa que leia os dados de um aluno e armazene em um dicionário com
# as chaves 'nome', 'idade', 'nota1', 'nota2'. Em seguida, calcule a média das
# notas, adicione ao dicionário com a chave 'media' e exiba:
#   - Todos os dados do aluno percorrendo o dicionário com for e .items()
#   - A situação: Aprovado (>= 7), Recuperação (>= 5), Reprovado (< 5)

aluno = {
    "nome": input("Nome: ").strip(),
    "idade": int(input("Idade: ")),
    "nota1": float(input("Nota 1: ")),
    "nota2": float(input("Nota 2: ")),
}
aluno["media"] = (aluno["nota1"] + aluno["nota2"]) / 2

for chave, valor in aluno.items():
    print(f"{chave}: {valor}")

if aluno["media"] >= 7:
    print("Aprovado")
elif aluno["media"] >= 5:
    print("Recuperação")
else:
    print("Reprovado")
