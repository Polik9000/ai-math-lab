/* Area C, second pass: generating polynomials (by set size) of several vertex-set families.
 * Input: graph6 lines on stdin (graphs with n <= 20). Output per graph one line:
 *   <graph6> F1:c0,c1,...,cn F2:... (coefficients of sum_{S in F} x^|S|)
 * Families:
 *   IND   independent sets          MIS   maximal independent sets
 *   DOM   dominating sets           MDOM  minimal dominating sets
 *   TDOM  total dominating sets     MTDOM minimal total dominating sets
 *   PERF  perfect dominating sets (every u outside S has exactly one neighbour in S)
 *   EFF   efficient dominating sets (|N[u] & S| = 1 for every u)
 *   CDOM  connected dominating sets (dominating, G[S] connected, S nonempty)
 * Usage: geng -c 7 | c_polys > out.txt
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>

enum { IND, MIS, DOM, MDOM, TDOM, MTDOM, PERF, EFF, CDOM, NF };
static const char *NAMES[NF] = {"IND", "MIS", "DOM", "MDOM", "TDOM", "MTDOM", "PERF", "EFF", "CDOM"};

int main(void) {
  char line[256];
  while (fgets(line, sizeof line, stdin)) {
    int len = strlen(line); while (len && (line[len-1] == '\n' || line[len-1] == '\r')) line[--len] = 0;
    if (!len) continue;
    int n = line[0] - 63; uint32_t adj[32] = {0}, closed[32];
    int k = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, k++) {
      int c = line[1 + k/6] - 63;
      if ((c >> (5 - k % 6)) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
    }
    for (int v = 0; v < n; v++) closed[v] = adj[v] | (1u << v);
    unsigned long long cnt[NF][33]; memset(cnt, 0, sizeof cnt);
    uint32_t full = (1u << n) - 1;
    for (uint32_t S = 0; ; S++) {
      int sz = __builtin_popcount(S);
      int dom = 1, tot = 1, ind = 1, perf = 1, eff = 1;
      uint32_t once = 0, onceo = 0;
      for (int u = 0; u < n; u++) {
        uint32_t a = S & closed[u], b = S & adj[u];
        if (!a) dom = 0; else if (!(a & (a - 1))) once |= 1u << u;
        if (!b) tot = 0; else if (!(b & (b - 1))) onceo |= 1u << u;
        if (((S >> u) & 1) && b) ind = 0;
        if (!((S >> u) & 1) && (!b || (b & (b - 1)))) perf = 0;
        if (!a || (a & (a - 1))) eff = 0;
      }
      if (ind) { cnt[IND][sz]++; if (dom) cnt[MIS][sz]++; }
      if (dom) {
        cnt[DOM][sz]++;
        int minimal = 1;
        for (uint32_t T = S; T && minimal; T &= T - 1) { int v = __builtin_ctz(T); if (!(closed[v] & once)) minimal = 0; }
        if (minimal) cnt[MDOM][sz]++;
        if (S) { /* connectivity of G[S] */
          uint32_t seen = S & (~S + 1), fr = seen;
          while (fr) { uint32_t nf = 0; for (uint32_t T = fr; T; T &= T - 1) nf |= adj[__builtin_ctz(T)]; nf &= S; fr = nf & ~seen; seen |= nf; }
          if (seen == S) cnt[CDOM][sz]++;
        }
      }
      if (tot) {
        cnt[TDOM][sz]++;
        int minimal = 1;
        for (uint32_t T = S; T && minimal; T &= T - 1) { int v = __builtin_ctz(T); if (!(adj[v] & onceo)) minimal = 0; }
        if (minimal) cnt[MTDOM][sz]++;
      }
      if (perf) cnt[PERF][sz]++;
      if (eff) cnt[EFF][sz]++;
      if (S == full) break;
    }
    fputs(line, stdout);
    for (int f = 0; f < NF; f++) {
      printf(" %s:", NAMES[f]);
      for (int s = 0; s <= n; s++) printf(s ? ",%llu" : "%llu", cnt[f][s]);
    }
    putchar('\n');
  }
  return 0;
}
