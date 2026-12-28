# Literatura k B2 (revize, 2. běh)

„Nedostupné“ znamená, že text nešlo získat. Neznamená to, že tam identita není.

## Nedostupné
- F. Mignosi, A. Restivo, M. Sciortino, *Words and forbidden factors*, TCS 273 (2002) 99–117, doi:10.1016/S0304-3975(00)00436-9.
  ScienceDirect: HTTP 403 (curl i web-fetch); CORE (core.ac.uk/download/41278517.pdf): HTTP 403. Unpaywall ho hlásí jako
  „bronze OA“ jen na ScienceDirect.
- A. Carpi, A. de Luca, *Words and special factors*, TCS 259 (2001) 145–182, doi:10.1016/S0304-3975(99)00334-5.
  ScienceDirect: HTTP 403.
- M.-P. Béal, F. Mignosi, A. Restivo, *Minimal forbidden words and symbolic dynamics* (STACS 1996). Záznam HAL hal-00619860
  nemá soubor (404). Podle CMR 1998 tam jsou minimální zakázaná slova nekonečných slov „closely related to the bispecial factors“.
- G. Fici, *Special factors and the combinatorics of suffix and factor automata*, TCS 412 (2011): na arXiv ani HAL nenalezeno.
- P. Charalampopoulos, M. Crochemore, S. P. Pissis, *On extended special factors of a word* (SPIRE 2018): na arXiv ani HAL nenalezeno.
- Google Scholar: HTTP 403.

## Otevřeno
| Zdroj | Co v něm je (doslovně, kde je to podstatné) | Vztah k B2 |
|---|---|---|
| Crochemore, Mignosi, Restivo, *Minimal forbidden words and factor automata*, MFCS 1998 (HAL hal-00619990, celý text) | Cor. 9: „A word v has no more than 2(\|v\|−2)(\|A_v\|−1)+\|A\| minimal forbidden words if \|v\| ≥ 3“. Důkaz počítá hrany do propadů v algoritmu MF-trie (podmínka „δ(p,a) undefined and (p = i or δ(s(p),a) defined)“) | jen horní mez; přesný počet přes bispeciální faktory ne. Algoritmus MF-trie je v revizi použit jako nezávislý způsob výpočtu MAW |
| G. Fici, *Minimal Forbidden Words and Applications*, disertace 2006 (HAL tel-00628628, 122 s., prohledáno grepem a čteno kolem výsledků o m(w)) | výsledky o délce nejdelšího MFW, algoritmy MF-trie a L-automaton | identitu jsem nenašel |
| Fici, Restivo, Rizzo, *Minimal forbidden factors of circular words*, arXiv:1707.04450 (celý text) | „In [22] (= MRS 2002) it is shown that the total number of minimal forbidden factors of w is smaller than or equal to σn.“ Lemma 3: \|A\|−1 ≤ \|M[w]\| ≤ \|A\| + (n−1)\|A(w)\| − n pro kruhová slova | meze, ne identita |
| G. Fici, *The Shortest Interesting Binary Words*, arXiv:2412.21145 (PDF) | „A word of length n can have at most n − 2 distinct bispecial factors [Carpi–de Luca, de Luca, Raffinot]“; „a binary word of length n > 2 has at most n distinct minimal forbidden factors [MRS 2002]“; příklady 0011 (bispeciální {ε}, MFF {000, 10, 111}) a 001011 (bispeciální {ε, 0, 01, 1}, 6 MFF) | obě čísla pro stejné příklady (3 = 1+2, 6 = 4+2), ale **bez spojení** |
| Inenaga a kol., arXiv:2402.18090 (1. běh, celé HTML) | Lemma 6: MRW ∖ EBF = MAW (množinová identita) | ne přesný počet |
| Fici, Gawrychowski, *Minimal absent words in rooted and unrooted trees*, arXiv:1907.12034 (grep) | meze pro stromy | identitu jsem nenašel |

## Hledání
- arXiv API (`results/novelty/B2_arxiv_revision.txt`): `abs:"minimal forbidden" AND abs:special` (5 nesouvisejících zásahů,
  plus 1204.1672 o bispeciálních sturmovských slovech), `abs:"minimal absent" AND abs:special` (0),
  `abs:"forbidden factors" AND abs:bispecial` (0), `abs:"extended special factors"` (0).
- Web (1 dotaz): Inenaga a kol., Fici 2412.21145, Fici–Restivo–Rizzo, Charalampopoulos–Crochemore–Pissis (jen záznam).
- HAL API: „minimal forbidden words“ (4 záznamy, výše), „extended special factors“ (0).

## Závěr
V otevřených textech identita není. Dva zdroje, kde by nejspíš byla (MRS 2002 a Carpi–de Luca 2001), jsou **nedostupné**.
Důkaz má jen pár řádků: standardní počet MAW tvaru aub pro pevné u a Cassaignova teleskopická suma bilaterálních násobností.
Proto je velmi pravděpodobné, že jde o známý nebo folklórní fakt.
