// Tipos que representam um jogador da corrida.

#ifndef JOGADOR_H
#define JOGADOR_H

#include <stdbool.h>

#define TAM_NOME 20 // até 19 caracteres + '\0'

// O que muda durante a partida
typedef struct {
    int posicao;
    bool perde_rodada;
    int jogadas;
} Estado;

// struct aninhada: o Jogador tem um Estado dentro dele
typedef struct {
    char nome[TAM_NOME];
    Estado estado;
} Jogador;

#endif
