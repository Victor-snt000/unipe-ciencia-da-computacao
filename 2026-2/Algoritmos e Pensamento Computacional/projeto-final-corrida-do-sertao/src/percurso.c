#include "percurso.h"

#include <stdio.h>
#include <string.h>

#include "terminal.h"

#define TAM_LINHA 128

static bool percurso_valido(const char* linha) {
    if (strlen(linha) != CASAS) {
        return false;
    }
    for (int i = 0; i < CASAS; i++) {
        bool simbolo_valido = strchr(CASAS_VALIDAS, linha[i]) != NULL;
        bool eh_final = linha[i] == CASA_FINAL;
        if (!simbolo_valido || eh_final != (i == CASA_CHEGADA)) {
            return false;
        }
    }
    return true;
}

StatusPercurso carregar_percurso(const char* arquivo, char percurso[CASAS + 1]) {
    FILE* f = fopen(arquivo, "r");
    if (f == NULL) {
        return PERCURSO_SEM_ARQUIVO;
    }

    char linha[TAM_LINHA];
    char* resultado = fgets(linha, sizeof linha, f);
    fclose(f);
    if (resultado == NULL) {
        return PERCURSO_INVALIDO;
    }
    linha[strcspn(linha, "\r\n")] = '\0';

    // Alguns editores do Windows gravam um marcador (BOM) no início do arquivo
    const char* inicio = linha;
    if (strncmp(inicio, "\xEF\xBB\xBF", 3) == 0) {
        inicio += 3;
    }

    if (!percurso_valido(inicio)) {
        return PERCURSO_INVALIDO;
    }
    copiar_texto(percurso, CASAS + 1, inicio);
    return PERCURSO_OK;
}

static void imprimir_legenda(void) {
    printf("Legenda:\n");
    printf("  %c  casa normal\n", CASA_NORMAL);
    printf("  %c  mandacaru (avança 2)\n", CASA_MANDACARU);
    printf("  %c  escorpião (volta 3)\n", CASA_ESCORPIAO);
    printf("  %c  fonte (joga de novo)\n", CASA_FONTE);
    printf("  %c  cobra (perde a vez)\n", CASA_COBRA);
    printf("  #  chegada\n\n");
}

void desenhar_percurso(const char percurso[], const Jogador jogadores[], int quantidade) {
    printf("\n");
    imprimir_linha('-');

    // Trilha: cada casa ocupa 2 colunas. A chegada aparece como '#'.
    for (int i = 0; i < CASAS; i++) {
        printf("%c ", percurso[i] == CASA_FINAL ? '#' : percurso[i]);
    }
    printf("\n");

    // Uma linha por jogador, com o número dele logo abaixo da casa em que está.
    // Assim jogadores na mesma casa não se escondem.
    for (int k = 0; k < quantidade; k++) {
        printf("%*s%d\n", jogadores[k].estado.posicao * 2, "", k + 1);
    }

    imprimir_linha('-');
    printf("\n");
    imprimir_legenda();

    imprimir_linha('=');
    for (int k = 0; k < quantidade; k++) {
        printf("Jogador %d (%s): casa %d\n", k + 1, jogadores[k].nome, jogadores[k].estado.posicao);
    }
    imprimir_linha('=');
}
