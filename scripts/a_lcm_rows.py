"""Area A: search closed forms for lcm/gcd of rows of number triangles.

For every triangle the p-adic valuations v_p(G(n)) give a linear system in the
exponents e_i of an ansatz G(n) = prod F_i(n)^e_i. Discovery range is small;
the fit is then checked on a disjoint, larger range.
Usage: python a_lcm_rows.py [Ndisc] [Ncheck]
"""
import sys
from math import comb, gcd, lcm, factorial
from fractions import Fraction
from functools import reduce
from sympy import primerange, Matrix
import numpy as np

ND = int(sys.argv[1]) if len(sys.argv) > 1 else 40
NC = int(sys.argv[2]) if len(sys.argv) > 2 else 120

def nar(n, k): return comb(n, k) * comb(n, k - 1) // n
def cat(k): return comb(2 * k, k) // (k + 1)
fib = [0, 1]
while len(fib) < 700: fib.append(fib[-1] + fib[-2])

R = range
TRI = {
 'C(n,k)C(n,k+1)': lambda n: [comb(n,k)*comb(n,k+1) for k in R(n)],
 'C(n,k)C(n,k+2)': lambda n: [comb(n,k)*comb(n,k+2) for k in R(n-1)],
 'C(n,k)C(n+1,k)': lambda n: [comb(n,k)*comb(n+1,k) for k in R(n+1)],
 'C(n,k)C(n+k,k)': lambda n: [comb(n,k)*comb(n+k,k) for k in R(n+1)],
 'C(n+k,k)': lambda n: [comb(n+k,k) for k in R(n+1)],
 'C(n+k,k) k<n': lambda n: [comb(n+k,k) for k in R(n)],
 'C(2k,k)C(2n-2k,n-k)': lambda n: [comb(2*k,k)*comb(2*n-2*k,n-k) for k in R(n+1)],
 'Cat(k)Cat(n-k)': lambda n: [cat(k)*cat(n-k) for k in R(n+1)],
 'C(n,k)C(2k,k)': lambda n: [comb(n,k)*comb(2*k,k) for k in R(n+1)],
 'C(n,k)Cat(k)': lambda n: [comb(n,k)*cat(k) for k in R(n+1)],
 'C(2n,2k)': lambda n: [comb(2*n,2*k) for k in R(n+1)],
 'C(2n,2k+1)': lambda n: [comb(2*n,2*k+1) for k in R(n)],
 'C(2n+1,2k)': lambda n: [comb(2*n+1,2*k) for k in R(n+1)],
 'C(n,2k)C(2k,k)': lambda n: [comb(n,2*k)*comb(2*k,k) for k in R(n//2+1)],
 'C(n,2k)Cat(k)': lambda n: [comb(n,2*k)*cat(k) for k in R(n//2+1)],
 'C(n-k,k)': lambda n: [comb(n-k,k) for k in R(n//2+1)],
 'Lucas n/(n-k)C(n-k,k)': lambda n: [n*comb(n-k,k)//(n-k) for k in R(n//2+1)],
 'Narayana': lambda n: [nar(n,k) for k in R(1,n+1)],
 'NarayanaInt': lambda n: [nar(n,k) for k in R(2,n)] or [1],
 'C(n,k)^2 diff': lambda n: [comb(n,k)**2-comb(n,k-1)*comb(n,k+1) for k in R(1,n)] or [1],
 'ballot C(n,k)-C(n,k-1)': lambda n: [comb(n,k)-comb(n,k-1) for k in R(1,n//2+1) if comb(n,k)!=comb(n,k-1)] or [1],
 'ballot2 (n-k+1)/(n+1)C(n+k,k)': lambda n: [(n-k+1)*comb(n+k,k)//(n+1) for k in R(n+1)],
 'kC(n,k)': lambda n: [k*comb(n,k) for k in R(1,n+1)],
 'kC(n,k)^2': lambda n: [k*comb(n,k)**2 for k in R(1,n+1)],
 'k(n-k)C(n,k)': lambda n: [k*(n-k)*comb(n,k) for k in R(1,n)] or [1],
 'k^2C(n,k)': lambda n: [k*k*comb(n,k) for k in R(1,n+1)],
 'C(k,2)C(n,k)': lambda n: [comb(k,2)*comb(n,k) for k in R(2,n+1)] or [1],
 'superCatalan m+k=n': lambda n: [factorial(2*k)*factorial(2*n-2*k)//(factorial(k)*factorial(n-k)*factorial(n)) for k in R(n+1)],
 'C(2n,k)': lambda n: [comb(2*n,k) for k in R(2*n+1)],
 'C(2n,n+k)k/n': lambda n: [Fraction(k*comb(2*n,n+k),n) for k in R(1,n+1)],
 'C(2n,n+k)k': lambda n: [k*comb(2*n,n+k) for k in R(1,n+1)],
 'C(3n,k)': lambda n: [comb(3*n,k) for k in R(3*n+1)],
 'C(3n,3k)': lambda n: [comb(3*n,3*k) for k in R(n+1)],
 'C(n+k,2k)': lambda n: [comb(n+k,2*k) for k in R(n+1)],
 'C(n,k)C(n,k+1)C(n,k+2)/..Hoggatt3': lambda n: [comb(n,k)*comb(n+1,k)*comb(n+2,k)//(comb(k+1,1)*comb(k+2,2)) if (comb(n,k)*comb(n+1,k)*comb(n+2,k))%(comb(k+1,1)*comb(k+2,2))==0 else 1 for k in R(n+1)],
 'C(n,k)C(n+1,k)C(n+2,k)': lambda n: [comb(n,k)*comb(n+1,k)*comb(n+2,k) for k in R(n+1)],
 'trinomial n!/(i!j!k!)': lambda n: [comb(n,i)*comb(n-i,j) for i in R(n+1) for j in R(n-i+1)] if n<=70 else None,
 'C(n,k)L(k)': None,
 'C(n,k)C(k,floor(k/2))': lambda n: [comb(n,k)*comb(k,k//2) for k in R(n+1)],
 'C(2k,k)C(n+k,2k)...=C(n,k)C(n+k,k)': None,
 'C(n,k)*k*C(n,k-1)': lambda n: [comb(n,k)*k*comb(n,k-1) for k in R(1,n+1)],
 'C(2n-k,n)': lambda n: [comb(2*n-k,n) for k in R(n+1)],
 'C(n,k)C(2n,k)': lambda n: [comb(n,k)*comb(2*n,k) for k in R(n+1)],
 'C(n,k)C(2n,2k)': lambda n: [comb(n,k)*comb(2*n,2*k) for k in R(n+1)],
 'C(2n,2k)/C(n,k)': lambda n: [Fraction(comb(2*n,2*k),comb(n,k)) for k in R(n+1)],
 'C(2n,2k)C(2k,k)': lambda n: [comb(2*n,2*k)*comb(2*k,k) for k in R(n+1)],
 'C(n,k) k|n': lambda n: [comb(n,k) for k in R(1,n+1) if n%k==0],
 'C(n,k) gcd(n,k)=1': lambda n: [comb(n,k) for k in R(1,n+1) if gcd(n,k)==1],
 'C(n,k) gcd(n,k)>1': lambda n: [comb(n,k) for k in R(1,n) if gcd(n,k)>1] or [1],
 'C(n+1,k)C(n,k)C(n,k-1)': lambda n: [comb(n+1,k)*comb(n,k)*comb(n,k-1) for k in R(1,n+1)],
 'C(n-1,k)C(n,k+1)C(n+1,k)': lambda n: [comb(n-1,k)*comb(n,k+1)*comb(n+1,k) for k in R(n)],
}
TRI = {k: v for k, v in TRI.items() if v}

def fgcd(xs): return reduce(lambda a, b: Fraction(gcd(a.numerator*b.denominator, b.numerator*a.denominator), a.denominator*b.denominator), map(Fraction, xs))
def flcm(xs): return 1/fgcd([1/Fraction(x) for x in xs])

LMAX = 3*NC + 10
L = [1]*(LMAX+1)
for i in range(1, LMAX+1): L[i] = lcm(L[i-1], i)
FEAT = {'2': lambda n: 2, '3': lambda n: 3}
for j in range(-1, 4): FEAT[f'L(n{j:+d})'] = lambda n, j=j: L[n+j]
for j in range(-1, 4): FEAT[f'L(2n{j:+d})'] = lambda n, j=j: L[2*n+j]
for j in range(-1, 3): FEAT[f'L(n//2{j:+d})'] = lambda n, j=j: L[max(n//2+j, 0)]
for j in (0, 1, 2): FEAT[f'L((n+1)//2{j:+d})'] = lambda n, j=j: L[(n+1)//2+j]
for j in range(-1, 4): FEAT[f'(n{j:+d})'] = lambda n, j=j: n+j
for j in (-1, 1, 3): FEAT[f'(2n{j:+d})'] = lambda n, j=j: 2*n+j
FEAT['n!'] = lambda n: factorial(n)
FEAT['(2n)!'] = lambda n: factorial(2*n)
for j in (0, 1, 2): FEAT[f'L(3n{j:+d})'] = lambda n, j=j: L[3*n+j]
names = list(FEAT)

def vp(x, p):
    x = Fraction(x); a, b, v = x.numerator, x.denominator, 0
    while a % p == 0: a //= p; v += 1
    while b % p == 0: b //= p; v -= 1
    return v

P = 2**61 - 1
def solve(rows, rhs):
    """Exact solve over Q of an overdetermined system, sparse-ish solution via rref mod P."""
    A = [[x % P for x in r] + [y % P] for r, y in zip(rows, rhs)]
    m = len(names); piv = []; r = 0
    for c in range(m + 1):
        i = next((i for i in range(r, len(A)) if A[i][c]), None)
        if i is None: continue
        if c == m: return None
        A[r], A[i] = A[i], A[r]
        inv = pow(A[r][c], P - 2, P); A[r] = [x*inv % P for x in A[r]]
        for t in range(len(A)):
            if t != r and A[t][c]:
                f = A[t][c]; A[t] = [(x - f*y) % P for x, y in zip(A[t], A[r])]
        piv.append(c); r += 1
    out = {}
    for i, c in enumerate(piv):
        v = A[i][m]
        for d in range(1, 13):
            w = v*d % P; w = w - P if w > P//2 else w
            if abs(w) < 200: break
        else: return None
        if w: out[names[c]] = Fraction(w, d)
    return out

def value_ok(G, sol, n, ps):
    for p in ps:
        if vp(G, p) != sum(e*vp(FEAT[f](n), p) for f, e in sol.items()): return False
    return True

if __name__ == '__main__':
    ns = range(4, ND+1)
    featv = {}
    for n in ns:
        for p in primerange(2, 3*n+4): featv[n, p] = [vp(FEAT[f](n), p) for f in names]
    for name, T in TRI.items():
        for op, fn in (('lcm', flcm), ('gcd', fgcd)):
            G = {n: fn([x for x in T(n) if x]) for n in ns}
            head = [str(G[n]) for n in list(ns)[:9]]
            if op == 'gcd' and all(G[n] == 1 for n in ns): continue
            rows, rhs = [], []
            for n in ns:
                for p in primerange(2, 3*n+4): rows.append(featv[n, p]); rhs.append(vp(G[n], p))
            u = {}
            for r, y in zip(rows, rhs): u.setdefault((tuple(r), y), 0)
            sol = solve([list(k[0]) for k in u], [k[1] for k in u])
            if sol is None: print(f'-- {op} {name}: no fit; {head[:7]}'); continue
            bad = None
            for n in range(ND+1, NC+1, 3):
                t = T(n) if not (name.startswith('trinomial') and n > 70) else None
                if t is None: break
                if not value_ok(fn([x for x in t if x]), sol, n, primerange(2, 3*n+4)): bad = n; break
            f = ' * '.join(f'{k}^{e}' for k, e in sol.items())
            print(f'{"OK " if bad is None else "BAD@"+str(bad)} {op} {name} = {f or 1}; {head[:6]}', flush=True)
