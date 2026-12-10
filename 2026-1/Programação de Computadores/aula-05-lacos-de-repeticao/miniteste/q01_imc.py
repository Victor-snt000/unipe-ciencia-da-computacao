# Questão 1
# Uma rede de academias quer automatizar a classificação dos seus alunos com
# base no IMC (Índice de Massa Corporal). O nutricionista da rede forneceu a
# tabela de referência abaixo para que o sistema possa emitir uma mensagem
# personalizada a cada avaliação.
#
#   TABELA DE CLASSIFICAÇÃO — IMC
#   - IMC menor que 18.5 → exibir "Abaixo do peso"
#   - IMC entre 18.5 e 24.9 → exibir "Peso normal"
#   - IMC entre 25.0 e 29.9 → exibir "Sobrepeso"
#   - IMC igual ou maior que 30.0 → exibir "Obesidade"
#
# Escreva um programa Python que receba uma variável imc com um valor numérico e
# exiba a classificação correspondente usando if, elif e else. Considere o valor
# imc = 22.3 para testar.
# Saída esperada: Peso normal

imc = 22.3

if imc < 18.5:
    print("Abaixo do peso")
elif imc < 25:
    print("Peso normal")
elif imc < 30:
    print("Sobrepeso")
else:
    print("Obesidade")
