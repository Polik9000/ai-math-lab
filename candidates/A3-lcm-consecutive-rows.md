# A3: LCM součinu c po sobě jdoucích řádků Pascalova trojúhelníku

## VERDIKT (3. běh, Lean): **formalizováno**
Tvrzení i ostrost meze jsou dokázány v Lean 4 + Mathlib, bez `sorry`, bez vlastních axiomů, bez `native_decide`
(`lean/A3/`, Lean v4.38.0-rc2, Mathlib d3bea86e). Kontrola: `lean/A3/check.sh /cesta/k/mathlib4` (41 s, 0 chyb, 0 varování).

| Výrok | Lean | Stav |
|---|---|---|
| Tvrzení: pro c ≥ 1, n ≥ max(0, 2c−5) platí identita | `A3.statement : A3.Statement` (`Main.lean`) | dokázáno |
| Mez je ostrá: c = 2^r+2, n = 2c−6 ⇒ identita selhává, **pro všechna r** | `A3.sharp : A3.SharpStatement` (`Sharp.lean`) | dokázáno |
| v₂ levé strany je v tom případě přesně o 1 menší | `A3.sharp_deficit` (`Sharp.lean`) | dokázáno |
| r = 0..7 přímým výpočtem (nezávisle na důkazu) | `A3.direct_r0` … `direct_r7`, `decide +kernel` (`SharpInstances.lean`) | ověřeno |
| Lemma 1 (Kummer), Lemma 2 (Farhi), konstrukce k*, klíčová nerovnost | `kummer`, `farhi_le`, `farhi_attained`, `kstar_ge`, `no_level_E2`, `key_ineq` | dokázáno |

`#print axioms` u všech 47 deklarací: jen `propext, Classical.choice, Quot.sound` (`results/a3_lean_axioms.txt`).
Znění v `lean/A3/Statement.lean` je doslovný přepis oddílu „Znění“ níže. Pravá strana je v ℚ, podmínka na n v ℤ.
Porovnání bod po bodu je v `REPORT.md` („Kontrola znění“): věcná nesrovnalost žádná. Předpoklad c ≥ 1 není v důkazu potřeba.

**Co to mění:** důkaz A3 už není jen „AI, neověřeno“: potvrdil ho Lean. Člověk má zkontrolovat jen, že 7 řádků
`Statement.lean` odpovídá znění. **Co to nemění:** novost dál není ověřená (viz 2. běh). Dodatek o posloupnostech se silnou
dělitelností (oblast F) formalizován není. Řádek „Lean: nezkoušeno“ v tabulce 2. běhu níže je tím překonán.

**Důkaz ostrosti** (nový, v Leanu `Sharp.lean`; v 1. běhu byl jen výpočet). Buď M = 2^r, n = 2M−2, c = M+2, p = 2.
Mez řádku N je e(N) − v₂(N+1), kde e(N) = ⌊log₂(N+1)⌋, a součet těchto mezí je v₂ pravé strany.
- k ≠ M−1 (pak r ≥ 1): v řádku t = 0 (N = 2M−2) je mez r. Úroveň j = r ale není přenos, protože N mod M = M−2 a
  k mod M ≠ M−1 (jinak k = M−1, protože k ≤ 2M−2). Proto v₂ C(N,k) ≤ r−1 < r.
- k = M−1: v řádku t = c−1 (N = 3M−1) je mez ≥ 1, protože e = r+1 a v₂(3M) = r. Přenos tam není žádný:
  pro j ≤ r je N mod 2^j = 2^j−1, pro j = r+1 je N mod 2M = M−1 = k.
Každé k tedy v nějakém řádku nedosáhne meze, takže v₂(levá) < v₂(pravá). Deficit je přesně 1, protože k* = M−1 dosáhne meze
ve všech řádcích t ≤ c−2 (konstrukce k* pro c−1 řádků, kde 2(c−1) ≤ n+5 platí) a mez posledního řádku je ≤ 1.

## VERDIKT (revize, 2. běh): **PŘEŽIL** – 4 nezávislé kontroly prošly; novost neověřena, Lean ne
Pokus tvrzení vyvrátit nebo najít díru v důkazu nebyl úspěšný. To z něj **nedělá ověřený výsledek**: důkaz je stále jen
AI-důkaz bez Leanu a bez lidské kontroly. Skeptická poznámka: důkaz je Farhiho důkaz přes Kummerovu větu, rozšířený o volbu
společného maximalizátoru k* (asi 10 řádků). Odborník může výsledek považovat za rutinní cvičení.

