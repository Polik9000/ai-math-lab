"""Machine checks for every step of the A2 proof (candidates/A2-lcm-box-partitions.md).
For each prime p, level q=p^i, n>=max(0,c-2):
  S0  PP(a,b,c) = H(a)H(b)H(c)H(a+b+c)/(H(a+b)H(b+c)H(a+c))  (superfactorial form)
  S1  V_q(a) = (nu-T)_+ - Phi(a)                              (step 3)
  S2  V_q(a) <= C_q := (nu-T)_+ - min(A, B-gamma)  for all a  (step 4)
  S3  a* = n - ((n+c) mod p^E) lies in [0,n] and V_q(a*) = C_q for q | p^E   (step 5)
  S4  C_q = R_q for q <= n+c, and V_q == 0 = R_q for q > n+c                (step 6)
Usage: python a2_proof_checks.py Nmax Cmax"""
import sys
from math import comb, factorial
from sympy import primerange
N, C = int(sys.argv[1]), int(sys.argv[2])
pos = lambda x: max(0, x)
def Hf(x):
    r = 1
    for k in range(x): r *= factorial(k)
    return r
def PP(a, b, c):
    x = 1
    for t in range(c): x *= comb(a+b+t, a)
    for t in range(1, c): x //= comb(a+t, t)
    return x
bad = {k: 0 for k in ('S0', 'S1', 'S2', 'S3', 'S4')}; tot = 0
for a in range(0, 12):
    for b in range(0, 12):
        for c in range(0, 8):
            bad['S0'] += PP(a, b, c) * Hf(a+b)*Hf(b+c)*Hf(a+c) != Hf(a)*Hf(b)*Hf(c)*Hf(a+b+c)
for c in range(1, C+1):
    for n in range(max(0, c-2), N+1):
        for p in primerange(2, n+c+2):
            E = 0
            while p**(E+1) <= n+c: E += 1
            P = p**E; ast = n - ((n+c) % P)
            if not 0 <= ast <= n: bad['S3'] += 1; continue
            q = p
            while q <= p*(n+2*c):
                hh = [0]
                for y in range(n+2*c+2): hh.append(hh[-1] + y//q)
                V = lambda a: hh[a]+hh[n-a]+hh[c]+hh[n+c]-hh[n]-hh[a+c]-hh[n-a+c]
                al, ga = divmod(c, q); T = q-ga; nu = n % q
                A = pos(nu-2*T); B = pos(nu+q-2*T); Cq = pos(nu-T) - min(A, B-ga)
                R = 2*sum(k//q for k in range(c)) + sum(n+t >= q for t in range(c, 2*c)) \
                    - sum((n+i+j-1) % q == 0 for i in range(1, c+1) for j in range(1, c+1))
                for a in range(n+1):
                    ra, rb = a % q, (n-a) % q; ka = int(ra+rb >= q)
                    Phi = -ka*ga + pos(ra-T) + pos(rb-T)
                    bad['S1'] += V(a) != pos(nu-T) - Phi
                    bad['S2'] += V(a) > Cq
                tot += 1
                if q <= n+c:
                    bad['S3'] += V(ast) != Cq
                    bad['S4'] += Cq != R
                else:
                    bad['S4'] += any(V(a) != 0 for a in range(n+1)) or R != 0
                q *= p
print(f'levels checked {tot}; failures per step: {bad}')
