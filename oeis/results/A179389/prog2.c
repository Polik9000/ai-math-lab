/* A179389, metoda 2: Newtonova rekurence pro uplne symetricke funkce, zadne deleni na kladne/zaporne:
   k*h_k(s,q) = sum_{j=1..k} sum_{v cele} h_{k-j}(s-j*v, q-j*v^2);  a(n)=h_n(0,n^2(n-1)).
   h_k(s,q)=h_k(-s,q). Delitelnost k se kontroluje. gcc -O3 -fopenmp prog2.c -lm && ./a.out 22 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long u64; typedef unsigned __int128 u;
int M,Q,S; u64*H;
#define h(k,s,q) H[((size_t)(k)*(S+1)+(s))*(Q+1)+(q)]
static u calc(int k,int s,int q){u t=0;
  for(int j=1;j<=k;j++){long s2max=0;(void)s2max;for(int v=0;j*v*v<=q;v++){int q2=q-j*v*v;int a=abs(s-j*v);if(a<=S)t+=h(k-j,a,q2);if(v){a=s+j*v;if(a<=S)t+=h(k-j,a,q2);}}}
  if(t%k){puts("nedelitelne");exit(1);}return t/k;}
static void pr(int n,u x){char s[50];int k=49;s[k]=0;if(!x)s[--k]='0';while(x){s[--k]='0'+(int)(x%10);x/=10;}printf("%d %s\n",n,s+k);fflush(stdout);}
int main(int c,char**v){M=atoi(v[1]);Q=M*M*(M-1);S=(int)sqrt((double)(M-1)*Q)+1; /* |s|<=sqrt(kq) */
  H=calloc((size_t)M*(S+1)*(Q+1),8);if(!H)return 1;h(0,0,0)=1;
  for(int n=1;n<=M;n++){ if(n>=2)pr(n,calc(n,0,n*n*(n-1))); if(n==M)break;
    #pragma omp parallel for schedule(dynamic,4) collapse(1)
    for(int s=0;s<=S;s++)for(int q=s;q<=Q;q+=2)if((long)s*s<=(long)n*q){u x=calc(n,s,q);if(x>>64){puts("preteceni");exit(1);}h(n,s,q)=(u64)x;}
  }}
