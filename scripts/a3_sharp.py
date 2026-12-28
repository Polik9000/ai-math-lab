"""A3 sharpness: for c = 2^r + 2 and n = 2^(r+1) - 2 = 2c - 6 the identity fails (p = 2)."""
from math import comb, lcm
for r in range(0, 8):
    c = 2**r + 2; n = 2*c - 6
    v = lambda x: (x & -x).bit_length() - 1
    def vC(N, k): return v(comb(N, k)) if comb(N, k) else 0
    lhs = max(sum(vC(n+t, k) for t in range(c)) for k in range(n+1))
    rhs = sum((n+t).bit_length() - 1 - v(n+t) for t in range(1, c+1))  # v2(L(x)/x)
    print(f'r={r} c={c} n={n}: v2(lcm)={lhs}, v2(formula)={rhs}, {"FAILS" if lhs != rhs else "holds"}')
