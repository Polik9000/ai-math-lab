// A323788-A323794, metoda 2 (bez Burnsidea): vygeneruje vsechny neizomorfni multimnoziny multimnozin multimnozin vahy n
// pridavanim jednoho vyskytu atomu k objektum vahy n-1 a kanonizaci programem nauty; pak primo testuje, ktere urovne jsou mnoziny.
// Graf: atomy - vyskyty - vnitrni - stredni (4 barvy). Odebrani vyskytu (a zaniklych prazdnych casti) dava objekt vahy n-1 => uplnost.
// g++ -O2 -march=native -fopenmp prog2.cpp -lnauty && ./a.out 10   -> 'n MMM SMM MSM SSM MMS SMS MSS SSS' (poradi: vnitrni, stredni, vnejsi)
#define MAXN 64
#include <bits/stdc++.h>
#define set nauty_set  /* kolize se std::set */
#include <nauty/nauty.h>
#include <omp.h>
using namespace std;
struct Ob{int n,A,I,M;unsigned char at[14],in[14],mid[14];}; // vyskyt->atom, vyskyt->vnitrni, vnitrni->stredni
static string canon(const Ob&o){
  static thread_local DEFAULTOPTIONS_GRAPH(op);static thread_local statsblk st;graph g[MAXN],cg[MAXN];int lab[MAXN],ptn[MAXN],orb[MAXN];
  int N=o.A+o.n+o.I+o.M,a0=0,o0=o.A,i0=o0+o.n,m0=i0+o.I;EMPTYGRAPH(g,1,N);
  for(int x=0;x<o.n;x++){ADDONEEDGE(g,a0+o.at[x],o0+x,1);ADDONEEDGE(g,o0+x,i0+o.in[x],1);}
  for(int x=0;x<o.I;x++)ADDONEEDGE(g,i0+x,m0+o.mid[x],1);
  for(int i=0;i<N;i++){lab[i]=i;ptn[i]=1;}ptn[o0-1]=ptn[i0-1]=ptn[m0-1]=ptn[N-1]=0;
  op.getcanon=TRUE;op.defaultptn=FALSE;densenauty(g,lab,ptn,orb,&op,&st,1,N,cg);
  string s;s.push_back(o.A);s.push_back(o.I);s.push_back(o.M);
  for(int x=0;x<o.n;x++){int a=-1,b=-1;for(int y=0;y<o.A;y++)if(ISELEMENT(cg+o0+x,y))a=y;for(int y=0;y<o.I;y++)if(ISELEMENT(cg+o0+x,i0+y))b=y;s.push_back(a);s.push_back(b);}
  for(int x=0;x<o.I;x++)for(int y=0;y<o.M;y++)if(ISELEMENT(cg+i0+x,m0+y))s.push_back(y);
  return s;}
static Ob dec(const string&s){Ob o;o.A=s[0];o.I=s[1];o.M=s[2];o.n=(s.size()-3-o.I)/2;for(int x=0;x<o.n;x++){o.at[x]=s[3+2*x];o.in[x]=s[4+2*x];}for(int x=0;x<o.I;x++)o.mid[x]=s[3+2*o.n+x];return o;}
static int type(const Ob&o){ // bity: 1 vnitrni jsou mnoziny, 2 stredni, 4 vnejsi
  vector<vector<int>>in(o.I);for(int x=0;x<o.n;x++)in[o.in[x]].push_back(o.at[x]);int t=7;
  for(auto&v:in){sort(v.begin(),v.end());if(adjacent_find(v.begin(),v.end())!=v.end())t&=~1;}
  vector<vector<vector<int>>>m(o.M);for(int x=0;x<o.I;x++)m[o.mid[x]].push_back(in[x]);
  for(auto&v:m){sort(v.begin(),v.end());if(adjacent_find(v.begin(),v.end())!=v.end())t&=~2;}
  sort(m.begin(),m.end());if(adjacent_find(m.begin(),m.end())!=m.end())t&=~4;return t;}
int main(int c,char**v){int N=atoi(v[1]);const int B=64;vector<unordered_set<string>>cur(B),nx(B);vector<omp_lock_t>L(B);for(auto&l:L)omp_init_lock(&l);
  puts("0 1 1 1 1 1 1 1 1");Ob o{};o.n=o.A=o.I=o.M=1;cur[0].insert(canon(o));
  for(int n=1;;n++){long T[8]={0};vector<const string*>all;for(auto&s:cur)for(auto&x:s)all.push_back(&x);
    #pragma omp parallel for schedule(dynamic,256) reduction(+:T[:8])
    for(size_t i=0;i<all.size();i++){int t=type(dec(*all[i]));for(int q=0;q<8;q++)if((t&q)==q)T[q]++;}
    printf("%d",n);for(int q=0;q<8;q++)printf(" %ld",T[q]);puts("");fflush(stdout);if(n==N)break;
    #pragma omp parallel for schedule(dynamic,64)
    for(size_t i=0;i<all.size();i++){Ob p=dec(*all[i]);
      auto add=[&](Ob&q){string s=canon(q);size_t b=hash<string>()(s)%B;omp_set_lock(&L[b]);nx[b].insert(move(s));omp_unset_lock(&L[b]);};
      for(int a=0;a<=p.A;a++){Ob q=p;q.n++;q.at[p.n]=a;q.A=max(p.A,a+1);
        for(int b=0;b<p.I;b++){q.in[p.n]=b;add(q);}
        q.in[p.n]=p.I;q.I=p.I+1;for(int m=0;m<=p.M;m++){q.mid[p.I]=m;q.M=max(p.M,m+1);add(q);}}}
    for(auto&s:cur)s.clear();cur.swap(nx);}
}
