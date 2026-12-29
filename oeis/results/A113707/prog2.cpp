// A113707, metoda 2: sigma(k) souctem delitelu bez prvocisel: pro kazde d a kazdy nasobek k=d*e, e>=d, pricti d+e (jednou d pri e=d).
// Test rotace na retezcich: sigma je podretezec zapisu kk stejne delky. g++ -O3 -march=native -fopenmp prog2.cpp && ./a.out 10000000000
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <cmath>
typedef unsigned long long u;
int main(int c,char**v){u N=strtoull(v[1],0,10);const u S=1<<18;
  #pragma omp parallel
  {std::vector<u>s(S);
  #pragma omp for schedule(dynamic,16)
  for(long b=0;b<(long)(N/S+1);b++){u lo=b*S,hi=lo+S;for(auto&x:s)x=0;
    for(u d=1;d*d<hi;d++){u e=(lo+d-1)/d;if(e<=d){e=d;s[d*d-lo]+=d;e++;}for(u k=d*e,a=d+e;k<hi;k+=d,a++)s[k-lo]+=a;}
    for(u i=b==0;i<S&&lo+i<=N;i++){u k=lo+i;if(s[i]>=10*k||(s[i]-k)%9)continue;std::string a=std::to_string(k),g=std::to_string(s[i]);
      if(a.size()==g.size()&&(a+a).find(g)!=std::string::npos){
        #pragma omp critical
        {printf("%llu %llu\n",k,s[i]);fflush(stdout);}}}}}
}
