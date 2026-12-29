#!/usr/bin/env python3
"""A326949, metoda 1: Burnside + inverzni plethysmus.
Vsech T(l)=2^(pocet cyklu permutace typu l na podmnozinach [j]) invariantnich systemu. Kazdy system vznikne z T_0 systemu
zdvojenim bodu: Z_vse = Z_T0 o (E-1). Inverze pri p_i -> x^i dava dosazeni p_i -> x^i - x^(2i), tedy
 t(n) = [x^n] sum_l T(l)/z_l * prod_i (x^i-x^(2i))^(m_i)   (T_0 na vsech n bodech; nejvys jeden bod nepokryty)
 pokryvajici c(n) = t(n)-c(n-1),  a(n) = sum_{k<=n} c(k)."""
import sys
from math import gcd, factorial, comb
from fractions import Fraction
from collections import Counter
def parts(n, m=None):
    m = m or n
    if n == 0: yield []; return
    for k in range(min(n, m), 0, -1):
        for r in parts(n-k, k): yield [k] + r
def lcm(a, b): return a*b//gcd(a, b)
def cyc_subsets(l):   # Burnside pro cyklickou grupu <tau> na podmnozinach
    o = 1
    for x in l: o = lcm(o, x)
    s = sum(2 ** sum(gcd(x, t) for x in l) for t in range(o)); assert s % o == 0
    return s // o
N = int(sys.argv[1]); t = [Fraction(0)] * (N+1)
for j in range(N+1):
    for l in parts(j):
        z = 1; poly = {0: 1}
        for i, m in Counter(l).items():
            z *= i**m * factorial(m)
            q = Counter()
            for e, c in poly.items():
                for r in range(m+1): q[e + i*(m-r) + 2*i*r] += c * comb(m, r) * (-1)**r
            poly = q
        w = Fraction(2 ** cyc_subsets(l), z)
        for e, c in poly.items():
            if e <= N: t[e] += c * w
c = a = 0
for n in range(N+1):
    assert t[n].denominator == 1
    c = int(t[n]) - c; a += c; print(n, a)
