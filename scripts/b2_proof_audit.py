"""Revision of B2: check each step of the written proof on concrete words (brute force over the factor set).
Usage: python3 b2_proof_audit.py"""
import itertools, random
from collections import Counter
cnt, bad = Counter(), Counter()
def chk(name, ok, info=None):
    cnt[name] += 1
    if not ok:
        bad[name] += 1
        if bad[name] <= 3: print('FAIL', name, info)
AL = 'abcd'
def audit(w, s):
    A = AL[:s]; n = len(w)
    F = {w[i:j] for i in range(n + 1) for j in range(i, n + 1)}
    f = [sum(1 for u in F if len(u) == k) for k in range(n + 3)]
    L = {u: {a for a in A if a + u in F} for u in F}; R = {u: {b for b in A if u + b in F} for u in F}
    E = {u: {(a, b) for a in A for b in A if a + u + b in F} for u in F}
    for k in range(n + 1):
        Uk = [u for u in F if len(u) == k]
        chk('1: Σ|L(u)| = f_{k+1}', sum(len(L[u]) for u in Uk) == f[k + 1])
        chk('1: Σ|R(u)| = f_{k+1}', sum(len(R[u]) for u in Uk) == f[k + 1])
        chk('1: Σ|E(u)| = f_{k+2}', sum(len(E[u]) for u in Uk) == f[k + 2])
    chk('2: Σ(|E|−|L|−|R|+1) = 1 − f_1', sum(len(E[u]) - len(L[u]) - len(R[u]) + 1 for u in F) == 1 - f[1])
    # MAWs from the definition: all proper factors in F
    cands = {u + a for u in F for a in A} - F
    maw = [x for x in cands if all(x[i:j] in F for i in range(len(x) + 1) for j in range(i, len(x) + 1) if (i, j) != (0, len(x)))]
    chk('3: E(u) ⊆ L(u)×R(u)', all(E[u] <= {(a, b) for a in L[u] for b in R[u]} for u in F))
    chk('3: MAW = (σ − f_1) + Σ(|L||R| − |E|)', len(maw) == s - f[1] + sum(len(L[u]) * len(R[u]) - len(E[u]) for u in F), w)
    chk('3: MAW délky ≥ 2 ⟺ aub s au, ub ∈ F, aub ∉ F', set(x for x in maw if len(x) >= 2) ==
        {a + u + b for u in F for a in L[u] for b in R[u] if (a, b) not in E[u]})
    chk('4: MAW = σ − 1 + Σ_u (|L|−1)(|R|−1)', len(maw) == s - 1 + sum((len(L[u]) - 1) * (len(R[u]) - 1) for u in F))
    for u in F:
        occ = sum(1 for i in range(n - len(u) + 1) if w[i:i + len(u)] == u)
        if not L[u]:
            chk('5: L(u) = ∅ ⇒ u neprázdné, jediný výskyt, |R(u)| ≤ 1', u != '' and occ == 1 and len(R[u]) <= 1)
            chk('5: L(u) = ∅ a R(u) = ∅ ⟺ u = w', (not R[u]) == (u == w))
        if not R[u]:
            chk('5: R(u) = ∅ ⇒ jediný výskyt, |L(u)| ≤ 1', u != '' and occ == 1 and len(L[u]) <= 1)
    bis = sum((len(L[u]) - 1) * (len(R[u]) - 1) for u in F if len(L[u]) >= 2 and len(R[u]) >= 2)
    chk('závěr: MAW = σ + Σ_bisp (|L|−1)(|R|−1)', len(maw) == s + bis, w)
for n in range(1, 11):
    for t in itertools.product('ab', repeat=n): audit(''.join(t), 2); audit(''.join(t), 3)
rnd = random.Random(5)
for _ in range(3000):
    s = rnd.choice([3, 4]); n = rnd.randrange(1, 18); w = ''.join(rnd.choice(AL[:rnd.randrange(1, s + 1)]) for _ in range(n)); audit(w, s)
print('binární slova n ≤ 10 (σ = 2 a 3) + 3 000 náhodných slov σ ∈ {3, 4}, n < 18')
for k in cnt: print(f'  {k}: {cnt[k]} případů, selhání {bad[k]}')
