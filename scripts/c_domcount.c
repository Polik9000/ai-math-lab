/* Area C, candidate C1 verification: for each graph (graph6 on stdin) count
 *   mindom = #minimal dominating sets, tdom = #total dominating sets,
 * check mindom <= tdom, and that equality holds iff G is a corona H o K1.
 * Minimality test: D dominating and every v in D has some u in N[v] with |N[u] & D| = 1.
 * Prints totals and the first few exceptions.  Usage: geng -c 10 | c_domcount
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>

static int is_corona(int n, const uint32_t *adj) {
  if (n % 2) return 0;
  int leaves = 0; uint32_t sup = 0, leafmask = 0;
  for (int v = 0; v < n; v++) if (__builtin_popcount(adj[v]) == 1) { leaves++; leafmask |= 1u << v; sup |= adj[v]; }
  return leaves == n/2 && __builtin_popcount(sup) == n/2 && !(sup & leafmask);
}

int main(void) {
  char line[256];
  unsigned long long skipped = 0, sum_md = 0, sum_td = 0, graphs = 0, viol = 0, eq = 0, eq_cor = 0, cor = 0, eq_noncor = 0;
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
    { uint32_t seen = 1, fr = 1; while (fr) { uint32_t nf = 0; for (uint32_t T = fr; T; T &= T - 1) nf |= adj[__builtin_ctz(T)]; fr = nf & ~seen; seen |= nf; }
      uint32_t all = (n == 32) ? 0xffffffffu : ((1u << n) - 1); if (seen != all || n < 3) { skipped++; continue; } }
    uint32_t full = (n == 32) ? 0xffffffffu : ((1u << n) - 1);
    unsigned long long md = 0, td = 0;
    for (uint32_t S = 1; S <= full; S++) {
      int dom = 1, tot = 1; uint32_t once = 0;
      for (int u = 0; u < n; u++) {
        uint32_t a = S & closed[u];
        if (!a) dom = 0;
        else if (!(a & (a - 1))) once |= 1u << u;
        if (!(S & adj[u])) tot = 0;
      }
      td += tot;
      if (dom) {
        int minimal = 1;
        for (uint32_t T = S; T && minimal; T &= T - 1) { int v = __builtin_ctz(T); if (!(closed[v] & once)) minimal = 0; }
        md += minimal;
      }
      if (S == full) break;
    }
    sum_md += md; sum_td += td;
    int c = is_corona(n, adj);
    graphs++; cor += c;
    if (md > td) { viol++; if (viol <= 5) printf("VIOLATION %s mindom=%llu tdom=%llu\n", line, md, td); }
    if (md == td) { eq++; if (c) eq_cor++; else { eq_noncor++; if (eq_noncor <= 5) printf("NONCORONA-EQUALITY %s %llu\n", line, md); } }
  }
  printf("skipped(disconnected or n<3) %llu  graphs %llu  mindom>tdom %llu  equality %llu  equality&corona %llu  coronas %llu  non-corona equality %llu  sum_mindom %llu sum_tdom %llu\n",
         skipped, graphs, viol, eq, eq_cor, cor, eq_noncor, sum_md, sum_td);
  return 0;
}
