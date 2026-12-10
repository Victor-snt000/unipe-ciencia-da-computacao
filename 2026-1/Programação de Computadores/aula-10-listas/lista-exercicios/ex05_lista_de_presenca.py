# Página 3
# Exercício 05 — Lista de Presença
# Crie um programa de lista de presença. O usuário digita nomes de alunos usando
# while até digitar 'fim'. O programa armazena os nomes em uma lista e ao final
# exibe a lista completa, o total de alunos e verifica se um nome específico
# (lido do usuário) está na lista.
#
# Exemplo de execução:
#   Digite o nome (ou 'fim'): Ana
#   Digite o nome (ou 'fim'): João
#   Digite o nome (ou 'fim'): fim
#   Presentes: ['Ana', 'João']
#   Total: 2 alunos
#   Verificar presença de: João
#   João está presente! ✓

presentes = []

nome = input("Digite o nome (ou 'fim'): ").strip()
while nome.lower() != "fim":
    presentes.append(nome)
    nome = input("Digite o nome (ou 'fim'): ").strip()

total = len(presentes)
print(f"Presentes: {presentes}")
print(f"Total: {total} {'aluno' if total == 1 else 'alunos'}")

procurado = input("Verificar presença de: ").strip()
if procurado in presentes:
    print(f"{procurado} está presente! ✓")
else:
    print(f"{procurado} não está presente.")
