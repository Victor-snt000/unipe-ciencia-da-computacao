// O percurso é a trilha de casas que os jogadores atravessam. Ele fica em um arquivo de
// texto para que as casas possam ser trocadas sem mexer no código.

#ifndef PERCURSO_H
#define PERCURSO_H

#include "jogador.h"

#define ARQUIVO_PERCURSO "percurso.txt"

#define CASAS 31                 // casas de 0 a 30
#define CASA_CHEGADA (CASAS - 1) // posição da casa final

// Símbolos usados no arquivo percurso.txt
#define CASA_NORMAL '*'
#define CASA_MANDACARU 'M'
#define CASA_ESCORPIAO 'E'
#define CASA_FONTE 'F'
#define CASA_COBRA 'C'
#define CASA_FINAL 'G'
#define CASAS_VALIDAS "*MEFCG"

typedef enum {
    PERCURSO_OK,
    PERCURSO_SEM_ARQUIVO,
    PERCURSO_INVALIDO,
} StatusPercurso;

// Lê o percurso do arquivo. Ele precisa ter exatamente CASAS símbolos válidos,
// com a casa final (G) apenas na última posição.
StatusPercurso carregar_percurso(const char* arquivo, char percurso[CASAS + 1]);

// Desenha a trilha, a posição dos jogadores, a legenda e a tabela de posições.
void desenhar_percurso(const char percurso[], const Jogador jogadores[], int quantidade);

#endif
