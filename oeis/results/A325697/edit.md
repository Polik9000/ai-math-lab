# A325697 – návrh úpravy (NEODESLÁNO)

**Number of rooted trees with n vertices with no proper terminal subtree appearing at only one position.**  
https://oeis.org/A325697

- Dosud členů: 15 (a(1)-a(15)). Nově ověřených: 10 (a(16)-a(25)).
- Reprodukce: oba programy dávají všech 15 členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
1, 0, 1, 1, 2, 2, 5, 5, 11, 13, 27, 30, 69, 76, 168, 199, 432, 502, 1128, 1316, 2928, 3507, 7743, 9288, 20729
```

## Extensions
```
a(16)-a(25) from _TVOJE JMÉNO_, DATUM
```

## b-file
Všechny členy se vejdou do DATA, server si b-file vytvoří sám. Soubor je tu jen pro úplnost.

## Keywords
`nonn,more` – `more` ponechat, dokud DATA nejsou zaplněná.

## Fakta pro tvoji kontrolu (není to text komentáře pro OEIS)
**Metoda 1 (`prog1.cpp`):** větev kořene s násobností >= 2 je vždy v pořádku; větev s násobností 1 se musí vyskytnout uvnitř jiné větve.
Sčítá se tedy přes množiny U typů s násobností >= 2 a libovolné podmnožiny jejich vlastních podstromů. Důkaz je v komentáři programu.
**Metoda 2 (`prog2.c`):** vygeneruje všechny kořenové stromy s n vrcholy (Beyer–Hedetniemi) a definici ověří přímo: každý vlastní podstrom se vyskytne aspoň dvakrát.
Podstromy se porovnávají 64bitovým hashem (teoretická kolize by se projevila neshodou s metodou 1).
**Kontrola generátoru:** počty stromů v `trees_checked.txt` mají odpovídat A000081 (n = 25: 2 067 174 645).
**Rozsah:** metoda 2 do n = 25. Metoda 1 je v `out1.txt` do n = 34, za ověřené se berou jen členy do 25.
