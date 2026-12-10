// Questão 3
// Escreva um programa para calcular e escrever o valor de S:
//
//   S = 1 + 3/2 + 5/3 + 7/4 + ... + 99/50
//
// (o i-ésimo termo é (2i - 1) / i, para i de 1 até 50)

#include <stdio.h>

int main(void) {
    double soma = 0;

    for (int i = 1; i <= 50; i++) {
        soma += (2.0 * i - 1) / i;
    }

    printf("S = %.6f\n", soma);
    return 0;
}
