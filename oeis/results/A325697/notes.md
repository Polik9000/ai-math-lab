**Metoda 1 (`prog1.cpp`):** větev kořene s násobností >= 2 je vždy v pořádku; větev s násobností 1 se musí vyskytnout uvnitř jiné větve.
Sčítá se tedy přes množiny U typů s násobností >= 2 a libovolné podmnožiny jejich vlastních podstromů. Důkaz je v komentáři programu.
**Metoda 2 (`prog2.c`):** vygeneruje všechny kořenové stromy s n vrcholy (Beyer–Hedetniemi) a definici ověří přímo: každý vlastní podstrom se vyskytne aspoň dvakrát.
Podstromy se porovnávají 64bitovým hashem (teoretická kolize by se projevila neshodou s metodou 1).
**Kontrola generátoru:** počty stromů v `trees_checked.txt` mají odpovídat A000081 (n = 25: 2 067 174 645).
**Rozsah:** metoda 2 do n = 25. Metoda 1 je v `out1.txt` do n = 34, za ověřené se berou jen členy do 25.
