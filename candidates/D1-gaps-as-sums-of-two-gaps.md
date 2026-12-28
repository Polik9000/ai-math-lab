# D1: které mezery numerické pologrupy nejsou součtem dvou mezer (a dvou různých mezer)

## VERDIKT (revize, 2. běh): **ZNÁMÉ** – (a) i (b) jsou v G. Oliveira, Manuscripta Math. 71 (1991) 431–450
- (a) = Věta (1.1)(ii) a zúžení Věty (1.3) na mezery: „If H is a non-hyperelliptic semigroup of genus g, then each integer r,
  2 ≤ r ≤ 2g, is the sum of two gaps of H, with exception only of ℓ_g if H is symmetric.“ (s. 433).
  Tvar přes prvky pologrupy připisuje Oliveira Buchweitzovi ([B]); Torres (Pro Mathematica 1996), Lema 2.1(b).
- (b) = Věta (1.7)(i) (s. 435): pro ℓ_3 = 3 (tj. m ≥ 4) je ℓ_j < 2j − 2 pro j = 4..g−1, pokud L není
  {1,…,g−2, 2g−4, 2g−3} (= mezery S_m) ani {1,2,3,6,7,11} (= ⟨4,5⟩). Tytéž dvě výjimky jako u nás. „The first part of the above
  theorem was proved by Buchweitz ([B], Satz (3.4)).“
- Převod: pro mezeru x = ℓ_j je r(x) = 2j − 1 − ℓ_j (krok 0). Podrobně a s citacemi: `results/novelty/D1_literature.md`.
- Článek byl přečten (sken z GDZ Göttingen, s. 431–435). Dřívější tvrzení „nenalezeno“ bylo chybné:
  Oliveiru minulý běh neotevřel a jen ho uvedl jako „nečteno“.

### Co bylo v revizi ověřeno a čím
| Kontrola | Čím | Výsledek |
|---|---|---|
| Literatura | Oliveira 1991 (plný text, s. 431–435), Torres 1996 (Pro Mathematica), Torres alg-geom/9407012, Contiero–Fontes 2023, Fontes 2017 | (a), (b) známé |
| Důkaz krok po kroku | ruční čtení (tabulka níže) + `scripts/d1_audit.py` (každý krok zvlášť, vlastní výčet stromu v Pythonu) | žádná díra; 1 nepřesnost v poznámce k m = 3 |
| Kroky na datech | `results/d1_audit_20.txt`: všech 93 141 pologrup rodu ≤ 20, 1 725 404 mezer | 0 selhání v žádném kroku |
| Protipříklady mimo g ≤ 31 | `scripts/d1_random.py`, `results/d1_random.txt`: 4 × 4 000 náhodných pologrup (6 typů: náhodné generátory, ⟨a,b⟩, ⟨m,…,m+k⟩, náhodné prvky pod vodičem, m ∈ {4,5} s velkým rodem, náhodná useknutí) + cílené rodiny S_m, T_m, ⟨m,…,2m−2⟩, ⟨m,m+1⟩, ⟨m,m+2⟩ pro m = 4..399; celkem 21 553 kontrol (cílená část se opakuje ve všech 4 bězích, různých pologrup je méně), rod až 79 600, 19 550 s rodem > 31, 13 462 s m ≥ 4 | 0 selhání (a) i (b) |
| Lean 4 + Mathlib | `lean/D1Gaps.lean`: `D1.D1a` (celé (a) jako ekvivalence pro libovolný `AddSubmonoid ℕ`), `D1.D1b_exceptional` (těžký směr (b)), `D1.D1b_exceptional_converse`; Lean v4.38.0-rc2, Mathlib d3bea86e | prochází, jen standardní axiomy, žádné `sorry` (`results/d1_lean_check.txt`) |

**Lean nepokrývá:** v (b) případ x = F. Lean ho nemá ve tvaru „F je výjimka ⟺ S ireducibilní (F ≥ 2g − 2)“, protože tento převod
z párování na počítání vyžaduje práci s mohutnostmi. Dále nepokrývá jednořádková pozorování r(1) = 0, r(2) = 1, r(3) = 2.
Lean dokazuje (b) jinou cestou než sepsaný důkaz: posun o d mezi mezerami místo Apéryho množin a pseudo-symetrických pologrup.

