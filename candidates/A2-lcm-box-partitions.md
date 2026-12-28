# A2: LCM počtů rovinných rozkladů v krabici a × (n−a) × c

**Stav:** prošel kontrolami (rozsah, netriviální, novost označena). Důkaz sepsán (AI, pokus 2), **neověřen Leanem ani člověkem**.

## Znění

PP(a, b, c) = ∏_{i=1}^{a} ∏_{j=1}^{b} ∏_{k=1}^{c} (i+j+k−1)/(i+j+k−2) je počet rovinných rozkladů v krabici a × b × c (MacMahon). H(x) = ∏_{k=0}^{x−1} k! (superfaktoriál) a L(x) = lcm(1, …, x).

**Tvrzení.** Pro všechna c ≥ 1 a n ≥ max(0, c−2):

lcm { PP(a, n−a, c) : 0 ≤ a ≤ n } = H(c)² · ∏_{j=c}^{2c−1} L(n+j) / ∏_{i=1}^{c} ∏_{i'=1}^{c} (n+i+i'−1).

- c = 1: Farhiho identita lcm_a C(n,a) = L(n+1)/(n+1).
- c = 2: PP(a, n−a, 2) jsou Narayanova čísla N(n+1, a+1). Vychází lcm_k N(m,k) = L(m+1)L(m+2) / (m(m+1)²(m+2)).
- Podmínka n ≥ c−2 je nutná: pro c ≥ 3 vzorec selhává v n = 0. Pro všechna testovaná c ≤ 24 je největší selhávající n rovno nejvýše c−3 (např. c = 6: selhává pro n ≤ 3; c = 7: jen pro n ≤ 2).

Členy (c = 3, n = 0..11): 1, 1, 4, 10, 100, 175, 1960, 8232, 493920, 2910600, 18295200, 18687240.

## Objev

`scripts/a_families.py`: fit p-adických valuací pro c ≤ 4, n ≤ 40. Konstanty 1, 1, 4, 144 rozpoznány jako H(c)². Pro c = 5, 6 fit selhal jen kvůli chybějícím příznakům L(n+8), L(n+9). Vzorec se pak testoval přímo.

## Ověření rozsahu

Přímý výpočet s velkými celými čísly (`scripts/a_verify.py`, `scripts/a2_big.py`):
- c = 1..14, max(0, c−2) ≤ n ≤ 220: **3 016 dvojic (n, c), 0 selhání** (`results/a2_big.txt`);
- c = 15..24, max(0, c−2) ≤ n ≤ 110: **933 dvojic, 0 selhání** (`results/a2_big2.txt`).
Kontroly kroků důkazu (`scripts/a2_proof_checks.py 90 12`): 40 925 úrovní (p, p^i), 0 selhání v každém z kroků S0–S4 (`results/a2_proof_checks.txt`). Uzavřený tvar maxima na úrovni ověřen i pro libovolné (ne prvočíselné) q ≤ 40: 59 475 případů, 0 selhání (`scripts/a2_closed_level.py`).

## Triviálnost

Neplyne z definice. Horní mez dává Legendre po úrovních. Rovnost vyžaduje jediné a, které je optimální na všech úrovních p^i najednou. Exponenty L(n+c), …, L(n+2c−1) a násobnosti min(j, 2c−j) ve jmenovateli z ničeho přímo neplynou.

## Novost (označeno: v prohledaných zdrojích nenalezeno; netvrdím, že je nové)

- OEIS podle členů: `1,1,3,6,20,150,525,980,7056,52920` (c = 2 / Narayana) a `1,1,4,10,100,175,1960,8232,493920` (c = 3): **0 zásahů**. Slovní „lcm Narayana“: jen A400125 a A271953 (nesouvisí). (`results/novelty/A_oeis.txt`)
- arXiv API: `abs:"least common multiple" AND abs:Narayana` a `abs:"least common multiple" AND abs:"plane partitions"`: 0 zásahů. (`results/novelty/A_arxiv.txt`)
- Formal Conjectures (commit 017f9f7): nic o lcm rovinných rozkladů ani Narayanových čísel.
- Web: dotaz „least common multiple Narayana numbers / plane partitions MacMahon box lcm“ našel jen Farhiho a příbuzné identity pro jeden řádek binomických koeficientů. Vazbu lcm na MacMahonův vzorec ani Narayanovu lcm identitu nenašel.

## Důkaz (pokus 2, úplný; AI, neověřeno)

Pokus 1 (hledání maximalizátoru tvaru n−((n+1) mod p^E) nebo p^E−1) selhal: oba tvary nefungují v ≈ 2/3 případů.

Fixuj prvočíslo p a úroveň q = p^i. Piš b = n−a, ν = n mod q, c = αq + γ (0 ≤ γ < q), T = q−γ, (x)₊ = max(0, x).

**Krok 0.** PP(a,b,c) = H(a)H(b)H(c)H(a+b+c) / (H(a+b)H(b+c)H(c+a)) (MacMahonův vzorec v superfaktoriálovém tvaru; shoda s produktovou definicí strojově zkontrolována v S0). Z Legendrea v_p(H(x)) = Σ_i h_{p^i}(x), kde h_q(x) = Σ_{y<x} ⌊y/q⌋. Tedy v_p(PP(a,b,c)) = Σ_i V_{p^i}(a) s

