// Questão 1
// Escreva um programa para ler o número total de eleitores de um município, o número de votos
// brancos, nulos e válidos. Calcular e escrever o percentual que cada um representa em relação ao
// total de eleitores.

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

static double percentual(int parte, int total) {
    return 100.0 * parte / total;
}

int main(void) {
    int total = ler_inteiro("Total de eleitores: ");
    int brancos = ler_inteiro("Votos brancos: ");
    int nulos = ler_inteiro("Votos nulos: ");
    int validos = ler_inteiro("Votos válidos: ");

    if (total <= 0 || brancos < 0 || nulos < 0 || validos < 0 ||
        brancos + nulos + validos > total) {
        fprintf(stderr, "Valores inconsistentes com o total de eleitores.\n");
        return EXIT_FAILURE;
    }

    printf("Brancos: %.2f%%\n", percentual(brancos, total));
    printf("Nulos: %.2f%%\n", percentual(nulos, total));
    printf("Válidos: %.2f%%\n", percentual(validos, total));
    return EXIT_SUCCESS;
}
