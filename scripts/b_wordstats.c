/* Area B: statistics of all binary words of length n.
 * Usage: b_wordstats n out.bin   -> writes 2^n rows of NSTAT uint16 (row index = word bits, w[i] = bit i)
 * Factor properties are precomputed in a table indexed by (length, value) for every word of length <= n.
 * Value convention inside the table: bit i of value = letter i of the factor.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

enum { D, P, S, LY, UB, CL, PV, PM, AP, RS, MAW, LRF, SAW, CFL, RUNS, PER, BORD, INV, MAJ, DES, ONES,
       ROT, LPF, PALOCC, PL, LZ, BLOCKS, LPS, SQOCC, PRIMSQ, LUB, UNI, BS, LSQ, NSTAT };
const char *NAMES[NSTAT] = {"D","P","S","LY","UB","CL","PV","PM","AP","RS","MAW","LRF","SAW","CFL","RUNS","PER",
  "BORD","INV","MAJ","DES","ONES","ROT","LPF","PALOCC","PL","LZ","BLOCKS","LPS","SQOCC","PRIMSQ","LUB","UNI","BS","LSQ"};

/* property bits per factor */
#define F_PAL 1
#define F_SQ 2
#define F_LYN 4
#define F_UNB 8
#define F_CLO 16
#define F_PRIV 32
#define F_PRIM 64
#define F_APAL 128
static uint8_t *prop[32];
static int NMAX;

static int getb(uint32_t v, int i) { return (v >> i) & 1; }

static void fail_func(const int *w, int n, int *f) { /* f[i] = length of longest proper border of w[0..i] */
  f[0] = 0;
  for (int i = 1, k = 0; i < n; i++) {
    while (k > 0 && w[i] != w[k]) k = f[k-1];
    if (w[i] == w[k]) k++;
    f[i] = k;
  }
}
static int count_occ(const int *w, int n, const int *u, int m) {
  int c = 0;
  for (int i = 0; i + m <= n; i++) { int ok = 1; for (int j = 0; j < m && ok; j++) ok = w[i+j] == u[j]; c += ok; }
  return c;
}

static void build_tables(void) {
  int w[32], f[32];
  for (int L = 1; L <= NMAX; L++) {
    prop[L] = calloc((size_t)1 << L, 1);
    for (uint32_t v = 0; v < (1u << L); v++) {
      for (int i = 0; i < L; i++) w[i] = getb(v, i);
      uint8_t pr = 0;
      int pal = 1; for (int i = 0; i < L/2; i++) if (w[i] != w[L-1-i]) pal = 0;
      if (pal) pr |= F_PAL;
      int apal = 1; for (int i = 0; i < L; i++) if (w[i] == w[L-1-i]) apal = 0;
      if (apal) pr |= F_APAL;
      if (L % 2 == 0) { int sq = 1; for (int i = 0; i < L/2; i++) if (w[i] != w[i+L/2]) sq = 0; if (sq) pr |= F_SQ; }
      fail_func(w, L, f);
      int per = L - f[L-1];
      int prim = !(L % per == 0 && per < L);
      if (prim) pr |= F_PRIM;
      if (f[L-1] == 0) pr |= F_UNB;
      /* Lyndon: strictly smaller than all proper suffixes (0 < 1) */
      int lyn = 1;
      for (int s = 1; s < L && lyn; s++) { /* compare suffix w[s..] with w */
        int j = 0; while (s + j < L && w[s+j] == w[j]) j++;
        if (s + j == L) lyn = 0;            /* suffix is a prefix -> not smaller... suffix < w, so not Lyndon */
        else if (w[s+j] < w[j]) lyn = 0;
      }
      if (lyn) pr |= F_LYN;
      /* closed: L<=1 or longest border (nonempty) occurs exactly twice */
      int b = f[L-1];
      if (L <= 1 || (b > 0 && count_occ(w, L, w, b) == 2)) pr |= F_CLO;
      /* privileged: L<=1 or longest privileged border occurs exactly twice (proof in candidate notes) */
      if (L <= 1) pr |= F_PRIV;
      else {
        int bb = f[L-1];
        while (bb > 0) {
          uint32_t pv = v & ((1u << bb) - 1);
          if (prop[bb][pv] & F_PRIV) break;
          bb = f[bb-1];
        }
        if (bb > 0 && count_occ(w, L, w, bb) == 2) pr |= F_PRIV;
      }
      prop[L][v] = pr;
    }
  }
}

static uint32_t *stamp[33]; static uint32_t STAMP = 0;
static uint16_t *occ[33];

