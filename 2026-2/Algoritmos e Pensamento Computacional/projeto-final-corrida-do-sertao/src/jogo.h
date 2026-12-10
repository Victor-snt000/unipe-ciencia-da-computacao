// Regras do jogo: turnos, efeitos das casas e uma partida completa.

#ifndef JOGO_H
#define JOGO_H

#include <stdbool.h>

#include "jogador.h"
#include "percurso.h"

#define MIN_JOGADORES 2
#define MAX_JOGADORES 4

// Faz o que a casa onde o jogador parou manda. Devolve true se ele joga de novo (fonte).
bool aplicar_casa(const char percurso[], Jogador* jogador);

// Executa a vez de um jogador. Devolve true se ele chegou ao fim do percurso.
bool jogar_turno(const char percurso[], Jogador* jogador);

// Pede os dados, joga uma partida inteira e registra o vencedor no ranking.
void nova_partida(void);

#endif
