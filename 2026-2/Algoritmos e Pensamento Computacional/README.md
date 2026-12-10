# Algoritmos e Pensamento Computacional

Listas de exercícios e projeto final da disciplina de Algoritmos e Pensamento
Computacional, do 2º período de Ciência da Computação no UNIPÊ (2026-2). A
linguagem é **C**.

## Conteúdo

| Pasta | Tema |
|-------|------|
| [`lista-01`](lista-01) | Lista #1: laços, vetores, funções e strings (10 questões) |
| [`lista-03`](lista-03) | Lista #3: vetores, matrizes, structs, arquivos e funções (10 questões) |
| [`projeto-final-corrida-do-sertao`](projeto-final-corrida-do-sertao) | Projeto final em grupo: jogo de tabuleiro no terminal |

A Lista #2 não está aqui.

## Estrutura de uma lista

```
lista-NN/
├── ex01.c
├── ...
└── ex10.c
```

Cada arquivo resolve uma questão e traz o enunciado em comentário no topo.

## Como compilar e executar

```sh
gcc -Wall -Wextra lista-01/ex01.c -o ex01
./ex01
```

As soluções compilam sem avisos com `-Wall -Wextra`. Os códigos seguem o estilo
do `clang-format` do meu ambiente.

A questão 6 da Lista #3 lê o arquivo `salarios.txt` da pasta atual, então rode
o executável a partir da pasta onde ele está.
