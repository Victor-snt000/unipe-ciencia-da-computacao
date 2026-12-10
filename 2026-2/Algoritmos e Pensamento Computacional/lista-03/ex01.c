// Questão 1
// Faça um programa em C que solicite ao usuário um número inteiro. Utilize um laço de repetição
// (for ou while) para calcular a tabuada desse número (de 1 a 10). Em vez de exibir o resultado na
// tela, o programa deve criar um arquivo de texto chamado "tabuada.txt" no modo de escrita ("w") e
// gravar toda a tabuada nele, escrevendo uma equação por linha (Exemplo: 5 x 1 = 5).

#include <stdio.h>
#include <stdlib.h>

#define NOME_ARQUIVO "tabuada.txt"

int main(void) {
    int numero;

    printf("Digite um número inteiro: ");
    if (scanf("%d", &numero) != 1) {
        fprintf(stderr, "Entrada inválida.\n");
        return EXIT_FAILURE;
    }

    FILE* arquivo = fopen(NOME_ARQUIVO, "w");
    if (arquivo == NULL) {
        perror(NOME_ARQUIVO);
        return EXIT_FAILURE;
    }

    for (int multiplicador = 1; multiplicador <= 10; multiplicador++) {
        fprintf(arquivo, "%d x %d = %d\n", numero, multiplicador, numero * multiplicador);
    }
    fclose(arquivo);

    printf("Tabuada gravada em %s\n", NOME_ARQUIVO);
    return EXIT_SUCCESS;
}
