# A235455 – návrh úpravy (NEODESLÁNO)

**Number of non-equivalent (mod D_4) ways to arrange 4 points on an n X n square grid so that no three points are collinear.**  
https://oeis.org/A235455

- Dosud členů: 13 (a(2)-a(14)). Nově ověřených: 14 (a(15)-a(28)).
- Reprodukce: oba programy dávají všech 13 členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
1, 15, 181, 1253, 6044, 22302, 68661, 183645, 439578, 964938, 1974128, 3801457, 6966581, 12230526, 20671848, 33823921, 53787620, 83358125, 126280665, 187374100, 272847897, 390673278, 550826161, 765578284, 1050240112, 1423536911, 1907985682
```

## Extensions
```
a(15)-a(28) from _TVOJE JMÉNO_, DATUM
```

## b-file
Všechny členy se vejdou do DATA, server si b-file vytvoří sám. Soubor je tu jen pro úplnost.

## Keywords
`nonn,more` – `more` ponechat, dokud DATA nejsou zaplněná.

## Fakta pro tvoji kontrolu (není to text komentáře pro OEIS)
**Metoda 1 (`prog1.py`):** Burnsideovo lemma pro D_4; špatné čtveřice se odečtou jako součet přes přímky mřížky (C(m,3)(n^2-m) + C(m,4) pro přímku s m body).
**Metoda 2 (`prog2.c`):** úplný výčet čtveřic s přímým testem kolinearity; součet velikostí stabilizátorů / 8.
**Rozsah:** výčet do n = 28 (C(784,4) = 1,56*10^10 čtveřic). Metoda 1 je spočítaná do n = 40, za ověřené se berou jen členy do 28.
