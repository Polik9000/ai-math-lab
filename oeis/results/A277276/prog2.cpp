// A256120/A277275, metoda 2: pro kazdy vzor promennych v listech (restricted growth string delky m) intervalove DP:
// interval listu -> mapa {pravdivostni tabulka -> pocty podle poctu negaci}. Zadna inkluze-exkluze, zadne transformace.
// g++ -O3 -march=native -fopenmp prog2.cpp && ./a.out 28   -> 'n taut contr'
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u;
int NM; typedef array<u,28> A; typedef unordered_map<u,A> M;
int main(int c,char**v){NM=atoi(v[1]);vector<u>T(NM+1),C(NM+1);
 for(int m=1;4*m-3<=NM;m++){int E=NM-(4*m-3);vector<vector<int>>P;vector<int>r(m);
  function<void(int,int)>f=[&](int i,int k){if(i==m){if(m==7&&k==7)return;/* read-once: nekonstantni */P.push_back(r);return;}for(int x=0;x<=k;x++){r[i]=x;f(i+1,max(k,x+1));}};f(0,0);
  #pragma omp parallel for schedule(dynamic,1)
  for(size_t p=0;p<P.size();p++){auto&q=P[p];int k=*max_element(q.begin(),q.end())+1;u full=k==6?~0ULL:(1ULL<<(1<<k))-1;
   vector<vector<M>>F(m,vector<M>(m+1));
   auto close=[&](M&G){M H;for(auto&[t,a]:G){A&x=H[t];for(int e=0;e<=E;e++)for(int j=0;e+j<=E;j+=2)x[e+j]+=a[e];A&y=H[~t&full];for(int e=0;e<=E;e++)for(int j=1;e+j<=E;j+=2)y[e+j]+=a[e];}G.swap(H);};
   for(int i=0;i<m;i++){u t=0;for(int b=0;b<1<<k;b++)if(b>>q[i]&1)t|=1ULL<<b;F[i][i+1][t][0]=1;close(F[i][i+1]);}
   for(int l=2;l<=m;l++)for(int i=0;i+l<=m;i++){M&G=F[i][i+l];bool top=l==m;A K0{},K1{};
    for(int s=i+1;s<i+l;s++)for(auto&[a,x]:F[i][s])for(auto&[b,y]:F[s][i+l]){
      u R[4]={a&b,a|b,(~a&full)|b,~(a^b)&full};bool any=!top;for(int o=0;o<4&&!any;o++)any=R[o]==0||R[o]==full;if(!any)continue;
      A z{};for(int e=0;e<=E;e++)if(x[e])for(int g=0;e+g<=E;g++)z[e+g]+=x[e]*y[g];
      for(int o=0;o<4;o++){if(!top){A&w=G[R[o]];for(int e=0;e<=E;e++)w[e]+=z[e];}else if(R[o]==0)for(int e=0;e<=E;e++)K0[e]+=z[e];else if(R[o]==full)for(int e=0;e<=E;e++)K1[e]+=z[e];}}
    if(top){G[0]=K0;G[full]=K1;}close(G);}
   #pragma omp critical
   for(int e=0;e<=E;e++){auto&G=F[0][m];if(G.count(full))T[4*m-3+e]+=G[full][e];if(G.count(0))C[4*m-3+e]+=G[0][e];}
  }}
 for(int n=1;n<=NM;n++)printf("%d %llu %llu\n",n,T[n],C[n]);}
