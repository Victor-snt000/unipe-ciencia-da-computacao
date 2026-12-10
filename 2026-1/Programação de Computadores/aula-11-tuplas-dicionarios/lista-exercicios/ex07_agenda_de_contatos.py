# Lista de exercícios (.txt) — Exercício 7 (Tuplas e Dicionários)
# Agenda de Contatos
# Crie uma agenda de contatos usando um dicionário onde cada chave é o nome da
# pessoa e o valor é uma tupla com telefone e cidade, no formato:
# agenda = {'Ana': ('83999990001', 'Joao Pessoa'),
#           'Carlos': ('83988880002', 'Campina Grande')}.
# Cadastre pelo menos 4 contatos diretamente no código. Em seguida, o programa
# deve: exibir todos os contatos percorrendo o dicionário com for e .items(),
# acessando os elementos da tupla por índice para exibir nome, telefone e cidade
# separadamente; ler um nome do usuário e verificar se está na agenda usando in
# — se existir, exibir telefone e cidade; se não existir, exibir
# 'Contato nao encontrado.'; e exibir a quantidade total de contatos usando
# len().
#
# Exemplo de saída:
#   Ana | Tel: 83999990001 | Cidade: Joao Pessoa
#   Total de contatos: 4
#   Buscar: Pedro
#   Contato nao encontrado.

agenda = {
    "Ana": ("83999990001", "João Pessoa"),
    "Carlos": ("83988880002", "Campina Grande"),
    "Beatriz": ("83977770003", "Patos"),
    "Diego": ("83966660004", "Santa Rita"),
}

for nome, dados in agenda.items():
    telefone = dados[0]
    cidade = dados[1]
    print(f"{nome} | Tel: {telefone} | Cidade: {cidade}")

print(f"Total de contatos: {len(agenda)}")

busca = input("Buscar: ").strip()
if busca in agenda:
    print(f"Tel: {agenda[busca][0]} | Cidade: {agenda[busca][1]}")
else:
    print("Contato nao encontrado.")
