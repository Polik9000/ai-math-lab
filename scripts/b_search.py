"""Area B search over all binary words, n in [N0, N1] (discovery).
 (1) equidistributed pairs of statistics (also refined jointly with ONES), with trivial ones
     (explained by reversal / complement / reverse-complement pointwise) flagged;
 (2) affine pointwise identities s = t + const and two-sided bounds of s - t, s + t - n that are constant in n;
 (3) for each stat: max over words, number of maximizers, sum over all words (for OEIS lookup).
Usage: python b_search.py N0 N1"""
import sys, numpy as np, itertools
N0, N1 = int(sys.argv[1]), int(sys.argv[2])
names = open('b_names.txt').read().split(); K = len(names)
data = {n: np.fromfile(f'../results/raw/w{n}.bin', dtype=np.uint16).reshape(1 << n, K).astype(np.int64) for n in range(N0, N1+1)}
def perm(n, kind):
    x = np.arange(1 << n); r = np.zeros_like(x)
    if kind == 'rev':
        for i in range(n): r |= ((x >> i) & 1) << (n-1-i)
        return r
    if kind == 'comp': return x ^ ((1 << n) - 1)
    return perm(n, 'rev') ^ ((1 << n) - 1)
perms = {n: {k: perm(n, k) for k in ('rev', 'comp', 'rc')} for n in data}
def hist(v): return np.bincount(v, minlength=600)
print('== (1) equidistributed pairs (all n in range) ==')
for i, j in itertools.combinations(range(K), 2):
    if all(np.array_equal(hist(data[n][:, i]), hist(data[n][:, j])) for n in data):
        pointwise = any(all(np.array_equal(data[n][:, i], data[n][perms[n][k], j]) for n in data) for k in ('rev', 'comp', 'rc')) \
            or all(np.array_equal(data[n][:, i], data[n][:, j]) for n in data)
        o = names.index('ONES')
        refined = all(np.array_equal(hist(data[n][:, i]*64 + data[n][:, o]), hist(data[n][:, j]*64 + data[n][:, o])) for n in data)
        print(f'  {names[i]} ~ {names[j]}  refined_by_ONES={refined}  trivial(pointwise via symmetry)={pointwise}')
print('== (2) pointwise relations constant in n ==')
for i, j in itertools.permutations(range(K), 2):
    d = [(data[n][:, i] - data[n][:, j]) for n in data]
    lo = {int(x.min()) for x in d}; hi = {int(x.max()) for x in d}
    if len(lo) == 1 and len(hi) == 1 and i < j: print(f'  {names[i]} - {names[j]} in [{lo.pop()}, {hi.pop()}]')
for i, j in itertools.combinations(range(K), 2):
    d = [(data[n][:, i] + data[n][:, j] - n) for n in data]
    hi = {int(x.max()) for x in d}; lo = {int(x.min()) for x in d}
    if len(hi) == 1: print(f'  {names[i]} + {names[j]} <= n + {hi.pop()}' + (f'  and >= n + {lo.pop()}' if len(lo) == 1 else ''))
for i in range(K):
    d = [(data[n][:, i] - n) for n in data]; hi = {int(x.max()) for x in d}; lo = {int(x.min()) for x in d}
    if len(hi) == 1 or len(lo) == 1: print(f'  {names[i]} - n: max {sorted(hi)} min {sorted(lo)}')
print('== (3) per-stat sequences ==')
for i in range(K):
    mx = [int(data[n][:, i].max()) for n in data]; cnt = [int((data[n][:, i] == m).sum()) for n, m in zip(data, mx)]
    mn = [int(data[n][:, i].min()) for n in data]; cmn = [int((data[n][:, i] == m).sum()) for n, m in zip(data, mn)]
    sm = [int(data[n][:, i].sum()) for n in data]
    print(f'  {names[i]}: max {mx}\n      #argmax {cnt}\n      min {mn} #argmin {cmn}\n      sum {sm}')
