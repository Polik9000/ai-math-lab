// A363933, metoda 2: P=1 mod (x+y-1) <=> sum p_ij x^i(1-x)^j = 1 jako polynom v x. Eliminace po mocninach x:
// zbytek rho_i(x), rho_0=1; pocet monomu x^i y^j v radku i je vynucen: t=rho_i(0); zvoli se multimnozina t exponentu j<=n-1-i a
// rho_(i+1)=(rho_i-sum (1-x)^j)/x. Celkem n monomu. Mez stupne n-1 je z komentare v OEIS.
// Orez: 0<=t<=zbyva; rho(x)>0 v kontrolnich bodech a rho(1) v {0,1}. g++ -O2 prog2.cpp && ./a.out 16
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<int> V; typedef unsigned long long u;
static ll C[64][64];
struct H{size_t operator()(const V&p)const{size_t h=1469598103934665603ULL;for(int c:p){h=(h^(unsigned)c)*0x9E3779B97F4A7C15ULL;h^=h>>31;}return h;}};
static int n; static unordered_map<V,u,H> memo;
static bool feas(const V&r,int rem,int D){ // rho = soucet presne rem clenu x^a(1-x)^b, a+b<=D
  bool z=true;for(int c:r)if(c){z=false;break;}if(z)return rem==0;if(!rem)return false;
  ll one=0;for(int c:r)one+=c;if(one<0||one>1)return false;
  for(int k=1;k<8;k++){double x=k/8.0,s=0,m=min(x,1-x),M=1;for(int i=r.size()-1;i>=0;i--)s=s*x+r[i];if(s<rem*pow(m,D)*(1-1e-9)||s>rem*M*(1+1e-9))return false;}
  return true;}
static u solve(const V&r,int i,int rem);
static void pick(V&r,int i,int left,int jm,int rem,u&tot){ // z r uz odecteny zvolene; posledni slozky do x
  if(!left){V q(r.begin()+1,r.end());while(q.size()&&!q.back())q.pop_back();if(feas(q,rem,n-2-i))tot+=solve(q,i+1,rem);return;}
  for(int j=jm;j>=0;j--){
    // rychly orez: dalsi radek ma r[1]+sum j monomu; zbyva left voleb s j<=jm
    ll cur=r.size()>1?r[1]:0;if(cur+(ll)left*j<0)break; if(cur+j>rem)continue;
    for(int k=0;k<=j;k++)r[k]-=(k&1?-C[j][k]:C[j][k]);
    pick(r,i,left-1,j,rem,tot);
    for(int k=0;k<=j;k++)r[k]+=(k&1?-C[j][k]:C[j][k]);}}
static u solve(const V&r,int i,int rem){if(r.empty())return rem==0;int t=r[0];if(t<0||t>rem||i>n-1)return 0;
  V key=r;key.push_back(1000+i);key.push_back(1000+rem);auto it=memo.find(key);if(it!=memo.end())return it->second;
  V w=r;w.resize(max((int)r.size(),n+1));u tot=0;pick(w,i,t,n-1-i,rem-t,tot);memo.emplace(key,tot);return tot;}
int main(int c,char**v){for(int i=0;i<64;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<i?C[i-1][j]:0);}
  for(n=1;n<=atoi(v[1]);n++){memo.clear();V o{1};printf("%d %llu\n",n,solve(o,0,n));fflush(stdout);}}
