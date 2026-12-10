# Página 24
# Um determinado clube de futebol pretende classificar seus atletas em
# categorias. Para isso, o clube contratou você para criar um programa que
# executasse essa tarefa. Baseada na tabela de categorias do clube, construa um
# programa que solicite a idade de um atleta e imprima sua categoria;
#   - De 05 a 10 anos – Infantil;
#   - De 11 a 15 anos – Juvenil;
#   - De 16 a 20 anos – Júnior;
#   - De 21 a 25 anos – Profissional;

idade = int(input("Digite a idade do atleta: "))

if 5 <= idade <= 10:
    categoria = "Infantil"
elif 11 <= idade <= 15:
    categoria = "Juvenil"
elif 16 <= idade <= 20:
    categoria = "Júnior"
elif 21 <= idade <= 25:
    categoria = "Profissional"
else:
    categoria = "Sem categoria (idade fora da tabela do clube)"

print(f"Categoria: {categoria}")
