// Ranking de vitórias, guardado em um arquivo de texto com um nome de vencedor por linha.

#ifndef RANKING_H
#define RANKING_H

#include <stdbool.h>

#define ARQUIVO_VITORIAS "vitorias.txt"

// Acrescenta uma vitória ao arquivo, sem apagar as anteriores. Devolve false se falhar.
bool registrar_vitoria(const char* nome);

// Mostra os jogadores com mais vitórias.
void mostrar_ranking(void);

#endif
