// Questão 9
// Faça um programa com uma função que leia do teclado uma mensagem e imprimir quantas letras A, E,
// I, O, U tem esta mensagem. Considerar minúscula e maiúscula.

#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAM_MENSAGEM 1024

static bool eh_vogal(char letra) {
    return letra != '\0' && strchr("aeiou", tolower((unsigned char)letra)) != NULL;
}

// Lê uma mensagem do teclado e devolve quantas vogais (A, E, I, O, U) ela possui.
static int ler_e_contar_vogais(void) {
    char mensagem[TAM_MENSAGEM];
    int vogais = 0;

    printf("Digite uma mensagem: ");
    if (fgets(mensagem, sizeof mensagem, stdin) == NULL) {
        fprintf(stderr, "Entrada inválida.\n");
        exit(EXIT_FAILURE);
    }

    for (const char* letra = mensagem; *letra != '\0'; letra++) {
        if (eh_vogal(*letra)) {
            vogais++;
        }
    }
    return vogais;
}

int main(void) {
    printf("Quantidade de vogais: %d\n", ler_e_contar_vogais());
    return EXIT_SUCCESS;
}
