# Výběr kandidátů

Zdroj: dump `oeis/oeisdata` z 2026-12-28 (403 234 posloupností). Filtr: `scripts/filter_more.py`.

| Krok filtru | Počet |
|---|---|
| `keyword:more` (stejně hlásí web) | 27 092 |
| vyřazeno: poslední úprava po 2024-12-29 | 14 161 |
| vyřazeno: komentář naznačuje, že další členy nejsou | 895 |
| vyřazeno: `dead`/`fini`/`full` | 86 |
| zbylo | 11 950 |

Ruční výběr: jen úplný výčet nebo počítání (žádná „probable primes“), bez `hard`, jednoznačná definice, dosavadní data z hrubé síly.

## 15 kandidátů
| # | Posloupnost | Členů | Proč jde dojít dál |
|---|---|---|---|
| 1 | A278554 bloky délky n v charakteristické posl. bezčtvercových čísel | 11 | stačí počítat přípustné množiny mod 4, 9, 25, … místo hledání v datech |
| 2 | A179389 celočíselné n-tice, průměr 0, směrodatná odchylka n | 10 | DP přes (počet, součet, součet čtverců) místo výpisu |
| 3 | A045610 energetické stavy n kladných a n záporných nábojů | 15 | celočíselná energie + třídění, 2^2n/4 konfigurací |
| 4 | A235454 trojice nekolineárních bodů n X n mod D_4 | 13 | Burnside, polynomiální čas |
| 5 | A235455 čtveřice bez tří kolineárních bodů mod D_4 | 13 | Burnside, polynomiální čas |
| 6 | A256120 tautologie délky n | 15 | DP přes pravdivostní tabulky místo výpisu formulí |
| 7 | A277275 kontradikce délky n | 11 | stejné DP |
| 8 | A363933 polynomy P = 1 mod (x+y-1), P(1,1) = n | 15 | DP po homogenních částech |
| 9 | A325697 kořenové stromy bez osamělého podstromu | 15 | přímé generování jen přípustných stromů |
| 10 | A331716 binární matice, 3 jedničky ve sloupci, mod permutace | 8 | počítání 3-uniformních hypergrafů Burnsidem |
| 11 | A326949 neoznačené T_0 systémy množin | 6 | Burnside + Möbiova inverze |
| 12 | A287220 cesty s právě jedním křížením | 12 | meandrový přenos stavů / výčet se střihem |
| 13 | A323790 množiny množin množin váhy n, neizomorfní | 8 | Burnside přes plethysmus |
| 14 | A092639 běhy 2 prvočísel 1 mod 4 pod 10^n | 11 | segmentové síto do 10^12 až 10^13 |
| 15 | A113707 sigma(k) je cyklický posun k | 10 | segmentové síto pro sigma do 10^10 a dál |

**Náhradníci:** A358453, A241208, A067679, A370723, A215971, A140980, A323787, A234351, A069578.

Pozn.: 6+7 a 4+5 sdílejí výpočet. V `REPORT.md` je to uvedené, aby metrika nevypadala lépe, než je.
