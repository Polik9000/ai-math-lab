/* A235455, metoda 2: vycet vsech ctveric bez kolinearni trojice; kazda se vazi 8/|draha| = |stabilizator|,
   takze a(n) = (soucet |Stab|)/8. Stabilizator se pocita primym porovnanim mnozin (zadny vzorec).
   gcc -O3 -march=native -fopenmp prog2.c && ./a.out 26 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int g[8][1600];
int main(int c,char**v){int M=atoi(v[1]);for(int n=2;n<=M;n++){int N=n*n;
  for(int p=0;p<N;p++){int x=p%n,y=p/n;for(int k=0;k<8;k++){g[k][p]=y*n+x;int t=x;x=n-1-y;y=t;if(k==3)x=n-1-x;}}
  long tot=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:tot)
  for(int a=0;a<N;a++){unsigned char on[1600];int cand[1600];
   for(int b=a+1;b<N;b++){int dx=b%n-a%n,dy=b/n-a/n,m=0;
    for(int d=b+1;d<N;d++)if(dx*(d/n-a/n)!=dy*(d%n-a%n))cand[m++]=d;
    for(int i=0;i<m;i++){int d=cand[i],ax=d%n-a%n,ay=d/n-a/n,bx=d%n-b%n,by=d/n-b/n;
     /* pocet e>d: ne na primkach ad, bd (ab uz vyrazena) */
     int k=0;for(int j=i+1;j<m;j++){int e=cand[j],ex=e%n,ey=e/n;k+=(ax*(ey-a/n)!=ay*(ex-a%n))&(bx*(ey-b/n)!=by*(ex-b%n));}
     tot+=k; /* identita */
     for(int t=1;t<8;t++){ /* e musi doplnit {a,b,d} na invariantni mnozinu */
       int I[3]={g[t][a],g[t][b],g[t][d]},out=-1,no=0;for(int r=0;r<3;r++)if(I[r]!=a&&I[r]!=b&&I[r]!=d){out=I[r];no++;}
       if(no>1)continue;
       if(no==1){int e=out;if(e<=d)continue;int G=g[t][e];if(G!=a&&G!=b&&G!=d)continue;
         if(dx*(e/n-a/n)!=dy*(e%n-a%n)&&ax*(e/n-a/n)!=ay*(e%n-a%n)&&bx*(e/n-b/n)!=by*(e%n-b%n))tot++;}
       else for(int j=i+1;j<m;j++){int e=cand[j];if(g[t][e]==e&&ax*(e/n-a/n)!=ay*(e%n-a%n)&&bx*(e/n-b/n)!=by*(e%n-b%n))tot++;}
     }}}
   (void)on;}
  if(tot%8){puts("chyba");return 1;}printf("%d %ld\n",n,tot/8);fflush(stdout);}}
