/* A113707, metoda 1: sigma(k) pro vsechna k po segmentech z rozkladu na prvocinitele (sito prvocisly <= sqrt(N)).
   Test: sigma(k) ma stejny pocet cislic a je cyklickym posunem cislic k. gcc -O3 -march=native -fopenmp prog1.c -lm && ./a.out 10000000000 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u;
#define S (1<<17)
int main(int c,char**v){u N=strtoull(v[1],0,10);int R=(int)sqrt((double)N)+2;char*cp=calloc(R+1,1);int*p=malloc(4L*R),np=0;
  for(int i=2;i<=R;i++)if(!cp[i]){p[np++]=i;for(u j=(u)i*i;j<=(u)R;j+=i)cp[j]=1;}
  #pragma omp parallel
  {u*s=malloc(8*S),*r=malloc(8*S);
  #pragma omp for schedule(dynamic,64)
  for(long b=0;b<(long)(N/S+1);b++){u lo=(u)b*S;for(int i=0;i<S;i++){s[i]=1;r[i]=lo+i;}
    for(int q=0;q<np;q++){u P=p[q];if(P*P>=lo+S)break;for(u i=(P-lo%P)%P;i<S;i++){if(b==0&&i==0){i+=P-1;continue;}u x=r[i],t=1;do{x/=P;t=t*P+1;}while(x%P==0);r[i]=x;s[i]*=t;i+=P-1;}}
    for(int i=b==0;i<S;i++){u k=lo+i,g=r[i]>1?s[i]*(r[i]+1):s[i];if((g-k)%9)continue;if(k>N)break;
      u t=1;while(t<=k/10)t*=10;if(g>=10*t||g<t)continue;u x=k;int hit=0;do{x=x%10*t+x/10;if(x==g){hit=1;break;}}while(x!=k);
      if(hit){
        #pragma omp critical
        {printf("%llu %llu\n",k,g);fflush(stdout);}}}}}
}
