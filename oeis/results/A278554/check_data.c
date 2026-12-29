/* A278554: skutecne bloky v charakteristicke posloupnosti bezctvercovych cisel do N (dolni odhad a(n)).
   gcc -O2 check_data.c && ./a.out 4000000000 20 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int c,char**v){long N=atol(v[1]);int M=atoi(v[2]);const long S=1<<22;unsigned char*f=malloc(S);
 unsigned char*seen[40];long cnt[40]={0},last[40]={0};for(int n=1;n<=M;n++)seen[n]=calloc(1L<<n>>3|1,1);
 int R=1;while((long)R*R<=N+S)R++;char*cp=calloc(R+1,1);int*p=malloc(4L*R);int np=0;for(int i=2;i<=R;i++)if(!cp[i]){p[np++]=i;for(long j=(long)i*i;j<=R;j+=i)cp[j]=1;}
 unsigned long w=0;long len=0;
 for(long lo=1;lo<=N;lo+=S){memset(f,1,S);for(int i=0;i<np;i++){long q=(long)p[i]*p[i];if(q>=lo+S)break;for(long j=(q-lo%q)%q;j<S;j+=q)f[j]=0;}
  for(long i=0;i<S;i++){w=w<<1|f[i];len++;for(int n=M;n>=1;n--){if(len<n)continue;unsigned long x=w&((1UL<<n)-1);if(seen[n][x>>3]>>(x&7)&1)break;seen[n][x>>3]|=1<<(x&7);cnt[n]++;last[n]=lo+i-n+1;}}}
 for(int n=1;n<=M;n++)printf("%d %ld  (posledni novy blok zacina na %ld)\n",n,cnt[n],last[n]);}
