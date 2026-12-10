// Questão 2
// Faça um código em C que crie um vetor de números decimais (float) com 5 posições para armazenar
// o tempo de corrida de 5 atletas. Solicite que o usuário digite os 5 tempos. Em seguida, crie uma
// lógica com laços de repetição para ordenar esse vetor do menor tempo para o maior tempo (Dica:
// utilize o método de ordenação bolha / Bubble Sort). Por fim, exiba o pódio ordenado na tela.
// Toda a lógica deve ser feita dentro da função principal.

#include <stdio.h>
#include <stdlib.h>

#define QTD_ATLETAS 5
#define VAGAS_NO_PODIO 3

int main(void) {
    float tempos[QTD_ATLETAS];

    for (int i = 0; i < QTD_ATLETAS; i++) {
        printf("Tempo do atleta %d: ", i + 1);
        if (scanf("%f", &tempos[i]) != 1) {
            fprintf(stderr, "Entrada inválida.\n");
            return EXIT_FAILURE;
        }
    }

    // Bubble Sort: a cada passada, o maior tempo restante "flutua" para o fim do vetor
    for (int passada = 0; passada < QTD_ATLETAS - 1; passada++) {
        for (int i = 0; i < QTD_ATLETAS - 1 - passada; i++) {
            if (tempos[i] > tempos[i + 1]) {
                float auxiliar = tempos[i];
                tempos[i] = tempos[i + 1];
                tempos[i + 1] = auxiliar;
            }
        }
    }

    printf("\nPódio:\n");
    for (int i = 0; i < QTD_ATLETAS; i++) {
        if (i == VAGAS_NO_PODIO) {
            printf("Demais colocados:\n");
        }
        printf("%dº lugar: %.2f\n", i + 1, tempos[i]);
    }
    return EXIT_SUCCESS;
}
