"""
Snake — Cobrinha em Modo Texto
Projeto Final de Semestre | Introdução à Programação com Python | Turma P1
UNIPÊ — Centro Universitário de João Pessoa | Prof. Dr. Leonardo Souto

Tema 09
Integrantes:
    - Aldo Baltar Viana Neto
    - Fábio Nicolas Silva
    - Julio Rafael Quirino Nunes
    - Luiz Ferreira dos Santos Neto
    - Victor Gabriel Alves Guedes dos Santos
Data de entrega: 08/06/2026

Descrição:
    A cobra é uma lista de posições [linha, coluna]. A cada turno o jogador
    informa a direção (W, A, S ou D) e a cobra anda uma casa: ganha uma nova
    cabeça e perde a cauda, a não ser que tenha comido a maçã, quando cresce.
    O jogo termina ao bater na borda, em um obstáculo ou no próprio corpo.
    O recorde de pontos é salvo em arquivo entre as partidas.
"""

import os
import random

# ==========================================
# CONSTANTES
# ==========================================
LINHAS = 15
COLUNAS = 25
ARQUIVO_RECORDE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "recorde.txt"
)

# Deslocamento [linha, coluna] de cada direção e a direção oposta (sem curva de 180°)
DESLOCAMENTOS = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}
OPOSTAS = {"w": "s", "s": "w", "a": "d", "d": "a"}

COBRA_INICIAL = [[7, 12], [7, 11], [7, 10]]  # cabeça primeiro
DIRECAO_INICIAL = "d"
OBSTACULOS = [[3, 8], [3, 9], [3, 10], [11, 15], [11, 16], [11, 17]]


# ==========================================
# FUNÇÕES DE SUPORTE
# ==========================================
def limpar_tela():
    """Limpa o terminal de acordo com o sistema operacional."""
    os.system("cls" if os.name == "nt" else "clear")


def ler_recorde():
    """Lê o recorde salvo em arquivo; devolve 0 se não existir ou for inválido."""
    try:
        with open(ARQUIVO_RECORDE, encoding="utf-8") as arquivo:
            return int(arquivo.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def salvar_recorde(pontos):
    """Grava a nova pontuação máxima no arquivo."""
    with open(ARQUIVO_RECORDE, "w", encoding="utf-8") as arquivo:
        arquivo.write(str(pontos))


def gerar_maca(cobra, obstaculos):
    """Sorteia uma posição livre para a maçã; devolve None se não houver nenhuma."""
    livres = [
        [linha, coluna]
        for linha in range(1, LINHAS - 1)
        for coluna in range(1, COLUNAS - 1)
        if [linha, coluna] not in cobra and [linha, coluna] not in obstaculos
    ]
    return random.choice(livres) if livres else None


# ==========================================
# RENDERIZAÇÃO E MOVIMENTAÇÃO
# ==========================================
def simbolo_da_celula(posicao, cobra, maca, obstaculos):
    """Devolve o caractere que representa o que está em uma posição do tabuleiro."""
    if posicao == cobra[0]:
        return "@"  # cabeça
    if posicao in cobra:
        return "o"  # corpo
    if posicao == maca:
        return "A"  # maçã
    if posicao in obstaculos:
        return "X"  # obstáculo
    return " "


def exibir_tabuleiro(cobra, maca, obstaculos, pontos, recorde):
    """Desenha o tabuleiro do jogo no terminal."""
    limpar_tela()
    print(f"RECORDE: {recorde} | PONTOS: {pontos}")
    print("#" * COLUNAS)
    for linha in range(1, LINHAS - 1):
        celulas = "".join(
            simbolo_da_celula([linha, coluna], cobra, maca, obstaculos)
            for coluna in range(1, COLUNAS - 1)
        )
        print(f"#{celulas}#")
    print("#" * COLUNAS)


def proxima_cabeca(cobra, direcao):
    """Calcula a posição que a cabeça ocupará ao andar uma casa na direção."""
    delta_linha, delta_coluna = DESLOCAMENTOS[direcao]
    linha, coluna = cobra[0]
    return [linha + delta_linha, coluna + delta_coluna]


def mover(cobra, direcao, comeu):
    """Insere a nova cabeça e remove a cauda (a não ser que a cobra tenha comido)."""
    cobra.insert(0, proxima_cabeca(cobra, direcao))
    if not comeu:
        cobra.pop()


def verificar_colisao(cobra, obstaculos):
    """Verifica se a cabeça bateu nas paredes, em obstáculos ou no próprio corpo."""
    linha, coluna = cabeca = cobra[0]
    bateu_na_parede = (
        linha <= 0 or linha >= LINHAS - 1 or coluna <= 0 or coluna >= COLUNAS - 1
    )
    return bateu_na_parede or cabeca in obstaculos or cabeca in cobra[1:]


# ==========================================
# LOOP PRINCIPAL DO JOGO
# ==========================================
def jogar():
    """Executa uma partida completa e atualiza o recorde, se for batido."""
    recorde = ler_recorde()
    pontos = 0
    direcao = DIRECAO_INICIAL
    cobra = [posicao[:] for posicao in COBRA_INICIAL]
    maca = gerar_maca(cobra, OBSTACULOS)
    mensagem_final = ""

    while not mensagem_final:
        exibir_tabuleiro(cobra, maca, OBSTACULOS, pontos, recorde)
        tecla = input("Direção (W=Cima, S=Baixo, A=Esquerda, D=Direita) + ENTER: ")
        tecla = tecla.lower().strip()

        # Ignora teclas inválidas e curvas de 180° (ENTER mantém a direção atual)
        if tecla in DESLOCAMENTOS and tecla != OPOSTAS[direcao]:
            direcao = tecla

        comeu = proxima_cabeca(cobra, direcao) == maca
        mover(cobra, direcao, comeu)

        if verificar_colisao(cobra, OBSTACULOS):
            mensagem_final = "FIM DE JOGO! Você bateu."
        elif comeu:
            pontos += 1
            maca = gerar_maca(cobra, OBSTACULOS)
            if maca is None:
                mensagem_final = "VITÓRIA! Você preencheu o tabuleiro inteiro."

    exibir_tabuleiro(cobra, maca, OBSTACULOS, pontos, recorde)
    print(f"\n{mensagem_final}")

    if pontos > recorde:
        print(f"NOVO RECORDE! Você conseguiu {pontos} pontos.")
        salvar_recorde(pontos)
    else:
        print(f"Sua pontuação final: {pontos} pontos.")


# ==========================================
# EXECUÇÃO PRINCIPAL
# ==========================================
def main():
    """Menu inicial e repetição de partidas."""
    try:
        while True:
            limpar_tela()
            print("JOGO DA COBRINHA (TERMINAL)")
            input("\nPressione ENTER para começar o jogo...")
            jogar()

            if input("\nQuer jogar de novo? (s/n): ").lower().strip() != "s":
                break
    except (KeyboardInterrupt, EOFError):
        print()  # saída limpa com Ctrl+C / Ctrl+D

    print("\nObrigado por jogar!")


if __name__ == "__main__":
    main()
