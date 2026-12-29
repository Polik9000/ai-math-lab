# A277276 – návrh úpravy (NEODESLÁNO)

**Number of tautologies and contradictions in propositional calculus of length n.**  
https://oeis.org/A277276

- Dosud členů: 11 (a(1)-a(11)). Nově ověřených: 17 (a(12)-a(28)).
- Reprodukce: oba programy dávají všech 11 členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
0, 0, 0, 0, 2, 8, 14, 26, 63, 215, 527, 1205, 3038, 10373, 30859, 86099, 225319, 698422, 2134134, 6429835, 18184534, 55572727, 173712579, 549237234, 1661810597, 5165561172, 16357880196, 52914266734
```

## Extensions
```
a(12)-a(28) from _TVOJE JMÉNO_, DATUM
```

## b-file
Všechny členy se vejdou do DATA, server si b-file vytvoří sám. Soubor je tu jen pro úplnost.

## Keywords
`nonn,more` – `more` ponechat, dokud DATA nejsou zaplněná.

## Fakta pro tvoji kontrolu (není to text komentáře pro OEIS)
Programy počítají A256120, A277275 a A277276 najednou (výstup `n taut contr`); `out1.txt` a `out2.txt` jsou příslušný sloupec, u A277276 součet.
**Konvence:** formule lišící se jen přejmenováním proměnných se počítají jednou (proměnné v pořadí prvního výskytu). Stejně to má autorův seznam `tautologies.txt`.
Abeceda má 52 písmen; formule délky 28 má nejvýš 7 proměnných, takže omezení nehraje roli.
**Metoda 1 (`prog1.py`):** pro nejvýš 4 proměnné DP nad všemi 65536 pravdivostními tabulkami (zeta a Walshova transformace, pak inkluze-exkluze přes počet proměnných);
pro 5 a 6 proměnných DP přes množiny dosažitelných funkcí opakovaných proměnných.
**Metoda 2 (`prog2.cpp`):** pro každý vzor proměnných v listech intervalové DP {tabulka -> počty podle počtu negací}. Bez transformací a bez inkluze-exkluze.
**Rozsah:** n <= 28; metoda 1 pro n >= 29 neplatí (8 listů).
