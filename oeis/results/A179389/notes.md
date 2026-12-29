**Metoda 1 (`prog1.c`):** n-tice se rozdělí na kladné, záporné a nulové složky; batohové DP pro počty rozkladů podle (počet částí, součet, součet čtverců), součet čtverců je n^2(n-1).
**Metoda 2 (`prog2.c`):** Newtonova rekurence pro úplné symetrické funkce, bez dělení na kladné a záporné; každé dělení k je kontrolované na beze zbytku.
**Rozsah:** metoda 1 do n = 28, metoda 2 do n = 23. Za ověřené se berou jen členy do n = 23. Členy n = 24..28 jsou jen v `out1.txt`, do b-file ani DATA nejdou.
Kontrola přetečení je v obou programech.
