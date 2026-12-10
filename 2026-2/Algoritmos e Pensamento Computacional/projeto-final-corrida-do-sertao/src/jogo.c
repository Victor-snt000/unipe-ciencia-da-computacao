#include "jogo.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ranking.h"
#include "terminal.h"

#define FACES_DADO 6
#define AVANCO_MANDACARU 2
#define RECUO_ESCORPIAO 3

// Tempo que o resultado de cada turno fica na tela antes de ser limpo
#ifndef PAUSA_ENTRE_TURNOS_MS
#define PAUSA_ENTRE_TURNOS_MS 3000
#endif

static int rolar_dado(void) {
    return rand() % FACES_DADO + 1;
}

// Anda (ou volta, com valor negativo) sem sair do percurso
static void mover_jogador(Jogador* jogador, int casas) {
    int destino = jogador->estado.posicao + casas;

    if (destino > CASA_CHEGADA) {
        destino = CASA_CHEGADA;
    }
    if (destino < 0) {
        destino = 0;
    }
    jogador->estado.posicao = destino;
}

static bool chegou(const Jogador* jogador) {
    return jogador->estado.posicao == CASA_CHEGADA;
}

bool aplicar_casa(const char percurso[], Jogador* jogador) {
    switch (percurso[jogador->estado.posicao]) {
        case CASA_MANDACARU:
            printf("  >>> Mandacaru! Você avança %d casas.\n", AVANCO_MANDACARU);
            mover_jogador(jogador, AVANCO_MANDACARU);
            break;
        case CASA_ESCORPIAO:
            printf("  >>> Escorpião! Você volta %d casas.\n", RECUO_ESCORPIAO);
            mover_jogador(jogador, -RECUO_ESCORPIAO);
            break;
        case CASA_FONTE:
            printf("  >>> Fonte de água! Você joga novamente.\n");
            return true;
        case CASA_COBRA:
            printf("  >>> Cobra! Você perde a próxima rodada.\n");
            jogador->estado.perde_rodada = true;
            break;
        default:
            break;
    }
    return false;
}

bool jogar_turno(const char percurso[], Jogador* jogador) {
    if (jogador->estado.perde_rodada) {
        printf("\n");
        imprimir_linha('=');
        printf("  >>> %s está se recuperando da cobra e perde a vez.\n", jogador->nome);
        imprimir_linha('=');
        jogador->estado.perde_rodada = false;
        return false;
    }

    char convite[TAM_NOME + 48];
    snprintf(convite, sizeof convite, "Vez de %s - aperte Enter para jogar o dado...",
             jogador->nome);

    // Repete enquanto cair na fonte, que dá direito a jogar o dado de novo
    bool joga_de_novo;
    do {
        esperar_enter(convite);

        int dado = rolar_dado();
        int origem = jogador->estado.posicao;
        jogador->estado.jogadas++;
        mover_jogador(jogador, dado);

        // Tudo o que aconteceu na jogada fica entre as linhas de =
        printf("\n");
        imprimir_linha('=');
        printf("  >>> %s tirou %d no dado!\n", jogador->nome, dado);
        printf("  >>> Andou da casa %d para a casa %d\n", origem, jogador->estado.posicao);

        if (chegou(jogador)) {
            imprimir_linha('=');
            return true;
        }

        int antes_da_casa = jogador->estado.posicao;
        joga_de_novo = aplicar_casa(percurso, jogador);
        if (jogador->estado.posicao != antes_da_casa) {
            printf("  >>> Agora %s está na casa %d\n", jogador->nome, jogador->estado.posicao);
        }
        imprimir_linha('=');

        if (chegou(jogador)) {
            return true;
        }
    } while (joga_de_novo);

    return false;
}

static bool carregar_percurso_da_partida(char percurso[CASAS + 1]) {
    switch (carregar_percurso(ARQUIVO_PERCURSO, percurso)) {
        case PERCURSO_OK:
            return true;
        case PERCURSO_SEM_ARQUIVO:
            printf("Erro: não encontrei o arquivo %s. Execute o jogo a partir da pasta dele.\n",
                   ARQUIVO_PERCURSO);
            break;
        case PERCURSO_INVALIDO:
            printf("Erro: %s deve ter uma linha com %d casas (%s), com o G só no final.\n",
                   ARQUIVO_PERCURSO, CASAS, CASAS_VALIDAS);
            break;
    }
    return false;
}

