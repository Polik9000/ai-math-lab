"""Area A, families: fit lcm/gcd over a row for (1) MacMahon box numbers PP(a,n-a,c),
(2) multinomial coefficients with at most m parts. Prints fits and checks them on a larger range."""
import sys
from math import comb, gcd, lcm, factorial
from functools import reduce
from sympy import primerange
sys.path.insert(0, '.')
import a_lcm_rows as A

LM = 400
L = [1]*(LM+1)
for i in range(1, LM+1): L[i] = lcm(L[i-1], i)
F = {}
for j in range(0, 8): F[f'L(n+{j})'] = lambda n, j=j: L[n+j]
for d in (2, 3, 4, 5):
    for j in range(0, 8): F[f'L((n+{j})//{d})'] = lambda n, j=j, d=d: L[(n+j)//d]
for j in range(0, 8): F[f'(n+{j})'] = lambda n, j=j: n+j
for q in (2, 3, 5): F[str(q)] = lambda n, q=q: q
A.FEAT = F; A.names = list(F)

def PP(a, b, c):
    x = 1
    for t in range(c): x *= comb(a+b+t, a)
    for t in range(1, c): x //= comb(a+t, t)
    return x

def parts(n, m, lo=1):
    if m == 1:
        if n >= lo: yield (n,)
        return
    for a in range(lo, n//m+1):
        for r in parts(n-a, m-1, a): yield (a,)+r

def multi(n, m):
    g = 1
    for q in range(1, m+1):
        for p in parts(n, q):
            x = factorial(n)
            for a in p: x //= factorial(a)
            g = lcm(g, x)
    return g

def fit(G, ns):
    rows, rhs, seen = [], [], set()
    for n in ns:
        for p in primerange(2, 2*n+12):
            r = tuple(A.vp(F[f](n), p) for f in A.names); y = A.vp(G[n], p)
            if (r, y) not in seen: seen.add((r, y)); rows.append(list(r)); rhs.append(y)
    return A.solve(rows, rhs)

def check(G, sol, n):
    return all(A.vp(G, p) == sum(e*A.vp(F[f](n), p) for f, e in sol.items()) for p in primerange(2, 2*n+12))

if __name__ == '__main__':
    ND, NC = 40, int(sys.argv[1]) if len(sys.argv) > 1 else 150
    for c in range(1, 7):
        for op in ('lcm', 'gcd'):
            fn = lcm if op == 'lcm' else gcd
            def G(n): return reduce(fn, [PP(a, n-a, c) for a in (range(n+1) if op == 'lcm' else range(1, n))])
            ns = range(3, ND+1); Gs = {n: G(n) for n in ns}
            sol = fit(Gs, ns)
            if sol is None: print(f'PP c={c} {op}: no fit'); continue
            bad = next((n for n in range(ND+1, NC+1) if not check(G(n), sol, n)), None)
            print(f'PP c={c} {op}: {"OK" if bad is None else "BAD@"+str(bad)} up to n={NC}:', ' * '.join(f'{k}^{e}' for k, e in sol.items()), flush=True)
    for m in range(2, 7):
        ns = range(3, 28); Gs = {n: multi(n, m) for n in ns}
        sol = fit(Gs, ns)
        print(f'multinomial m={m}:', sol and ' * '.join(f'{k}^{e}' for k, e in sol.items()), flush=True)