int main(int argc, char **argv) {
  int n = atoi(argv[1]); NMAX = n;
  build_tables();
  for (int L = 0; L <= n; L++) { stamp[L] = calloc((size_t)1 << L, 4); occ[L] = calloc((size_t)1 << L, 2); }
  int summary = argc > 3;   /* summary mode: no rows, print per-stat max/#argmax/min/#argmin/sum + identity checks */
  FILE *out = summary ? NULL : fopen(argv[2], "wb");
  uint16_t smax[NSTAT], smin[NSTAT]; uint64_t cmax[NSTAT], cmin[NSTAT], ssum[NSTAT]; uint64_t bad_pv = 0, bad_maw = 0;
  for (int k = 0; k < NSTAT; k++) { smax[k] = 0; smin[k] = 65535; cmax[k] = cmin[k] = ssum[k] = 0; }
  uint16_t st[NSTAT];
  int w[32], f[32];
  uint32_t facs[33][34]; int nf[33];
  int ispal[32][33];
  for (uint64_t word = 0; word < (1ull << n); word++) {
    STAMP++;
    memset(st, 0, sizeof st);
    for (int i = 0; i < n; i++) w[i] = (word >> i) & 1;
    /* distinct factors by length */
    for (int L = 0; L <= n; L++) {
      nf[L] = 0;
      for (int i = 0; i + L <= n; i++) {
        uint32_t v = (uint32_t)((word >> i) & ((L == 32) ? 0xffffffffu : ((1u << L) - 1)));
        if (stamp[L][v] != STAMP) { stamp[L][v] = STAMP; occ[L][v] = 0; facs[L][nf[L]++] = v; }
        occ[L][v]++;
      }
    }
    int lrf = 0, saw = 0;
    for (int L = 1; L <= n; L++) {
      st[D] += nf[L];
      if (nf[L] < n - L + 1) lrf = L;
      if (!saw && nf[L] < (1 << L)) saw = L;
      for (int k = 0; k < nf[L]; k++) {
        uint32_t v = facs[L][k]; uint8_t pr = prop[L][v];
        if (pr & F_PAL) st[P]++;
        if (pr & F_SQ) { st[S]++; if (prop[L/2][v & ((1u << (L/2)) - 1)] & F_PRIM) st[PRIMSQ]++; if (L > st[LSQ]) st[LSQ] = L; }
        if (pr & F_LYN) st[LY]++;
        if (pr & F_UNB) { st[UB]++; if (L > st[LUB]) st[LUB] = L; }
        if (pr & F_CLO) st[CL]++;
        if (pr & F_PRIV) st[PV]++;
        if (pr & F_PRIM) st[PM]++;
        if (pr & F_APAL) st[AP]++;
        if (occ[L][v] == 1) st[UNI]++;
      }
    }
    if (!saw) saw = n + 1;
    st[LRF] = lrf; st[SAW] = saw;
    /* right special / bispecial (including the empty factor) */
    for (int L = 0; L < n; L++)
      for (int k = 0; k < nf[L]; k++) {
        uint32_t v = facs[L][k];
        int r0 = stamp[L+1][v] == STAMP, r1 = stamp[L+1][v | (1u << L)] == STAMP;
        int l0 = stamp[L+1][v << 1] == STAMP, l1 = stamp[L+1][(v << 1) | 1] == STAMP;
        if (r0 && r1) { st[RS]++; if (l0 && l1) st[BS]++; }
      }
    /* minimal absent words: letters absent, and a u b absent with a u, u b present */
    for (int a = 0; a < 2; a++) if (stamp[1][a] != STAMP) st[MAW]++;
    for (int L = 0; L + 2 <= n + 1; L++)
      for (int k = 0; k < nf[L]; k++) {
        uint32_t u = facs[L][k];
        for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) {
          uint32_t au = a | (u << 1), ub = u | ((uint32_t)b << L), aub = a | (u << 1) | ((uint32_t)b << (L+1));
          if (L + 1 > n) continue;
          if (stamp[L+1][au] == STAMP && stamp[L+1][ub] == STAMP && (L + 2 > n || stamp[L+2][aub] != STAMP)) st[MAW]++;
        }
      }
    /* Lyndon factorization (Duval) */
    { int i = 0, c = 0; while (i < n) { int j = i + 1, k = i; while (j < n && w[k] <= w[j]) { if (w[k] < w[j]) k = i; else k++; j++; }
        while (i <= k) { i += j - k; c++; } } st[CFL] = c; }
    /* runs */
    { int seen_s[512], seen_e[512], ns = 0;
      for (int p = 1; 2*p <= n; p++) {
        int i = 0;
        while (i + p < n) {
          if (w[i] != w[i+p]) { i++; continue; }
          int s = i; while (i + p < n && w[i] == w[i+p]) i++;
          if (i - s >= p) { int e = i + p, dup = 0;
            for (int t = 0; t < ns; t++) if (seen_s[t] == s && seen_e[t] == e) dup = 1;
            if (!dup) { seen_s[ns] = s; seen_e[ns] = e; ns++; } }
        }
      }
      st[RUNS] = ns; }
    fail_func(w, n, f);
    st[PER] = n - f[n-1];
    { int c = 0, b = f[n-1]; while (b > 0) { c++; b = f[b-1]; } st[BORD] = c; }
    { int ones = 0, inv = 0, maj = 0, des = 0, blocks = 1;
      for (int i = 0; i < n; i++) { if (w[i]) ones++; else inv += ones; }
      for (int i = 0; i + 1 < n; i++) { if (w[i] > w[i+1]) { des++; maj += i + 1; } if (w[i] != w[i+1]) blocks++; }
      st[ONES] = ones; st[INV] = inv; st[MAJ] = maj; st[DES] = des; st[BLOCKS] = blocks; }
    { uint64_t mask = (1ull << n) - 1; int r = 0; for (int s = 1; s <= n; s++) { uint64_t rot = ((word >> s) | (word << (n - s))) & mask; if (rot == word) { r = s; break; } } st[ROT] = r; }
    /* palindromes table */
    for (int i = 0; i < n; i++) { ispal[i][1] = 1; ispal[i][0] = 1; }
    for (int L = 2; L <= n; L++) for (int i = 0; i + L <= n; i++) ispal[i][L] = (w[i] == w[i+L-1]) && ispal[i+1][L-2];
    { int lpf = 0, occp = 0, lps = 0;
      for (int L = 1; L <= n; L++) for (int i = 0; i + L <= n; i++) if (ispal[i][L]) { occp++; if (L > lpf) lpf = L; if (i + L == n && L > lps) lps = L; }
      st[LPF] = lpf; st[PALOCC] = occp; st[LPS] = lps;
      int dp[33]; dp[0] = 0;
      for (int j = 1; j <= n; j++) { dp[j] = 1000; for (int i = 0; i < j; i++) if (ispal[i][j-i] && dp[i] + 1 < dp[j]) dp[j] = dp[i] + 1; }
      st[PL] = dp[n]; }
    /* square occurrences */
    { int c = 0; for (int L = 1; 2*L <= n; L++) for (int i = 0; i + 2*L <= n; i++) { int ok = 1; for (int j = 0; j < L && ok; j++) ok = w[i+j] == w[i+L+j]; c += ok; } st[SQOCC] = c; }
    /* LZ factorization (self-referential, longest previous factor; fresh letter = 1 phrase) */
    { int i = 0, c = 0;
      while (i < n) { int best = 0;
        for (int s = 0; s < i; s++) { int l = 0; while (i + l < n && w[s+l] == w[i+l]) l++; if (l > best) best = l; }
        i += best > 0 ? best : 1; c++; }
      st[LZ] = c; }
    if (!summary) fwrite(st, sizeof(uint16_t), NSTAT, out);
    else {
      for (int k = 0; k < NSTAT; k++) {
        ssum[k] += st[k];
        if (st[k] > smax[k]) { smax[k] = st[k]; cmax[k] = 0; } if (st[k] == smax[k]) cmax[k]++;
        if (st[k] < smin[k]) { smin[k] = st[k]; cmin[k] = 0; } if (st[k] == smin[k]) cmin[k]++;
      }
      if (st[PV] != n) bad_pv++;
      if (st[MAW] != st[BS] + 2) bad_maw++;
    }
  }
  if (out) fclose(out);
  if (summary) {
    printf("n=%d words=%llu  PV!=n: %llu  MAW!=BS+2: %llu\n", n, (unsigned long long)(1ull << n), (unsigned long long)bad_pv, (unsigned long long)bad_maw);
    for (int k = 0; k < NSTAT; k++) printf("%s max %u #argmax %llu min %u #argmin %llu sum %llu\n", NAMES[k], smax[k], (unsigned long long)cmax[k], smin[k], (unsigned long long)cmin[k], (unsigned long long)ssum[k]);
  }
  FILE *nm = fopen("b_names.txt", "w"); for (int k = 0; k < NSTAT; k++) fprintf(nm, "%s\n", NAMES[k]); fclose(nm);
  return 0;
}
