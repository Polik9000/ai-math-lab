**Metoda 1 (`prog1.c`):** prohledávání do hloubky s potenciálem; energie je celé číslo E*L, L = lcm(1..2n-1); různé hodnoty se spočítají řazením po částech.
**Metoda 2 (`prog2.rs`, Rust):** energie z autokorelace binárního slova (popcount), jen slova menší než jejich zrcadlo, různé hodnoty v hešovací tabulce s přesnými klíči.
**Přesnost:** vše v celých číslech; pro n = 18 je |E*L| pod 2^63. Zaměnit dvě různé energie nejde.
**Rozsah:** n <= 18 (C(35,17) = 4 537 567 650 konfigurací). a(0) = 1 je převzatá konvence.
