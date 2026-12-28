/* Area E: statistics on all integer partitions of n, n in [n0, n1].
 * For every partition lambda the program writes 2*NS uint16 values: the statistics of lambda and
 * then the statistics of its conjugate lambda' (so that equidistributions explained by conjugation
 * can be recognised pointwise).
 * Usage: e_partitions n0 n1 out.bin
 * Statistics (signed ones are stored with offset 128):
 *   0 N size, 1 K number of parts, 2 L largest part, 3 D number of distinct part sizes,
 *   4 DUR Durfee square, 5 RANK L-K (+128), 6 CRANK Andrews-Garvan crank (+128), 7 ONES number of 1s,
 *   8 MM maximal multiplicity, 9 EV even parts, 10 OD odd parts, 11 SM smallest part,
 *   12 ML multiplicity of the largest part, 13 RUNS maximal runs of consecutive integers among the part sizes,
 *   14 ALT alternating sum l1-l2+l3-..., 15 H2 cells with hook length 2, 16 HO cells with odd hook length,
 *   17 C2 size of the 2-core, 18 C3 size of the 3-core, 19 BG BG-rank (+128), 20 SG part sizes of multiplicity 1,
 *   21 DE distinct even part sizes, 22 DO distinct odd part sizes, 23 G2 i with l_i - l_{i+1} >= 2 (l_{K+1} = 0),
 *   24 G1 i with l_i - l_{i+1} = 1, 25 FX i with l_i = i, 26 K2 parts >= 2, 27 HL hook length of cell (1,1) = L+K-1,
 *   28 H1 cells with hook length 1 (= D, check), 29 HMAX2 number of i with l_i >= 2i (cells strictly right of 2-diagonal... ),
 *   30 DIAG2 number of i with l_i >= i+1, 31 MEX least positive integer that is not a part,
 *   32 MAXEX largest integer below L that is not a part (0 if none), 33 MU number of parts larger than ONES,
 *   34 H3 cells with hook length 3, 35 P2 parts equal to 2, 36 DR Durfee rectangle (max d with l_d >= d+1),
 *   37 LR largest part size of multiplicity >= 2 (0 if none), 38 NR part sizes of multiplicity >= 2,
 *   39 PAR i with l_i = i (mod 2), 40 BIG parts larger than K
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define NS 41
#define MAXN 128
static FILE *out;

static int core_size(const int *lam, int k, int t) {
  /* t-core size via beta-numbers (abacus): beta_i = lam_i - i + k, i = 1..k */
  int beta[MAXN + 1], cnt[16] = {0};
  for (int i = 0; i < k; i++) { beta[i] = lam[i] - (i + 1) + k; cnt[beta[i] % t]++; }
  /* slide beads up on each runner: new beta set has cnt[r] beads at r, r+t, ..., ; size = sum(beta) - k(k-1)/2 */
  long s = 0;
  for (int r = 0; r < t; r++) for (int j = 0; j < cnt[r]; j++) s += r + (long)j * t;
  return (int)(s - (long)k * (k - 1) / 2);
}

