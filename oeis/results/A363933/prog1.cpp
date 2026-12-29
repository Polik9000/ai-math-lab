// A363933, metoda 1: P = 1+(x+y-1)Q po homogennich castech Q_d (celociselne vektory delky d+1).
// Podminka: 0 <= (x+y)Q_(d-1)-Q_d po slozkach, sum c_d = n-1 (c_d=Q_d(1,1)), za posledni nenulovou casti (x+y)Q>=0.
// f(q,r) = pocet pokracovani po casti q, kdyz zbyva soucet r. Orez: (x+y)^(r+1) q >= 0 (kazda dalsi cast ma soucet >=1).
// Vektor a zrcadlo maji stejny pocet pokracovani. g++ -O2 -fopenmp prog1.cpp && ./a.out 18
#include <bits/stdc++.h>
using namespace std; typedef vector<signed char> V; typedef unsigned long long u;
struct H{size_t operator()(const pair<V,int>&p)const{size_t h=p.second*0x9E3779B97F4A7C15ULL;for(char c:p.first){h=(h^(unsigned char)c)*0x100000001b3ULL;h^=h>>29;}return h;}};
static thread_local unordered_map<pair<V,int>,u,H>memo;
static bool okpow(const V&q,int k){ // (x+y)^k q >= 0 ?
  long a[128];int m=q.size();bool neg=false;for(int i=0;i<m;i++){a[i]=q[i];neg|=a[i]<0;}
  if(!neg)return true;if(q[0]<0||q[m-1]<0)return false;
  for(;k;k--){neg=false;a[m]=0;for(int i=m;i>0;i--){a[i]+=a[i-1];}m++;for(int i=0;i<m;i++)neg|=a[i]<0;if(!neg)return true;}return false;}
static u f(V q,int r);
static void rec(const V&top,int i,int left,int s,V&cur,int r,u&tot){ // left = kolik smime jeste odebrat; c = s-odebrano, 1<=c<=r
  int m=top.size();
  if(i==m){int c=s-(s-1-left);if(c>r)return;if(!okpow(cur,r-c+1))return;V w(cur.rbegin(),cur.rend());tot+=f(min(cur,w),r-c);return;}
  int hi=left;if(i==0||i==m-1)hi=min(hi,(int)top[i]); // krajni koeficienty musi byt >=0
  for(int d=0;d<=hi;d++){cur[i]=top[i]-d;rec(top,i+1,left-d,s,cur,r,tot);}cur[i]=0;}
static u f(V q,int r){if(!r)return okpow(q,1);auto k=make_pair(q,r);auto it=memo.find(k);if(it!=memo.end())return it->second;
  int m=q.size();V t(m+1);int s=0;for(int i=0;i<=m;i++){t[i]=(i?q[i-1]:0)+(i<m?q[i]:0);s+=t[i];}
  u tot=0;V cur(m+1);rec(t,0,s-1,s,cur,r,tot);memo.emplace(k,tot);return tot;}
int main(int c,char**v){int N=atoi(v[1]);for(int n=1;n<=N;n++){printf("%d %llu\n",n,n==1?1:f(V{1},n-2));fflush(stdout);}}