### Audit sepsaného důkazu (řádek po řádku)
| Krok | Hodnocení | Poznámka / kódová kontrola (`scripts/d1_audit.py`, rod ≤ 20) |
|---|---|---|
| 0: x ∉ G+G ⟺ párování; r(x) = 2|G∩[1,x)| − (x−1) | OK | pro sudé x je t = x/2 vždy mezera, tvrzení platí; 1 725 404 případů, 0 selhání |
| 1: useknutí T je pologrupa, F(T) = x, symetrická | OK | 94 460 případů, 0 selhání |
| 2: symetrická, m ≥ 3 ⇒ žádný min. generátor > F | OK | F ≥ m + 1 (ordinární je symetrická jen pro m = 2: ověřeno m ≤ 39); y − m ∉ T, jinak y = m + (y−m); max Ap = F + m (93 141 případů); w > m pro w ∈ Ap ∖ {0}; 1 129 symetrických, 0 selhání |
| 3: min(T∖S) je min. generátor T | OK | 1 632 263 případů, 0 selhání |
| 4: věta (a) | OK | x > m: pro x < m je x = 1 + (x−1); m(T) = m, protože m < x |
| opačný směr (a), m = 2 | OK | |
| (b) úvod: r(x) ≤ 1 ⟺ x není součtem dvou různých mezer | OK | (h, h) je jediný uspořádaný rozklad s a = b |
| 5: useknutí pseudo-symetrické | OK | 93 844 případů, 0 selhání |
| 6(i): h + s ∈ T | OK | i když h − s < 0, spor plyne přímo; 605 případů |
| 6(ii): y = h + m | OK | potřebuje |Ap| = m ≥ 4 a h + m ≠ F + m |
| 6(iii): F = 2m − 2, T = T_m | OK | interval [F−m+1, m−1] obsahuje h, protože h < m; 605 případů, 0 selhání |
| 7: S = S_m nebo ⟨4,5⟩ | OK | 4m − 6 ≥ 3m − 1 ⟺ m ≥ 5; pro m = 4 rozhoduje 11 |
| opačný směr (b) | OK | r(F) = 2g − 1 − F |
| poznámka „pro m = 3 je 4 = 2 + 2 vždy výjimka“ | **nepřesné** | platí jen, je-li 4 mezera menší než F (např. ⟨3,4,5⟩ mezeru 4 nemá); opravená verze: 79 případů, 0 selhání |

Sepsaný důkaz je tedy správný, ale nic nového nepřináší: Oliveira (1.1)/(1.3) a (1.7) dokazuje totéž kratší cestou.

---
## Původní záznam (1. běh, ponechán beze změn)

## Znění
**(a)** Nechť S ⊆ ℕ je numerická pologrupa s množinou mezer G = ℕ ∖ S, rodem g = |G| ≥ 1, multiplicitou
m = min(S ∖ {0}) a Frobeniovým číslem F = max G. Pak:

- je-li m ≥ 3, jsou mezery, které nejsou součtem dvou mezer, přesně
  - {1}, není-li S symetrická,
  - {1, F}, je-li S symetrická (F = 2g − 1);
- je-li m = 2 (tj. S = ⟨2, 2g+1⟩), není součtem dvou mezer žádná mezera.

Ekvivalentně: |G ∩ (G + G)| = g − 1 − [S symetrická] pro m ≥ 3.


**(b) zjemnění na dvě různé mezery.** Je-li m ≥ 4, jsou mezery, které nejsou součtem dvou *různých* mezer, přesně
{1, 2} ∪ {F, je-li S ireducibilní (symetrická nebo pseudo-symetrická)}, s jedinými výjimkami
- S_m = {0} ∪ [m, 2m−3] ∪ [2m, ∞) (m ≥ 4, rod m+1): navíc mezera 2m − 2 (= (m−1) + (m−1)),
- S = ⟨4, 5⟩: navíc mezera 6 (= 3 + 3).

Pro m = 3 tvar (b) neplatí (např. 4 = 2 + 2 je vždy výjimka, a jsou i další), nezkoumáno.

Ekvivalentní „hustotní“ tvar (viz krok 0 důkazu): pro m ≥ 3 a každou mezeru x s 1 < x < F je
|G ∩ [1, x)| > (x − 1)/2, tj. pod každou takovou mezerou leží víc než polovina čísel 1..x−1 v G.