static void stats(const int *lam, int k, int n, uint16_t *s) {
  int L = k ? lam[0] : 0;
  int conj[MAXN + 2] = {0};
  for (int j = 1; j <= L; j++) { int c = 0; while (c < k && lam[c] >= j) c++; conj[j - 1] = c; }
  int D = 0, ones = 0, mm = 0, ev = 0, od = 0, ml = 0, runs = 0, alt = 0, sg = 0, de = 0, dodd = 0, g2 = 0, g1 = 0, fx = 0, dur = 0, h2 = 0, ho = 0, bg = 0, hmax2 = 0, diag2 = 0;
  for (int i = 0; i < k; i++) {
    if (lam[i] == 1) ones++;
    if (lam[i] % 2) od++; else ev++;
    alt += (i % 2 ? -1 : 1) * lam[i];
    bg += (i % 2 ? -1 : 1) * (lam[i] % 2);
    int nxt = i + 1 < k ? lam[i + 1] : 0;
    if (lam[i] - nxt >= 2) g2++;
    if (lam[i] - nxt == 1) g1++;
    if (lam[i] == i + 1) fx++;
    if (lam[i] >= i + 1) dur++;
    if (lam[i] >= 2 * (i + 1)) hmax2++;
    if (lam[i] >= i + 2) diag2++;
    for (int j = 0; j < lam[i]; j++) { int h = lam[i] - j + conj[j] - i - 1; if (h == 2) h2++; if (h % 2) ho++; }
  }
  for (int i = 0; i < k; ) {
    int j = i; while (j < k && lam[j] == lam[i]) j++;
    int mult = j - i; D++;
    if (mult > mm) mm = mult;
    if (i == 0) ml = mult;
    if (mult == 1) sg++;
    if (lam[i] % 2) dodd++; else de++;
    if (i == 0 || lam[i - 1] != lam[i] + 1) runs++; /* a new run starts unless the previous size is exactly one bigger */
    i = j;
  }
  int crank;
  if (ones == 0) crank = L; else { int mu = 0; for (int i = 0; i < k; i++) if (lam[i] > ones) mu++; crank = mu - ones; }
  s[0] = n; s[1] = k; s[2] = L; s[3] = D; s[4] = dur; s[5] = 128 + L - k; s[6] = 128 + crank; s[7] = ones; s[8] = mm;
  s[9] = ev; s[10] = od; s[11] = k ? lam[k - 1] : 0; s[12] = ml; s[13] = runs; s[14] = alt; s[15] = h2; s[16] = ho;
  s[17] = core_size(lam, k, 2); s[18] = core_size(lam, k, 3); s[19] = 128 + bg; s[20] = sg; s[21] = de; s[22] = dodd;
  s[23] = g2; s[24] = g1; s[25] = fx; s[26] = k - ones; s[27] = k ? L + k - 1 : 0; s[28] = D; s[29] = hmax2; s[30] = diag2;
  { char present[MAXN + 2] = {0}; int mult2[MAXN + 2] = {0};
    for (int i = 0; i < k; i++) { present[lam[i]] = 1; mult2[lam[i]]++; }
    int mex = 1; while (mex <= MAXN && present[mex]) mex++;
    int maxex = 0; for (int x = L - 1; x >= 1; x--) if (!present[x]) { maxex = x; break; }
    int mu = 0, h3 = 0, p2 = 0, dr = 0, lr = 0, nr = 0, par = 0, big = 0;
    for (int i = 0; i < k; i++) {
      if (lam[i] > ones) mu++;
      if (lam[i] == 2) p2++;
      if (lam[i] >= i + 2) dr = i + 1;
      if ((lam[i] - (i + 1)) % 2 == 0) par++;
      if (lam[i] > k) big++;
      for (int j = 0; j < lam[i]; j++) if (lam[i] - j + conj[j] - i - 1 == 3) h3++;
    }
    for (int x = 1; x <= L; x++) if (mult2[x] >= 2) { nr++; lr = x; }
    s[31] = mex; s[32] = maxex; s[33] = mu; s[34] = h3; s[35] = p2; s[36] = dr; s[37] = lr; s[38] = nr; s[39] = par; s[40] = big; }
  /* sanity: number of hooks of length 1 equals D */
  int h1 = 0; for (int i = 0; i < k; i++) for (int j = 0; j < lam[i]; j++) if (lam[i] - j + conj[j] - i - 1 == 1) h1++;
  if (h1 != D) { fprintf(stderr, "hook-1 check failed\n"); exit(1); }
}

static int lam[MAXN + 1];
static unsigned long long count;
static void emit(int k, int n) {
  uint16_t s[2 * NS];
  stats(lam, k, n, s);
  int L = k ? lam[0] : 0, conj[MAXN + 1];
  for (int j = 1; j <= L; j++) { int c = 0; while (c < k && lam[c] >= j) c++; conj[j - 1] = c; }
  stats(conj, L, n, s + NS);
  fwrite(s, sizeof s, 1, out);
  count++;
}
static void gen(int rem, int maxp, int k, int n) {
  if (rem == 0) { emit(k, n); return; }
  for (int p = rem < maxp ? rem : maxp; p >= 1; p--) { lam[k] = p; gen(rem - p, p, k + 1, n); }
}

int main(int argc, char **argv) {
  int n0 = atoi(argv[1]), n1 = atoi(argv[2]);
  out = fopen(argv[3], "wb");
  for (int n = n0; n <= n1; n++) { unsigned long long c0 = count; gen(n, n, 0, n); fprintf(stderr, "n=%d p=%llu\n", n, count - c0); }
  fclose(out);
  FILE *nf = fopen("e_names.txt", "w");
  const char *names = "N K L D DUR RANK CRANK ONES MM EV OD SM ML RUNS ALT H2 HO C2 C3 BG SG DE DO G2 G1 FX K2 HL H1 HMAX2 DIAG2 MEX MAXEX MU H3 P2 DR LR NR PAR BIG";
  fprintf(nf, "%s\n", names); fclose(nf);
  return 0;
}
