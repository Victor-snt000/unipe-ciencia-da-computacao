# Página 2
# Exercício 02 — Calculadora com Validação
# Crie uma calculadora simples. O programa deve ler dois números reais (float) e
# um operador matemático (+, -, *, /). Em seguida, realize a operação e exiba o
# resultado formatado com duas casas decimais.
#
# Regras obrigatórias:
#   - Se o operador digitado não for +, -, * ou /, exibir "Operador inválido!"
#   - Se a operação for divisão e o segundo número for zero, exibir
#     "Erro: divisão por zero!"
#   - Caso contrário, exibir o resultado no formato: "Resultado: X.XX"
#
# Exemplo 1 — Entrada: 10 / 2 | Saída: Resultado: 5.00
# Exemplo 2 — Entrada: 8 / 0  | Saída: Erro: divisão por zero!

from operator import add, mul, sub, truediv

OPERACOES = {"+": add, "-": sub, "*": mul, "/": truediv}

a = float(input("Primeiro número: "))
operador = input("Operador (+, -, *, /): ").strip()
b = float(input("Segundo número: "))

if operador not in OPERACOES:
    print("Operador inválido!")
elif operador == "/" and b == 0:
    print("Erro: divisão por zero!")
else:
    print(f"Resultado: {OPERACOES[operador](a, b):.2f}")
