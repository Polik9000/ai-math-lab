/* Area D, candidate D2 (and D1 again, by another formula): for a gap x let
 *   r(x) = #{(a,b) : a, b gaps, a + b = x} = 2 |G ∩ [1,x)| - (x - 1).
 * D1: r(x) = 0  iff  x = 1, or x = F with S symmetric, or m = 2.
 * D2 (m >= 4): r(x) <= 1  iff  x in {1,2}, or x = F with S irreducible, or (S, x) is one of the
 *     exceptions S_m = {0} u [m, 2m-3] u [2m, oo) with x = 2m-2, and S = <4,5> with x = 6.
 * Lemma 5: a pseudo-symmetric T with m >= 4 for which F/2 + m is a minimal generator is
 *     T_m = {0} u [m, 2m-3] u [2m-1, oo).
 * Usage: d2_check maxg   (maxg <= 31) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int maxg;
static unsigned long long ng[64], bad1, bad2, bad5, nexc, nlem5;
static inline int in(uint64_t gaps, int x) { return x >= 64 || !((gaps >> x) & 1); }
static uint64_t range(int a, int b) { uint64_t r = 0; for (int x = a; x <= b; x++) r |= 1ULL << x; return r; }
static void visit(uint64_t gaps, int g) {
  ng[g]++;
  int F = gaps ? 63 - __builtin_clzll(gaps) : -1, m = 1;
  while (!in(gaps, m)) m++;
  int sym = gaps && 2 * g == F + 1, ps = gaps && 2 * g == F + 2;
  uint64_t Sm = m >= 2 ? range(1, m - 1) | (1ULL << (2 * m - 2)) | (1ULL << (2 * m - 1)) : 0; /* gaps of S_m */
  uint64_t S45 = range(1, 3) | (1ULL << 6) | (1ULL << 7) | (1ULL << 11);                    /* gaps of <4,5> */
  for (uint64_t T = gaps; T; T &= T - 1) {
    int x = __builtin_ctzll(T);
    int r = 2 * __builtin_popcountll(gaps & ((1ULL << x) - 1)) - (x - 1);
    int e1 = (x == 1) || (x == F && sym) || m == 2;
    if ((r == 0) != e1) { if (++bad1 <= 3) printf("D1 FAIL g=%d gaps=%llx x=%d\n", g, (unsigned long long)gaps, x); }
    if (m >= 4) {
      int exc = (gaps == Sm && x == 2 * m - 2) || (gaps == S45 && x == 6);
      int e2 = x <= 2 || (x == F && (sym || ps)) || exc;
      nexc += exc;
      if ((r <= 1) != e2) { if (++bad2 <= 3) printf("D2 FAIL g=%d gaps=%llx x=%d r=%d\n", g, (unsigned long long)gaps, x, r); }
    }
  }
  if (g == maxg) return;
  int lo = F + 1 > m ? F + 1 : m, hi = F + m > m ? F + m : m;
  for (int x = lo; x <= hi; x++) {
    if (!in(gaps, x)) continue;
    int red = 0;
    for (int a = m; a <= x - a && !red; a++) if (in(gaps, a) && in(gaps, x - a)) red = 1;
    if (red) continue;
    if (ps && m >= 4 && x == F / 2 + m) {
      nlem5++;
      uint64_t Tm = range(1, m - 1) | (1ULL << (2 * m - 2));
      if (gaps != Tm) { if (++bad5 <= 3) printf("LEMMA5 FAIL g=%d gaps=%llx\n", g, (unsigned long long)gaps); }
    }
    visit(gaps | (1ULL << x), g + 1);
  }
}
int main(int argc, char **argv) {
  maxg = atoi(argv[1]); if (maxg > 31) return 1;
  visit(0, 0);
  unsigned long long tot = 0; for (int g = 0; g <= maxg; g++) tot += ng[g];
  printf("semigroups g<=%d: %llu  D1 failures %llu  D2 failures %llu  (exception cases met %llu)  lemma5 cases %llu failures %llu\n",
         maxg, tot, bad1, bad2, nexc, nlem5, bad5);
  return 0;
}
