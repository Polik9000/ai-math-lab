**Metoda 1 (`prog1.cpp`):** P = 1+(x+y-1)Q po homogenních částech Q_d; DP s memoizací a ořezem „(x+y)^k Q_d musí být nezáporné“.
**Metoda 2 (`prog2.cpp`):** dosazení y = 1-x; podmínka je rovnost polynomů v x, řeší se po mocninách x (počet monomů x^i y^j v každém řádku i je vynucený).
**Předpoklad:** metoda 2 používá mez stupně P <= n-1 z komentáře v OEIS; metoda 1 ji nepotřebuje.
