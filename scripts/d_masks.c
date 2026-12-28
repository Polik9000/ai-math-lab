/* Area D helper: print the gap mask (hex) and genus of every numerical semigroup of genus <= maxg.
 * Usage: d_masks maxg > masks.txt */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int maxg;
static inline int in(uint64_t gaps, int x) { return x >= 64 || !((gaps >> x) & 1); }
static void visit(uint64_t gaps, int g) {
  printf("%d %llx\n", g, (unsigned long long)gaps);
  if (g == maxg) return;
  int F = gaps ? 63 - __builtin_clzll(gaps) : -1, m = 1;
  while (!in(gaps, m)) m++;
  for (int x = F + 1 > m ? F + 1 : m; x <= (F + m > m ? F + m : m); x++) {
    if (!in(gaps, x)) continue;
    int red = 0;
    for (int a = m; a <= x - a && !red; a++) if (in(gaps, a) && in(gaps, x - a)) red = 1;
    if (!red) visit(gaps | (1ULL << x), g + 1);
  }
}
int main(int argc, char **argv) { maxg = atoi(argv[1]); if (maxg > 31) return 1; visit(0, 0); return 0; }
