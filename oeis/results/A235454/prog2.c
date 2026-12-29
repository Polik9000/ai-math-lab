/* A235454, metoda 2: vycet vsech trojic, pocitaji se jen kanonicke (nejmensi z 8 obrazu) a nekolinearni.
   gcc -O3 -fopenmp prog2.c && ./a.out 40 */
#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){int M=atoi(v[1]);for(int n=2;n<=M;n++){int N=n*n;static int g[8][10000];
  for(int p=0;p<N;p++){int x=p%n,y=p/n;for(int k=0;k<8;k++){g[k][p]=y*n+x;int t=x;x=n-1-y;y=t;if(k==3)x=n-1-x;}}
  long cnt=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:cnt)
  for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){int dx=b%n-a%n,dy=b/n-a/n;for(int d=b+1;d<N;d++){
     if(dx*(d/n-a/n)==dy*(d%n-a%n))continue;int ok=1;
     for(int k=1;k<8;k++){int p=g[k][a],q=g[k][b],r=g[k][d],t;if(p<a||q<a||r<a){ok=0;break;}
       if(p>q){t=p;p=q;q=t;}if(q>r){t=q;q=r;r=t;}if(p>q){t=p;p=q;q=t;}
       if(p==a&&(q<b||(q==b&&r<d))){ok=0;break;}}
     cnt+=ok;}}
  printf("%d %ld\n",n,cnt);fflush(stdout);}}
