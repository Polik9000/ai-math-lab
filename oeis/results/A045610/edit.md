# A045610 – návrh úpravy (NEODESLÁNO)

**Number of different energy states of n positive and n negative charges on a string.**  
https://oeis.org/A045610

- Dosud členů: 15 (a(0)-a(14)). Nově ověřených: 3 (a(15)-a(17)).
- Reprodukce: oba programy dávají všech 15 členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
1, 1, 3, 7, 22, 70, 249, 880, 3238, 12180, 46247, 174458, 672920, 2585414, 10015955, 38729111, 150058395, 582857442
```

## Extensions
```
a(15)-a(17) from _TVOJE JMÉNO_, DATUM
```

## b-file
Všechny členy se vejdou do DATA, server si b-file vytvoří sám. Soubor je tu jen pro úplnost.

## Keywords
`nonn,more` – `more` ponechat, dokud DATA nejsou zaplněná.

## Fakta pro tvoji kontrolu (není to text komentáře pro OEIS)
**Metoda 1 (`prog1.c`):** prohledávání do hloubky s potenciálem; energie je celé číslo E*L, L = lcm(1..2n-1); různé hodnoty se spočítají řazením po částech.
**Metoda 2 (`prog2.rs`, Rust):** energie z autokorelace binárního slova (popcount), jen slova menší než jejich zrcadlo, různé hodnoty v hešovací tabulce s přesnými klíči.
**Přesnost:** vše v celých číslech; pro n = 18 je |E*L| pod 2^63. Zaměnit dvě různé energie nejde.
**Rozsah:** n <= 18 (C(35,17) = 4 537 567 650 konfigurací). a(0) = 1 je převzatá konvence.
