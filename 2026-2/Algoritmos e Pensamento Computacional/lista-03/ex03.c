// Questão 3
// Faça um programa em C que peça ao usuário para digitar uma palavra (sem espaços). Utilize um laço
// de repetição para percorrer a string caractere por caractere. Crie um contador que seja
// incrementado apenas se a letra analisada for uma vogal ('A', 'E', 'I', 'O', 'U', aceitando
// maiúsculas e minúsculas). Ao final, exiba na tela a quantidade total de vogais encontradas na
// palavra.

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>

#define TAM_PALAVRA 50

int main(void) {
    char palavra[TAM_PALAVRA];
    int vogais = 0;

    printf("Digite uma palavra: ");
    if (scanf("%49s", palavra) != 1) {
        fprintf(stderr, "Entrada inválida.\n");
        return EXIT_FAILURE;
    }

    for (int i = 0; palavra[i] != '\0'; i++) {
        switch (toupper((unsigned char)palavra[i])) {
            case 'A':
            case 'E':
            case 'I':
            case 'O':
            case 'U':
                vogais++;
                break;
            default:
                break;
        }
    }

    printf("Quantidade de vogais: %d\n", vogais);
    return EXIT_SUCCESS;
}