| # | Kontrola | Čím | Výsledek |
|---|---|---|---|
| 1 | Literatura | `results/novelty/A_revision_literature.md`: Farhi 2009, Hong 2009, Guo 2010, Farhi 1002.1383 (celý), Bousla–Farhi 1907.06700, Huber 2609.23024, Voloshyn 2612.32680, 4 otázky MSE; OEIS (c = 2 i c = 3), arXiv, Stack Exchange API | tvrzení nenalezeno. Google Scholar nedostupný (403) |
| 2 | Ruční audit důkazu řádek po řádku | tabulka níže | žádná díra |
| 3 | Kroky důkazu na konkrétních hodnotách | `scripts/a3_proof_audit.py 400 60`, `results/a3_proof_audit.txt` | Kummer (4 504 342), Farhi po prvočíslech (17 470), vlastnosti k* (1 108 438), k* dosahuje maxima v každém řádku (34 089 629 trojic): 0 selhání |
| 4 | Protipříklady, nová implementace valuací (Legendre přes prefixové součty, ne Kummerovy přenosy jako `a3_perprime.py`) | `scripts/a3_attack.py`, `results/a3_attack.txt`: okraj n ∈ [2c−5, 2c+15], c ≤ 300 (6 278 dvojic); náhodně n ≤ 20 000, c ≤ 199 (4 × 400); n+1 u mocnin p ∈ {2,…,13}, c až (n+5)/2 (1 365, n ≤ 28 563, c ≤ 14 284); jediné místo, kde je nerovnost důkazu těsná (p = 2, n+2 = 2^{E+1}, c ≈ (n+5)/2), n ∈ [2^{r+1}−6, 2^{r+1}+2], c ∈ [(n+5)/2 − 2, (n+5)/2] pro r = 2..16 (405 dvojic, n ≤ 131 074, c ≤ 65 539); hill climbing na nejmenší rezervu nerovnosti c < p^E(p−1)+2 (30 lokálních minim, dosaženo 0 v (14, 9)) | 0 selhání |
| 5 | Přímý výpočet ve velkých číslech | `a3_attack.py bigint`: c ≤ 8, n ≤ 259 (2 044 dvojic) | 0 selhání |
| – | Lean | nezkoušeno; viz `BLOCKED.md` | neověřeno |

Implementace ve 4 a 5 najde známá selhání pod mezí (n = 2c−6 pro c = 2^r+2, r = 1..5), takže chyby vůbec umí najít.

### Audit důkazu
| Krok | Hodnocení | Poznámka |
|---|---|---|
| Lemma 1 (Kummer v podobě „k mod p^j > N mod p^j“) | OK | přenos do řádu j ⟺ k mod p^j + (N−k) mod p^j ≥ p^j ⟺ k mod p^j > N mod p^j |
| Lemma 2 (Farhi po prvočíslech) | OK | úrovně p^j ≤ N+1 s p^j ∤ N+1 jsou právě ty s p^j ≤ N; k = p^e − 1 ≤ N |
| Horní mez | OK | součet maxim po řádcích |
| k* ∈ [0, n], k* ≡ −1 (mod p^E) | OK | (n+1) mod p^E ≤ p^E − 1 ≤ n |
| úrovně j ≤ E | OK | |
| úroveň j ≥ E+2 nenastane | OK | p^{E+2} ≥ 2P ≥ 2n+4 > n+c ⟺ n > c−4, plyne z n ≥ 2c−5 pro c ≥ 2; c = 1 triviálně |
| úroveň j = E+1 | OK | n+t+1 = P je vyloučeno (P | n+t+1), takže (n+t) mod P = n+t−P; postačující podmínka c ≤ p^E(p−1)+1 z P ≥ 2c−3 |
| závěr (k* závisí na p) | OK | valuace lcm je maximum přes k pro každé p zvlášť, společné k pro různá p není potřeba |

**Kde je důkaz těsný:** jen p = 2, n = 2^{E+1} − 2, c = 2^E + 1 (rezerva 0). Hned za tím, c = 2^E + 2 při n = 2c − 6, identita
selhává. To odpovídá ostrosti meze z 1. běhu.

