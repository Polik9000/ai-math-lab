# STATUS

Metrika (kandidáti, kteří prošli všemi kontrolami: rozsah, netriviální, novost ověřena/označena): **3**

| Oblast | Stav | Kandidáti |
|---|---|---|
| A. LCM/GCD řádků kombinatorických trojúhelníků | hotovo | A1, A2, A3 |
| B. Statistiky na binárních slovech | další | – |
| C. Malé grafy a stromy (nauty) | čeká | – |

## Oblast A (hotovo)
- Prohledáno ~55 trojúhelníků (lcm i gcd řádku) fitem p-adických valuací (`scripts/a_lcm_rows.py`, `results/a_search.txt`).
- Zahozeno jako triviální nebo známé: lcm_k C(n,k) (Farhi), lcm_k kC(n,k) = L(n) (Nair), lcm C(2n,k) a lcm C(2n+1,2k) (specializace Farhiho), lcm k²C(n,k) a gcd-tvary typu gcd_k kC(n,k) = n (jedna řádka algebry).
- Zbylé nálezy se slily do tří rodin: A1 (multinomické), A2 (MacMahonovy krabice, obsahuje Narayanova čísla), A3 (součin po sobě jdoucích řádků).
- Všechny tři mají sepsaný důkaz (AI, neověřený). Lean: TODO, nic z toho není krátké.

## Prostředí
- nauty 2.9.3 a Lean 4.37.1 nainstalovány do scratchpadu (mimo repozitář).
- OEIS, arXiv API, Formal Conjectures (git) i web search jsou dostupné.
