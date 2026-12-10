# Página 14 (slides) — Exercício 2
# Faça um programa que lê o nome e o salário de 3 funcionários e armazena em um
# dicionário. Ao final, exiba o funcionário com maior salário.

QUANTIDADE = 3

funcionarios = {}
while len(funcionarios) < QUANTIDADE:
    nome = input(f"Nome do funcionário {len(funcionarios) + 1}: ").strip()
    if nome in funcionarios:
        print("Esse funcionário já foi cadastrado.")
        continue
    funcionarios[nome] = float(input("Salário: R$ "))

# max() compara os pares (nome, salário) pelo salário (posição 1 de cada par)
mais_bem_pago, maior_salario = max(funcionarios.items(), key=lambda par: par[1])
print(f"Maior salário: {mais_bem_pago} - R$ {maior_salario:.2f}")
