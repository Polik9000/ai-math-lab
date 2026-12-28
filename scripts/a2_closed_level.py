"""A2 step (i): check the closed form of the per-level maximum
   max_a V_q(a) = (nu+gamma-q)_+ - min(A, B-gamma)
against brute force and against R_q, for all n,c and q (q need not be a prime power here)."""
import sys
N, C, Q = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
pos = lambda x: max(0, x)
def h(x, q): return sum(y // q for y in range(x))
bad_cf = bad_r = tot = 0
for q in range(2, Q+1):
    H = [h(x, q) for x in range(N+2*C+2)]
    for c in range(1, C+1):
        al, ga = divmod(c, q)
        for n in range(0, N+1):
            brute = max(H[a]+H[n-a]+H[c]+H[n+c]-H[n]-H[a+c]-H[n-a+c] for a in range(n+1))
            nu = n % q
            A = pos(nu+2*ga-2*q)
            B = pos(nu+2*ga-q) if (n >= q and nu <= q-2) else 10**9
            cf = pos(nu+ga-q) - min(A, B-ga)
            R = 2*H[c]*0 + 2*sum(k//q for k in range(c)) + sum(n+t >= q for t in range(c, 2*c)) \
                - sum((n+i+j-1) % q == 0 for i in range(1, c+1) for j in range(1, c+1))
            tot += 1; bad_cf += cf != brute
            if n >= c-2: bad_r += R != brute
print(f'cases {tot}: closed form != brute: {bad_cf}; (n>=c-2) R_q != brute: {bad_r}')
