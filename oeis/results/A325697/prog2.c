/* A325697, metoda 2: vygeneruje vsechny korenove stromy s n vrcholy (Beyer-Hedetniemi, posloupnosti urovni) a definici overi primo:
   podstrom v kazdem vrcholu dostane kanonicky kod a kazdy kod krome korene se musi vyskytnout >=2x.
   Kontrola generatoru: pocet stromu = A000081(n) (stderr). gcc -O3 prog2.c && ./a.out od do */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u;
static inline u mix(u x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^x>>31;}
int main(int c,char**v){for(int n=atoi(v[1]);n<=atoi(v[2]);n++){int L[64],par[64];long all=0,good=0;
  if(n==1){puts("1 1");continue;}
  for(int i=0;i<n;i++)L[i]=i;
  for(;;){all++;
    int last[64];for(int i=0;i<n;i++){last[L[i]]=i;par[i]=i?last[L[i]-1]:-1;}
    /* rychle zamitnuti: jediny list => cesta */
    u h[64];for(int i=0;i<n;i++)h[i]=1;
    for(int i=n-1;i>0;i--){h[i]=mix(h[i]+0x9e3779b97f4a7c15ULL);h[par[i]]+=mix(h[i]^0x5851f42d4c957f2dULL);}
    /* h: komutativni 64bit kod multimnoziny vetvi */
    int ok=1;for(int i=n-1;i>0&&ok;i--){int f=0;for(int j=1;j<n;j++)if(j!=i&&h[j]==h[i]){f=1;break;}ok=f;}
    good+=ok;
    int p=n-1;while(p>0&&L[p]==1)p--;if(p<=0)break;int q=p-1;while(L[q]!=L[p]-1)q--;for(int i=p;i<n;i++)L[i]=L[i-(p-q)];
  }
  printf("%d %ld\n",n,good);fflush(stdout);fprintf(stderr,"n=%d stromu %ld\n",n,all);}}
