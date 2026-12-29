# A235454 – návrh úpravy (NEODESLÁNO)

**Number of non-equivalent (mod D_4) ways to arrange 3 points on an n X n square grid so that they are not collinear.**  
https://oeis.org/A235454

- Dosud členů: 13 (a(2)-a(14)). Nově ověřených: 31 (a(15)-a(45)).
- Reprodukce: oba programy dávají všech 13 členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
1, 13, 70, 290, 867, 2266, 5068, 10475, 19764, 35406, 59817, 97375, 152154, 231313, 341091, 492404, 694526, 963099, 1311193, 1760502, 2328634, 3044948, 3932773, 5030159, 6367238, 7993042, 9945364, 12285661, 15061287, 18347797, 22203318, 26720226, 31968165
```

## Extensions
```
a(15)-a(34) from _TVOJE JMÉNO_, DATUM
```

## LINKS (b-file přidává členy nad rámec DATA)
```
TVOJE JMÉNO, <a href="/A235454/b235454.txt">Table of n, a(n) for n = 2..45</a>
```
Nahrát `b235454.txt`.

## Keywords
`nonn,more` – `more` lze odebrat (DATA jsou zaplněná).

## Fakta pro tvoji kontrolu (není to text komentáře pro OEIS)
**Metoda 1 (`prog1.py`):** Burnsideovo lemma pro D_4; kolineární trojice se odečtou přes gcd vektoru mezi krajními body.
**Metoda 2 (`prog2.c`):** úplný výčet trojic, počítají se jen kanoničtí zástupci (nejmenší z 8 obrazů).
**Rozsah:** výčet do n = 45. Metoda 1 má v `out1.txt` hodnoty do n = 1000, ale za ověřené se berou jen členy do 45.