// Devolve a quantidade de jogadores, ou 0 se a entrada acabou
static int pedir_quantidade_de_jogadores(void) {
    char pergunta[48];
    char entrada[16];
    int quantidade;

    snprintf(pergunta, sizeof pergunta, "Quantos jogadores (%d a %d)? ", MIN_JOGADORES,
             MAX_JOGADORES);
    while (true) {
        if (!ler_linha(pergunta, entrada, sizeof entrada)) {
            return 0;
        }
        if (texto_para_inteiro(entrada, &quantidade) && quantidade >= MIN_JOGADORES &&
            quantidade <= MAX_JOGADORES) {
            return quantidade;
        }
        printf("Digite um número entre %d e %d.\n", MIN_JOGADORES, MAX_JOGADORES);
    }
}

static bool nome_em_uso(const Jogador jogadores[], int cadastrados, const char* nome) {
    for (int i = 0; i < cadastrados; i++) {
        if (strcmp(jogadores[i].nome, nome) == 0) {
            return true;
        }
    }
    return false;
}

// Devolve false se a entrada acabou antes de cadastrar todos
static bool cadastrar_jogadores(Jogador jogadores[], int quantidade) {
    for (int i = 0; i < quantidade; i++) {
        char pergunta[48];
        char nome[TAM_NOME];

        snprintf(pergunta, sizeof pergunta, "Nome do jogador %d: ", i + 1);
        while (true) {
            if (!ler_linha(pergunta, nome, sizeof nome)) {
                return false;
            }
            if (nome[0] == '\0') {
                printf("O nome não pode ficar vazio.\n");
            } else if (nome_em_uso(jogadores, i, nome)) {
                printf("Já existe um jogador com esse nome.\n");
            } else {
                break;
            }
        }
        copiar_texto(jogadores[i].nome, TAM_NOME, nome);
        jogadores[i].estado = (Estado){.posicao = 0, .perde_rodada = false, .jogadas = 0};
    }
    return true;
}

// Alterna os turnos até alguém chegar. Devolve o índice do vencedor, ou -1 se a entrada
// acabou no meio da partida (por exemplo, com Ctrl+D) e ela precisou ser abandonada.
static int executar_partida(const char percurso[], Jogador jogadores[], int quantidade) {
    for (int vez = 0;; vez = (vez + 1) % quantidade) {
        limpar_tela();
        desenhar_percurso(percurso, jogadores, quantidade);

        bool venceu = jogar_turno(percurso, &jogadores[vez]);
        pausar_ms(PAUSA_ENTRE_TURNOS_MS); // deixa o resultado na tela antes de limpar
        if (feof(stdin)) {
            return -1;
        }
        if (venceu) {
            return vez;
        }
    }
}

static void anunciar_vencedor(const char percurso[], const Jogador jogadores[], int quantidade,
                              const Jogador* vencedor) {
    limpar_tela();
    desenhar_percurso(percurso, jogadores, quantidade);
    printf("\n");
    imprimir_linha('=');
    printf("  *** %s atravessou o sertão e venceu em %d jogadas! ***\n", vencedor->nome,
           vencedor->estado.jogadas);
    imprimir_linha('=');
}

void nova_partida(void) {
    char percurso[CASAS + 1];
    Jogador jogadores[MAX_JOGADORES];

    if (!carregar_percurso_da_partida(percurso)) {
        return;
    }

    int quantidade = pedir_quantidade_de_jogadores();
    if (quantidade == 0 || !cadastrar_jogadores(jogadores, quantidade)) {
        return;
    }

    int indice_vencedor = executar_partida(percurso, jogadores, quantidade);
    if (indice_vencedor < 0) {
        return;
    }

    const Jogador* vencedor = &jogadores[indice_vencedor];
    anunciar_vencedor(percurso, jogadores, quantidade, vencedor);
    if (!registrar_vitoria(vencedor->nome)) {
        printf("Aviso: não foi possível salvar a vitória em %s.\n", ARQUIVO_VITORIAS);
    }
}
