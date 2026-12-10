#include "ranking.h"

#include <stdio.h>
#include <string.h>

#include "jogador.h"
#include "terminal.h"

#define MAX_RANKING 100 // nomes diferentes considerados (os demais são ignorados)
#define TAMANHO_TOP 5   // quantos aparecem na tela
#define TAM_LINHA 128

typedef struct {
    char nome[TAM_NOME];
    int vitorias;
} Recorde;

bool registrar_vitoria(const char* nome) {
    FILE* f = fopen(ARQUIVO_VITORIAS, "a"); // "a" para não apagar as vitórias antigas
    if (f == NULL) {
        return false;
    }
    fprintf(f, "%s\n", nome);
    return fclose(f) == 0;
}

// Cada linha do arquivo é uma vitória: se o nome já está na lista soma 1, senão entra com 1.
static int contar_vitorias(FILE* f, Recorde lista[]) {
    char linha[TAM_LINHA];
    int total = 0;

    while (fgets(linha, sizeof linha, f) != NULL) {
        linha[strcspn(linha, "\r\n")] = '\0';
        if (linha[0] == '\0') {
            continue;
        }

        char nome[TAM_NOME];
        copiar_texto(nome, sizeof nome, linha);

        int posicao = 0;
        while (posicao < total && strcmp(lista[posicao].nome, nome) != 0) {
            posicao++;
        }
        if (posicao < total) {
            lista[posicao].vitorias++;
        } else if (total < MAX_RANKING) {
            copiar_texto(lista[total].nome, TAM_NOME, nome);
            lista[total].vitorias = 1;
            total++;
        }
    }
    return total;
}

// Bubble sort: quem tem mais vitórias fica no topo (empates mantêm a ordem de chegada).
static void ordenar_por_vitorias(Recorde lista[], int total) {
    for (int passada = 0; passada < total - 1; passada++) {
        for (int i = 0; i < total - 1 - passada; i++) {
            if (lista[i].vitorias < lista[i + 1].vitorias) {
                Recorde auxiliar = lista[i];
                lista[i] = lista[i + 1];
                lista[i + 1] = auxiliar;
            }
        }
    }
}

void mostrar_ranking(void) {
    printf("\n=== RANKING DE VITÓRIAS ===\n");

    FILE* f = fopen(ARQUIVO_VITORIAS, "r");
    if (f == NULL) {
        printf("Ninguém venceu ainda. Vá para o sertão!\n");
        return;
    }

    Recorde lista[MAX_RANKING];
    int total = contar_vitorias(f, lista);
    fclose(f);

    if (total == 0) {
        printf("Ninguém venceu ainda. Vá para o sertão!\n");
        return;
    }

    ordenar_por_vitorias(lista, total);
    for (int i = 0; i < total && i < TAMANHO_TOP; i++) {
        printf("%d. %s - %d vitória(s)\n", i + 1, lista[i].nome, lista[i].vitorias);
    }
}
