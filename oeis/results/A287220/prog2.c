/* A287220/1/2, metoda 2: primy vycet permutaci p(1..n) po krocich; krizeni noveho oblouku se starsimi oblouky na teze strane
   se pocita z definice (a<x<b<y), vetev konci pri >3 krizenich. gcc -O3 -fopenmp prog2.c && ./a.out 16   (-DK=1 pro A287220: rychlejsi) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef K
#define K 3
#endif
typedef unsigned long long u; static int n;
typedef struct{int pos,used,step,cr;unsigned char lo[2][34],hi[2][34];int cnt[2];u res[K+1];}S;
static inline int cross(S*s,int z,int a,int b){int c=0;for(int i=0;i<s->cnt[z];i++){int x=s->lo[z][i],y=s->hi[z][i];c+=(a<x&&x<b&&b<y)|(x<a&&a<y&&y<b);}return c;}
static void go(S*s,int pos,unsigned used,int step,int cr){int z=step&1;
  if(step==n){cr+=cross(s,z,pos,n+1);if(cr<=K)s->res[cr]++;return;}
  for(int q=1;q<=n;q++)if(!(used>>q&1)){int a=pos<q?pos:q,b=pos<q?q:pos,c=cr+cross(s,z,a,b);if(c>K)continue;
    int k=s->cnt[z]++;s->lo[z][k]=a;s->hi[z][k]=b;go(s,q,used|1u<<q,step+1,c);s->cnt[z]--;}}
int main(int c,char**v){int N=atoi(v[1]);printf("0 1");for(int i=0;i<K;i++)printf(" 0");puts("");for(n=1;n<=N;n++){u R[K+1]={0};
  if(n<4){S s;memset(&s,0,sizeof s);go(&s,0,0,0,0);memcpy(R,s.res,sizeof R);}
  else
  #pragma omp parallel for schedule(dynamic,1)
  for(int x=0;x<n*n;x++){int p=x/n+1,q=x%n+1;if(p==q)continue;S s;memset(&s,0,sizeof s);
    s.lo[0][0]=0;s.hi[0][0]=p;s.lo[1][0]=p<q?p:q;s.hi[1][0]=p<q?q:p;s.cnt[0]=s.cnt[1]=1;go(&s,q,1u<<p|1u<<q,2,0);
    #pragma omp critical
    for(int i=0;i<=K;i++)R[i]+=s.res[i];}
  printf("%d",n);for(int i=0;i<=K;i++)printf(" %llu",R[i]);puts("");fflush(stdout);}}
