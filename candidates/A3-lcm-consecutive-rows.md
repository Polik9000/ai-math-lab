# A3: LCM součinu c po sobě jdoucích řádků Pascalova trojúhelníku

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

## Lean

TODO. Krátké není: potřebuje Kummerovu větu ve tvaru „počet j s k mod p^j > N mod p^j“ (Mathlib má `Nat.Prime.multiplicity_choose`, ale převod a lcm přes Finset jsou práce navíc). Formalizaci jsem nezkoušel.
