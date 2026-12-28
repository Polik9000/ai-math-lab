# NEXT

## Výběr oblastí a zdůvodnění

**A. LCM a GCD řádků kombinatorických trojúhelníků** (aritmetické funkce na celých číslech) – HOTOVO (A1–A3)
- Objekt: pro trojúhelník T(n,k) funkce n ↦ lcm_k T(n,k) a n ↦ gcd_k T(n,k).
- Proč: p-adické valuace dávají přeurčenou lineární soustavu pro exponenty uzavřeného tvaru, takže náhodná shoda je téměř vyloučená. Důkazy přes Kummerovu/Legendreovu větu jsou reálné a novost jde hledat v OEIS podle členů.

**B. Statistiky na slovech nad binární abecedou** – HOTOVO (B2)
- Objekt: všech 2^n binárních slov a statistiky (počet různých palindromických faktorů, čtverců, Lyndonových faktorů, hranic, period, různých faktorů…).
- Proč: úplný výčet do n ≈ 20–24 je levný. Hledají se ekvidistribuce (dvě statistiky se stejným rozdělením) a ostré lineární nerovnosti s charakterizací extrémů.

**C. Malé grafy a stromy (nauty)** – DALŠÍ
- Objekt: souvislé grafy do n = 9–10, stromy do n ≈ 20.
- Proč: objev na n ≤ 8, ověření na řádově větší množině. Hledají se nerovnosti mezi invarianty, které nejsou důsledkem známých řetězců.

**Rezerva:** D. numerické pologrupy, E. rozklady čísel (partitions).

## Otevřené body z oblasti A
- Lean formalizace A1/A3 (TODO; A3 je nejkratší kandidát).
- Rodina gcd_{2≤k≤n−1} N(n,k) (Narayana) nemá uzavřený tvar ve fitu. Nezkoumáno.

## Otevřené body z oblasti B
- PL(w) ≤ min(#0, #1) + 1 (palindromická délka): ověřeno do n = 14, důkaz ani novost nezkoumány.
- Plné texty Mignosi–Restivo–Sciortino 2002 a Carpi–de Luca 2001 nebyly k dispozici. Prověřit, jestli neobsahují identitu B2.
