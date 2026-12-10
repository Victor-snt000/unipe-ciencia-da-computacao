// Questão 6
// Faça um código em C que abra um arquivo de texto chamado "salarios.txt" no modo de leitura
// ("r"). (Atenção: crie este arquivo manualmente no Bloco de Notas contendo 5 números, um em cada
// linha, antes de testar o código). Utilize um laço de repetição junto com a função fscanf para
// ler os 5 salários do arquivo. Durante a leitura, o programa deve utilizar uma lógica para
// descobrir qual é o maior salário lido e, no final, exibi-lo na tela. Não esqueça de fechar o
// arquivo.

#include <stdio.h>
#include <stdlib.h>

#define NOME_ARQUIVO "salarios.txt"
#define QTD_SALARIOS 5

int main(void) {
    FILE* arquivo = fopen(NOME_ARQUIVO, "r");
    if (arquivo == NULL) {
        perror(NOME_ARQUIVO);
        return EXIT_FAILURE;
    }

    double maior = 0;
    for (int i = 0; i < QTD_SALARIOS; i++) {
        double salario;
        if (fscanf(arquivo, "%lf", &salario) != 1) {
            fprintf(stderr, "O arquivo %s precisa ter %d números válidos.\n", NOME_ARQUIVO,
                    QTD_SALARIOS);
            fclose(arquivo);
            return EXIT_FAILURE;
        }
        if (i == 0 || salario > maior) {
            maior = salario;
        }
    }
    fclose(arquivo);

    printf("Maior salário: R$ %.2f\n", maior);
    return EXIT_SUCCESS;
}
