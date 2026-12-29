/* A179389, metoda 1: n-tice = k1 kladnych, k2 zapornych, zbytek nuly.
   P[k][s][q] = pocet rozkladu s na k kladnych casti se souctem ctvercu q (batohove DP po hodnotach casti).
   a(n) = sum_{k1+k2<=n} sum_{s,q} P[k1][s][q]*P[k2][s][N-q], N=n^2(n-1).
   gcc -O3 -fopenmp prog1.c -lm && ./a.out 30 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long u64; typedef unsigned __int128 u;
int K,Q,S; u64*P;
#define A(k,s) (P+((size_t)(k)*(S+1)+(s))*(Q+1))
static void pr(int n,u x){char s[50];int k=49;s[k]=0;if(!x)s[--k]='0';while(x){s[--k]='0'+(int)(x%10);x/=10;}printf("%d %s\n",n,s+k);fflush(stdout);}
int main(int c,char**v){
  int M=atoi(v[1]);K=M-1;Q=M*M*(M-1);S=(int)(sqrt((double)M/2*Q/2))+2; /* s^2<=k1 q1, s^2<=k2 q2 => s^2<=n N/4 */
  P=calloc((size_t)(K+1)*(S+1)*(Q+1),8);if(!P)return 1;A(0,0)[0]=1;
  for(int x=1;x*x<=Q;x++)for(int k=1;k<=K;k++){
    #pragma omp parallel for schedule(dynamic,8)
    for(int s=x;s<=S;s++){u64*d=A(k,s),*e=A(k-1,s-x);int q2=x*x;for(int q=q2;q<=Q;q++){u64 t=d[q]+e[q-q2];if(t<d[q]){puts("preteceni");exit(1);}d[q]=t;}}
  } /* k roste: P[k-1] uz obsahuje cast x => neomezene opakovani */
  for(int n=2;n<=M;n++){long N=(long)n*n*(n-1);u t=0;
    for(int k1=0;k1<=n-1;k1++)for(int k2=0;k1+k2<=n;k2++){if((k1==0)!=(k2==0)||k2>K)continue;
      for(int s=0;s<=S;s++){u64*d=A(k1,s),*e=A(k2,s);for(long q=0;q<=N;q++)if(d[q])t+=(u)d[q]*e[N-q];}}
    pr(n,t);}
}
