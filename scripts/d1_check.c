/* Area D, candidate D1: for every numerical semigroup S of genus g <= maxg check that the gaps
 * which are not a sum of two gaps are exactly {1} (S not symmetric) or {1, F} (S symmetric) when
 * the multiplicity m >= 3, and that no gap is a sum of two gaps when m = 2.
 * Also counts symmetric semigroups per genus (compared with OEIS A158206 by hand).
 * The semigroup tree is split at genus `split`: the node number there modulo `mod` selects the part.
 * Usage: d1_check maxg [res mod split]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef unsigned __int128 u128;
static int maxg, res = 0, mod = 1, split = 0;
static unsigned long long nsplit = 0, ng[64], nsym[64], bad[64], sym_leaf_bad = 0;

static inline int in(uint64_t gaps, int x) { return x >= 64 || !((gaps >> x) & 1); }

static void visit(uint64_t gaps, int g) {
  if (g == split && mod > 1) { if ((nsplit++ % mod) != (unsigned long long)res) return; }
  int F = gaps ? 63 - __builtin_clzll(gaps) : -1;
  int m = 1; while (!in(gaps, m)) m++;
  int sym = gaps && (2 * g == F + 1);
  if (g >= split || mod == 1) {
    ng[g]++; nsym[g] += sym;
    /* gaps that are not a sum of two gaps */
    int ok = 1;
    for (uint64_t T = gaps; T; T &= T - 1) {
      int x = __builtin_ctzll(T), sum = 0;
      for (uint64_t U = gaps & ((1ULL << x) - 1); U && !sum; U &= U - 1) { int a = __builtin_ctzll(U); if (a > x - a) break; if ((gaps >> (x - a)) & 1) sum = 1; }
      int expect_nonsum = (m == 2) || x == 1 || (x == F && sym);
      if (sum == expect_nonsum) ok = 0;
    }
    if (!ok) { bad[g]++; if (bad[g] <= 3) printf("FAIL g=%d gaps=%llx\n", g, (unsigned long long)gaps); }
  }
  if (g == maxg) return;
  /* children: minimal generators x in (F, F+m] */
  int lo = F + 1 > m ? F + 1 : m;
  int nch = 0;
  for (int x = lo; x <= F + m || x == m; x++) {
    if (!in(gaps, x)) continue;
    int red = 0;
    for (int a = m; a <= x - a && !red; a++) if (in(gaps, a) && in(gaps, x - a)) red = 1;
    if (!red) { nch++; visit(gaps | (1ULL << x), g + 1); }
    if (x == m && F + m < m) break;
  }
  if (sym && m >= 3 && nch) sym_leaf_bad++;
}

int main(int argc, char **argv) {
  maxg = atoi(argv[1]);
  if (argc >= 5) { res = atoi(argv[2]); mod = atoi(argv[3]); split = atoi(argv[4]); }
  if (maxg > 31) return 1;
  visit(0, 0);
  unsigned long long tot = 0, totbad = 0;
  for (int g = 0; g <= maxg; g++) {
    if (g < split && mod > 1) continue;
    printf("g=%d n=%llu symmetric=%llu fail=%llu\n", g, ng[g], nsym[g], bad[g]);
    tot += ng[g]; totbad += bad[g];
  }
  printf("total %llu  failures %llu  symmetric-with-children(m>=3, g<maxg) %llu\n", tot, totbad, sym_leaf_bad);
  return 0;
}
