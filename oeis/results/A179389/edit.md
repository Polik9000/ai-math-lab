# A179389 – návrh úpravy (NEODESLÁNO)

**The number of sorted length n integer sequences with mean zero and sample standard deviation n.**  
https://oeis.org/A179389

- Dosud členů: 10 (a(2)-a(11)). Nově ověřených: 12 (a(12)-a(23)).
- Reprodukce: oba programy dávají všech 10 členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
0, 1, 2, 6, 55, 360, 3035, 20502, 160077, 1369317, 11607095, 103874482, 955734294, 8926685593, 85197887238, 827951641709, 8175760202388, 81833307128073, 829512057953374, 8506204106156164, 88110405273897890, 921249213016914785
```

## Extensions
```
a(12)-a(23) from _TVOJE JMÉNO_, DATUM
```

## b-file
Všechny členy se vejdou do DATA, server si b-file vytvoří sám. Soubor je tu jen pro úplnost.

## Keywords
`nonn,more` – `more` ponechat, dokud DATA nejsou zaplněná.

## Fakta pro tvoji kontrolu (není to text komentáře pro OEIS)
**Metoda 1 (`prog1.c`):** n-tice se rozdělí na kladné, záporné a nulové složky; batohové DP pro počty rozkladů podle (počet částí, součet, součet čtverců), součet čtverců je n^2(n-1).
**Metoda 2 (`prog2.c`):** Newtonova rekurence pro úplné symetrické funkce, bez dělení na kladné a záporné; každé dělení k je kontrolované na beze zbytku.
**Rozsah:** metoda 1 do n = 28, metoda 2 do n = 23. Za ověřené se berou jen členy do n = 23. Členy n = 24..28 jsou jen v `out1.txt`, do b-file ani DATA nejdou.
Kontrola přetečení je v obou programech.
