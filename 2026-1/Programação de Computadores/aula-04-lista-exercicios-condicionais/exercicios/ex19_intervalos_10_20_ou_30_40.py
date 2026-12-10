# Página 3
# 19. Leia um número e informe se ele está em um dos intervalos:
#     - entre 10 e 20
#     - entre 30 e 40

numero = float(input("Digite um número: "))

if 10 <= numero <= 20 or 30 <= numero <= 40:
    print("Está em um dos intervalos")
else:
    print("Não está em nenhum dos intervalos")