## Objev
`scripts/d_semigroups.c` počítá 23 statistik pro všechny pologrupy rodu ≤ 23 (průchod stromem pologrup;
počty n_g souhlasí s OEIS A007323). `scripts/d_search.py` na rodech 6..18 (33 255 pologrup) našel
mez GS + SYM ≤ g − 1 (GS = počet mezer, které jsou součtem dvou mezer), s rovností u n_g − 1 pologrup
každého rodu. Jediná výjimka v každém rodu je ⟨2, 2g+1⟩. Statistiky programu jsou zkontrolované proti
nezávislé Pythonové referenci `scripts/d_reference.py` (výčet podmnožin, ne strom) pro g ≤ 12: 0 nesouladů.

## Ověření (rozsah)
`scripts/d1_check.c` (samostatný program, bitové masky, jiný kód než `d_semigroups.c`) kontroluje
přímo množinu mezer, které nejsou součtem dvou mezer, pro **všech 23 663 126 numerických pologrup rodu ≤ 31**
(n_31 = 9 266 788). Počty po rodech g = 0..31 souhlasí s OEIS A007323 a počty symetrických pologrup rodu g
s A158206(2g−1) pro g = 1..30 (strojové porovnání s daty staženými z OEIS, `results/d1_oeis_counts.txt`). Výsledek: 0 selhání (`results/d1_check_31.txt`).
Objev byl na 33 255 pologrupách (g ≤ 18), ověření je na ~700× větší množině.

Týž program ověřil i pomocné lemma 3 níže: žádná symetrická pologrupa s m ≥ 3 a g ≤ 30 nemá potomka ve stromu.

Část (b) a znovu část (a) (jiným vzorcem, přes r(x) = 2·popcount − (x−1)) ověřil `scripts/d2_check.c` na všech
23 663 126 pologrupách rodu ≤ 31: 0 selhání v (a) i (b); výjimky S_m, ⟨4,5⟩ se vyskytly 28× (m = 4..30 a ⟨4,5⟩).
Ověřeno i lemma 5 níže (27 případů, 0 selhání). Výstup `results/d2_check_31.txt`. Část (b) byla objevena
na g ≤ 16 (11 770 pologrup, Python nad maskami z `scripts/d_masks.c`).

## Triviálnost
Neplyne z definice ani z jedné řádky. Krok 0 (přeformulování) je jednořádkový, ale samotné tvrzení
potřebuje strukturní argument (kroky 2–4). **Pozor:** klíčová lemmata (kroky 2 a 5) jsou známá
(Bras-Amorós–Bulygin, viz Novost), takže s nimi je důkaz krátký: useknutí S na [0, x] + známý popis
ireducibilních pologrup, které nejsou listy stromu. Hodnocení „netriviální“ je proto hraniční.

## Novost (co bylo prohledáno)
- arXiv API: `abs:"sum of two gaps"`, `abs:"sums of two gaps"`, `abs:"numerical semigroup" AND abs:"sum of two gaps"`,
  `abs:"numerical semigroup" AND abs:"gaps" AND abs:"sumset"`, `abs:"symmetric numerical semigroup" AND abs:"children"`,
  `abs:Buchweitz AND abs:semigroup`, `abs:"Weierstrass semigroup" AND abs:"two gaps"`,
  `ti:"gaps" AND abs:"numerical semigroup" AND abs:"symmetric"` (`results/novelty/D_arxiv.txt`). Nic relevantního.
- Web search (2 dotazy, mj. „Buchweitz … sums of two gaps“): jen obecné výsledky o Buchweitzově kritériu |G+G| ≤ 3g−3.
- Přečteno (přes web-fetch, plný text HTML):
  - S. Eliahou, J. I. García-García, D. Marín-Aragón, A. Vigneron-Tenorio, „The Buchweitz set of a numerical semigroup“,
    arXiv:2011.09187. Tvrzení ani ekvivalent tam není. Nejbližší je Příklad 1.4, který cituje
    J. Komeda (Semigroup Forum 57, 1998) a G. Oliveira (Manuscripta Math. 71, 1991): pro symetrické S s m ≥ 3 je
    |nG| = (2n−1)(g−1) pro n ≥ 2. To je počet prvků sumy, ne popis toho, které mezery v ní leží.
  - O. P. Bhardwaj, C. Cisto, P. Deshpande, „Structure of gaps and generalized Wilf's conjecture“, arXiv:2611.20086
    (doslovně jen první třetina textu, zbytek přes souhrn): nenalezeno.
  - P. A. García-Sánchez, „Numerical semigroups mini-course“ (ugr.es, PDF převedeno pdftotext): sekce 8–9 o symetrických
    a ireducibilních pologrupách, tvrzení tam není.
