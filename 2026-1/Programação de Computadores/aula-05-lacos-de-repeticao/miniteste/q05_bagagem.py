# Questão 5
# Uma companhia aérea de baixo custo criou um sistema de precificação dinâmica
# para as bagagens despachadas. O preço cobrado depende do peso da mala e da
# antecedência com que a bagagem foi registrada no site (em dias antes do voo).
# As regras são:
#
#   TABELA DE TARIFAS — BAGAGEM
#   - Peso até 10 kg e registro com 7 ou mais dias de antecedência
#       → "Bagagem gratuita"
#   - Peso até 10 kg e registro com menos de 7 dias → "Taxa de R$ 50,00"
#   - Peso entre 10 kg e 23 kg (inclusive) → "Taxa de R$ 120,00"
#   - Peso acima de 23 kg → "Taxa de R$ 250,00 — excesso de bagagem"
#
# Escreva um programa Python com as variáveis peso (float) e dias_antecedencia
# (int). Aplique corretamente if, elif, else e o operador and para exibir a
# tarifa correspondente. Teste com peso = 8.5 e dias_antecedencia = 10.
# Saída esperada: Bagagem gratuita

peso = 8.5
dias_antecedencia = 10

if peso <= 10 and dias_antecedencia >= 7:
    print("Bagagem gratuita")
elif peso <= 10:
    print("Taxa de R$ 50,00")
elif peso <= 23:
    print("Taxa de R$ 120,00")
else:
    print("Taxa de R$ 250,00 — excesso de bagagem")
