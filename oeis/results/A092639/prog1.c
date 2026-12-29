/* A092639 a pribuzne: maximalni behy po sobe jdoucich prvocisel stejneho zbytku mod 4. Prvocislo 2 beh prerusuje (je pred vsemi).
   Metoda 1: vlastni segmentove sito (jen licha cisla, bity), bloky paralelne, behy pres hranice bloku se spoji.
   Vystup: 'n zbytek delka A B'; A = behy s poslednim prvocislem <10^n, B = behy s prvnim prvocislem <10^n.
   gcc -O3 -march=native -fopenmp prog1.c -lm && ./a.out 12 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u;
#define ML 64
#define SEG (1<<21) /* bitu v segmentu = 2^22 cisel */
typedef struct{int any,fr,fl,lr,ll,one;u h[2][ML];}Blk; /* fr/fl prvni beh, lr/ll posledni beh; h = uzavrene vnitrni */
static unsigned*pr;static int np;
static void sieve(u lo,u hi,Blk*b){ /* [lo,hi), lo,hi sude */
  memset(b,0,sizeof*b);static __thread u*a;if(!a)a=malloc(SEG/8);int cr=-1,cl=0,first=1;
  u*nxt=malloc(8*(size_t)(np+1));for(int i=0;i<np;i++){u p=pr[i],s=p*p;if(s<lo){s=(lo+p-1)/p*p;if(!(s&1))s+=p;}nxt[i]=s;}
  for(u L=lo;L<hi;L+=2*(u)SEG){u H=L+2*(u)SEG;if(H>hi)H=hi;u nb=(H-L)/2;memset(a,0xff,SEG/8);
    for(int i=0;i<np;i++){u p=pr[i];if(p*p>=H)break;u j=(nxt[i]-L)/2;for(;j<nb;j+=p)a[j>>6]&=~(1ULL<<(j&63));nxt[i]=L+2*j+1;}
    if(L==0)a[0]&=~1ULL;
    u base=(L/2)&1;
    for(u w=0;w<(nb+63)/64;w++){u x=a[w];if((w+1)*64>nb&&(nb&63))x&=(1ULL<<(nb&63))-1;
      while(x){int t=__builtin_ctzll(x);x&=x-1;int r=((t&1)^base); /* cislo=L+2i+1; mod 4 = 1 pokud (L/2+i) sude */
        if(r==cr)cl++;else{if(cr>=0){if(first){b->fr=cr;b->fl=cl;first=0;}else b->h[cr][cl]++;}cr=r;cl=1;}}}}
  free(nxt);if(cr>=0){b->any=1;if(first){b->one=1;b->fr=cr;b->fl=cl;}b->lr=cr;b->ll=cl;}}
int main(int c,char**v){int N=atoi(v[1]);u X=1;for(int i=0;i<N;i++)X*=10;int R=(int)sqrt((double)X*1.0001)+100;char*cp=calloc(R+1,1);pr=malloc(4*(size_t)R/2+64);
  for(int i=3;i<=R;i+=2)if(!cp[i]){pr[np++]=i;for(u j=(u)i*i;j<=R;j+=2*i)cp[j]=1;}
  static u T[2][ML];int cr=-1,cl=0;u pos=0;
  for(int n=1;n<=N;n++){u hi=1;for(int i=0;i<n;i++)hi*=10;u bs=hi<1000000000ULL?hi-pos:hi/10000;if(bs<100000000&&hi>=1000000000ULL)bs=100000000;long nb=(hi-pos)/bs;
    for(long s=0;s<nb;s+=64){long e=s+64<nb?s+64:nb;static Blk B[64];
      #pragma omp parallel for schedule(dynamic,1)
      for(long i=s;i<e;i++)sieve(pos+i*bs,pos+(i+1)*bs,&B[i-s]);
      for(long i=s;i<e;i++){Blk*b=&B[i-s];if(!b->any)continue;
        if(b->fr==cr)cl+=b->fl;else{if(cr>=0)T[cr][cl]++;cr=b->fr;cl=b->fl;}
        if(!b->one){T[cr][cl]++;for(int r=0;r<2;r++)for(int l=0;l<ML;l++)T[r][l]+=b->h[r][l];cr=b->lr;cl=b->ll;}}}
    pos=hi;Blk t;int more=0;sieve(hi,hi+20000,&t);int cont=t.fr==cr;more=t.fl;
    for(int r=0;r<2;r++)for(int l=1;l<=12;l++){u A=T[r][l],Bv=T[r][l];if(r==cr){int full=cl+(cont?more:0);if(l==full){Bv++;if(!cont)A++;}}
      printf("%d %d %d %llu %llu\n",n,r?3:1,l,A,Bv);}fflush(stdout);}}
