// nanosleep faz parte do POSIX, então precisa ser habilitado com -std=c11
#define _POSIX_C_SOURCE 200809L

#include "terminal.h"

#include <ctype.h>
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#ifdef _WIN32
#include <windows.h>
#endif

void configurar_terminal(void) {
#ifdef _WIN32
    // Faz o console do Windows exibir acentos corretamente
    SetConsoleOutputCP(CP_UTF8);
#endif
}

void limpar_tela(void) {
#ifdef _WIN32
    const char* comando = "cls";
#else
    const char* comando = "clear";
#endif
    if (system(comando) != 0) {
        printf("\n\n"); // sem como limpar, ao menos separa as telas
    }
}

void pausar_ms(int milissegundos) {
    if (milissegundos <= 0) {
        return;
    }
#ifdef _WIN32
    Sleep((DWORD)milissegundos);
#else
    struct timespec tempo = {.tv_sec = milissegundos / 1000,
                             .tv_nsec = (long)(milissegundos % 1000) * 1000000L};
    nanosleep(&tempo, NULL);
#endif
}

void imprimir_linha(char caractere) {
    for (int i = 0; i < LARGURA_LINHA; i++) {
        putchar(caractere);
    }
    putchar('\n');
}

static void aparar_espacos(char* texto) {
    size_t inicio = strspn(texto, " \t");
    size_t fim = strlen(texto);

    while (fim > inicio && (texto[fim - 1] == ' ' || texto[fim - 1] == '\t')) {
        fim--;
    }
    memmove(texto, texto + inicio, fim - inicio);
    texto[fim - inicio] = '\0';
}

bool ler_linha(const char* pergunta, char* destino, size_t tamanho) {
    if (pergunta != NULL) {
        printf("%s", pergunta);
        fflush(stdout);
    }
    if (fgets(destino, (int)tamanho, stdin) == NULL) {
        return false;
    }

    size_t fim_da_linha = strcspn(destino, "\r\n");
    if (destino[fim_da_linha] == '\0') {
        // A linha não coube no buffer: descarta o resto para não vazar para a próxima leitura
        int caractere;
        while ((caractere = getchar()) != '\n' && caractere != EOF) {
        }
    }
    destino[fim_da_linha] = '\0';
    aparar_espacos(destino);
    return true;
}

void esperar_enter(const char* mensagem) {
    char descarte[8];
    ler_linha(mensagem, descarte, sizeof descarte);
}

bool texto_para_inteiro(const char* texto, int* valor) {
    char* fim;

    errno = 0;
    long numero = strtol(texto, &fim, 10);
    if (fim == texto || errno == ERANGE || numero < INT_MIN || numero > INT_MAX) {
        return false;
    }
    while (isspace((unsigned char)*fim)) {
        fim++;
    }
    if (*fim != '\0') {
        return false;
    }
    *valor = (int)numero;
    return true;
}

void copiar_texto(char* destino, size_t tamanho, const char* origem) {
    size_t comprimento = strlen(origem);

    if (comprimento >= tamanho) {
        comprimento = tamanho - 1;
    }
    memcpy(destino, origem, comprimento);
    destino[comprimento] = '\0';
}
