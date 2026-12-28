"""Area A: direct verification of the three conjectured closed forms (exact integers).
A1  lcm of multinomial coefficients of n with at most m parts
      = prod_{j=1}^{m-1} L(floor((n+m-1)/j)) / prod_{j=1}^{m-1} (n+j)
    verified per prime: v_p(lcm) = max over compositions of v_p(multinomial),
    computed exactly by a max-plus DP on base-p digit sums (Legendre).
A2  lcm_{0<=a<=n} PP(a,n-a,c) = H(c)^2 prod_{j=c}^{2c-1} L(n+j) / prod_{i,j=1}^{c} (n+i+j-1),
    H(c) = prod_{i=0}^{c-1} i!   (PP = MacMahon box formula), exact big integers.
A3  lcm_{0<=k<=n} prod_{t=0}^{c-1} C(n+t,k) = prod_{t=1}^{c} L(n+t)/(n+t), exact big integers.
Usage: python a_verify.py A1|A2|A3 Nmax Mmax
"""
import sys
from math import comb, lcm, factorial
from functools import reduce
import numpy as np
from sympy import primerange

def Ltab(N):
    L = [1]*(N+1)
    for i in range(1, N+1): L[i] = lcm(L[i-1], i)
    return L

def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v

def A1(N, M):
    """For every prime p <= N+M and m in 2..M, n in 0..N compare v_p."""
    L = Ltab(N+M)
    bad, cases = [], 0
    for p in primerange(2, N+M+1):
        s = np.zeros(N+1, dtype=np.int64)
        for k in range(1, N+1): s[k] = s[k//p] + k % p
        f = s.copy()                 # f[n] = max digit-sum total with 1 part
        for m in range(2, M+1):
            g = np.full(N+1, -10**9, dtype=np.int64)
            for k in range(N+1):     # max-plus convolution f (*) s
                g[k:] = np.maximum(g[k:], f[:N+1-k] + s[k])
            f = g
            for n in range(N+1):
                lhs = (int(f[n]) - int(s[n])) // (p-1)
                rhs = sum(vp(L[(n+m-1)//j], p) for j in range(1, m)) - sum(vp(n+j, p) for j in range(1, m))
                cases += 1
                if lhs != rhs: bad.append((n, m, p, lhs, rhs))
    return cases, bad

def PP(a, b, c):
    x = 1
    for t in range(c): x *= comb(a+b+t, a)
    for t in range(1, c): x //= comb(a+t, t)
    return x

def A2(N, C):
    L = Ltab(N+2*C); bad, cases = [], 0
    for c in range(1, C+1):
        H = 1
        for i in range(c): H *= factorial(i)
        for n in range(N+1):
            lhs = reduce(lcm, (PP(a, n-a, c) for a in range(n+1)))
            num = H*H
            for j in range(c, 2*c): num *= L[n+j]
            den = 1
            for i in range(1, c+1):
                for j in range(1, c+1): den *= n+i+j-1
            cases += 1
            if num % den or lhs != num//den: bad.append((n, c))
    return cases, bad

def A3(N, C):
    L = Ltab(N+C+1); bad, cases = [], 0
    for c in range(1, C+1):
        for n in range(N+1):
            lhs = 1
            for k in range(n+1):
                x = 1
                for t in range(c): x *= comb(n+t, k)
                lhs = lcm(lhs, x)
            rhs = 1
            for t in range(1, c+1): rhs *= L[n+t]//(n+t)
            cases += 1
            if lhs != rhs: bad.append((n, c))
    return cases, bad

if __name__ == '__main__':
    which, N, M = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    cases, bad = {'A1': A1, 'A2': A2, 'A3': A3}[which](N, M)
    print(which, f'N={N} M/C={M}', 'cases', cases, 'failures', len(bad), bad[:20])
