# Páginas 1 e 2
# 6. Leia a nota de um aluno e informe sua situação:
#    - Aprovado (nota ≥ 7)
#    - Recuperação (nota ≥ 5 e < 7)
#    - Reprovado (nota < 5)

nota = float(input("Digite a nota do aluno: "))

if nota >= 7:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")
