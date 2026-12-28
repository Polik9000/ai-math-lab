# G1: |A−A| + |A| − 1 ≤ |A+A+A| — ZAMÍTNUTO (explicitní protipříklad)

## Znění (jak bylo nalezeno)
Pro každou konečnou množinu celých čísel A s |A| ≥ 1 platí |A − A| + |A| − 1 ≤ |A + A + A|.

## Jak bylo nalezeno
`scripts/g_sumsets.c` počítá 19 aditivních statistik pro všechny množiny {0, n} ⊆ A ⊆ [0, n]
(statistiky ověřeny nezávislou referencí `scripts/g_reference.py` pro n ≤ 12: 0 nesouladů).
`scripts/g_search.py` hledal afinní meze X ± Y ≥ aK + bn + c, které jsou těsné pro každé n = 8..16
(`results/g_search.txt`). Téměř všechny nalezené meze jsou součty dvou triviálních mezí nebo klasické
(Freiman |A+A| ≥ 2|A| − 1, |3A| ≥ |2A| + |A| − 1 pro celá čísla). Výjimka byla D2 − S3 ≤ −K + 1, tj. výše uvedené znění.

## Ověření rozsahu
- Všechny množiny {0, n} ⊆ A ⊆ [0, n], n ≤ 22 (4 194 303 množin; to je každá konečná A ⊂ Z s rozpětím max − min ≤ 22 až na posunutí):
  0 porušení; rovnost nastává u 1, 2, 4, 5, 8, 12, 14, 22, 27, 40, 50, 68, 80, 128, 152, 205, 268, 362, 462, 628, 756, 1066 množin (n = 1..22).
- Náhodné množiny (řídké, Sidonovské, sjednocení AP, projekce 2-dim. GAP, MSTD typ): 4 × 40 000 množin, minimální rezerva 0.
- Hill climbing (`scripts/g_d3_attack.py`, `results/g_d3_attack.txt`) našel ve všech 4 bězích množiny s rezervou −1,
  tj. **protipříklady**. Nezávislá kontrola přes množiny v Pythonu: `scripts/g_d3_verify.py`, `results/g_d3_verify.txt`.
- Nejmenší nalezený (hill climbing přes rozpětí 23..34, `scripts/g_d3_minspan.py`, `results/g_d3_minspan.txt`):
  A = {0, 3, 6, 9, 12, 15, 17, 18, 20, 24, 26, 30, 32, 34}, |A| = 14, |A − A| = 67, |3A| = 79 < 80 = |A−A| + |A| − 1.
  Tvar: AP s diferencí 3 spojená s AP s diferencí 2. Že je rozpětí 34 nejmenší, není dokázáno; úplné ověření pro rozpětí 23..33 neproběhlo (~8,6·10⁹ množin).
- Pro husté množiny (n ≤ 2|A| − 3) by nerovnost měla plynout z Freimanovy 3k−4 věty a Levovy věty o |hA| (náčrt AI; přesná znění vět zde nebyla otevřena).

## Proč zamítnuto
Explicitní protipříklad výše (rozpětí 34 > 22 = rozsah úplného ověření). Silnější tvrzení |A−A| ≤ |3A| také obecně neplatí:
I. Z. Ruzsa, *More differences than multiple sums*, arXiv:1601.04146 (abstrakt a HTML přečteny přes web-fetch):
„We show the existence of sets such that |kA| < |A−A|^{α_k} with α_k < 1.“ Věta 2.3: 1 − 2^{−k} ≤ α_k < 1,
kde α_k = inf_{q ≥ 2} log G_k(q) / log q a G_k(q) = min{|kA| : A ⊂ Z, A − A ⊇ {a+1, …, a+q} pro nějaké a}.
Z α_3 < 1 plyne, že existuje q s G_3(q) < q, tedy množina celých čísel A s |3A| < q ≤ |A − A|.
(Dedukce z definic v článku; článek sám ji jako větu neuvádí. Konstrukce je neexplicitní, velikost množiny neuvedena.)
Podobně M. B. Nathanson, arXiv:1604.03015 (metoda Haight–Ruzsa, množiny v Z/mZ).

Omezené znění „pro rozpětí ≤ N“ je jen konečné ověření bez struktury, proto se nepočítá jako kandidát.

## Novost
Netýká se (zamítnuto).
