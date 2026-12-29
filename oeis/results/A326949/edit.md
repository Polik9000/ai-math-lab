# A326949 – návrh úpravy (NEODESLÁNO)

**Number of unlabeled T_0 sets of subsets of {1..n}.**  
https://oeis.org/A326949

- Dosud členů: 6 (a(0)-a(5)). Nově ověřených: 3 (a(6)-a(8)).
- Reprodukce: oba programy dávají všech 6 členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
2, 4, 10, 68, 3838, 37320356, 25626412154989038, 67516342973185974174429228794674084, 2871827610052485009904013737758920847197195429745670949144011080373033310
```

## Extensions
```
a(6)-a(8) from _TVOJE JMÉNO_, DATUM
```

## b-file
Všechny členy se vejdou do DATA, server si b-file vytvoří sám. Soubor je tu jen pro úplnost.

## Keywords
`nonn,more` – `more` ponechat, dokud DATA nejsou zaplněná.

## Fakta pro tvoji kontrolu (není to text komentáře pro OEIS)
**Co se počítá:** a(n) = součet přes k <= n počtu neizomorfních systémů množin, které pokrývají přesně k bodů a mají různé stopy bodů (T_0). Prázdná množina smí v systému být.
**Metoda 1 (`prog1.py`):** Burnsideovo lemma pro všechny systémy (2^(počet cyklů na podmnožinách)) a inverzní plethysmus: dosazení p_i -> x^i - x^(2i).
**Metoda 2 (`prog2.py`):** Burnsideovo lemma, podmínka T_0 a pokrytí přímou Möbiovou inverzí přes všechny rozklady množiny {0..k}; bez plethysmu.
**Společný prvek:** obě metody stojí na Burnsideově lemmatu, liší se zpracování T_0. Obě reprodukují a(0)-a(5), kde a(5) spočítal Max Alekseyev.
**Rozsah:** obě metody do n = 8. Hodnota n = 9 (149 číslic) je jen v `out1.txt`.
