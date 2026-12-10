# Questão 2
# Um banco digital concede empréstimo automático apenas para clientes que
# atendem simultaneamente a dois critérios: ter uma pontuação de crédito (score)
# maior que 700 e possuir renda mensal acima de R$ 3.000,00. Se o cliente não
# atender às duas condições ao mesmo tempo, o sistema deve recusar o pedido e
# orientá-lo a buscar atendimento com um gerente.
#
# Escreva um programa Python com as variáveis score e renda e use o operador and
# para verificar se o empréstimo será aprovado. Teste com score = 750 e
# renda = 2800.00.
# Saída esperada: Empréstimo negado. Procure um gerente.
#
# Dica: mesmo que o score seja alto, a renda abaixo do limite é suficiente para
# negar o pedido. Reflita sobre como o and se comporta quando uma das condições
# é falsa.
# (Resposta: o and só é verdadeiro se as duas condições forem verdadeiras; basta
# uma ser falsa para a expressão inteira ser falsa.)

score = 750
renda = 2800.00

if score > 700 and renda > 3000:
    print("Empréstimo aprovado.")
else:
    print("Empréstimo negado. Procure um gerente.")
