"""Revision of B2: try to refute  MAW(w) = sigma + sum_{u bispecial} (|L(u)|-1)(|R(u)|-1).
Independent of the proof: both sides are computed from the suffix automaton (SAM) of w, using
 - MAW count = #{(p, a): delta(p, a) undefined and (p = initial or delta(link(p), a) defined)}
   (algorithm MF-trie of Crochemore-Mignosi-Restivo 1998, HAL hal-00619990, Thm 8 / Cor 9: one MAW per such arc),
 - for the longest word u of a state q: |R(u)| = out-degree of q, |L(u)| = number of suffix-link children of q;
   shorter words of q have exactly one left extension and contribute 0.
Both are cross-checked against brute force from the definition (all proper factors) on short words.
Usage: python3 b2_attack.py MODE SEED  (MODE: brute | exhaust | random | struct | climb)"""
import sys, random, itertools
mode, seed = sys.argv[1], int(sys.argv[2]); rnd = random.Random(seed)
def sam(w):
    nxt, link, ln = [{}], [-1], [0]; last = 0
    for ch in w:
        cur = len(nxt); nxt.append({}); link.append(-1); ln.append(ln[last] + 1); p = last
        while p != -1 and ch not in nxt[p]: nxt[p][ch] = cur; p = link[p]
        if p == -1: link[cur] = 0
        else:
            q = nxt[p][ch]
            if ln[p] + 1 == ln[q]: link[cur] = q
            else:
                cl = len(nxt); nxt.append(dict(nxt[q])); link.append(link[q]); ln.append(ln[p] + 1)
                while p != -1 and nxt[p].get(ch) == q: nxt[p][ch] = cl; p = link[p]
                link[q] = cl; link[cur] = cl
        last = cur
    return nxt, link, ln
def sides(w, alphabet):
    nxt, link, ln = sam(w)
    maw = 0
    for p in range(len(nxt)):
        for a in alphabet:
            if a not in nxt[p] and (p == 0 or a in nxt[link[p]]): maw += 1
    children = [0] * len(nxt)
    for p in range(1, len(nxt)): children[link[p]] += 1
    bis = sum((children[q] - 1) * (len(nxt[q]) - 1) for q in range(len(nxt)) if children[q] >= 2 and len(nxt[q]) >= 2)
    nbis = sum(1 for q in range(len(nxt)) if children[q] >= 2 and len(nxt[q]) >= 2)
    return maw, len(alphabet) + bis, nbis
def brute(w, alphabet):
    n = len(w); F = {w[i:j] for i in range(n + 1) for j in range(i, n + 1)}
    maw = 0
    # candidates: every MAW x has x[:-1] in F, so enumerate u+a
    cands = {u + a for u in F for a in alphabet} - F
    for x in cands:
        if all(x[i:j] in F for i in range(len(x) + 1) for j in range(i, len(x) + 1) if (i, j) != (0, len(x))): maw += 1
    bis = 0
    for u in F:
        Lu = sum(1 for a in alphabet if a + u in F); Ru = sum(1 for b in alphabet if u + b in F)
        if Lu >= 2 and Ru >= 2: bis += (Lu - 1) * (Ru - 1)
    return maw, len(alphabet) + bis
AL = 'abcdefghijklmnopqrstuvwxyz'
cnt = 0; fails = 0; maxn = 0
def test(w, s):
    global cnt, fails, maxn
    m, r, _ = sides(w, AL[:s]); cnt += 1; maxn = max(maxn, len(w))
    if m != r:
        fails += 1; print('FAIL', s, w[:80], m, r, flush=True)
    return m
if mode == 'brute':            # SAM-based counts vs brute force from the definition
    bad = 0
    for s in (2, 3, 4):
        for _ in range(1500):
            n = rnd.randrange(1, 40); k = rnd.randrange(1, s + 1)
            w = ''.join(rnd.choice(AL[:k]) for _ in range(n))
            m, r, _ = sides(w, AL[:s]); bm, br = brute(w, AL[:s]); cnt += 1; maxn = max(maxn, n)
            if (m, r) != (bm, br): bad += 1; print('MISMATCH', s, w, (m, r), (bm, br))
            if bm != br: fails += 1; print('FAIL (brute)', s, w, bm, br)
    print('SAM vs brute mismatches:', bad)
