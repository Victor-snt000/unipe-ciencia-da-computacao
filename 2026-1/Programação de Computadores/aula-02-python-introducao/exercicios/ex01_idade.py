# Página 42
# Faça um algoritmo que receba o ano de nascimento de uma pessoa e o ano atual,
# calcule e mostre:
#   - A idade desta pessoa;
#   - Quantos anos ela terá em 2025;

ANO_REFERENCIA = 2025

nascimento = int(input("Digite o ano de nascimento: "))
ano_atual = int(input("Digite o ano atual: "))

print(f"Idade atual: {ano_atual - nascimento} anos")
print(f"Idade em {ANO_REFERENCIA}: {ANO_REFERENCIA - nascimento} anos")
