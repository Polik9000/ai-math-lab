// A287220/1/2, metoda 1: pruchod silnici zleva doprava (prenos stavu).
// Reka: 0 -> p(1) -> ... -> p(n) -> n+1, oblouky stridave dole/nahore (prvni dole). Kazdy z bodu 1..n ma jeden konec nahore a jeden dole.
// Stav = dva zasobniky otevrenych oblouku (popisky komponent) + pocet krizeni. Uzavreni oblouku v hloubce d stoji d krizeni
// (krizi prave d pozdeji otevrenych a dosud otevrenych oblouku na teze strane). Uzavreni cyklu je zakazane.
// Bod 0: jeden dolni konec (oznaceni 0). Bod n+1 uzavre posledni oblouk na strane n mod 2.
// g++ -O3 prog1.cpp && ./a.out 15  -> 'n pocet0 .. pocetK'  (-DKK=1 pro A287220: rychlejsi)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; 
#ifndef KK
#define KK 3
#endif
const int K=KK; typedef array<u,K+1> A;
struct St{vector<signed char> s[2];}; // popisky: 0 = komponenta zacatku (ma 1 otevreny konec), ostatni po dvou
static string key(const St&t){string k;map<int,int>m;m[0]=0;for(int z=0;z<2;z++){for(int c:t.s[z]){auto it=m.find(c);if(it==m.end()){int v=m.size();it=m.emplace(c,v).first;}k+=char('A'+it->second);}k+='|';}return k;}
static St dec(const string&k){St t;int z=0;for(char c:k){if(c=='|')z++;else t.s[z].push_back(c-'A');}return t;}
int main(int c,char**v){int N=atoi(v[1]);unordered_map<string,A>cur,nx;cur["|A|"]=A{1};
  // s[0]=nahore, s[1]=dole
  for(int n=0;;n++){A r{};auto it=cur.find(n%2?"A||":"|A|");if(it!=cur.end())r=it->second;
    printf("%d",n);for(u x:r)printf(" %llu",x);puts("");fflush(stdout);if(n==N)break;
    nx.clear();for(auto&[k,a]:cur){St t=dec(k);int H=t.s[0].size(),L=t.s[1].size();
      // horni konec: -1 = otevrit, jinak zavrit hloubku d; stejne dolni
      for(int d=-1;d<H&&d<=K;d++)for(int e=-1;e<L&&d+(e>0?e:0)<=K+(d<0);e++){
        int cost=max(d,0)+max(e,0);if(cost>K)break;St q=t;const int F=100;int lu=F,ll=F; // popisky pripojenych komponent
        if(d>=0){auto&s=q.s[0];lu=s[H-1-d];s.erase(s.begin()+(H-1-d));}
        if(e>=0){auto&s=q.s[1];ll=s[L-1-e];s.erase(s.begin()+(L-1-e));}
        if(d>=0&&e>=0){if(lu==ll)continue;int a1=min(lu,ll),b1=max(lu,ll);for(auto&s:q.s)for(auto&x:s)if(x==b1)x=a1;}
        else if(d>=0)q.s[1].push_back(lu);else if(e>=0)q.s[0].push_back(ll);
        else{q.s[0].push_back(F);q.s[1].push_back(F);}
        if((int)(q.s[0].size()+q.s[1].size())>1+2*(N-n-1))continue; // kazdy dalsi bod ubere nejvys 2 otevrene konce
        A&w=nx[key(q)];for(int i=0;i+cost<=K;i++)w[i+cost]+=a[i];}}
    cur.swap(nx);}
}
