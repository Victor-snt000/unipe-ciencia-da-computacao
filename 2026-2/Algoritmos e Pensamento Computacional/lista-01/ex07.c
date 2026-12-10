// Questão 7
// Escreva um programa para ler um valor A e um valor N. Imprimir a soma do N números a partir de A
// (inclusive). Caso N seja negativo ou zero, deverá ser lido um novo número para N (só para N).
//
// Valores para testes:
//   A = 3;  N = 2; Soma = 7 (3+4)
//   A = 4;  N = 5; Soma = 30 (4+5+6+7+8)
//   A = -2; N = 4; Soma = -2 (-2+ -1 + 0 + 1)

#include <stdio.h>
#include <stdlib.h>

static int ler_inteiro(const char* pergunta) {
    int valor;

    printf("%s", pergunta);
    if (scanf("%d", &valor) != 1) {
        fprintf(stderr, "Entrada inválida.\n");
        exit(EXIT_FAILURE);
    }
    return valor;
}

int main(void) {
    int a = ler_inteiro("Valor de A: ");
    int n = ler_inteiro("Valor de N: ");

    while (n <= 0) {
        printf("N deve ser positivo.\n");
        n = ler_inteiro("Valor de N: ");
    }

    long soma = 0;
    for (int i = 0; i < n; i++) {
        soma += a + i;
    }

    printf("Soma = %ld\n", soma);
    return EXIT_SUCCESS;
}
