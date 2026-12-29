/* A045610, metoda 1: celociselna energie E=sum_{i<j} s_i s_j * L/(j-i), L=lcm(1..2n-1); s_0=+1 (zmena znamenek E nemeni).
   DFS po pozicich s polem potencialu; hodnoty se deli do kosu podle hashe, v kazdem pruchodu se radi a pocitaji ruzne.
   gcc -O3 -march=native -fopenmp prog1.c && ./a.out nmax pruchody */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef long long ll; typedef unsigned long long u64;
static int n,m,P,pass; static ll w[64];
#define NB 256
typedef struct{ll*d;size_t n,c;}V; static V B[16][NB];
static inline u64 mix(u64 x){x^=x>>31;x*=0x9E3779B97F4A7C15ULL;return x^x>>29;}
static void put(int t,ll e){u64 h=mix((u64)e);if((int)((h>>40)%P)!=pass)return;V*b=&B[t][h>>56];if(b->n==b->c){b->c=b->c?b->c*2:1024;b->d=realloc(b->d,b->c*8);if(!b->d)exit(2);}b->d[b->n++]=e;}
static void rec(int t,int i,int plus,ll*pot,ll e){ /* pot[j], j>=i: potencial od umistenych */
  if(i==m){put(t,e);return;}
  ll q[64];
  if(plus<n){for(int j=i+1;j<m;j++)q[j]=pot[j]+w[j-i];rec(t,i+1,plus+1,q,e+pot[i]);}
  if(i-plus<n){for(int j=i+1;j<m;j++)q[j]=pot[j]-w[j-i];rec(t,i+1,plus,q,e-pot[i]);}
}
static int cmp(const void*a,const void*b){ll x=*(ll*)a,y=*(ll*)b;return(x>y)-(x<y);}
static void radix(ll*a,ll*b,size_t k){ /* LSD, 8 pruchodu */
  if(k<2000){qsort(a,k,8,cmp);return;}
  static __thread size_t c[65536];ll*o=a;for(int s=0;s<64;s+=16){memset(c,0,sizeof c);for(size_t i=0;i<k;i++)c[(u64)a[i]>>s&65535]++;size_t t=0;for(int i=0;i<65536;i++){size_t x=c[i];c[i]=t;t+=x;}for(size_t i=0;i<k;i++)b[c[(u64)a[i]>>s&65535]++]=a[i];ll*z=a;a=b;b=z;}(void)o;}
int main(int c,char**v){int lo=c>3?atoi(v[3]):0,M=atoi(v[1]);for(n=lo;n<=M;n++){if(!n){puts("0 1");continue;}m=2*n;P=n<16?1:atoi(v[2]);
  ll L=1;for(int i=2;i<m;i++){ll x=L,y=i;while(y){ll t=x%y;x=y;y=t;}L=L/x*i;}for(int i=1;i<m;i++)w[i]=L/i;
  ll total=0;
  for(pass=0;pass<P;pass++){
    int D=m<12?0:9;
    #pragma omp parallel for schedule(dynamic,1)
    for(int x=0;x<1<<D;x++){int t=omp_get_thread_num();ll pot[64];for(int j=1;j<m;j++)pot[j]=w[j];ll e=0;int pl=1,ok=1;
      for(int i=1;i<=D;i++){int s=x>>(i-1)&1;if(s){e+=pot[i];pl++;}else e-=pot[i];for(int j=i+1;j<m;j++)pot[j]+=s?w[j-i]:-w[j-i];}
      if(pl>n||D+1-pl>n)ok=0;if(ok)rec(t,D+1,pl,pot,e);}
    #pragma omp parallel for schedule(dynamic,1) reduction(+:total)
    for(int b=0;b<NB;b++){size_t k=0;for(int t=0;t<16;t++)k+=B[t][b].n;if(!k)continue;ll*a=malloc(k*8),*q=malloc(k*8);k=0;for(int t=0;t<16;t++){memcpy(a+k,B[t][b].d,B[t][b].n*8);k+=B[t][b].n;B[t][b].n=0;}
      radix(a,q,k);total++;for(size_t i=1;i<k;i++)total+=a[i]!=a[i-1];free(a);free(q);}
  }
  printf("%d %lld\n",n,total);fflush(stdout);}}
