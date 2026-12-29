// A092639 a pribuzne, metoda 2: prvocisla dodava knihovna primesieve (K. Walisch); kazdy blok pocita behy, ktere v nem ZACINAJI,
// a kazdy dobehne za hranici bloku; zadne spojovani. Vystup jako prog1.
// g++ -O3 -march=native -fopenmp prog2.cpp -lprimesieve && ./a.out 12
#include <primesieve.hpp>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstring>
typedef unsigned long long u;
struct R{u c[2][64];};
static void run(u lo,u hi,R&r){ // behy s prvnim prvocislem v [lo,hi)
  memset(&r,0,sizeof r);primesieve::iterator it(lo,hi+100000);u p=lo?it.prev_prime():0;int prev=p<3?-1:(int)(p>>1&1);
  if(lo){it.jump_to(lo,hi+100000);} p=it.next_prime();if(p<lo)p=it.next_prime();while(p<3)p=it.next_prime();
  int cur=prev;bool counting=false;int len=0;
  for(;;p=it.next_prime()){int m=p>>1&1;if(m!=cur){if(counting)r.c[cur][len]++;if(p>=hi)return;cur=m;len=1;counting=true;}else{if(!counting&&p>=hi)return;len++;}}}
int main(int c,char**v){int N=atoi(v[1]);static u T[2][64];u pos=0,hi=1;for(int n=1;n<=N;n++){hi*=10;u bs=hi<1000000000ULL?hi-pos:hi/2000;long nb=(hi-pos)/bs;std::vector<R>r(nb);
  #pragma omp parallel for schedule(dynamic,1)
  for(long i=0;i<nb;i++)run(pos+i*bs,pos+(i+1)*bs,r[i]);
  for(auto&x:r)for(int a=0;a<2;a++)for(int l=0;l<64;l++)T[a][l]+=x.c[a][l];pos=hi;
  // beh zasahujici pres 10^n: najdi jeho zacatek a konec
  primesieve::iterator it(hi);u p=it.prev_prime();int m=p>>1&1,len=0;while(p>2&&(int)(p>>1&1)==m){len++;p=it.prev_prime();}
  primesieve::iterator jt(hi);u q=jt.next_prime();bool cont=(int)(q>>1&1)==m;while((int)(q>>1&1)==m){len++;q=jt.next_prime();}
  for(int a=0;a<2;a++)for(int l=1;l<=12;l++){u B=T[a][l],A=B-(cont&&a==m&&l==len);printf("%d %d %d %llu %llu\n",n,a?3:1,l,A,B);}fflush(stdout);}}