- M. Bras-Amorós, S. Bulygin, „Towards a Better Understanding of the Semigroup Tree“, arXiv:0810.1619 (2008), přečteno
  přes ar5iv: Lemma 4 „Non-hyperelliptic symmetric semigroups are leaves.“ (= krok 2 níže); Lemma 6 (jediná
  pseudo-symetrická pologrupa rodu g s jedním intervalem prvků pod vodičem je {0, g, …, 2g−3} ∪ [2g−1, ∞);
  pro g = 4 má jediného potomka přes generátor 7, pro g ≥ 5 je to „stick“ s generátorem c), Lemma 7 (m = 3),
  Lemma 8 (ostatní pseudo-symetrické s m ≠ 3 jsou listy). To je obsah kroků 5–6. O mezerách jako součtech dvou
  mezer, o G + G ani o useknutích S ∩ [0, x] ∪ (x, ∞) tam nic není.
- arXiv API dále: `abs:"two distinct gaps"` (jen fyzika), `abs:"pseudo-symmetric" AND abs:"children"` (0); další tři
  dotazy skončily HTTP 429.
- Formal Conjectures (commit 017f9f77): soubory o numerických pologrupách (`NumericalSemigroup.lean`,
  `Arxiv/2012.05075/NumericalSemigroupGenus.lean`, `Wikipedia/WilfNumericalSemigroupConjecture.lean`) – nic o součtech mezer.
- OEIS: tvrzení není posloupnost; prohledáno nebylo.
- **Nečteno:** Komeda 1998, Oliveira 1991 (nedostupné), kniha Rosales–García-Sánchez „Numerical semigroups“ (2009).
  Lemma 3 je velmi pravděpodobně standardní; samotné tvrzení D1 se v uvedených zdrojích nenašlo.
  Nic z toho neznamená, že je nové.

## Důkaz (AI, neověřený; 1. pokus, úspěšný)
**Krok 0 (přeformulování).** Pro mezeru x a 1 ≤ t ≤ x−1 nemohou být t i x − t v S (jinak x ∈ S). Proto
x ∉ G + G ⟺ pro každé 0 ≤ t ≤ x leží v S právě jedno z čísel t, x − t
⟺ |G ∩ [1, x)| = (x − 1)/2 (obecně je |G ∩ [1, x)| ≥ (x−1)/2, rozdíl 2|G∩[1,x)| − (x−1) je počet uspořádaných rozkladů x = a + b, a, b ∈ G).

**Krok 1 (useknutí).** Je-li x mezera, x ∉ G + G, pak T := (S ∩ [0, x]) ∪ {n : n > x} je numerická pologrupa
(součet dvou prvků ≤ x, který je ≤ x, leží v S), F(T) = x a podle kroku 0 je T symetrická.

**Krok 2 (lemma 3: symetrická pologrupa s m ≥ 3 nemá minimální generátor větší než F).** Nechť T je symetrická,
m = m(T) ≥ 3. Pak F(T) > m (ordinární pologrupa {0} ∪ [m, ∞) je symetrická jen pro m = 2, jinak F ≥ m+1).
Nechť y > F je minimální generátor. Pak y − m ≥ 1 a y − m ∉ T, takže y − m je mezera a ze symetrie
F − (y − m) ∈ T. Protože 0 ≤ F − y + m < m, je F − y + m = 0, tj. y = F + m. Apéryho množina Ap(T, m)
má m prvků (po jednom v každé třídě mod m), maximum F + m a obsahuje 0. Pro m ≥ 3 existuje w ∈ Ap(T, m),
w ∉ {0, F + m}; pak w > m, w − m je mezera, a ze symetrie F + m − w ∈ T, přičemž 0 < F + m − w.
Tedy F + m = w + (F + m − w) je součet dvou nenulových prvků T, není to minimální generátor. Spor.

**Krok 3 (lemma 4).** Jsou-li S ⊊ T numerické pologrupy, pak y = min(T ∖ S) je minimální generátor T.
(Jinak y = a + b, a, b ∈ T ∖ {0}, a, b < y, tedy a, b ∈ S a y ∈ S.)

