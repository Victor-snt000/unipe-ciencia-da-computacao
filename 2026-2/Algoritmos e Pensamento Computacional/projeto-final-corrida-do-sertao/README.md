# Corrida do Sertão

Jogo de tabuleiro em modo texto, em C, para 2 a 4 jogadores. Vence quem chegar primeiro à
última casa do percurso. Projeto final de Algoritmos e Pensamento Computacional (UNIPÊ).

## Autoria

Projeto feito em grupo.

- Repositório original, de Julio Rafael: <https://github.com/Julio-Rafael/Corrida-do-Sertao>
- Integrantes:
  - Aldo Baltar Viana Neto
  - Fábio Nicolas Silva
  - Julio Rafael Quirino Nunes
  - Luiz Ferreira dos Santos Neto
  - Victor Gabriel Alves Guedes dos Santos

Esta versão é uma revisão feita depois da entrega: o código foi dividido em
módulos, os bugs encontrados foram corrigidos (entradas inválidas, arquivo de
percurso sem chegada, jogadores sobrepostos no tabuleiro) e foram acrescentados
`Makefile` e `.gitignore`.

## Como compilar e jogar

Com `make`:

```sh
make run
```

Sem `make` (por exemplo, no Windows com o MinGW):

```sh
gcc -std=c11 -Wall -Wextra -o corrida src/*.c
./corrida
```

Execute sempre **a partir desta pasta**, porque o jogo lê `percurso.txt` e grava
`vitorias.txt` na pasta atual.

## Regras

Cada jogador rola um dado (1 a 6) e anda essa quantidade de casas. A casa onde parar tem um efeito:

| Símbolo | Casa      | Efeito                       |
|---------|-----------|------------------------------|
| `*`     | normal    | nada acontece                |
| `M`     | mandacaru | avança 2 casas               |
| `E`     | escorpião | volta 3 casas                |
| `F`     | fonte     | joga o dado de novo          |
| `C`     | cobra     | perde a próxima rodada       |
| `G`     | chegada   | vence quem chegar ou passar  |

O efeito de uma casa não dispara em cadeia: se o mandacaru levar o jogador a um escorpião,
ele só sofre o efeito do escorpião na próxima vez que parar ali.
Quem vence é registrado em `vitorias.txt`, e o menu mostra o ranking com os 5 maiores vencedores.

## Personalizar o percurso

O tabuleiro fica em `percurso.txt`, em **uma linha com exatamente 31 casas**, usando os
símbolos da tabela acima. O `G` deve aparecer só na última posição. Se o arquivo estiver
fora desse formato, o jogo avisa em vez de começar a partida.

## Organização do código

```
src/
├── main.c        menu principal
├── jogo.c/.h     regras: turnos, efeitos das casas, cadastro e partida
├── percurso.c/.h leitura e validação do percurso, desenho do tabuleiro
├── ranking.c/.h  gravação e exibição das vitórias
├── jogador.h     structs Jogador e Estado (struct aninhada)
└── terminal.c/.h entrada e saída: tela, pausa, leitura de linhas
                  (todo código específico de sistema operacional fica aqui)
```
