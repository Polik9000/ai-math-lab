Programy počítají A256120, A277275 a A277276 najednou (výstup `n taut contr`); `out1.txt` a `out2.txt` jsou příslušný sloupec, u A277276 součet.
**Konvence:** formule lišící se jen přejmenováním proměnných se počítají jednou (proměnné v pořadí prvního výskytu). Stejně to má autorův seznam `tautologies.txt`.
Abeceda má 52 písmen; formule délky 28 má nejvýš 7 proměnných, takže omezení nehraje roli.
**Metoda 1 (`prog1.py`):** pro nejvýš 4 proměnné DP nad všemi 65536 pravdivostními tabulkami (zeta a Walshova transformace, pak inkluze-exkluze přes počet proměnných);
pro 5 a 6 proměnných DP přes množiny dosažitelných funkcí opakovaných proměnných.
**Metoda 2 (`prog2.cpp`):** pro každý vzor proměnných v listech intervalové DP {tabulka -> počty podle počtu negací}. Bez transformací a bez inkluze-exkluze.
**Rozsah:** n <= 28; metoda 1 pro n >= 29 neplatí (8 listů).