**Krok 4 (věta).** Nechť m ≥ 3 a x ∈ G, x ∉ G + G, x ≠ 1. Pro x < m by x = 1 + (x−1) byl součet dvou mezer,
takže x > m. Vezmi T z kroku 1; T ∩ [0, x] = S ∩ [0, x], tedy m(T) = m ≥ 3 a T je symetrická s F(T) = x.
Kdyby x < F(S), pak F(S) ∈ T ∖ S, takže S ⊊ T a podle kroku 3 je y = min(T ∖ S) minimální generátor T;
protože S a T se shodují na [0, x], je y > x = F(T). To odporuje kroku 2. Tedy x = F(S), T = S a S je symetrická.

**Opačný směr (a).** 1 ∉ G + G vždy. Je-li S symetrická, F ∉ G + G podle kroku 0. Pro m = 2 je S = ⟨2, 2g+1⟩,
všechny mezery jsou lichá čísla a součet dvou mezer je sudý. ∎

**Část (b).** Nechť m ≥ 4, x mezera, 2 < x < F(S), r(x) ≤ 1. Podle (a) je r(x) ≥ 1, tedy r(x) = 1. Uspořádané
rozklady (a, b), (b, a) s a ≠ b se počítají dvakrát, proto je jediný rozklad x = h + h, h = x/2 mezera. Pro x < m
by bylo r(x) = x − 1 ≥ 2, takže x > m.

*Krok 5 (useknutí, pseudo-symetrická verze).* T := (S ∩ [0, x]) ∪ (x, ∞) je numerická pologrupa s F(T) = x = 2h,
m(T) = m, a pro t ∈ [0, x], t ≠ h leží v S právě jedno z t, x − t; tedy T je pseudo-symetrická.
Protože x < F(S), je S ⊊ T a y = min(T ∖ S) je minimální generátor T s y > F(T) (krok 3).

*Krok 6 (pseudo-symetrická T s m ≥ 4 a generátorem y > F; známé, Bras-Amorós–Bulygin Lemmata 6–8).* Vlastní odvození:
(i) h + s ∈ T pro každé s ∈ T ∖ {0} (jinak by ze symetrie h − s ∈ T a h ∈ T). Tedy h + m ∈ Ap(T, m).
(ii) y − m je mezera. Je-li y − m ≠ h, pak F − (y − m) ∈ T leží v [0, m), takže y = F + m. Ale Ap(T, m) má m ≥ 4 prvků,
mezi nimi 0, h + m, F + m; pro jiný w je F + m − w ∈ T ∖ {0}, takže F + m = w + (F + m − w) není minimální generátor.
Tedy y = h + m, a y > F = 2h dává h < m.
(iii) Platí F ≥ m (ordinární pologrupa {0} ∪ [m, ∞) je pseudo-symetrická jen pro m = 3). Pro t ∈ [1, m − 1], t ≠ h,
je F − t ∈ T a F − t ≠ 0, a proto F − t ≥ m. Interval [F − m + 1, m − 1] (symetrický kolem h) tedy
obsahuje jen h, odkud F = 2m − 2, h = m − 1 a T = {0} ∪ [m, 2m − 3] ∪ [2m − 1, ∞), y = 2m − 1.

*Krok 7 (dopočtení S).* S ∩ [0, 2m − 1] = {0} ∪ [m, 2m − 3] a S ⊇ [m, 2m−3] + [m, 2m−3] = [2m, 4m − 6].
Pro m ≥ 5 je 4m − 6 ≥ 3m − 1, takže S obsahuje m po sobě jdoucích čísel od 2m a S = S_m.
Pro m = 4 je S ⊇ {0, 4, 5, 8, 9, 10, 12, 13, 14, 15}; buď 11 ∈ S (S = S_4), nebo 11 ∉ S (S = ⟨4, 5⟩).
V obou případech je výjimečná mezera x = 2m − 2.

*Opačný směr (b).* r(1) = 0, r(2) = 1 (pro m ≥ 3). r(F) = 2g − F − 1 ≤ 1 právě když F ≥ 2g − 2, tj. S ireducibilní.
Pro S_m: mezery pod 2m − 2 jsou 1..m−1, r = 2(m−1) − (2m−3) = 1. Pro ⟨4,5⟩: mezery pod 6 jsou 1, 2, 3, r = 6 − 5 = 1. ∎

## Lean
(1. běh: TODO, Mathlib nebyl k dispozici.) 2. běh: hotovo, viz verdikt nahoře a `lean/D1Gaps.lean`.
