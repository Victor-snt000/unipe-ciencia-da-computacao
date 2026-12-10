// Questão 2
// Escreva um programa para ler 2 valores e se o segundo valor informado for ZERO, deve ser lido um
// novo valor, ou seja, para o segundo valor não pode ser aceito o valor zero e imprimir o
// resultado da divisão do primeiro valor lido pelo segundo valor lido. (utilizar a estrutura
// ENQUANTO). Acrescentar uma mensagem de 'VALOR INVÁLIDO' caso o segundo valor informado seja ZERO.

#include <stdio.h>
#include <stdlib.h>

static double ler_valor(const char* pergunta) {
    double valor;

    printf("%s", pergunta);
    if (scanf("%lf", &valor) != 1) {
        fprintf(stderr, "Entrada inválida.\n");
        exit(EXIT_FAILURE);
    }
    return valor;
}

int main(void) {
    double primeiro = ler_valor("Primeiro valor: ");
    double segundo = ler_valor("Segundo valor: ");

    while (segundo == 0) {
        printf("VALOR INVÁLIDO\n");
        segundo = ler_valor("Segundo valor: ");
    }

    printf("%g / %g = %g\n", primeiro, segundo, primeiro / segundo);
    return EXIT_SUCCESS;
}
