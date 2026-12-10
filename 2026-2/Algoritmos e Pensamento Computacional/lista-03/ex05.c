// Questão 5
// Faça um programa em C que declare uma matriz 3x3 de números inteiros. Peça ao usuário para
// preencher todas as 9 posições digitando apenas o número 0 (representando um espaço vazio) ou o
// número 1 (representando uma bomba em um campo minado). Após preencher a matriz, utilize laços de
// repetição aninhados para percorrê-la, conte quantas bombas (número 1) existem no total e exiba a
// contagem na tela.

#include <stdio.h>
#include <stdlib.h>

#define LINHAS 3
#define COLUNAS 3

int main(void) {
    int campo[LINHAS][COLUNAS];

    for (int i = 0; i < LINHAS; i++) {
        for (int j = 0; j < COLUNAS; j++) {
            do {
                printf("Posição [%d][%d] (0 = vazio, 1 = bomba): ", i, j);
                if (scanf("%d", &campo[i][j]) != 1) {
                    fprintf(stderr, "Entrada inválida.\n");
                    return EXIT_FAILURE;
                }
            } while (campo[i][j] != 0 && campo[i][j] != 1);
        }
    }

    int bombas = 0;
    for (int i = 0; i < LINHAS; i++) {
        for (int j = 0; j < COLUNAS; j++) {
            if (campo[i][j] == 1) {
                bombas++;
            }
        }
    }

    printf("Total de bombas: %d\n", bombas);
    return EXIT_SUCCESS;
}
