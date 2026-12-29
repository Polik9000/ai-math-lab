# A331716 – návrh úpravy (NEODESLÁNO)

**Number of nonequivalent binary matrices with n distinct columns and any number of distinct nonzero rows with 3 ones in every column up to permutation of rows and columns.**  
https://oeis.org/A331716

- Dosud členů: 8 (a(0)-a(7)). Nově ověřených: 3 (a(8)-a(10)).
- Reprodukce: oba programy dávají všech 8 členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
1, 0, 0, 3, 19, 141, 1571, 21928, 382584, 7957623, 192279415
```

## Extensions
```
a(8)-a(10) from _TVOJE JMÉNO_, DATUM
```

## b-file
Všechny členy se vejdou do DATA, server si b-file vytvoří sám. Soubor je tu jen pro úplnost.

## Keywords
`nonn,more` – `more` ponechat, dokud DATA nejsou zaplněná.

## Fakta pro tvoji kontrolu (není to text komentáře pro OEIS)
**Metoda 1 (`prog1.py`):** matice jako množina různých neprázdných řádků, Burnside pro permutace sloupců, různost sloupců inverzním plethysmem.
**Metoda 2 (`run2.sh`, `prog2.c`):** `genbg` z balíku nauty (B. McKay) vygeneruje neizomorfní bipartitní grafy (sloupce stupně 3, řádky s různým sousedstvím, nejvýš 2n řádků); filtr nechá jen ty s různými sloupci.
**Rozsah:** metoda 2 do n = 10, za ověřené se berou jen tyto členy. Metoda 1 má v `out1.txt` i n = 11.
