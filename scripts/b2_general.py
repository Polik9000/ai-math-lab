"""B2 general form: for every word w over an alphabet of size sigma (all sigma letters allowed),
   #MAW(w) = sigma + sum_{u factor (incl. empty), |L(u)|>=2, |R(u)|>=2} (|L(u)|-1)(|R(u)|-1),
where L(u) = {a : au is a factor}, R(u) = {b : ub is a factor}. Exhaustive check.
Usage: python b2_general.py sigma nmax"""
import sys, itertools
sig, NM = int(sys.argv[1]), int(sys.argv[2])
A = ''.join('abcdefgh'[:sig])
tot = bad = 0
for n in range(1, NM+1):
    for w in itertools.product(A, repeat=n):
        w = ''.join(w)
        F = {w[i:j] for i in range(n) for j in range(i, n+1)}           # includes ''
        maw = sum(1 for a in A if a not in F)
        rhs = sig
        for u in F:
            L = [a for a in A if a+u in F]; R = [b for b in A if u+b in F]
            for a in L:
                for b in R:
                    if a+u+b not in F: maw += 1
            if len(L) >= 2 and len(R) >= 2: rhs += (len(L)-1)*(len(R)-1)
        tot += 1; bad += maw != rhs
print(f'sigma={sig}, n<={NM}: words {tot}, failures {bad}')
