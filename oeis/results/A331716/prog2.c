/* A331716, metoda 2: filtr pro program genbg (nauty, B. McKay), ktery primo generuje neizomorfni bipartitni grafy.
   Trida 1 = n sloupcu (stupen presne 3), trida 2 = v radku s ruznymi sousedstvimi (-z), stupen >=1.
   Tento filtr cte graph6 a pocita jen grafy, kde maji i sloupce ruzna sousedstvi.
   Pouziti: run2.sh n */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int c,char**v){int n1=atoi(v[1]);long cnt=0,all=0;char s[600];while(fgets(s,600,stdin)){if(s[0]=='>')continue;int N=s[0]-63;unsigned a[64]={0};int k=0;
  for(int j=1;j<N;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){a[i]|=1u<<j;a[j]|=1u<<i;}
  int ok=1;for(int i=0;i<n1&&ok;i++)for(int j=0;j<i;j++)if(a[i]==a[j]){ok=0;break;}all++;cnt+=ok;}printf("%ld %ld\n",cnt,all);}
