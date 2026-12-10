// Funções de entrada e saída no terminal, isoladas aqui para que o resto do jogo
// não precise saber nada sobre o sistema operacional.

#ifndef TERMINAL_H
#define TERMINAL_H

#include <stdbool.h>
#include <stddef.h>

// Largura das linhas de separação (2 caracteres por casa do percurso).
#define LARGURA_LINHA 62

void configurar_terminal(void);
void limpar_tela(void);
void pausar_ms(int milissegundos);
void imprimir_linha(char caractere);

// Mostra a pergunta e lê uma linha do teclado, sem o Enter e sem espaços nas pontas.
// Linhas maiores que o buffer são truncadas. Devolve false se a entrada acabou (EOF).
bool ler_linha(const char* pergunta, char* destino, size_t tamanho);

// Mostra a mensagem e espera o jogador apertar Enter.
void esperar_enter(const char* mensagem);

// Converte um texto inteiro em número. Devolve false se o texto não for um inteiro válido.
bool texto_para_inteiro(const char* texto, int* valor);

// Copia origem em destino, truncando se necessário e sempre terminando com '\0'.
void copiar_texto(char* destino, size_t tamanho, const char* origem);

#endif
