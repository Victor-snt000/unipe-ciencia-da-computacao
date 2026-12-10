// Questão 5
// Escreva um programa que permita a leitura das notas de uma turma de 20 alunos e as armazene em
// um vetor. Calcular a média da turma e contar quantos alunos obtiveram nota acima desta média
// calculada. Escrever a média da turma e o resultado da contagem.

#include <stdio.h>
#include <stdlib.h>

#define QTD_ALUNOS 20

int main(void) {
    double notas[QTD_ALUNOS];
    double soma = 0;

    for (int i = 0; i < QTD_ALUNOS; i++) {
        printf("Nota do aluno %d: ", i + 1);
        if (scanf("%lf", &notas[i]) != 1) {
            fprintf(stderr, "Entrada inválida.\n");
            return EXIT_FAILURE;
        }
        soma += notas[i];
    }

    double media = soma / QTD_ALUNOS;
    int acima_da_media = 0;
    for (int i = 0; i < QTD_ALUNOS; i++) {
        if (notas[i] > media) {
            acima_da_media++;
        }
    }

    printf("Média da turma: %.2f\n", media);
    printf("Alunos acima da média: %d\n", acima_da_media);
    return EXIT_SUCCESS;
}
