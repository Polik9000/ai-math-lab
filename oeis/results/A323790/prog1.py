#!/usr/bin/env python3
"""Trojite vnorene (multi)mnoziny vahy n az na prejmenovani atomu: A323787-A323795 (a kontrolne A007716, A283877 ...).
Metoda 1: Burnside pres S_n na n atomech. Pro sigma typu l se na kazde urovni drzi Fix_d(w) = pocet objektu vahy w pevnych pro sigma^d.
Pocet cyklu delky k: c_k(w) = (1/k) sum_{d|k} mu(k/d) Fix_d(w). Vyssi uroven (pevna pro sigma^d): cyklus delky k se pod sigma^d
rozpadne na g=gcd(k,d) cyklu delky k/g, takze faktor (1+-t^(w k/g))^(+-g c_k(w)).
Argumenty: nmax, typy tri urovni odvnitr ven, S = mnozina, M = multimnozina; vnitrni dve urovne neprazdne."""
import sys
from math import gcd, factorial, comb
from fractions import Fraction
from collections import Counter
def parts(n, m=None):
    m = m or n
    if n == 0: yield []; return
    for k in range(min(n, m), 0, -1):
        for r in parts(n-k, k): yield [k] + r
def mob(n):
    r, p = 1, 2
    while n > 1:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            r = -r
        p += 1
    return r
def lcm(a, b): return a*b//gcd(a, b)
def run(n, types):
    tot = Fraction(0)
    for l in parts(n):
        o = 1
        for x in l: o = lcm(o, x)
        D = [d for d in range(1, o+1) if o % d == 0]
        cyc = {k: {1: v} for k, v in Counter(l).items()}      # cykly atomu: delka -> {vaha: pocet}
        for lev, ty in enumerate(types):
            fix = {}
            for d in D:
                p = [1] + [0]*n
                for k, W in cyc.items():
                    g = gcd(k, d)
                    for w, c in W.items():
                        st, e = w*(k//g), g*c
                        if st > n or not e: continue
                        q = [0]*(n+1)
                        for j in range(n//st + 1):
                            b = comb(e, j) if ty == 'S' else comb(e+j-1, j)
                            if b:
                                for i in range(n - j*st + 1): q[i+j*st] += b*p[i]
                        p = q
                fix[d] = p
            if lev == len(types)-1: break
            cyc = {}
            for k in D:
                W = {}
                for w in range(1, n+1):
                    s = sum(mob(k//d)*fix[d][w] for d in D if k % d == 0); assert s % k == 0 and s >= 0
                    if s: W[w] = s//k
                if W: cyc[k] = W
        z = 1
        for i, m in Counter(l).items(): z *= i**m*factorial(m)
        tot += Fraction(fix[1][n], z)
    assert tot.denominator == 1
    return int(tot)
if __name__ == "__main__":
    for n in range(int(sys.argv[1])+1): print(n, run(n, sys.argv[2]), flush=True)
