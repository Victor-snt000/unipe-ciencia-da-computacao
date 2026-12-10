// Questão 4
// Escreva um programa que permita a leitura dos nomes de 10 pessoas e armazene os nomes lidos em
// um vetor. Após isto, o algoritmo deve permitir a leitura de mais 1 nome qualquer de pessoa e
// depois escrever a mensagem ACHEI, se o nome estiver entre os 10 nomes lidos anteriormente
// (guardados no vetor), ou NÃO ACHEI caso contrário.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define QTD_NOMES 10
#define TAM_NOME 50

static void ler_nome(const char* pergunta, char* destino, int tamanho) {
    printf("%s", pergunta);
    if (fgets(destino, tamanho, stdin) == NULL) {
        fprintf(stderr, "Entrada inválida.\n");
        exit(EXIT_FAILURE);
    }
    destino[strcspn(destino, "\n")] = '\0';
}

int main(void) {
    char nomes[QTD_NOMES][TAM_NOME];
    char procurado[TAM_NOME];
    char pergunta[TAM_NOME];

    for (int i = 0; i < QTD_NOMES; i++) {
        snprintf(pergunta, sizeof pergunta, "Nome %d: ", i + 1);
        ler_nome(pergunta, nomes[i], TAM_NOME);
    }

    ler_nome("Nome a procurar: ", procurado, TAM_NOME);

    int achou = 0;
    for (int i = 0; i < QTD_NOMES && !achou; i++) {
        achou = strcmp(nomes[i], procurado) == 0;
    }

    printf("%s\n", achou ? "ACHEI" : "NÃO ACHEI");
    return EXIT_SUCCESS;
}