V_q(a) = h(a) + h(b) + h(c) + h(n+c) − h(n) − h(a+c) − h(b+c) = G(0) + G(n) − G(a) − G(b), kde G(x) = h(x+c) − h(x) = Σ_{y=x}^{x+c−1} ⌊y/q⌋.

**Krok 1 (valuace pravé strany).** Stejně z v_p(L(x)) = #{i : p^i ≤ x} je v_p(pravá strana) = Σ_i R_{p^i}, kde
R_q = 2·Σ_{k<c} ⌊k/q⌋ + #{t ∈ [c, 2c−1] : n+t ≥ q} − #{(i,i') ∈ [1,c]² : q | n+i+i'−1}.

**Krok 2 (tvar G).** c po sobě jdoucích čísel se rozpadne na α celých bloků délky q (Σ_{y=z}^{z+q−1} ⌊y/q⌋ = z) a γ zbylých. Pro x = q⌊x/q⌋ + ρ tak vychází G(x) = c⌊x/q⌋ + αρ + (ρ−T)₊ + K s K = qα(α−1)/2 + αγ = G(0).

**Krok 3.** Pro a + b = n je ⌊a/q⌋ + ⌊b/q⌋ = ⌊n/q⌋ − κ a (a mod q) + (b mod q) = ν + κq, kde κ ∈ {0,1} je přenos. Dosazením:
V_q(a) = (ν−T)₊ − Φ(a), kde Φ(a) = −κγ + (ρ_a−T)₊ + (ρ_b−T)₊ a ρ_a = a mod q, ρ_b = b mod q.

**Krok 4 (horní mez).** Pro (x−T)₊ + (y−T)₊ ≥ (x+y−2T)₊ platí: pro κ = 0 je Φ ≥ A := (ν−2T)₊, pro κ = 1 je Φ ≥ B − γ, kde B := (ν+q−2T)₊. Tedy pro každé a: V_q(a) ≤ C_q := (ν−T)₊ − min(A, B−γ).

**Krok 5 (společný maximalizátor).** Buď E = ⌊log_p(n+c)⌋, P = p^E a a* = n − ((n+c) mod P), tj. největší a ≤ n s a ≡ −c (mod P).
- a* ∈ [0, n]: pro P ≥ c je (n+c) mod P = n+c − mP ≤ n (m ≥ 1). Pro P < c dává n ≥ c−2 nerovnost P ≤ n+1, a tedy (n+c) mod P ≤ P−1 ≤ n. **(Jediné místo, kde je potřeba n ≥ c−2.)**
- Pro q | P je ρ_{a*} = (−c) mod q a ρ_{b*} = (ν+γ) mod q.
 - γ = 0: Φ(a*) = 0 = min(A, B) (rampy s T = q jsou nulové), tedy V_q(a*) = C_q.
 - γ ≥ 1, ν+γ < q: ρ_{a*} = T, ρ_{b*} = ν+γ, přenos κ = 1. Φ(a*) = −γ + (ν+2γ−q)₊ = B−γ a B−γ ≤ A (ověří se rozborem ν+2γ ≤ q / > q). Tedy V_q(a*) = C_q.
 - γ ≥ 1, ν+γ ≥ q: ρ_{b*} = ν+γ−q < γ, κ = 0. Φ(a*) = (ν+2γ−2q)₊ = A a A ≤ B−γ = ν+γ−q. Tedy V_q(a*) = C_q.
- Pro q > n+c jsou všechny argumenty h nejvýše q, takže V_q ≡ 0 pro každé a. Jiné úrovně nejsou, protože p^{E+1} > n+c.

**Krok 6 (C_q = R_q pro q ≤ n+c).** Počítej zbytky i ∈ [1, c] mod q: γ tříd má α+1 prvků, ostatní α. Odtud
#{(i,i') : q | n+i+i'−1} = qα² + 2αγ + Z, kde Z = z(u+1) + z(q+u+1), u = q−ν, z(s) = #{(r,r') ∈ [1,γ]² : r+r' = s}.
Pro q ≤ n+c je #{t} = c, takže R_q = γ − (min(u, 2γ−u))₊ − (2γ−q−u)₊. Současně C_q = (γ−u)₊ − min((2γ−q−u)₊, (2γ−u)₊ − γ). Případy u ≤ γ, γ < u ≤ 2γ a u > 2γ dávají v obou výrazech stejně γ−u−(2γ−q−u)₊, u−γ, resp. γ. (Pro q > n+c vychází R_q = 0 podobně: α = 0 a oba členy se odečtou.)

**Závěr.** Pro každé a je v_p(PP(a, n−a, c)) = Σ_i V_{p^i}(a) ≤ Σ_i C_{p^i} = Σ_i R_{p^i} = v_p(pravá strana) a a* dosahuje rovnosti. Valuace lcm je maximum valuací, a tak se shoduje s valuací pravé strany pro každé p. ∎

## Lean

TODO. Důkaz má 6 kroků s případovými rozbory a potřeboval by MacMahonův vzorec, který v Mathlibu podle mých znalostí není. Formalizaci jsem nezkoušel.
