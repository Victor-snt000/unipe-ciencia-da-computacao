// Questão 10
// Faça um programa que receba do usuário uma string. O programa imprime a string sem suas vogais.

#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAM_TEXTO 1024

static bool eh_vogal(char letra) {
    return letra != '\0' && strchr("aeiou", tolower((unsigned char)letra)) != NULL;
}

int main(void) {
    char texto[TAM_TEXTO];

    printf("Digite uma string: ");
    if (fgets(texto, sizeof texto, stdin) == NULL) {
        fprintf(stderr, "Entrada inválida.\n");
        return EXIT_FAILURE;
    }
    texto[strcspn(texto, "\n")] = '\0';

    printf("Sem vogais: ");
    for (const char* letra = texto; *letra != '\0'; letra++) {
        if (!eh_vogal(*letra)) {
            putchar(*letra);
        }
    }
    putchar('\n');
    return EXIT_SUCCESS;
}
