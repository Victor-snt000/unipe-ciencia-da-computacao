// Questão 6
// Desenvolva um programa onde o usuário informe a idade e se tem alguma doença crônica. Caso tenha
// alguma doença crônica, deve-se informar também a quantidade de doenças que possui. O valor da
// mensalidade do plano de saúde sofrerá um acréscimo conforme a tabela abaixo, e no final o
// programa tem que informar qual o valor total a ser pago na mensalidade.
//
//   Idade             Taxa Básica    Add por Doença
//   0 – 18 anos           83,15            0%
//   19 – 33 anos         133,88            5%
//   33 – 44 anos         203,73           10%
//   45 – 58 anos         312,44           15%
//   Acima de 58 anos     498,53           30%
//
// Observações sobre a interpretação: a faixa "33 – 44" da tabela repete o 33 da faixa anterior;
// aqui, 33 anos pertence a "19 – 33" e a faixa seguinte vai de 34 a 44. O acréscimo é aplicado
// por doença, ou seja, percentual × quantidade de doenças, sobre a taxa básica.

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    double taxa_basica;
    double adicional_por_doenca;
} Faixa;

static Faixa faixa_da_idade(int idade) {
    if (idade <= 18) {
        return (Faixa){83.15, 0.00};
    }
    if (idade <= 33) {
        return (Faixa){133.88, 0.05};
    }
    if (idade <= 44) {
        return (Faixa){203.73, 0.10};
    }
    if (idade <= 58) {
        return (Faixa){312.44, 0.15};
    }
    return (Faixa){498.53, 0.30};
}

int main(void) {
    int idade;
    char resposta;
    int doencas = 0;

    printf("Idade: ");
    if (scanf("%d", &idade) != 1 || idade < 0) {
        fprintf(stderr, "Idade inválida.\n");
        return EXIT_FAILURE;
    }

    printf("Possui doença crônica? (s/n): ");
    if (scanf(" %c", &resposta) != 1 || (tolower(resposta) != 's' && tolower(resposta) != 'n')) {
        fprintf(stderr, "Resposta inválida.\n");
        return EXIT_FAILURE;
    }

    if (tolower(resposta) == 's') {
        printf("Quantidade de doenças crônicas: ");
        if (scanf("%d", &doencas) != 1 || doencas < 1) {
            fprintf(stderr, "Quantidade inválida.\n");
            return EXIT_FAILURE;
        }
    }

    Faixa faixa = faixa_da_idade(idade);
    double total = faixa.taxa_basica * (1 + faixa.adicional_por_doenca * doencas);

    printf("Valor total da mensalidade: R$ %.2f\n", total);
    return EXIT_SUCCESS;
}