elif mode == 'exhaust':        # all words, larger alphabets than before
    for s, nmax in ((3, 12), (4, 9), (5, 7), (6, 6)):
        for n in range(1, nmax + 1):
            for t in itertools.product(AL[:s], repeat=n):
                w = ''.join(t)
                if w[0] != 'a': break          # first letter fixed by symmetry
                test(w, s)
elif mode == 'random':
    for _ in range(3000):
        s = rnd.choice([2, 2, 3, 4, 5, 8, 26]); n = rnd.choice([rnd.randrange(1, 200), rnd.randrange(200, 5000), rnd.randrange(5000, 60000)])
        k = rnd.randrange(1, s + 1)
        if rnd.random() < 0.5: w = ''.join(rnd.choice(AL[:k]) for _ in range(n))
        else:                   # low entropy: biased Markov chain
            ps = [rnd.random() ** 4 for _ in range(k)]; w = ''.join(rnd.choices(AL[:k], ps, k=n))
        test(w, s + rnd.randrange(0, 3))
elif mode == 'struct':         # structured words
    def fib(n):
        a, b = 'a', 'ab'
        while len(b) < n: a, b = b, b + a
        return b[:n]
    def tm(n): return ''.join('ab'[bin(i).count('1') % 2] for i in range(n))
    def sturm(n, al): return ''.join('ab'[int((i + 2) * al) - int((i + 1) * al)] for i in range(n))
    def debruijn(k, m):
        a = [0] * k * m; seq = []
        def db(t, p):
            if t > m:
                if m % p == 0: seq.extend(a[1:p + 1])
            else:
                a[t] = a[t - p]; db(t + 1, p)
                for j in range(a[t - p] + 1, k): a[t] = j; db(t + 1, t)
        db(1, 1); return ''.join(AL[x] for x in seq)
    for n in list(range(1, 300)) + [1000, 5000, 20000, 50000]:
        for w in (fib(n), tm(n), sturm(n, 2 ** 0.5 - 1), sturm(n, 3 ** 0.5 / 7), 'a' * n, 'a' * (n // 2) + 'b' * (n - n // 2),
                  ('ab' * n)[:n], ('aab' * n)[:n], ('abc' * n)[:n], 'a' * (n // 2) + 'b' + 'a' * (n // 2)):
            if w: test(w, 2 if set(w) <= set('ab') else 3); test(w, 4)
    for k, m in ((2, 3), (2, 6), (2, 10), (3, 3), (3, 6), (4, 4), (5, 3)):
        d = debruijn(k, m); test(d, k); test(d + d[:m - 1], k); test(d, k + 2)
    for _ in range(500):          # random perturbations of periodic words
        per = ''.join(rnd.choice('abc') for _ in range(rnd.randrange(1, 8))); n = rnd.randrange(1, 3000)
        w = list((per * (n // len(per) + 1))[:n])
        for _ in range(rnd.randrange(0, 4)): w[rnd.randrange(n)] = rnd.choice('abcd')
        test(''.join(w), 4)
elif mode == 'climb':          # hill climbing towards words with many MAWs (extremal words), identity checked at every step
    for run in range(40):
        s = rnd.choice([2, 3, 4]); n = rnd.randrange(8, 60)
        w = [rnd.choice(AL[:s]) for _ in range(n)]; best = test(''.join(w), s)
        for step in range(400):
            v = w[:]; v[rnd.randrange(n)] = rnd.choice(AL[:s])
            m = test(''.join(v), s)
            if m >= best: w, best = v, m
        print('climb', run, 'sigma', s, 'n', n, 'max MAW found', best, 'ratio', round(best / n, 3), flush=True)
print(f'mode {mode}: {cnt} words, max length {maxn}, failures {fails}')
