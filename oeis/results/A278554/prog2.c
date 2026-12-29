/* A278554, metoda 2: dopredne DP bez inkluze-exkluze. Pozice se prochazeji po tridach mod 25.
   Stav = (zasazene tridy mod 4, zasazene tridy mod 9, vynechana nejaka trida mod 25?).
   Kazda mnozina A projde DP prave jednou. Pro n<=30 navic uplny vycet (kontrola samotneho DP), vcetne p=7 netreba.
   gcc -O2 prog2.c && ./a.out */
#include <stdio.h>
#include <string.h>
typedef unsigned __int128 u;
static u a[16][512][2], b[16][512][2];
static void pr(int n,u x){char s[50];int k=49;s[k]=0;if(!x)s[--k]='0';while(x){s[--k]='0'+(int)(x%10);x/=10;}printf("%d %s\n",n,s+k);fflush(stdout);}
int main(void){
  for(int n=0;n<95;n++){
    memset(a,0,sizeof a);a[0][0][0]=1;
    for(int c=0;c<25;c++){
      int pos[4],k=0;for(int i=c;i<n;i+=25)pos[k++]=i;
      memset(b,0,sizeof b);
      for(int s=0;s<1<<k;s++){
        int m4=0,m9=0;for(int j=0;j<k;j++)if(s>>j&1){m4|=1<<pos[j]%4;m9|=1<<pos[j]%9;}
        for(int x=0;x<16;x++)for(int y=0;y<512;y++)for(int z=0;z<2;z++)if(a[x][y][z])b[x|m4][y|m9][z|(s==0)]+=a[x][y][z];
      }
      memcpy(a,b,sizeof a);
    }
    u t=0;for(int x=0;x<15;x++)for(int y=0;y<511;y++)t+=a[x][y][1]; /* prazdna trida = vynechana */
    if(n==0)t=1;
    if(n<=26){ /* uplny vycet */
      long cnt=0;for(long A=0;A<1L<<n;A++){int ok=1;for(int p=2;p*p<=n&&ok;p++){if(p==4)continue;int q=p*p,all=1;
        for(int c=0;c<q&&all;c++){long m=0;for(int i=c;i<n;i+=q)m|=1L<<i;if(!(A&m))all=0;}if(all)ok=0;}cnt+=ok;}
      if((u)cnt!=t){fprintf(stderr,"DP chyba n=%d\n",n);return 1;}
    }
    pr(n,t);
  }
}
