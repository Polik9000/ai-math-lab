"""Area C: counting invariants of connected graphs (nauty geng), vectorized over vertex subsets.
mindom uses the private-neighbour criterion: D dominating and every v in D has u in N[v] with |N[u] & D| = 1.
Usage: python c_graphs.py GENG nmin nmax out.npz [res/mod]"""
import sys, subprocess, numpy as np, networkx as nx
NAMES = ['n', 'm', 'indep', 'dom', 'tdom', 'mis', 'mindom', 'mintdom', 'gamma', 'gamma_t', 'alpha', 'mindeg', 'corona']
def popcnt(x):
    c = np.zeros_like(x)
    while True:
        nz = x != 0
        if not nz.any(): return c
        c += nz; x = x & (x - 1)
def counts(n, adj):
    S = np.arange(1 << n, dtype=np.int64); full = (1 << n) - 1
    closed = [adj[i] | (1 << i) for i in range(n)]
    cN = [popcnt(S & closed[i]) for i in range(n)]
    oN = [popcnt(S & adj[i]) for i in range(n)]
    bit = [(S >> i) & 1 for i in range(n)]
    dom = np.ones(len(S), bool); tdom = np.ones(len(S), bool); indep = np.ones(len(S), bool)
    for i in range(n):
        dom &= cN[i] > 0; tdom &= oN[i] > 0; indep &= ~((bit[i] == 1) & (oN[i] > 0))
    mind = dom.copy(); mint = tdom.copy()
    for v in range(n):
        priv = np.zeros(len(S), bool); tpriv = np.zeros(len(S), bool)
        for u in range(n):
            if (closed[v] >> u) & 1: priv |= cN[u] == 1
            if (adj[v] >> u) & 1: tpriv |= oN[u] == 1
        mind &= ~((bit[v] == 1) & ~priv); mint &= ~((bit[v] == 1) & ~tpriv)
    size = popcnt(S)
    return dict(indep=int(indep.sum()), dom=int(dom.sum()), tdom=int(tdom.sum()), mis=int((indep & dom).sum()),
                mindom=int(mind.sum()), mintdom=int(mint.sum()), gamma=int(size[dom].min()),
                gamma_t=int(size[tdom].min()) if tdom.any() else -1, alpha=int(size[indep].max()))
def is_corona(G):
    n = G.number_of_nodes()
    if n % 2: return 0
    leaves = [v for v in G if G.degree(v) == 1]
    if len(leaves) != n // 2: return 0
    sup = {next(iter(G[v])) for v in leaves}
    return int(len(sup) == n // 2 and not (sup & set(leaves)))
if __name__ == '__main__':
    geng, n0, n1, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    extra = sys.argv[5:] if len(sys.argv) > 5 else []
    rows, g6 = [], []
    for n in range(n0, n1+1):
        for line in subprocess.run([geng, '-cq', str(n)] + extra, capture_output=True, text=True).stdout.split():
            G = nx.from_graph6_bytes(line.encode()); idx = {v: i for i, v in enumerate(G)}
            adj = [0]*n
            for u, v in G.edges(): adj[idx[u]] |= 1 << idx[v]; adj[idx[v]] |= 1 << idx[u]
            c = counts(n, adj); c.update(n=n, m=G.number_of_edges(), mindeg=min(d for _, d in G.degree()), corona=is_corona(G))
            rows.append([c[k] for k in NAMES]); g6.append(line)
    np.savez(out, X=np.array(rows, dtype=np.int64), names=np.array(NAMES), g6=np.array(g6)); print('graphs', len(rows))
