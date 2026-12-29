// A325697, metoda 1. Rozklad: strom = koren + multimnozina vetvi. Typ vetve s nasobnosti 1 se musi vyskytnout i uvnitr jine vetve
// (jeho podstromy pak take), typ s nasobnosti >=2 je v poradku automaticky. Necht U = typy s nasobnosti >=2, C(U) = jejich vlastni
// podstromy. Typy s nasobnosti 1 tvori libovolnou podmnozinu C(U)\U (maximalni vzhledem k obsazeni musi byt v U).
// a(n) = [x^(n-1)] sum_U prod_{u in U} x^{2|u|}/(1-x^|u|) * prod_{c in C(U)\U} (1+x^|c|).
// g++ -O2 prog1.cpp && ./a.out 36
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 u;
int NM,H;vector<vector<int>>ch,sub;vector<int>sz,by;vector<u>tot;vector<int>inU,cnt;
void gen(int s,int mx,vector<int>&cur,int want){ // multimnoziny vetvi (indexy nerostou)
  if(!s){int id=ch.size();ch.push_back(cur);sz.push_back(want);set<int>S;for(int c:cur){S.insert(c);S.insert(sub[c].begin(),sub[c].end());}sub.push_back({S.begin(),S.end()});(void)id;return;}
  for(int i=mx;i>=0;i--)if(sz[i]<=s){cur.push_back(i);gen(s-sz[i],i,cur,want);cur.pop_back();}}
void rec(int start,int left,const vector<u>&poly){ // poly = prod_{U} x^{2|u|}/(1-x^|u|), cnt[] = pocet u in U obsahujicich typ
  vector<u>q=poly;for(size_t c=0;c<cnt.size();c++)if(cnt[c]&&!inU[c]){int s=sz[c];for(int i=NM-1;i>=s;i--)q[i]+=q[i-s];}
  for(int i=0;i<NM;i++)tot[i+1]+=q[i];
  for(int t=start;t<(int)sz.size()&&sz[t]<=left;t++){int s=sz[t];vector<u>p(NM);for(int i=2*s;i<NM;i++)p[i]=poly[i-2*s]+(i>=s?p[i-s]:0);
    inU[t]=1;for(int c:sub[t])cnt[c]++;rec(t+1,left-s,p);inU[t]=0;for(int c:sub[t])cnt[c]--;}}
int main(int c,char**v){NM=atoi(v[1]);H=(NM-1)/2;tot.assign(NM+1,0);
  for(int s=1;s<=H;s++){int k=ch.size();vector<int>cur;gen(s-1,k-1,cur,s);}
  inU.assign(sz.size(),0);cnt.assign(sz.size(),0);vector<u>p(NM);p[0]=1;rec(0,H,p);
  for(int n=1;n<=NM;n++)printf("%d %llu\n",n,(unsigned long long)tot[n]);}
