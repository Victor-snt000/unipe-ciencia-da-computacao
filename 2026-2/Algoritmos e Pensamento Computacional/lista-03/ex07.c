// Questão 7
// Faça um programa em C que defina uma função chamada "para_maiuscula", que recebe um único
// caractere (char). A função deve verificar se o caractere recebido é uma letra minúscula (entre
// 'a' e 'z'). Se for, a função deve subtrair 32 do seu valor para convertê-la em maiúscula
// (baseado na tabela ASCII) e retorná-la. Caso contrário, deve retornar a própria letra sem
// alterações. No main(), leia uma palavra do usuário, percorra a string com um laço e passe cada
// letra por essa função, atualizando a string original. Exiba a palavra final.

#include <stdio.h>
#include <stdlib.h>

#define TAM_PALAVRA 50

static char para_maiuscula(char letra) {
    if (letra >= 'a' && letra <= 'z') {
        return (char)(letra - 32);
    }
    return letra;
}

int main(void) {
    char palavra[TAM_PALAVRA];

    printf("Digite uma palavra: ");
    if (scanf("%49s", palavra) != 1) {
        fprintf(stderr, "Entrada inválida.\n");
        return EXIT_FAILURE;
    }

    for (int i = 0; palavra[i] != '\0'; i++) {
        palavra[i] = para_maiuscula(palavra[i]);
    }

    printf("Palavra final: %s\n", palavra);
    return EXIT_SUCCESS;
}
