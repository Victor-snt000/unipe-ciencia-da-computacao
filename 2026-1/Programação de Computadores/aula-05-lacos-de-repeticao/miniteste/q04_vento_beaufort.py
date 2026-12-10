# Questão 4
# Um estudante de programação foi contratado para criar um sistema que classifica
# a velocidade do vento de acordo com a escala de Beaufort (versão simplificada).
# Ele entregou o código abaixo, mas o sistema está retornando resultados errados
# para alguns valores de vento. O supervisor percebeu o problema e pediu que você
# o identifique e corrija.
#
#   velocidade = 45
#
#   if velocidade < 20:
#       print("Vento fraco")
#   if velocidade < 50:
#       print("Vento moderado")
#   if velocidade >= 50:
#       print("Vento forte")
#
# Identifique o erro lógico no código acima, explique brevemente por que ele está
# errado e reescreva-o corretamente usando if, elif e else. Para velocidade = 45,
# a saída deve ser apenas uma linha.
# Saída esperada: Vento moderado
#
# ERRO: os três blocos são ifs independentes, então todos são avaliados. Com
# velocidade < 20 (ex.: 10), tanto "Vento fraco" quanto "Vento moderado" são
# impressos, pois 10 também é < 50. Os testes deveriam ser mutuamente exclusivos,
# o que se garante encadeando com elif/else: assim que uma condição é verdadeira,
# as demais são ignoradas.

velocidade = 45

if velocidade < 20:
    print("Vento fraco")
elif velocidade < 50:
    print("Vento moderado")
else:
    print("Vento forte")
