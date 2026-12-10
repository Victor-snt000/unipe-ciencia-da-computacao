CC ?= gcc
CFLAGS = -std=c11 -Wall -Wextra -pedantic -O2
FONTES = $(wildcard src/*.c)
HEADERS = $(wildcard src/*.h)

corrida: $(FONTES) $(HEADERS)
	$(CC) $(CFLAGS) -o $@ $(FONTES)

run: corrida
	./corrida

clean:
	rm -f corrida corrida.exe

.PHONY: run clean
