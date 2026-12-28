# D1 – rešerše (revize, druhý běh)

## Přečteno (plný text)
- **G. Oliveira, „Weierstrass semigroups and the canonical ideal of non-trigonal curves“, Manuscripta Math. 71 (1991) 431–450.**
  Sken z GDZ Göttingen (EuDML 155625 → gdz.sub.uni-goettingen.de, PPN365956996_0071, LOG_0030), strany 431–435 přečteny
  jako obrázky (sken nemá textovou vrstvu). Doslovně:
  - s. 432: „The corresponding characterization in terms of non-gaps was obtained in [B]; but to fix the technique used here we will give another proof.“
  - s. 432, „(1.1) Theorem. Let H be a semigroup of genus g. Then: (i) H is hyperelliptic if and only if ℓ_j = 2j − 1, for each integer j = 1, 2, …, g.
    (ii) H is non-hyperelliptic if and only if ℓ_j ≤ 2j − 2, for each integer j = 2, …, g − 1, and ℓ_g ≤ 2g − 1.“
    Důkaz používá dvojice (r, ℓ_j − r) – to je náš krok 0.
  - s. 433, „(1.2) Proposition. Let H be a semigroup of genus g such that ℓ_g = 2g − 2. Then g − 1 ∉ H and for each integer n ≠ g − 1 we have: n ∈ H if and only if ℓ_g − n ∉ H.“
  - s. 433, „(1.3) Theorem. If H is a non-hyperelliptic semigroup of genus g, then each integer r, 2 ≤ r ≤ 2g, is the sum of two gaps of H, with exception only of ℓ_g if H is symmetric.“
  - s. 435, „(1.7) Theorem. Let H be a semigroup of genus g such that ℓ_3 = 3. If L differs from the sets {1, …, g − 2, 2g − 4, 2g − 3} and {1, 2, 3, 6, 7, 11}, then:
    (i) ℓ_j < 2j − 2 for each j ∈ {4, …, g − 1}. (ii) For each integer k ∈ {3, …, g − 1} there are i_k, j_k ∈ {2, …, k − 1} such that ℓ_k + 1 = ℓ_{i_k} + ℓ_{j_k}.“
    A dále: „The first part of the above theorem was proved by Buchweitz ([B], Satz (3.4)).“
- F. Torres, „Semigrupos de Weierstrass“, Pro Mathematica X (1996), 19–20 (PDF z revistas.pucp.edu.pe, pdftotext), Lema 2.1:
  „(b) H es no-hiperelíptico ⟺ m_i ≥ 2i + 1 para i = 1, …, g − 2, m_{g−1} ≥ 2g − 2 y m_g = 2g“ (m_i = i-tý kladný prvek H).
  Citace v OCR je „([8])“; položka [8] v seznamu literatury není, pravděpodobně jde o [B] = Buchweitz (nepotvrzeno).
- F. Torres, arXiv:alg-geom/9407012 (pdftotext): cituje [O, Thm. 1.5] (#nG = (2n−1)(g−1) pro symetrické) a [O, Prop. 1.2].
- A. Contiero, A. Fontes, Doc. Math. 28 (2023) 1027–1052, a A. L. Fontes, disertace UFMG 2017 (pdftotext):
  citují Oliveira [Thm. 1.3, 1.5, 1.7], nic dalšího k D1.

## Převod D1 na Oliveirovy věty
Krok 0: pro mezeru x = ℓ_j je r(x) = 2(j − 1) − (x − 1) = 2j − 1 − ℓ_j.
- x ∉ G + G ⟺ r(x) = 0 ⟺ ℓ_j = 2j − 1. D1(a) pro m ≥ 3 je tedy Věta (1.1)(ii) (spolu s ℓ_g = 2g − 1 ⟺ symetrická),
  a je to přímo zúžení Věty (1.3) na mezery. Případ m = 2 je (1.1)(i).
- x není součtem dvou různých mezer ⟺ r(x) ≤ 1 ⟺ ℓ_j ≥ 2j − 2. Pro m ≥ 4 (⟺ ℓ_3 = 3) je D1(b) na j = 4..g−1 přesně Věta (1.7)(i)
  se stejnými dvěma výjimkami ({1,…,g−2,2g−4,2g−3} = mezery S_m, g = m + 1; {1,2,3,6,7,11} = mezery ⟨4,5⟩);
  j = 1, 2, 3 a j = g jsou jednořádkové (r(1) = 0, r(2) = 1, r(3) = 2, r(F) = 2g − 1 − F).

## Nedostupné (nečteno)
- J. Komeda, „Non-Weierstrass numerical semigroups“, Semigroup Forum 57 (1998) 157–185: Springer, za paywallem; volnou kopii
  jsem nenašel (web search). Pro D1 už není potřeba.
- R.-O. Buchweitz, „Über Deformationen monomialer Kurvensingularitäten und Weierstrasspunkte auf Riemannschen Flächen“
  (disertace, Hannover 1976) – na tu Oliveira odkazuje jako [B], Satz (3.4). Nedostupné.
- Rosales, García-Sánchez, „Numerical semigroups“ (Springer 2009): nedostupné.
- R. Rocha, diplomová práce UFC 2015 (o Oliveirově článku): stažení selhalo (spojení přerušeno).
