"""Revision of D1 (second run): check every step of the AI proof of D1 separately on concrete semigroups.
Independent of d_semigroups.c / d1_check.c / d2_check.c: plain Python sets, own semigroup-tree enumeration.
Usage: python3 d1_audit.py GMAX"""
import sys
from collections import Counter
GMAX = int(sys.argv[1])

def semigroups(gmax):
    """yield gap sets (frozenset) of all numerical semigroups of genus <= gmax via the semigroup tree."""
    stack = [frozenset()]
    while stack:
        G = stack.pop()
        yield G
        if len(G) == gmax: continue
        F = max(G, default=-1); m = min(set(range(1, F + 3)) - G)
        # minimal generators > F: y in (F, F+m] that are not a sum of two nonzero elements of S
        for y in range(max(F + 1, 1), max(F + m, 1) + 1):  # for N itself (F = -1, m = 1) the only child removes 1
            if not any((a not in G) and (y - a not in G) for a in range(1, y)):
                stack.append(G | {y})

def inS(G, t): return t >= 0 and t not in G
def mingens(G):
    F = max(G, default=-1); m = min(set(range(1, F + 3)) - G)
    return [y for y in range(m, F + m + 1) if inS(G, y) and not any(inS(G, a) and inS(G, y - a) for a in range(1, y))]
def r(G, x): return sum(1 for a in range(1, x) if a in G and (x - a) in G)
def trunc(G, x): return frozenset(t for t in G if t < x) | {x}   # gaps of T = S∩[0,x] ∪ (x,∞) when x is a gap
def is_semigroup(G):
    F = max(G, default=-1)
    return all(not (inS(G, a) and inS(G, b)) or inS(G, a + b) for a in range(F + 1) for b in range(a, F + 1))
def sym(G):
    F = max(G); return all(inS(G, t) != inS(G, F - t) for t in range(F + 1))
def psym(G):
    F = max(G); return F % 2 == 0 and all(inS(G, t) != inS(G, F - t) for t in range(F + 1) if 2 * t != F)
def apery(G, m):
    return [next(s for s in range(i, 10 ** 9, m) if inS(G, s)) for i in range(m)]  # first element of S in each class mod m

fail = Counter(); count = Counter()
def check(name, cond):
    count[name] += 1
    if not cond: fail[name] += 1
for G in semigroups(GMAX):
    if not G: continue
    g = len(G); F = max(G); m = min(set(range(1, F + 3)) - G)
    S_sym, S_psym = sym(G), psym(G)
    # krok 0: r(x) = 2|G∩[1,x)| − (x−1);  x ∉ G+G ⟺ v každé dvojici (t, x−t) je právě jeden prvek S
    for x in G:
        rx = r(G, x)
        check('0: r(x) = 2|G∩[1,x)| − (x−1)', rx == 2 * sum(1 for t in G if t < x) - (x - 1))
        check('0: x∉G+G ⟺ dvojice', (rx == 0) == all(inS(G, t) != inS(G, x - t) for t in range(x + 1)))
        T = trunc(G, x)
        # krok 1 / krok 5: useknutí je pologrupa s F = x; je symetrická (r=0) resp. pseudo-symetrická (r=1, x sudé)
        check('1: useknutí je num. pologrupa', is_semigroup(T) and max(T) == x)
        if rx == 0: check('1: r(x)=0 ⇒ useknutí symetrické', sym(T))
        if rx == 1: check('5: r(x)=1 ⇒ x sudé a useknutí pseudo-symetrické', x % 2 == 0 and psym(T))
        # krok 3: S ⊊ T ⇒ min(T∖S) je minimální generátor T
        if x < F:
            y = min(t for t in G if t > x)
            check('3: min(T∖S) je min. generátor T', y in mingens(T))
    gens = mingens(G)
    # krok 2: symetrická s m ≥ 3 nemá min. generátor > F; max Ap(S,m) = F + m (vždy)
    if S_sym and m >= 3: check('2: symetrická, m≥3 ⇒ žádný generátor > F', all(y <= F for y in gens))
    check('2: max Ap(S,m) = F + m', max(apery(G, m)) == F + m)
    # krok 6: pseudo-symetrická s m ≥ 4: generátor > F jen u {0}∪[m,2m−3]∪[2m−1,∞), a to 2m−1
    if S_psym and m >= 4:
        h = F // 2
        check('6(i): h + s ∈ S pro s ∈ S∖{0}', all(inS(G, h + s) for s in range(1, F + m + 1) if inS(G, s)))
        big = [y for y in gens if y > F]
        Tm = frozenset(range(1, m)) | {2 * m - 2}
        check('6: generátor > F ⟺ T_m, pak jen 2m−1', big == ([2 * m - 1] if G == Tm else []))
    # (a) a (b) samotné
    nonsum = sorted(x for x in G if r(G, x) == 0)
    if m == 2: check('(a) m=2: žádná mezera v G+G', nonsum == sorted(G))
    else: check('(a) m≥3', nonsum == [1] + ([F] if S_sym else []))
    if m >= 4:
        nd = sorted(x for x in G if r(G, x) <= 1)
        exp = [1, 2] + ([F] if (S_sym or S_psym) else [])
        Sm = frozenset(range(1, m)) | {2 * m - 2, 2 * m - 1}
        if G == Sm or G == frozenset({1, 2, 3, 6, 7, 11}): exp = sorted(exp + [2 * m - 2])
        check('(b) m≥4', nd == exp)
    if m == 3 and 4 in G and 4 < F: check('pozn. m=3: 4 je výjimka (b), je-li mezera < F', r(G, 4) <= 1)
# krok 2/6 (iii): ordinární pologrupa {0}∪[m,∞) je symetrická ⟺ m = 2, pseudo-symetrická ⟺ m = 3
for mm in range(2, 40):
    Go = frozenset(range(1, mm))
    check('2(iii): ordinární symetrická ⟺ m=2', sym(Go) == (mm == 2))
    check('6(iii): ordinární pseudo-sym. ⟺ m=3', psym(Go) == (mm == 3))
print(f'všechny numerické pologrupy rodu 1..{GMAX}')
for k in count: print(f'  {k}: {count[k]} případů, selhání {fail[k]}')
