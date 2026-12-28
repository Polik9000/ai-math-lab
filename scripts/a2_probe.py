"""A2 per-level probe. PP(a,n-a,c) = prod_{k<c} C(n+2k,a+k) / prod_{k<c} C(n+2k,k).
Level q=p^j: M_q = max_a #{k<c: (a+k)%q > (n+2k)%q}, D_q = #{k<c: k%q > (n+2k)%q},
R_q = 2 sum_{k<c} floor(k/q) + #{t in [c,2c-1]: n+t >= q} - #{(i,i') in [1,c]^2: q | n+i+i'-1}."""
import sys
from sympy import primerange
N, C = int(sys.argv[1]), int(sys.argv[2])
lvl_bad = 0; lvl = 0; sim_bad = 0; sims = 0; ex = []
for c in range(1, C+1):
    for n in range(max(0, c-2), N+1):
        for p in primerange(2, n+2*c+1):
            q = p; per = []
            while q <= n+2*c:
                cnt = [sum((a+k) % q > (n+2*k) % q for k in range(c)) for a in range(n+1)]
                M = max(cnt); D = sum(k % q > (n+2*k) % q for k in range(c))
                R = 2*sum(k//q for k in range(c)) + sum(n+t >= q for t in range(c, 2*c)) \
                    - sum((n+i+i2-1) % q == 0 for i in range(1, c+1) for i2 in range(1, c+1))
                lvl += 1
                if M - D != R: lvl_bad += 1; ex.append((n, c, p, q, M-D, R))
                per.append((cnt, M)); q *= p
            sims += 1
            if per and not any(all(cnt[a] == M for cnt, M in per) for a in range(n+1)): sim_bad += 1
print('levels', lvl, 'per-level mismatches', lvl_bad, ex[:10])
print('(n,c,p) triples', sims, 'without simultaneous maximizer', sim_bad)
