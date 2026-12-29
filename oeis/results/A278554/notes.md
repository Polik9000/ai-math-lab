**Metoda 1 (`prog1.py`):** inkluze-exkluze přes vynechané třídy mod 4 a mod 9, mod 25 součinem přes třídy.
**Metoda 2 (`prog2.c`):** dopředné DP přes stavy (zasažené třídy mod 4, mod 9, vynechaná třída mod 25), pro n <= 26 navíc úplný výčet podmnožin.
**Rozsah:** n <= 94. Pro n >= 95 by bylo nutné přidat p = 7 (pro n <= 94 ho podmínka mod 4 zaručuje).

**Pozor, na čem to stojí:** oba programy počítají bloky *přípustné* mod p^2, tedy to, co je v záznamu jako Conjecture 1.
Že se každý přípustný blok opravdu vyskytne, plyne z krátkého argumentu (AI, neověřeno člověkem ani Leanem):
1. Nechť A je množina pozic jedniček, {0..n-1}\A pozice nul. Pro každé p s p^2 <= n zvol třídu, kterou A vynechává, a x tak, aby p^2 nedělilo x+a pro a z A.
2. Každé nule j přiřaď vlastní prvočíslo q_j > n a polož x = -j mod q_j^2. Pak q_j^2 nedělí x+a (0 < |a-j| < n < q_j^2).
3. Podle čínské věty o zbytcích tvoří taková x aritmetickou posloupnost. Pro ostatní p (p^2 > n >= |A|) má podmínka „p^2 nedělí x+a pro žádné a“ hustotu
   součinu (1-|A|/p^2) > 0, takže vhodných x je nekonečně mnoho.

**Kontrola na datech (`check_data.c`, bezčtvercová čísla do 10^10):** pro n <= 11 nalezeno přesně a(n) bloků (tedy i nový člen a(11) = 1019).
Pro n = 12 nalezeno 1694 z 1695; pro n = 13..15 také méně než a(n), protože poslední bloky přicházejí až za 10^10.

**Rozhodnutí:** pokud editoři nepřijmou argument výše, lze bez něj poslat jen a(11) = 1019 (potvrzené přímo daty zdola a podmínkou mod p^2 shora).
Pravidla OEIS chtějí u AI důkazů formální verifikaci, proto argument nenavrhuji k vložení.
