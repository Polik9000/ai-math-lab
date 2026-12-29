# A256120 – návrh úpravy (NEODESLÁNO)

**Number of tautologies in propositional calculus of length n.**  
https://oeis.org/A256120

- Dosud členů: 15 (a(1)-a(15)). Nově ověřených: 13 (a(16)-a(28)).
- Reprodukce: oba programy dávají všech 15 členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
0, 0, 0, 0, 2, 2, 12, 6, 57, 88, 373, 554, 2198, 5413, 20397, 45066, 148497, 391137, 1370817, 3651588, 11450630, 32740462, 109462861, 326373601, 1032732540, 3114992657, 10233640391, 32206313333
```

## Extensions
```
a(16)-a(28) from _TVOJE JMÉNO_, DATUM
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
