/* Area D: numerical semigroups, all of genus <= maxg (maxg <= 31), via the semigroup tree
 * (children of S: remove a minimal generator x > F(S)).
 * A semigroup is stored as a 64-bit gap mask (bit x set iff x is a gap); F <= 2g-1 <= 61,
 * so every x >= 64 is an element.
 * Usage:
 *   d_semigroups maxg rows out.bin   write one record of NS uint16 statistics per semigroup
 *   d_semigroups maxg summary        print n_g and, per genus, the max/min of each statistic
 * Statistics (index: name):
 *   0 G genus, 1 F Frobenius number (-1 for N stored as 0), 2 M multiplicity, 3 E embedding dimension,
 *   4 T type (number of pseudo-Frobenius numbers), 5 SG special gaps (PF with 2x in S),
 *   6 FG fundamental gaps (gaps x with 2x, 3x in S), 7 CH children (generators > F),
 *   8 L = c - g (elements below the conductor, 0 included), 9 Q = ceil(c/m),
 *   10 W Weierstrass weight (sum of gaps - g(g+1)/2), 11 GS gaps that are a sum of two gaps,
 *   12 GB generators below c, 13 HG gaps x with 2x > F, 14 LB elements of S in [c-m, c),
 *   15 G2 gaps in (m, 2m), 16 ARF Arf property (0/1), 17 SYM symmetric (0/1),
 *   18 PS pseudo-symmetric (0/1), 19 MED e == m (0/1), 20 SS elements of S in [1, F] that are sums
 *   of two gaps, 21 IR gaps x with F - x a gap (= 2g - c, sanity check), 22 DG gaps x with x < m or
 *   x - m a gap (= g, sanity check)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

enum { G, F, M, E, T, SG, FG, CH, L, Q, W, GS, GB, HG, LB, G2, ARF, SYM, PS, MED, SS, IR, DG, NS };
static const char *NAMES[NS] = {"G","F","M","E","T","SG","FG","CH","L","Q","W","GS","GB","HG","LB","G2","ARF","SYM","PS","MED","SS","IR","DG"};

static inline int in(uint64_t gaps, int x) { return x >= 0 && (x >= 64 || !((gaps >> x) & 1)); }

static int maxg;
static FILE *out;
static unsigned long long ng[64];
static int mx[64][NS], mn[64][NS];

static void stats(uint64_t gaps, int *s, int *gens, int *ngens) {
  int g = __builtin_popcountll(gaps);
  int Fr = gaps ? 63 - __builtin_clzll(gaps) : -1;
  int c = Fr + 1;
  int m = 1; while (!in(gaps, m)) m++;
  /* minimal generators: elements in [m, c+m) not sum of two nonzero elements */
  int ne = 0;
  int ub = c + m - 1 < m ? m : c + m - 1;
  for (int x = m; x <= ub; x++) {
    if (!in(gaps, x)) continue;
    int red = 0;
    for (int a = m; a <= x - a && !red; a++) if (in(gaps, a) && in(gaps, x - a)) red = 1;
    if (!red) gens[ne++] = x;
  }
  *ngens = ne;
  int t = 0, sg = 0, fg = 0, gs = 0, hg = 0, ss = 0, ir = 0, dg = 0, w = 0;
  for (int x = 1; x <= Fr; x++) {
    if (in(gaps, x)) {
      for (int a = 1; a <= x - a; a++) if (!in(gaps, a) && !in(gaps, x - a)) { ss++; break; }
      continue;
    }
    w += x;
    int pf = 1;
    for (int s2 = m; s2 <= Fr && pf; s2++) if (in(gaps, s2) && !in(gaps, x + s2)) pf = 0;
    if (pf) { t++; if (in(gaps, 2 * x)) sg++; }
    if (in(gaps, 2 * x) && in(gaps, 3 * x)) fg++;
    for (int a = 1; a <= x - a; a++) if (!in(gaps, a) && !in(gaps, x - a)) { gs++; break; }
    if (2 * x > Fr) hg++;
    if (!in(gaps, Fr - x)) ir++;
    if (x < m || !in(gaps, x - m)) dg++;
  }
  w -= g * (g + 1) / 2;
  int ch = 0, gb = 0;
  for (int i = 0; i < ne; i++) { if (gens[i] > Fr) ch++; if (gens[i] < c) gb++; }
  int lb = 0; for (int x = c - m; x < c; x++) if (x >= 0 && in(gaps, x)) lb++;
  int g2 = 0; for (int x = m + 1; x < 2 * m; x++) if (!in(gaps, x)) g2++;
  /* Arf property, via the known equivalent form: 2x - y in S for all x >= y in S (only x < c matters). */
  int arf = 1;
  for (int x = 0; x < c && arf; x++) if (in(gaps, x))
    for (int y = 0; y <= x && arf; y++) if (in(gaps, y) && !in(gaps, 2 * x - y)) arf = 0;
  s[G] = g; s[F] = Fr < 0 ? 0 : Fr; s[M] = m; s[E] = ne; s[T] = t; s[SG] = sg; s[FG] = fg; s[CH] = ch;
  s[L] = c - g; s[Q] = (c + m - 1) / m; s[W] = w; s[GS] = gs; s[GB] = gb; s[HG] = hg; s[LB] = lb; s[G2] = g2;
  s[ARF] = arf; s[SYM] = (g > 0 && 2 * g == c) || g == 0; s[PS] = (2 * g == c + 1); s[MED] = (ne == m);
  s[SS] = ss; s[IR] = ir; s[DG] = dg;
}

static void visit(uint64_t gaps) {
  int s[NS], gens[128], ne;
  stats(gaps, s, gens, &ne);
  int g = s[G];
  ng[g]++;
  for (int i = 0; i < NS; i++) {
    if (ng[g] == 1 || s[i] > mx[g][i]) mx[g][i] = s[i];
    if (ng[g] == 1 || s[i] < mn[g][i]) mn[g][i] = s[i];
  }
  if (out) { uint16_t r[NS]; for (int i = 0; i < NS; i++) r[i] = (uint16_t)s[i]; fwrite(r, sizeof r, 1, out); }
  if (g == maxg) return;
  int Fr = gaps ? 63 - __builtin_clzll(gaps) : -1;
  for (int i = 0; i < ne; i++) if (gens[i] > Fr) visit(gaps | (1ULL << gens[i]));
}

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: %s maxg rows out.bin | summary\n", argv[0]); return 1; }
  maxg = atoi(argv[1]);
  if (maxg > 31) { fprintf(stderr, "maxg <= 31\n"); return 1; }
  if (!strcmp(argv[2], "rows")) { out = fopen(argv[3], "wb"); if (!out) return 1; }
  visit(0);
  if (out) fclose(out);
  FILE *nf = fopen("d_names.txt", "w"); if (nf) { for (int i = 0; i < NS; i++) fprintf(nf, "%s\n", NAMES[i]); fclose(nf); }
  for (int g = 0; g <= maxg; g++) {
    printf("g=%d n_g=%llu", g, ng[g]);
    if (!strcmp(argv[2], "summary")) for (int i = 0; i < NS; i++) printf(" %s:%d..%d", NAMES[i], mn[g][i], mx[g][i]);
    printf("\n");
  }
  return 0;
}
