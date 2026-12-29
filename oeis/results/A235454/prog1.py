#!/usr/bin/env python3
"""A235454, metoda 1: Burnside pro D_4 a vzorec pro nekolinearni trojice.
Vsechny trojice C(n^2,3) minus kolinearni (krajni body s vektorem (dx,dy) maji gcd-1 bodu mezi sebou).
Rotace: zadna nekolinearni trojice neni invariantni (rot. o 180: stred + dvojice = kolinearni).
Osova soumernost: trojice = par {p,gp} + bod osy mimo primku p-gp."""
from math import gcd
def a(n):
    N = n * n
    col = 0
    for dx in range(n):
        for dy in range(n):
            if dx == dy == 0: continue
            m = (n - dx) * (n - dy) * (2 if dx and dy else 1)
            col += m * (gcd(dx, dy) - 1)
    tot = N * (N - 1) * (N - 2) // 6 - col
    # svisla osa: body osy jen pro n liche (n bodu); paru n*(n-1)/2, primka paru protina osu v jednom bode mrizky
    v = n * (n * (n - 1) // 2) * 1 - n * (n - 1) // 2 if n % 2 else 0
    # diagonala: n bodu osy, paru n(n-1)/2, primka paru {(i,j),(j,i)} protina osu v ((i+j)/2,(i+j)/2)
    d = sum(n - (1 if (i + j) % 2 == 0 else 0) for i in range(n) for j in range(i))
    s = tot + 2 * v + 2 * d
    assert s % 8 == 0
    return s // 8
for n in range(2, 1001): print(n, a(n))
