// Questão 8
// Faça um programa para ler um vetor de inteiros positivos de 20 posições. Imprimir a quantidade
// e quais são os números primos presentes nele.

#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

#define TAMANHO 20

static bool eh_primo(int numero) {
    if (numero < 2) {
        return false;
    }
    for (int divisor = 2; divisor * divisor <= numero; divisor++) {
        if (numero % divisor == 0) {
            return false;
        }
    }
    return true;
}

int main(void) {
    int numeros[TAMANHO];

    for (int i = 0; i < TAMANHO; i++) {
        do {
            printf("Posição %d (inteiro positivo): ", i + 1);
            if (scanf("%d", &numeros[i]) != 1) {
                fprintf(stderr, "Entrada inválida.\n");
                return EXIT_FAILURE;
            }
        } while (numeros[i] <= 0);
    }

    int quantidade = 0;
    printf("Primos encontrados:");
    for (int i = 0; i < TAMANHO; i++) {
        if (eh_primo(numeros[i])) {
            printf(" %d", numeros[i]);
            quantidade++;
        }
    }
    printf("\nQuantidade de primos: %d\n", quantidade);
    return EXIT_SUCCESS;
}
