// Corrida do Sertão: jogo de tabuleiro em modo texto para 2 a 4 jogadores.

#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#include "jogo.h"
#include "ranking.h"
#include "terminal.h"

typedef enum {
    OPCAO_INVALIDA = -1,
    OPCAO_SAIR = 0,
    OPCAO_NOVA_PARTIDA = 1,
    OPCAO_RANKING = 2,
} Opcao;

// Mostra o menu e lê a escolha. Se a entrada acabar (EOF), equivale a sair.
static Opcao escolher_opcao(void) {
    char entrada[16];
    int numero;

    limpar_tela();
    printf("=== CORRIDA DO SERTÃO ===\n1 - Nova partida\n2 - Ranking\n0 - Sair\n");
    if (!ler_linha("> ", entrada, sizeof entrada)) {
        return OPCAO_SAIR;
    }
    if (!texto_para_inteiro(entrada, &numero)) {
        return OPCAO_INVALIDA;
    }
    return (Opcao)numero;
}

int main(void) {
    configurar_terminal();
    srand((unsigned)time(NULL));

    Opcao opcao;
    do {
        opcao = escolher_opcao();
        limpar_tela();

        switch (opcao) {
            case OPCAO_NOVA_PARTIDA:
                nova_partida();
                break;
            case OPCAO_RANKING:
                mostrar_ranking();
                break;
            case OPCAO_SAIR:
                break;
            default:
                printf("Opção inválida.\n");
                break;
        }

        if (opcao != OPCAO_SAIR) {
            esperar_enter("\nAperte Enter para voltar ao menu...");
        }
    } while (opcao != OPCAO_SAIR);

    return EXIT_SUCCESS;
}
