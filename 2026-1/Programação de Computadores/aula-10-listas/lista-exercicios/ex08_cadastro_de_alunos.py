# Página 5
# Exercício 08 (⭐ bônus) — Cadastro de Alunos com Busca e Remoção
# Crie um sistema de cadastro de alunos com menu em loop usando while com as
# opções:
#   1 — Cadastrar aluno (sem duplicatas)
#   2 — Listar todos os alunos com numeração
#   3 — Buscar aluno (informar se está ou não na lista)
#   4 — Remover aluno (se não existir, exibir 'Aluno não encontrado.')
#   0 — Sair (exibir total de alunos cadastrados)

MENU = """
1 - Cadastrar aluno
2 - Listar alunos
3 - Buscar aluno
4 - Remover aluno
0 - Sair"""

alunos = []

opcao = None
while opcao != "0":
    print(MENU)
    opcao = input("Escolha uma opção: ").strip()

    match opcao:
        case "1":
            nome = input("Nome do aluno: ").strip()
            if nome in alunos:
                print("Aluno já cadastrado.")
            else:
                alunos.append(nome)
                print(f"{nome} cadastrado com sucesso.")
        case "2":
            if not alunos:
                print("Nenhum aluno cadastrado.")
            for posicao, nome in enumerate(alunos, start=1):
                print(f"{posicao}. {nome}")
        case "3":
            nome = input("Nome do aluno: ").strip()
            if nome in alunos:
                print(f"{nome} está na lista.")
            else:
                print(f"{nome} não está na lista.")
        case "4":
            nome = input("Nome do aluno: ").strip()
            if nome in alunos:
                alunos.remove(nome)
                print(f"{nome} removido.")
            else:
                print("Aluno não encontrado.")
        case "0":
            print(f"Total de alunos cadastrados: {len(alunos)}")
        case _:
            print("Opção inválida!")
