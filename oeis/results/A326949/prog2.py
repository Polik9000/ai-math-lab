#!/usr/bin/env python3
"""A326949, metoda 2: Burnside, T_0 a pokryti primou Mobiovou inverzi ve svazu rozkladu (bez plethysmu).
Body 0..k, bod 0 je umely nepokryty bod; system pokryva [k] a je T_0 <=> vsechny body 0..k maji ruzne stopy.
Pro permutaci tau (tau(0)=0): #= sum_pi mu(0,pi)*#{tau-invariantni systemy, jejichz mnoziny jsou sjednoceni bloku pi},
kde se pi nejdriv zjemni na nejmensi tau-invariantni rozklad >= pi (spojeni obrazu). Cykly na podmnozinach se pocitaji primo."""
import sys
from math import factorial
from collections import Counter
def parts(n, m=None):
    m = m or n
    if n == 0: yield []; return
    for k in range(min(n, m), 0, -1):
        for r in parts(n-k, k): yield [k] + r
def rgs(n):
    def f(p, k):
        if len(p) == n: yield p, k; return
        for x in range(k+1): yield from f(p + [x], max(k, x+1))
    yield from f([0], 1)
cache = {}
def cycles_on_subsets(perm):   # perm na blocich; primy pruchod vsemi 2^m podmnozinami
    perm = tuple(perm)
    if perm not in cache:
        m = len(perm); seen = bytearray(1 << m); c = 0
        for s in range(1 << m):
            if seen[s]: continue
            c += 1; x = s
            while not seen[x]:
                seen[x] = 1; y = 0
                for i in range(m):
                    if x >> i & 1: y |= 1 << perm[i]
                x = y
        cache[perm] = c
    return cache[perm]
def cov(k):
    R = [(p, m) for p, m in rgs(k+1)]; tot = 0
    for l in parts(k):
        tau = [0]
        for x in l: b = len(tau); tau += [b + (i+1) % x for i in range(x)]
        z = 1
        for i, m in Counter(l).items(): z *= i**m * factorial(m)
        tally = Counter()
        for p, m in R:
            mu = (-1) ** (k+1-m)
            for v in Counter(p).values(): mu *= factorial(v-1)
            u = list(range(k+1))
            def fd(x):
                while u[x] != x: x = u[x]
                return x
            first = {}; st = []
            for x in range(k+1): st.append((x, first.setdefault(p[x], x)))
            while st:
                x, y = st.pop(); fx, fy = fd(x), fd(y)
                if fx != fy: u[max(fx, fy)] = min(fx, fy); st.append((tau[x], tau[y]))
                # spojeni je tau-invariantni: kazde nove spojeni se posle dal; stare uz poslane bylo
            roots = [x for x in range(1, k+1) if fd(x) == x]; ix = {r: i for i, r in enumerate(roots)}
            tally[cycles_on_subsets([ix[fd(tau[r])] for r in roots])] += mu
        tot += factorial(k) // z * sum(c * 2**e for e, c in tally.items())
    assert tot % factorial(k) == 0
    return tot // factorial(k)
a = 0
for n in range(int(sys.argv[1]) + 1): a += cov(n); print(n, a, flush=True)
