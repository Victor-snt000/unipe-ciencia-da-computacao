// Questão 9
// Faça um programa em C que pergunte ao usuário o nome de um motorista e a quilometragem percorrida
// por ele no dia. Em seguida, o programa deve abrir um arquivo de texto chamado "diario.txt" no
// modo de adição ("a" - append) e gravar essas duas informações em uma nova linha. Execute o
// programa duas vezes informando dados diferentes e verifique se o arquivo guardou todos os
// registros sem apagar o conteúdo anterior.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NOME_ARQUIVO "diario.txt"
#define TAM_NOME 50

int main(void) {
    char motorista[TAM_NOME];
    double quilometragem;

    printf("Nome do motorista: ");
    if (fgets(motorista, sizeof motorista, stdin) == NULL) {
        fprintf(stderr, "Entrada inválida.\n");
        return EXIT_FAILURE;
    }
    motorista[strcspn(motorista, "\n")] = '\0';

    printf("Quilometragem percorrida: ");
    if (scanf("%lf", &quilometragem) != 1) {
        fprintf(stderr, "Entrada inválida.\n");
        return EXIT_FAILURE;
    }

    FILE* arquivo = fopen(NOME_ARQUIVO, "a");
    if (arquivo == NULL) {
        perror(NOME_ARQUIVO);
        return EXIT_FAILURE;
    }
    fprintf(arquivo, "Motorista: %s | Quilometragem: %.1f km\n", motorista, quilometragem);
    fclose(arquivo);

    printf("Registro adicionado a %s\n", NOME_ARQUIVO);
    return EXIT_SUCCESS;
}
