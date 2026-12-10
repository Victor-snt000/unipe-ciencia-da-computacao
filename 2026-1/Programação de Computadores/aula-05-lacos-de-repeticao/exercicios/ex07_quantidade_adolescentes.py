# Página 17
# Faça um programa que lê a idade de várias pessoas (enquanto o usuário digitar
# valores positivos). Em seguida, o algoritmo deverá apresentar a quantidade de
# adolescentes (de 12 a 17 anos);

adolescentes = 0

idade = int(input("Digite a idade: "))
while idade > 0:
    if 12 <= idade <= 17:
        adolescentes += 1
    idade = int(input("Digite a idade: "))

print(f"Quantidade de adolescentes: {adolescentes}")
