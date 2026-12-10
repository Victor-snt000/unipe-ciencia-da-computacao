// Questão 8
// Faça um código em C que declare uma matriz 3x3 de números inteiros. Solicite que o usuário digite
// os 9 valores para preencher a matriz. A lógica principal do programa deve calcular e exibir na
// tela apenas a soma dos números que compõem a diagonal principal da matriz (Lembrete: a diagonal
// principal é formada pelos elementos onde o índice da linha é exatamente igual ao índice da
// coluna).

#include <stdio.h>
#include <stdlib.h>

#define TAMANHO 3

int main(void) {
    int matriz[TAMANHO][TAMANHO];

    for (int i = 0; i < TAMANHO; i++) {
        for (int j = 0; j < TAMANHO; j++) {
            printf("Posição [%d][%d]: ", i, j);
            if (scanf("%d", &matriz[i][j]) != 1) {
                fprintf(stderr, "Entrada inválida.\n");
                return EXIT_FAILURE;
            }
        }
    }

    int soma_diagonal = 0;
    for (int i = 0; i < TAMANHO; i++) {
        soma_diagonal += matriz[i][i];
    }

    printf("Soma da diagonal principal: %d\n", soma_diagonal);
    return EXIT_SUCCESS;
}
