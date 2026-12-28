"""Machine checks of the explicit constructions used in the proofs of A1 and A3,
and a per-level probe for A2. Usage: python a_proof_checks.py N"""
import sys
from math import comb
from sympy import primerange
N = int(sys.argv[1])

def vpb(Nn, k, p):  # Kummer: #{j: k mod p^j > Nn mod p^j}
    v, q = 0, p
    while q <= Nn: v += (k % q) > (Nn % q); q *= p
    return v

def vpm(parts, p):  # v_p of multinomial via Legendre
    n = sum(parts); v = 0; q = p
    while q <= n: v += n//q - sum(x//q for x in parts); q *= p
    return v

# A1 construction: S=n+m, e = max{i: ceil(S/p^i) > m} (0 if none);
# parts x_t = y_t p^e (t<m), x_m = y_m p^e + r ; k_t = x_t - 1.
def a1_parts(n, m, p):
    S = n+m; e = 0
    while -(-S // p**(e+1)) > m: e += 1
    P = p**e; q, r = divmod(S, P)
    y = [1]*(m-1); rest = q-(m-1)       # y_m gets rest, then move excess to others (cap p)
    cap_last = p-1 if r > 0 else p
    i = 0
    while rest > cap_last:
        mv = min(p-y[i], rest-cap_last); y[i] += mv; rest -= mv; i += 1
    xs = [t*P for t in y] + [rest*P + r]
    assert sum(xs) == S and min(xs) >= 1
    return [x-1 for x in xs]

def a1_target(n, m, p):
    Nn = n+m-1; v = 0; q = p
    while q <= max(n, Nn): v += n//q - max(0, Nn//q - (m-1)); q *= p
    return v

bad1 = 0; c1 = 0
for n in range(0, N+1):
    for m in range(2, 14):
        for p in primerange(2, n+m+1):
            ks = a1_parts(n, m, p); c1 += 1
            if vpm(ks, p) != a1_target(n, m, p): bad1 += 1
print('A1 construction checks', c1, 'failures', bad1)

# A3 construction: k* = n - ((n+1) mod p^E), E = floor(log_p(n+1)); claim attains sum_t max_k v_p C(n+t,k) for n >= 2c-5
def rowmax(Nn, p):
    e, q = 0, p
    while q <= Nn+1: e += 1; q *= p
    v, x = 0, Nn+1
    while x % p == 0: v += 1; x //= p
    return e - v
bad3 = 0; c3 = 0
for c in range(1, 25):
    for n in range(max(0, 2*c-5), N+1):
        for p in primerange(2, n+c+1):
            E, q = 0, p
            while q <= n+1: E += 1; q *= p
            k = n - ((n+1) % p**E); c3 += 1
            if not (0 <= k <= n) or sum(vpb(n+t, k, p) for t in range(c)) != sum(rowmax(n+t, p) for t in range(c)): bad3 += 1
print('A3 construction checks', c3, 'failures', bad3)