**Co zůstává neověřeno:** formální důkaz (Lean nebo člověk), novost, a dodatek o posloupnostech se silnou dělitelností
(oblast F): ten v revizi nebyl auditován. Byla jen přečtena Věta 2.1 Bously a Farhiho, na které stojí.

---
## Původní záznam (1. běh, ponechán beze změn)

**Stav:** prošel kontrolami (rozsah, netriviální, novost označena). Důkaz sepsán (AI, pokus 1), **neověřen Leanem ani člověkem**.

## Znění

L(x) = lcm(1, …, x). **Tvrzení.** Pro všechna c ≥ 1 a n ≥ max(0, 2c−5):

lcm_{0≤k≤n} ∏_{t=0}^{c−1} C(n+t, k) = ∏_{t=1}^{c} L(n+t)/(n+t).

Podle Farhiho identity je pravá strana rovna ∏_t lcm_k C(n+t−1, k), takže tvrzení říká: „lcm součinu = součin lcm“, a to jedním společným k pro všech c řádků.

**Mez je ostrá:** pro c = 2^r + 2 a n = 2c−6 = 2^{r+1}−2 identita selhává (v₂ levé strany je o 1 menší). Ověřeno pro r = 0..7, tj. c ≤ 130 (`scripts/a3_sharp.py`, `results/a3_sharp.txt`).

Členy (c = 2, n = 0..9): 1, 2, 6, 36, 120, 600, 6300, 29400, 70560, 635040.

## Objev

`scripts/a_lcm_rows.py`: fit pro c = 2, 3 a n ≤ 30. Selhání pro malá n se objevila v `scripts/a_verify.py A3` a hranice 2c−5 v `scripts/a3_perprime.py`.

## Ověření rozsahu

- `scripts/a_verify.py A3 200 10` (přímo s velkými čísly): c ≤ 10, n ≤ 200; mimo oblast n < 2c−5 0 selhání.
- `scripts/a3_perprime.py 600 20` (po prvočíslech, přes Kummera): c ≤ 20, n ≤ 600, všechna p ≤ n+c. Všechna selhání mají n ≤ 2c−6, největší je n = 30 pro c = 18..20 (`results/a3_perprime.txt`). To je **11 696 dvojic (n, c) s n ≥ 2c−5, 0 selhání**.
- Konstrukce z důkazu (k*) strojově ověřena na 86 538 trojicích (n, c, p), c ≤ 24, n ≤ 160: 0 selhání (`scripts/a_proof_checks.py`).

## Triviálnost

Vztah „lcm součinů dělí součin lcm“ je triviální. Rovnost ale vyžaduje společný maximalizátor pro všech c řádků a každé p. To neplatí obecně, jak ukazují selhání pro n ≤ 2c−6, takže tvrzení netriviální je.

## Novost (označeno: v prohledaných zdrojích nenalezeno; netvrdím, že je nové)

- OEIS podle členů `1,2,6,36,120,600,6300,29400,70560,635040` (c = 2): **0 zásahů**. (`results/novelty/A_oeis.txt`)
- arXiv API `abs:"least common multiple" AND abs:"binomial coefficients"`: 2 zásahy (1002.1383 „analog of the arithmetic triangle…“ a 2612.32680 „Polynomial Binomid Sequences…“), podle názvů nesouvisí. Obsah jsem nečetl.
- Web „least common multiple of products of binomial coefficients C(n,k)C(n+1,k)“: jen jednořádkové identity (Farhi, Hong, Guo, Bousla–Farhi).
- Formal Conjectures: nic.

## Důkaz (pokus 1, úplný; AI, neověřeno)

**Lemma 1 (Kummer).** Pro 0 ≤ k ≤ N je v_p C(N,k) = #{j ≥ 1 : (k mod p^j) > (N mod p^j)}. Přenos z nejnižších j cifer při sčítání k + (N−k) nastane, právě když k mod p^j > N mod p^j.

**Lemma 2 (Farhi po prvočíslech).** Buď e = ⌊log_p(N+1)⌋. Pak max_k v_p C(N,k) = e − v_p(N+1) = v_p(L(N+1)/(N+1)). Pro p^j > N je k mod p^j = k ≤ N, takže nerovnost neplatí. Pro p^j | N+1 je N mod p^j = p^j − 1, takže nerovnost také neplatí. Ostatních j ≤ e je přesně e − v_p(N+1) a k = p^e − 1 je splní všechna.

