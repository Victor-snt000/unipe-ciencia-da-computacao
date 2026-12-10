# Página 32
# Faça um programa que lê o número de gols marcados pelo Flamengo e o número de
# gols marcados pelo Vasco. Escrever o nome do time vencedor. Caso não haja
# vencedor, escrever EMPATE;

gols_flamengo = int(input("Gols do Flamengo: "))
gols_vasco = int(input("Gols do Vasco: "))

if gols_flamengo > gols_vasco:
    print("Flamengo")
elif gols_vasco > gols_flamengo:
    print("Vasco")
else:
    print("EMPATE")
