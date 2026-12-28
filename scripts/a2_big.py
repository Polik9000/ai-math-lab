import sys, a_verify as V
from math import lcm, factorial
from functools import reduce
c, N = int(sys.argv[1]), int(sys.argv[2])
L = V.Ltab(N+2*c); H = 1
for i in range(c): H *= factorial(i)
bad = []
for n in range(N+1):
    lhs = reduce(lcm, (V.PP(a, n-a, c) for a in range(n+1)))
    num = H*H
    for j in range(c, 2*c): num *= L[n+j]
    den = 1
    for i in range(1, c+1):
        for j in range(1, c+1): den *= n+i+j-1
    if num % den or lhs != num//den: bad.append(n)
print(f'c={c} n<= {N}: failures at n =', bad)
