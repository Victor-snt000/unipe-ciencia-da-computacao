// Questão 4
// Faça um código em C que defina uma struct chamada "Produto" contendo "nome" (string) e "preco"
// (float). Crie uma função chamada "aplicar_desconto" que receba um Produto inteiro como
// parâmetro, aplique 15% de desconto no seu preço e retorne a struct atualizada. No main(),
// solicite que o usuário preencha os dados do produto, chame a função para sobrescrever a variável
// original e imprima o novo preço com o desconto aplicado.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAM_NOME 50
#define DESCONTO 0.15f

typedef struct {
    char nome[TAM_NOME];
    float preco;
} Produto;

static Produto aplicar_desconto(Produto produto) {
    produto.preco *= 1 - DESCONTO;
    return produto;
}

int main(void) {
    Produto produto;

    printf("Nome do produto: ");
    if (fgets(produto.nome, sizeof produto.nome, stdin) == NULL) {
        fprintf(stderr, "Entrada inválida.\n");
        return EXIT_FAILURE;
    }
    produto.nome[strcspn(produto.nome, "\n")] = '\0';

    printf("Preço: R$ ");
    if (scanf("%f", &produto.preco) != 1) {
        fprintf(stderr, "Entrada inválida.\n");
        return EXIT_FAILURE;
    }

    produto = aplicar_desconto(produto);

    printf("Novo preço de %s com 15%% de desconto: R$ %.2f\n", produto.nome, produto.preco);
    return EXIT_SUCCESS;
}
