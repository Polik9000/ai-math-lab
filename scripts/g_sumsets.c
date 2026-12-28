/* Area G: additive statistics of all sets A with {0, n} ⊆ A ⊆ [0, n], n in [n0, n1] (n <= 30).
 * Usage: g_sumsets n0 n1 rows out.bin   (one record of NS uint16 per set)
 *        g_sumsets n0 n1 summary        (per n: min/max of each statistic)
 * Statistics:
 *   0 N, 1 K = |A|, 2 S2 = |A+A|, 3 D2 = |A-A|, 4 S3 = |A+A+A|, 5 U1 = #x with exactly one representation
 *   x = a+b (a <= b), 6 U2 = #x with exactly two representations, 7 MR = max number of representations,
 *   8 AS = |A ∩ (A*+A*)| with A* = A \ {0}, 9 SYM = [A = n - A], 10 H2 = 2n+1-|A+A| (holes of A+A),
 *   11 RS = |A +^ A| (restricted sums a < b), 12 RA = number of maximal blocks of consecutive integers in A,
 *   13 R2 = number of maximal blocks in A+A, 14 LO = |(A+A) ∩ [0, n]|, 15 MD = number of d > 0 with exactly
 *   one representation d = b - a (a < b in A), 16 E2 = additive energy / 2 rounded (#{a+b=c+d} ordered) >> 0 (capped),
 *   17 SM = |A ∩ (A+A)| with 0 allowed (= K, sanity), 18 DD = number of distinct differences b-a in [1,n] (= (D2-1)/2)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef unsigned __int128 u128;
enum { N_, K_, S2_, D2_, S3_, U1_, U2_, MR_, AS_, SYM_, H2_, RS_, RA_, R2_, LO_, MD_, E2_, SM_, DD_, NS };
static const char *NAMES[NS] = {"N","K","S2","D2","S3","U1","U2","MR","AS","SYM","H2","RS","RA","R2","LO","MD","E2","SM","DD"};

static int pc128(u128 x) { return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64)); }
static int blocks64(uint64_t x) { return __builtin_popcountll(x & ~(x << 1)); }

int main(int argc, char **argv) {
  int n0 = atoi(argv[1]), n1 = atoi(argv[2]);
  int rows = !strcmp(argv[3], "rows");
  FILE *out = rows ? fopen(argv[4], "wb") : NULL;
  for (int n = n0; n <= n1; n++) {
    int mn[NS], mx[NS]; for (int i = 0; i < NS; i++) { mn[i] = 1 << 30; mx[i] = -1; }
    unsigned long long cnt = 0;
    uint32_t inner = n >= 2 ? (1u << (n - 1)) : 1;
    for (uint32_t mid = 0; mid < inner; mid++) {
      uint64_t A = 1ULL | (n >= 1 ? (1ULL << n) : 0) | ((uint64_t)mid << 1);
      if (n == 0) A = 1;
      int el[40], k = 0;
      for (uint64_t T = A; T; T &= T - 1) el[k++] = __builtin_ctzll(T);
      uint64_t S = 0, Dm = 0; u128 S3 = 0;
      for (int i = 0; i < k; i++) { S |= A << el[i]; Dm |= A >> el[i]; }
      for (int i = 0; i < k; i++) S3 |= ((u128)S) << el[i];
      int rep[64] = {0}, rs = 0; uint64_t RSm = 0; int drep[64] = {0}; unsigned long long energy = 0;
      for (int i = 0; i < k; i++) for (int j = i; j < k; j++) { rep[el[i] + el[j]]++; if (i < j) { RSm |= 1ULL << (el[i] + el[j]); drep[el[j] - el[i]]++; } }
      rs = __builtin_popcountll(RSm);
      int u1 = 0, u2 = 0, mr = 0, md = 0;
      for (int x = 0; x <= 2 * n; x++) {
        if (rep[x] == 1) u1++;
        if (rep[x] == 2) u2++;
        if (rep[x] > mr) mr = rep[x];
        int ordered = 0; for (int i = 0; i < k; i++) { int b = x - el[i]; if (b >= 0 && ((A >> b) & 1)) ordered++; }
        energy += (unsigned long long)ordered * ordered;
      }
      for (int d = 1; d <= n; d++) if (drep[d] == 1) md++;
      uint64_t As = A & ~1ULL, Ss = 0;
      for (int i = 1; i < k; i++) Ss |= As << el[i];
      uint64_t rev = 0; for (int i = 0; i < k; i++) rev |= 1ULL << (n - el[i]);
      int s[NS];
      s[N_] = n; s[K_] = k; s[S2_] = __builtin_popcountll(S); s[D2_] = 2 * __builtin_popcountll(Dm) - 1; s[S3_] = pc128(S3);
      s[U1_] = u1; s[U2_] = u2; s[MR_] = mr; s[AS_] = __builtin_popcountll(A & Ss); s[SYM_] = rev == A; s[H2_] = 2 * n + 1 - s[S2_];
      s[RS_] = rs; s[RA_] = blocks64(A); s[R2_] = blocks64(S); s[LO_] = __builtin_popcountll(S & ((n >= 63) ? ~0ULL : ((1ULL << (n + 1)) - 1)));
      s[MD_] = md; s[E2_] = (int)(energy > 65535 ? 65535 : energy); s[SM_] = __builtin_popcountll(A & S); s[DD_] = __builtin_popcountll(Dm) - 1;
      for (int i = 0; i < NS; i++) { if (s[i] < mn[i]) mn[i] = s[i]; if (s[i] > mx[i]) mx[i] = s[i]; }
      if (out) { uint16_t r[NS]; for (int i = 0; i < NS; i++) r[i] = (uint16_t)s[i]; fwrite(r, sizeof r, 1, out); }
      cnt++;
      if (n == 0) break;
    }
    if (!rows) { printf("n=%d sets=%llu", n, cnt); for (int i = 0; i < NS; i++) printf(" %s:%d..%d", NAMES[i], mn[i], mx[i]); printf("\n"); }
  }
  if (out) fclose(out);
  FILE *nf = fopen("g_names.txt", "w"); for (int i = 0; i < NS; i++) fprintf(nf, "%s\n", NAMES[i]); fclose(nf);
  return 0;
}