**Horní mez.** v_p(∏_t C(n+t,k)) = Σ_t v_p C(n+t,k) ≤ Σ_t v_p(L(n+t+1)/(n+t+1)).

**Dosažení.** Fixuj p. Buď E = ⌊log_p(n+1)⌋ a k* = n − ((n+1) mod p^E). Pak 0 ≤ k* ≤ n a k* ≡ −1 (mod p^E). Podle lemmatu 1 stačí pro každé t < c a každé j ≤ ⌊log_p(n+t+1)⌋ s p^j ∤ n+t+1 ukázat k* mod p^j > (n+t) mod p^j.
- j ≤ E: k* mod p^j = p^j − 1 a (n+t) mod p^j ≠ p^j − 1, protože p^j ∤ n+t+1.
- j > E: pak p^j ≤ n+c. Buď P = p^{E+1} ≥ n+2. Úroveň j ≥ E+2 nenastane, protože p^{E+2} ≥ 2P ≥ 2n+4 > n+c (to platí, když n > c−4, což plyne z n ≥ 2c−5 pro c ≥ 2; pro c = 1 triviálně). Zbývá j = E+1. Z P ≤ n+t+1 < 2P plyne (n+t) mod P = n+t−P ≤ n+c−1−P, a protože k* ≤ n < P, je k* mod P = k*. Potřebujeme k* > n+c−1−P, tj. (n+1) mod p^E < P−c+1. Stačí p^E − 1 < P−c+1, tj. c < p^E(p−1) + 2. Z P ≥ n+2 ≥ 2c−3 plyne p^E(p−1) = P(p−1)/p ≥ P/2 ≥ c − 3/2, tedy celočíselně p^E(p−1) ≥ c−1 a p^E(p−1) + 2 ≥ c+1 > c. ✓

k* tedy dosahuje horní meze ve všech řádcích najednou, pro každé p. ∎

## Zobecnění na posloupnosti se silnou dělitelností (oblast F, dodatek)
Pro posloupnost kladných celých čísel u se silnou dělitelností (gcd(u_a, u_b) = u_gcd(a,b), např. Fibonacciho,
Pellova čísla, q-čísla (q^n − 1)/(q − 1), obecné Lucasovy posloupnosti v absolutní hodnotě) nahraď n! → u_1⋯u_n,
binomické/multinomické koeficienty → u-binomické, L(x) → lcm(u_1, …, u_x) a n → u_n.
- Přímý test (`scripts/f_lucas_probe.py`): Fibonacci, q = 2, q = 3, Pell, (P,Q) = (3,1): c = 2..6, 2c−5 ≤ n < 50, 0 selhání.
- Test na úrovni valuací (`scripts/f_chain_test.py`, `results/f_chain_test.txt`): pro prvočíslo p je p^e | u_n ⟺ r_e | n
  pro řetězec r_1 | r_2 | …, takže v_p(u_n) = #{e : r_e | n}. Identita byla ověřena pro 168 řetězců
  (108 tvaru (z,…,z, zp, zp², …) jako u Lucasových posloupností a 60 s náhodnými podíly), n < 60: 0 selhání.
- Farhiho identitu samotnou pro tyto posloupnosti dokázali Bousla a Farhi (arXiv:1907.06700, Věta 2.1; v revizi
  otevřeno a přečteno). Zobecnění tohoto kandidáta se v hledáních nenašlo.
- Důkaz: argument výše přechází doslova, s p^j → r_j, E = max{e : r_e ≤ n+1}, k* = n − ((n+1) mod r_E), P = nejmenší
  r_j > n+1. Používá se jen to, že dva různé členy řetězce se liší aspoň dvojnásobně (r_E ≤ P/2, další různý modul ≥ 2P);
  opakované členy (r_e = r_{e+1}) dávají jen stejnou podmínku dvakrát. (AI, neověřeno.)

## Lean

TODO. Krátké není: potřebuje Kummerovu větu ve tvaru „počet j s k mod p^j > N mod p^j“ (Mathlib má `Nat.Prime.multiplicity_choose`, ale převod a lcm přes Finset jsou práce navíc). Formalizaci jsem nezkoušel.
