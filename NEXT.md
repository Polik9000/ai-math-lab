# NEXT

## Výběr oblastí a zdůvodnění

**A. LCM a GCD řádků kombinatorických trojúhelníků** (aritmetické funkce na celých číslech) – HOTOVO (A1–A3)
- Objekt: pro trojúhelník T(n,k) funkce n ↦ lcm_k T(n,k) a n ↦ gcd_k T(n,k).
- Proč: p-adické valuace dávají přeurčenou lineární soustavu pro exponenty uzavřeného tvaru, takže náhodná shoda je téměř vyloučená. Důkazy přes Kummerovu/Legendreovu větu jsou reálné a novost jde hledat v OEIS podle členů.

**B. Statistiky na slovech nad binární abecedou** – HOTOVO (B2)
- Objekt: všech 2^n binárních slov a statistiky (počet různých palindromických faktorů, čtverců, Lyndonových faktorů, hranic, period, různých faktorů…).
- Proč: úplný výčet do n ≈ 20–24 je levný. Hledají se ekvidistribuce (dvě statistiky se stejným rozdělením) a ostré lineární nerovnosti s charakterizací extrémů.

**C. Malé grafy a stromy (nauty)** – HOTOVO, bez kandidáta (C1 vyvrácen, C2 známé)
- Objekt: souvislé grafy do n = 9–10, stromy do n ≈ 20.
- Proč: objev na n ≤ 8, ověření na řádově větší množině. Hledají se nerovnosti mezi invarianty, které nejsou důsledkem známých řetězců.

**D. Numerické pologrupy** – HOTOVO (D1)
- Objekt: všechny numerické pologrupy s rodem g ≤ ~30 (strom pologrup, počet n_g roste zhruba jako φ^g; přesné počty spočítá a ověří skript proti OEIS A007323) a invarianty: Frobeniovo číslo F, rod g, multiplicita m, embedding dimension e, typ t, počet mezer nad/pod F/2, počet Apéryho prvků, počet „special gaps“, počet ideálů atd.
- Proč: rychlý úplný výčet podle rodu, jednoduše zadané objekty, hodně invariantů. Hledají se rovnosti rozdělení dvou invariantů na pologrupách daného rodu a meze s charakterizací extrémů.
- Riziko: rozsáhlá známá literatura (Wilfova domněnka, Kaplanova čísla, Zhaiova asymptotika). Novost se musí prověřit pečlivě.

**E. Rozklady čísel (partitions)** – HOTOVO, bez kandidáta
- Objekt: všechny rozklady n ≤ ~60–80 a statistiky (počet částí, největší část, Durfeeho čtverec, počet různých částí, rank, crank, počet částí rovných 1, hooky, …).
- Proč: rychlý výčet (p(60) ≈ 10⁶), jednoduché objekty. Hledají se rovnosti rozdělení dvou statistik a jejich zjemnění.
- Riziko: obrovská literatura (Andrews, Fine, MacMahon). Rovnosti rozdělení bývají známé; novost se musí kontrolovat přes OEIS po řádcích tabulek.

**F. Posloupnosti se silnou dělitelností** – HOTOVO, bez nového kandidáta (zobecnění A1, A3)
- Objekt: u-binomické koeficienty pro Fibonacciho, Pellova, q-čísla. Proč: stejný aparát jako v A (valuace), rychlé.

**G. Součtové a rozdílové množiny A ⊆ [0, n]** – HOTOVO, bez kandidáta (G1 vyvrácen)
- Proč: 2^{n−1} množin, bitové operace, rychlé. Výsledek: jen klasické meze; G1 padl na protipříkladu.

**Konec běhu: stagnace (E, F, G bez nového kandidáta).** Kdyby se pokračovalo: domněnky A1/A2/A3 a D1
převést do Lean s Mathlib, dočíst „nečtené“ zdroje (Komeda 1998, Oliveira 1991, MRS 2002, Carpi–de Luca 2001).

## Otevřené body z oblasti A
- Lean formalizace A1/A3 (TODO; A3 je nejkratší kandidát).
- Rodina gcd_{2≤k≤n−1} N(n,k) (Narayana) nemá uzavřený tvar ve fitu. Nezkoumáno.

## Otevřené body z oblasti B
- PL(w) ≤ min(#0, #1) + 1 (palindromická délka): ověřeno do n = 14, důkaz ani novost nezkoumány.
- Plné texty Mignosi–Restivo–Sciortino 2002 a Carpi–de Luca 2001 nebyly k dispozici. Prověřit, jestli neobsahují identitu B2.

## Otevřené body z oblasti C
- mindom ≤ tdom pro grafy s minimálním stupněm ≥ 2 (protipříklady C1 jsou stromy s visícími P2): nezkoumáno.
- Charakterizace stromů s TDOM(T,−1) = 1 (Hu a kol. dávají jen {0,1}): nezkoumáno.

## Otevřené body z oblasti D
- D1(b) pro m = 3: popsat výjimky (4 = 2+2 je vždy výjimka, další sporadické).
- Obecně r(x) ≥ k pro mezery k < x < F při m ≥ k+2, až na konečně mnoho rodin? Nezkoumáno (minimum r je 1 pro každé m kvůli S_m).

## Otevřené body z oblasti F
- Důkaz zobecnění A1 pro obecné řetězce dělitelů (TODO). Analogie A2 (u-MacMahonovy krabice) netestována.

## Otevřené body z oblasti G
- Nejmenší rozpětí protipříkladu k |A−A| + |A| − 1 ≤ |3A| (heuristicky 34; úplné ověření 23..33 neproběhlo).
