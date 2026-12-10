// Questão 10
// Faça um código em C que integre os conteúdos estudados. Primeiro, defina uma struct chamada
// "Carga" com os atributos "peso_kg" (float) e "valor_frete" (float). Crie uma função chamada
// "calcular_frete" que receba uma struct Carga, calcule o frete cobrando R$ 5,00 por cada quilo,
// atualize o atributo valor_frete e retorne a struct atualizada. No main(), crie um vetor com 3
// Cargas e peça os pesos ao usuário. Use um laço para passar cada carga pela função. Por fim, abra
// um arquivo chamado "relatorio_cargas.txt" no modo de escrita ("w") e grave o peso e o valor do
// frete das 3 cargas.

#include <stdio.h>
#include <stdlib.h>

#define NOME_ARQUIVO "relatorio_cargas.txt"
#define QTD_CARGAS 3
#define VALOR_POR_QUILO 5.00f

typedef struct {
    float peso_kg;
    float valor_frete;
} Carga;

static Carga calcular_frete(Carga carga) {
    carga.valor_frete = carga.peso_kg * VALOR_POR_QUILO;
    return carga;
}

int main(void) {
    Carga cargas[QTD_CARGAS];

    for (int i = 0; i < QTD_CARGAS; i++) {
        printf("Peso da carga %d (kg): ", i + 1);
        if (scanf("%f", &cargas[i].peso_kg) != 1 || cargas[i].peso_kg < 0) {
            fprintf(stderr, "Peso inválido.\n");
            return EXIT_FAILURE;
        }
        cargas[i] = calcular_frete(cargas[i]);
    }

    FILE* arquivo = fopen(NOME_ARQUIVO, "w");
    if (arquivo == NULL) {
        perror(NOME_ARQUIVO);
        return EXIT_FAILURE;
    }
    for (int i = 0; i < QTD_CARGAS; i++) {
        fprintf(arquivo, "Carga %d: peso = %.2f kg | frete = R$ %.2f\n", i + 1, cargas[i].peso_kg,
                cargas[i].valor_frete);
    }
    fclose(arquivo);

    printf("Relatório gravado em %s\n", NOME_ARQUIVO);
    return EXIT_SUCCESS;
}
