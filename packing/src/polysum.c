/* Maximise the sum of side lengths of n regular k-gons packed in a unit container.
 * Local solver: sequential LP with trust region; each LP is solved by a primal-dual
 * interior point method (Mehrotra) with skyline Cholesky. Global: iterated local search.
 * usage: polysum k container n seconds seed bestfile [target] [extra seed files...]
 *   k         sides of the packed polygons (3,4,5,...)
 *   container 0 = circle of radius 1, m>=3 = regular m-gon with side 1
 * bestfile: first line value, then n lines "x y theta s" (container centred at origin,
 *   one container edge horizontal at the bottom).                                      */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <unistd.h>
#include <sys/file.h>
#include <fcntl.h>
#define NM 52
#define VM (4*NM)
#define RM 6000
static int K,C,N; static double SR,SA; /* circumradius, apothem for side 1 */
static double cvx[16],cvy[16],cnx[16],cny[16],CA,CR; /* container */
static double cb[16],sb[16],cm[16],sm_[16];
static unsigned long long rs[2];
static unsigned long long rnd64(void){unsigned long long a=rs[0],b=rs[1];rs[0]=b;a^=a<<23;rs[1]=a^b^(a>>17)^(b>>26);return rs[1]+b;}
static double U(void){return (rnd64()>>11)*0x1p-53;}
static double G(void){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+1e-9*t.tv_nsec;}

typedef struct{int nz,ix[8];double a[8],b;}Row;
static Row R[RM];static int nr;
static double M_[VM][VM];static int sky[VM];
static int chol(int m){
  for(int i=0;i<m;i++){double*Li=M_[i];int k0=sky[i];
    for(int j=k0;j<i;j++){double*Lj=M_[j];int k1=sky[j]>k0?sky[j]:k0;double s=0;
      for(int k=k1;k<j;k++)s+=Li[k]*Lj[k];
      Li[j]=(Li[j]-s)*Lj[j];}
    double s=0;for(int k=k0;k<i;k++)s+=Li[k]*Li[k];
    double d=Li[i]-s;if(!(d>1e-300))d=1e30;Li[i]=1/sqrt(d);} /* store inverse diag */
  return 0;}
static void csolve(int m,double*x){
  for(int i=0;i<m;i++){double s=x[i],*L=M_[i];for(int k=sky[i];k<i;k++)s-=L[k]*x[k];x[i]=s*L[i];}
  for(int i=m-1;i>=0;i--){double*L=M_[i];x[i]*=L[i];double v=x[i];for(int k=sky[i];k<i;k++)x[k]-=L[k]*v;}}
/* min c d + nu sum t, A d - t <= b, l<=d<=u (l<0<u) */
static double lp(int m,const double*c,const double*l,const double*u,double nu,double tol,double*d){
  static double t[RM],z[RM],y[RM],pl[VM],pu[VM],rd[VM],dd[VM],dy[RM],dt[RM],dz[RM],dpl[VM],dpu[VM],D[RM],g[RM],Ad[RM],czy[RM],ctw[RM],cl[VM],cu[VM];
  double bs=0;for(int i=0;i<m;i++)bs=fmax(bs,u[i]);
  for(int i=0;i<m;i++){d[i]=0;pl[i]=pu[i]=0.5;}
  for(int r=0;r<nr;r++){t[r]=fmax(-R[r].b,0)+0.3*bs;z[r]=R[r].b+t[r];y[r]=fmin(0.5,nu/2);}
  for(int i=0;i<m;i++)sky[i]=i&~3;
  for(int r=0;r<nr;r++){int mn=m;for(int a=0;a<R[r].nz;a++)if(R[r].ix[a]<mn)mn=R[r].ix[a];
    for(int a=0;a<R[r].nz;a++)if(mn<sky[R[r].ix[a]])sky[R[r].ix[a]]=mn;}
  double nc=2.0*nr+2.0*m;
  for(int it=0;it<40;it++){
    double mu=0;for(int r=0;r<nr;r++)mu+=z[r]*y[r]+t[r]*(nu-y[r]);
    for(int i=0;i<m;i++){mu+=(d[i]-l[i])*pl[i]+(u[i]-d[i])*pu[i];rd[i]=c[i]-pl[i]+pu[i];}
    mu/=nc;double rn=0;
    for(int r=0;r<nr;r++)for(int a=0;a<R[r].nz;a++)rd[R[r].ix[a]]+=R[r].a[a]*y[r];
    for(int i=0;i<m;i++)rn=fmax(rn,fabs(rd[i]));
    if(mu*nc<tol&&rn<1e-7)break;
    for(int i=0;i<m;i++){memset(M_[i]+sky[i],0,sizeof(double)*(i-sky[i]+1));M_[i][i]=pl[i]/(d[i]-l[i])+pu[i]/(u[i]-d[i]);}
    for(int r=0;r<nr;r++){double w=nu-y[r];D[r]=1/(t[r]/w+z[r]/y[r]);
      for(int a=0;a<R[r].nz;a++){double q=D[r]*R[r].a[a];int ia=R[r].ix[a];
        for(int e=0;e<R[r].nz;e++)if(R[r].ix[e]<=ia)M_[ia][R[r].ix[e]]+=q*R[r].a[e];}}
    chol(m);
    double sg=0,alp=1,ald=1;
    for(int ph=0;ph<2;ph++){
      for(int i=0;i<m;i++){double a=d[i]-l[i],b=u[i]-d[i];
        cl[i]=-a*pl[i];cu[i]=-b*pu[i];
        if(ph){cl[i]+=sg*mu-dd[i]*dpl[i];cu[i]+=sg*mu+dd[i]*dpu[i];}
      }
      for(int r=0;r<nr;r++){double w=nu-y[r];
        czy[r]=-z[r]*y[r];ctw[r]=-t[r]*w;
        if(ph){czy[r]+=sg*mu-dz[r]*dy[r];ctw[r]+=sg*mu+dt[r]*dy[r];}
        g[r]=czy[r]/y[r]-ctw[r]/w;}
      for(int i=0;i<m;i++)dd[i]=-rd[i]+cl[i]/(d[i]-l[i])-cu[i]/(u[i]-d[i]);
      for(int r=0;r<nr;r++){double q=D[r]*g[r];for(int a=0;a<R[r].nz;a++)dd[R[r].ix[a]]-=q*R[r].a[a];}
      csolve(m,dd);
      alp=ald=1;double ga=ph?0.9995:1;
      for(int i=0;i<m;i++){double a=d[i]-l[i],b=u[i]-d[i];
        dpl[i]=(cl[i]-pl[i]*dd[i])/a;dpu[i]=(cu[i]+pu[i]*dd[i])/b;
        if(dd[i]<0)alp=fmin(alp,-ga*a/dd[i]);else if(dd[i]>0)alp=fmin(alp,ga*b/dd[i]);
        if(dpl[i]<0)ald=fmin(ald,-ga*pl[i]/dpl[i]);if(dpu[i]<0)ald=fmin(ald,-ga*pu[i]/dpu[i]);}
      for(int r=0;r<nr;r++){double s=0;for(int a=0;a<R[r].nz;a++)s+=R[r].a[a]*dd[R[r].ix[a]];
        Ad[r]=s;double w=nu-y[r];dy[r]=D[r]*(s+g[r]);dt[r]=(ctw[r]+t[r]*dy[r])/w;dz[r]=dt[r]-s;
        if(dt[r]<0)alp=fmin(alp,-ga*t[r]/dt[r]);if(dz[r]<0)alp=fmin(alp,-ga*z[r]/dz[r]);
        if(dy[r]<0)ald=fmin(ald,-ga*y[r]/dy[r]);else if(dy[r]>0)ald=fmin(ald,ga*w/dy[r]);}
      if(!ph){double m2=0;
        for(int r=0;r<nr;r++)m2+=(z[r]+alp*dz[r])*(y[r]+ald*dy[r])+(t[r]+alp*dt[r])*(nu-y[r]-ald*dy[r]);
        for(int i=0;i<m;i++)m2+=(d[i]+alp*dd[i]-l[i])*(pl[i]+ald*dpl[i])+(u[i]-d[i]-alp*dd[i])*(pu[i]+ald*dpu[i]);
        m2/=nc;sg=m2/mu;sg=sg*sg*sg;}
    }
    for(int i=0;i<m;i++){d[i]+=alp*dd[i];pl[i]+=ald*dpl[i];pu[i]+=ald*dpu[i];
      if(d[i]-l[i]<1e-18)d[i]=l[i]+1e-18;if(u[i]-d[i]<1e-18)d[i]=u[i]-1e-18;}
    for(int r=0;r<nr;r++){t[r]+=alp*dt[r];z[r]+=alp*dz[r];y[r]+=ald*dy[r];
      if(t[r]<1e-22)t[r]=1e-22;if(z[r]<1e-22)z[r]=1e-22;if(y[r]<1e-22)y[r]=1e-22;if(nu-y[r]<1e-22)y[r]=nu*(1-1e-16);}
  }
  double f=0;for(int i=0;i<m;i++)f+=c[i]*d[i];
  for(int r=0;r<nr;r++){double s=-R[r].b;for(int a=0;a<R[r].nz;a++)s+=R[r].a[a]*d[R[r].ix[a]];if(s>0)f+=nu*s;}
  return f;}

typedef struct{double p[NM][4];}Cfg; /* x y th s */
/* best separating axis of i vs j: returns gap; ax encodes polygon and edge */
static double sepax(const double*a,const double*b,int*e){
  double best=-1e9;double c=cos(a[2]),s=sin(a[2]),cc=cos(b[2]),ss=sin(b[2]);double dx=b[0]-a[0],dy=b[1]-a[1];
  double vx[16],vy[16];for(int v=0;v<K;v++){vx[v]=dx+SR*b[3]*(cc*cb[v]-ss*sb[v]);vy[v]=dy+SR*b[3]*(ss*cb[v]+cc*sb[v]);}
  for(int k=0;k<K;k++){double nx=c*cm[k]-s*sm_[k],ny=s*cm[k]+c*sm_[k];if(nx*dx+ny*dy<best)continue;
    double m=1e9;for(int v=0;v<K;v++){double q=nx*vx[v]+ny*vy[v];if(q<m)m=q;}
    m-=SA*a[3];if(m>best){best=m;*e=k;}}
  return best;}
static double viol(const Cfg*c){ /* sum of violations */
  double V=0;for(int i=0;i<N;i++){const double*a=c->p[i];
    for(int v=0;v<K;v++){double x=a[0]+SR*a[3]*cos(a[2]+2*M_PI*v/K),y=a[1]+SR*a[3]*sin(a[2]+2*M_PI*v/K);
      if(!C){double r=sqrt(x*x+y*y);if(r>1)V+=r-1;}
      else for(int k=0;k<C;k++){double q=cnx[k]*x+cny[k]*y-CA;if(q>0)V+=q;}}
    for(int j=i+1;j<N;j++){const double*b=c->p[j];double dx=b[0]-a[0],dy=b[1]-a[1],rr=SR*(a[3]+b[3]);
      if(dx*dx+dy*dy>=rr*rr)continue;int e;double g=sepax(a,b,&e);if(g>=0)continue;double h=sepax(b,a,&e);if(h>g)g=h;if(g<0)V-=g;}}
  return V;}
static double sum(const Cfg*c){double s=0;for(int i=0;i<N;i++)s+=c->p[i][3];return s;}
static int cmpi(const void*a,const void*b);static double key[NM];
static int cmpi(const void*a,const void*b){double x=key[*(int*)a],y=key[*(int*)b];return x<y?-1:x>y;}
static long nlp=0;static double cutoff=-1;static double CF=3; /* abandon a local search that cannot reach cutoff */
/* symmetry: SYM=0 none, f>=2 rotation C_f, -1 mirror x->-x. Pieces 0..MB-1 are the variables, the rest are images. */
static int SYM=0,MB,NF;           /* NF = number of fixed base pieces (centre / on the axis), stored last among bases */
static int bi[NM],mult[NM];static double Q_[NM][4],sg_[NM],ofs[NM];static int fixd[NM];
static void symsetup(int sym,int nf){SYM=sym;NF=nf;int f=sym==0?1:sym<0?2:sym;MB=(N-nf)/f+nf;int j=MB;
  for(int i=0;i<MB;i++){bi[i]=i;Q_[i][0]=Q_[i][3]=1;Q_[i][1]=Q_[i][2]=0;sg_[i]=1;ofs[i]=0;fixd[i]=i>=MB-nf;mult[i]=fixd[i]?1:f;}
  for(int i=0;i<MB-nf;i++)for(int g=1;g<f;g++,j++){bi[j]=i;if(sym<0){Q_[j][0]=-1;Q_[j][1]=Q_[j][2]=0;Q_[j][3]=1;sg_[j]=-1;ofs[j]=M_PI;}
    else{double a=2*M_PI*g/f;Q_[j][0]=cos(a);Q_[j][1]=-sin(a);Q_[j][2]=sin(a);Q_[j][3]=cos(a);sg_[j]=1;ofs[j]=a;}}}
static void expand(Cfg*c){for(int j=MB;j<N;j++){double*b=c->p[bi[j]],*p=c->p[j];p[0]=Q_[j][0]*b[0]+Q_[j][1]*b[1];p[1]=Q_[j][2]*b[0]+Q_[j][3]*b[1];p[2]=sg_[j]*b[2]+ofs[j];p[3]=b[3];}}

/* sequential LP; returns merit value; c feasible to ~tol on exit */
static double slp(Cfg*c,double Dl,double stop,int maxit){
  const double nu=4;int m=4*MB;double cst[VM],l[VM],u[VM],d[VM],sc[NM];
  double V=viol(c),f=-sum(c)+nu*V;
  /* order by x */
  if(!SYM){int id[NM];for(int i=0;i<N;i++){id[i]=i;key[i]=c->p[i][0]*0.8+c->p[i][1]*0.6;}qsort(id,N,sizeof(int),cmpi);Cfg q=*c;for(int i=0;i<N;i++)memcpy(c->p[i],q.p[id[i]],32);}
  int small=0;
  for(int it=0;it<maxit;it++){
    nr=0;
    for(int i=0;i<MB;i++){double*a=c->p[i];sc[i]=1/fmax(SR*a[3],0.3*SR/sqrt(N)*(C?1:1.7));
      for(int q=0;q<4;q++){cst[4*i+q]=0;l[4*i+q]=-Dl;u[4*i+q]=Dl;}
      cst[4*i+3]=-mult[i];if(fixd[i]){if(SYM>0){l[4*i]=l[4*i+1]=l[4*i+2]=-1e-15;u[4*i]=u[4*i+1]=u[4*i+2]=1e-15;}else{l[4*i]=l[4*i+2]=-1e-15;u[4*i]=u[4*i+2]=1e-15;}}l[4*i+3]=fmax(-Dl,-a[3]-1e-12);
      double reach=(2+SR)*Dl*1.5;
      for(int v=0;v<K;v++){double cv=cos(a[2]+2*M_PI*v/K),sv=sin(a[2]+2*M_PI*v/K);double x=a[0]+SR*a[3]*cv,y=a[1]+SR*a[3]*sv;
        if(!C){double r=sqrt(x*x+y*y);if(r<1-reach)continue;Row*w=&R[nr++];w->nz=4;for(int q=0;q<4;q++)w->ix[q]=4*i+q;
          double nx=x/r,ny=y/r;w->a[0]=nx;w->a[1]=ny;w->a[2]=SR*a[3]*(-nx*sv+ny*cv)*sc[i];w->a[3]=SR*(nx*cv+ny*sv);w->b=1-r;}
        else for(int k=0;k<C;k++){double g=CA-cnx[k]*x-cny[k]*y;if(g>reach)continue;Row*w=&R[nr++];w->nz=4;for(int q=0;q<4;q++)w->ix[q]=4*i+q;
          double nx=cnx[k],ny=cny[k];w->a[0]=nx;w->a[1]=ny;w->a[2]=SR*a[3]*(-nx*sv+ny*cv)*sc[i];w->a[3]=SR*(nx*cv+ny*sv);w->b=g;}
      }}
    for(int j=MB;j<N;j++)sc[j]=sc[bi[j]];
    for(int i=0;i<MB;i++)for(int j=i+1;j<N;j++){if(bi[j]<i)continue;double*a=c->p[i],*b=c->p[j];double dx=b[0]-a[0],dy=b[1]-a[1],rr=SR*(a[3]+b[3])+2.2*(2+SR)*Dl;
      if(dx*dx+dy*dy>=rr*rr)continue;int e1=0,e2=0;double g=sepax(a,b,&e1),h=sepax(b,a,&e2);int I=i,J=j,e=e1;if(h>g){I=j;J=i;e=e2;g=h;}
      if(g>2.2*(2+SR)*Dl)continue;
      a=c->p[I];b=c->p[J];dx=b[0]-a[0];dy=b[1]-a[1];double ph=a[2]+M_PI/K+2*M_PI*e/K,nx=cos(ph),ny=sin(ph);
      for(int v=0;v<K;v++){double cv=cos(b[2]+2*M_PI*v/K),sv=sin(b[2]+2*M_PI*v/K);double X=dx+SR*b[3]*cv,Y=dy+SR*b[3]*sv;
        double G0=nx*X+ny*Y-SA*a[3];if(G0>2.5*(2+SR)*Dl)continue;if(nr>=RM-20)break;
        Row*w=&R[nr++];w->nz=8;for(int q=0;q<4;q++){w->ix[q]=4*I+q;w->ix[4+q]=4*J+q;}
        w->a[0]=nx;w->a[1]=ny;w->a[2]=-(-ny*X+nx*Y)*sc[I];w->a[3]=SA;
        w->a[4]=-nx;w->a[5]=-ny;w->a[6]=-SR*b[3]*(-nx*sv+ny*cv)*sc[J];w->a[7]=-SR*(nx*cv+ny*sv);w->b=G0;
        if(SYM)for(int h=0;h<8;h+=4){int P=h?J:I;if(P>=MB){double A0=w->a[h],A1=w->a[h+1];w->a[h]=A0*Q_[P][0]+A1*Q_[P][2];w->a[h+1]=A0*Q_[P][1]+A1*Q_[P][3];w->a[h+2]*=sg_[P];int b0=4*bi[P];for(int q=0;q<4;q++)w->ix[h+q]=b0+q;}}}}
    double pf=lp(m,cst,l,u,nu,fmax(1e-14,fmin(1e-5,stop*0.05)),d);nlp++;
    double pred=f+sum(c)-pf; /* f = -sum+nu V ; model value = -sum + pf */
    Cfg q=*c;for(int i=0;i<MB;i++){q.p[i][0]+=d[4*i];q.p[i][1]+=d[4*i+1];q.p[i][2]+=d[4*i+2]*sc[i];q.p[i][3]=fmax(0,q.p[i][3]+d[4*i+3]);}
    expand(&q);double V2=viol(&q),f2=-sum(&q)+nu*V2;double act=f-f2;
    if(act>0){*c=q;f=f2;V=V2;}
    if(act>0.7*pred)Dl=fmin(Dl*2,0.2);else if(act<0.25*pred)Dl*=act<0?0.25:0.5;
    if(it>=4&&-f+CF*pred<cutoff)break;
    if(pred<stop){if(++small>=2)break;}else small=0;
    if(Dl<1e-13)break;
  }
  return f;}
/* make strictly feasible value: shrink all by total violation (cheap bound) */
static double value(const Cfg*c){return sum(c)-4*viol(c);}

static void randpt(double*x,double*y){for(;;){*x=(2*U()-1)*CR;*y=(2*U()-1)*CR;if(!C){if(*x**x+*y**y<1)return;}else{int ok=1;for(int k=0;k<C;k++)if(cnx[k]**x+cny[k]**y>CA)ok=0;if(ok)return;}}}
static double area(void){return C?C/(4*tan(M_PI/C)):M_PI;}
static double kar(void){return K/(4*tan(M_PI/K));}
static double typ(void){return sqrt(0.75*area()/(N*kar()));}
static void rstart(Cfg*c){
  int mode=rnd64()%4;double s0=typ();
  if(mode==0){for(int i=0;i<N;i++){randpt(&c->p[i][0],&c->p[i][1]);c->p[i][2]=2*M_PI*U();c->p[i][3]=s0*0.2;}return;}
  if(mode==1){ /* rotational symmetry f-fold */
    int f=C?C:2+rnd64()%6;if(C==4&&U()<.5)f=2;int i=0;int cen=N%f;
    while(i<N){if(N-i<=cen){randpt(&c->p[i][0],&c->p[i][1]);if(cen==1){c->p[i][0]*=1e-3;c->p[i][1]*=1e-3;}c->p[i][2]=2*M_PI*U();c->p[i][3]=s0*.2;i++;continue;}
      double x,y,t=2*M_PI*U();randpt(&x,&y);for(int q=0;q<f;q++,i++){double a=2*M_PI*q/f;c->p[i][0]=x*cos(a)-y*sin(a);c->p[i][1]=x*sin(a)+y*cos(a);c->p[i][2]=t+a;c->p[i][3]=s0*.2;}}
    return;}
  if(mode==2){ /* mirror symmetry about y axis (container symmetric) */
    int ax=0;for(int i=0;i<N;i++){if(i+1<N&&(U()<0.85)){randpt(&c->p[i][0],&c->p[i][1]);c->p[i][2]=2*M_PI*U();c->p[i][3]=s0*.2;
        c->p[i+1][0]=-c->p[i][0];c->p[i+1][1]=c->p[i][1];c->p[i+1][2]=M_PI-c->p[i][2];c->p[i+1][3]=s0*.2;i++;}
      else{double x,y;randpt(&x,&y);c->p[i][0]=0;c->p[i][1]=y;c->p[i][2]=M_PI/2+(U()<.5?0:M_PI/K);c->p[i][3]=s0*.2;ax++;}}
    return;}
  /* lattice start: tilings for k=3,4; hex-like rows for others */
  double sc=sqrt(area()/(N*kar()))*(0.8+0.3*U()),rot=C&&U()<.6?(U()<.5?0:M_PI/2):2*M_PI*U(),ox=U()*sc,oy=U()*sc;
  static double q[4000][4];int m=0;
  for(int i=-14;i<=14;i++)for(int j=-14;j<=14;j++)for(int h=0;h<(K==3?2:1);h++){double x,y,t=0;
    if(K==3){x=i+0.5*j+(h?0.5:0);y=j*sqrt(3)/2+(h?sqrt(3)/6:-0);t=h?-M_PI/2:M_PI/2;if(h){x+=0;y+=0;}
      /* up triangle centroid (x0+.5, h/3), down (x0+1, 2h/3) */
      x=i+0.5*j+(h?1:0.5);y=j*sqrt(3)/2+(h?2:1)*sqrt(3)/6;}
    else if(K==4){x=i;y=j;t=M_PI/4;}
    else{double w=2*SR*0.93,hh=2*SA*0.93;x=(i+0.5*(j&1))*w;y=j*hh;t=M_PI/2+((i+j)&1)*M_PI/K;}
    x=x*sc+ox;y=y*sc+oy;double X=x*cos(rot)-y*sin(rot),Y=x*sin(rot)+y*cos(rot);
    double out=0;for(int v=0;v<K;v++){double vx=X+SR*sc*cos(t+rot+2*M_PI*v/K),vy=Y+SR*sc*sin(t+rot+2*M_PI*v/K);double o=0;
      if(!C)o=sqrt(vx*vx+vy*vy)-1;else for(int k=0;k<C;k++)o=fmax(o,cnx[k]*vx+cny[k]*vy-CA);if(o>0)out+=o;}
    q[m][0]=X;q[m][1]=Y;q[m][2]=t+rot;q[m][3]=out;m++;}
  for(int i=0;i<N;i++){int b=i;for(int j=i+1;j<m;j++)if(q[j][3]<q[b][3])b=j;double tmp[4];memcpy(tmp,q[i],32);memcpy(q[i],q[b],32);memcpy(q[b],tmp,32);
    memcpy(c->p[i],q[i],24);c->p[i][3]=sc*0.7;}
}
static double hole(const Cfg*c,double x,double y){double g=C?1e9:1-sqrt(x*x+y*y);if(C)for(int k=0;k<C;k++)g=fmin(g,CA-cnx[k]*x-cny[k]*y);
  for(int i=0;i<N;i++){if(c->p[i][3]<=0)continue;double s=-1e9;double X=x-c->p[i][0],Y=y-c->p[i][1];for(int k=0;k<K;k++){double a=c->p[i][2]+M_PI/K+2*M_PI*k/K;s=fmax(s,cos(a)*X+sin(a)*Y-SA*c->p[i][3]);}g=fmin(g,s);}return g;}
static void move(Cfg*c){
  double r=U();double s0=sum(c)/N;
  if(r<0.45){ /* remove few, reinsert into holes / at random */
    int k=1+(int)(3*U()*U());double mean=s0;int bias=U()<.5;
    for(int q=0;q<k;q++){int i=rnd64()%MB;if(bias)for(int t=0;t<2;t++){int j=rnd64()%MB;if(c->p[j][3]<c->p[i][3])i=j;}
      c->p[i][3]=0;double bx=0,by=0,bg=-1e9;int tr=U()<.3?1:(int)(1+60*U());for(int t=0;t<tr;t++){double x,y;randpt(&x,&y);double g=hole(c,x,y);if(g>bg){bg=g;bx=x;by=y;}}
      c->p[i][0]=bx;c->p[i][1]=by;c->p[i][2]=2*M_PI*U();c->p[i][3]=mean*(0.1+0.6*U());}
    if(U()<.5)for(int i=0;i<MB;i++)c->p[i][3]*=0.97;
  }else if(r<0.65){ /* local scramble */
    double x,y;randpt(&x,&y);double rad=s0*(0.8+1.6*U()),am=0.1+0.7*U();
    for(int i=0;i<MB;i++){double X=c->p[i][0]-x,Y=c->p[i][1]-y;if(X*X+Y*Y<rad*rad){c->p[i][0]+=am*s0*G()*.5;c->p[i][1]+=am*s0*G()*.5;c->p[i][2]+=am*G()*2;c->p[i][3]*=0.6;}}
  }else if(r<0.8){ /* global jitter */
    double am=exp(log(0.02)+U()*log(12));for(int i=0;i<MB;i++){c->p[i][0]+=am*s0*G();c->p[i][1]+=am*s0*G();c->p[i][2]+=am*G()*1.5;c->p[i][3]*=1-am;}
  }else if(r<0.9){ /* swap sizes / rotate one */
    int i=rnd64()%MB,j=rnd64()%MB;double t=c->p[i][3];c->p[i][3]=c->p[j][3];c->p[j][3]=t;if(U()<.5)c->p[i][2]+=M_PI/K*(U()<.5?1:2*U());
  }else{ /* rotate a disc-shaped cluster */
    double x,y;randpt(&x,&y);double rad=s0*(1+2.0*U()),a=(U()<.5?M_PI/K:2*M_PI*U());double ca=cos(a),sa=sin(a);
    for(int i=0;i<MB;i++){double X=c->p[i][0]-x,Y=c->p[i][1]-y;if(X*X+Y*Y<rad*rad){c->p[i][0]=x+ca*X-sa*Y;c->p[i][1]=y+sa*X+ca*Y;c->p[i][2]+=a;c->p[i][3]*=0.8;}}
  }
  for(int i=0;i<MB;i++){double*p=c->p[i];for(int t=0;t<50;t++){int in=1;if(!C)in=p[0]*p[0]+p[1]*p[1]<1;else for(int k=0;k<C;k++)if(cnx[k]*p[0]+cny[k]*p[1]>CA)in=0;if(in)break;p[0]*=.93;p[1]*=.93;}}
  for(int i=0;i<MB;i++)if(fixd[i]){c->p[i][0]=0;if(SYM>0)c->p[i][1]=0;else{double e=M_PI/K;c->p[i][2]=M_PI/2+e*floor((c->p[i][2]-M_PI/2)/e+0.5);}}
  expand(c);
}
static int load(const char*f,Cfg*c){FILE*g=fopen(f,"r");if(!g)return 0;double v;int n=0;if(fscanf(g,"%lf",&v)!=1){fclose(g);return 0;}
  memset(c,0,sizeof*c);while(n<NM&&fscanf(g,"%lf %lf %lf %lf",&c->p[n][0],&c->p[n][1],&c->p[n][2],&c->p[n][3])==4)n++;fclose(g);return n;}
static double fbest(const char*f){FILE*g=fopen(f,"r");double v=-1;if(g){if(fscanf(g,"%lf",&v)!=1)v=-1;fclose(g);}return v;}
static int save(const char*f,Cfg*c,double v){char lk[512],tm[540];snprintf(lk,512,"%s.lock",f);int fd=open(lk,O_CREAT|O_RDWR,0644);flock(fd,LOCK_EX);int ok=0;
  if(v>fbest(f)+1e-12){snprintf(tm,540,"%s.tmp%d",f,getpid());FILE*g=fopen(tm,"w");fprintf(g,"%.17g\n",v);for(int i=0;i<N;i++)fprintf(g,"%.17g %.17g %.17g %.17g\n",c->p[i][0],c->p[i][1],c->p[i][2],c->p[i][3]);fclose(g);rename(tm,f);ok=1;}
  flock(fd,LOCK_UN);close(fd);return ok;}
int main(int ac,char**av){
  K=atoi(av[1]);C=atoi(av[2]);N=atoi(av[3]);double T=atof(av[4]);unsigned long long sd=strtoull(av[5],0,10);const char*bf=av[6];double target=ac>7?atof(av[7]):1e9;
  rs[0]=sd*0x9E3779B97F4A7C15ULL+1;rs[1]=sd^0xD1B54A32D192ED03ULL;for(int i=0;i<20;i++)rnd64();
  SR=1/(2*sin(M_PI/K));SA=1/(2*tan(M_PI/K));for(int k=0;k<K;k++){cb[k]=cos(2*M_PI*k/K);sb[k]=sin(2*M_PI*k/K);cm[k]=cos(M_PI/K+2*M_PI*k/K);sm_[k]=sin(M_PI/K+2*M_PI*k/K);}
  if(C){CA=1/(2*tan(M_PI/C));CR=1/(2*sin(M_PI/C));for(int k=0;k<C;k++){double a=-M_PI/2+2*M_PI*k/C;cnx[k]=cos(a);cny[k]=sin(a);}}else CR=1;
  double t0=now(),best=-1,tb=0;Cfg B,cur,q;long nl=0;int verb=getenv("VERB")!=0;if(getenv("CF"))CF=atof(getenv("CF"));
  /* extra seeds: solutions of neighbouring n */
  Cfg sdv[40];int sn[40],ns=0;for(int a=8;a<ac&&ns<40;a++){int k=load(av[a],&sdv[ns]);if(k>0){sn[ns]=k;ns++;}}
  symsetup(0,0);const char*se=getenv("SYM");int symmode=se?atoi(se):0; /* SYM=1: search in random symmetric subspaces, relax into full space */
  if(symmode){
    double sb[16];for(int i=0;i<16;i++)sb[i]=-1;long tr=0,imp=0;
    while(now()-t0<T){tr++;
      int f,nf;for(;;){double r=U();if(r<0.4){f=-1;nf=N%2+2*(rnd64()%3);if(nf>N)continue;}
        else{if(C==0)f=2+rnd64()%5;else if(C==4)f=U()<.6?2:4;else f=C;nf=N%f;if(nf>1)continue;if(nf==1&&K%f)continue;}
        break;}
      symsetup(f,nf);double s0=typ();
      double tb1=-1;
      for(int z=0;z<5;z++){for(int i=0;i<MB;i++){randpt(&q.p[i][0],&q.p[i][1]);q.p[i][2]=2*M_PI*U();q.p[i][3]=s0*.3;if(fixd[i]){q.p[i][0]=0;if(f>0)q.p[i][1]=0;q.p[i][2]=M_PI/2+(U()<.5?0:M_PI/K);}}
        expand(&q);slp(&q,0.05,1e-4,60);double v=value(&q);nl++;if(v>tb1){tb1=v;cur=q;}}
      slp(&cur,0.03,1e-6,80);double cv=value(&cur),tv=cv;Cfg tc=cur;int stall=0;
      while(stall<60+8*MB&&now()-t0<T){q=cur;move(&q);cutoff=cv*(1-0.03/N);slp(&q,0.04,1e-4,40);cutoff=-1;double v=value(&q);nl++;
        if(v>cv-0.004*cv/N*2){slp(&q,0.01,1e-7,40);v=value(&q);}
        double Tm=0.004*cv/N*(stall%60<30?0.15:1)*2;stall++;
        if(v>cv+1e-7||U()<exp((v-cv)/Tm)){cur=q;cv=v;}
        if(v>tv+1e-7){tv=v;tc=q;stall=0;}
        if(stall==40+4*MB){cur=tc;cv=tv;}}
      /* relax without symmetry */
      symsetup(0,0);q=tc;for(int i=0;i<N;i++)for(int e=0;e<3;e++)q.p[i][e]+=1e-3*s0*G();
      slp(&q,0.01,1e-7,80);slp(&tc,0.001,1e-13,60);if(value(&q)<value(&tc))q=tc;
      Cfg c2=q;double c2v=value(&q);for(int z=0;z<(c2v>0.997*fbest(bf)?3*N:10);z++){q=c2;move(&q);cutoff=c2v*(1-0.01/N);slp(&q,0.04,1e-4,40);cutoff=-1;double v=value(&q);nl++;if(v>c2v-0.002*c2v/N){slp(&q,0.01,1e-7,40);v=value(&q);}if(v>c2v+1e-7){c2v=v;c2=q;z=0;}}
      if(verb)fprintf(stderr,"%.0fs sym %d nf %d: %.8f relaxed %.8f\n",now()-t0,f,nf,tv,c2v);
      if(c2v>best){slp(&c2,0.001,1e-13,60);best=value(&c2);B=c2;tb=now()-t0;imp+=save(bf,&B,best);}
    }
    printf("k%d c%d n%d seed %llu SYM best %.12f at %.0fs traj %ld loc %ld lp %ld\n",K,C,N,sd,best,tb,tr,nl,nlp);return 0;
  }
  if(T<=0){ /* polish mode: refine the configuration in bestfile, write result to argv[7] */
    Cfg z;if(load(bf,&z)!=N){printf("bad seed\n");return 1;}
    for(int t=0;t<24;t++){q=z;double am=t?0.004*(t%6):0;for(int i=0;i<N;i++){q.p[i][0]+=am*z.p[i][3]*G();q.p[i][1]+=am*z.p[i][3]*G();q.p[i][2]+=am*G();q.p[i][3]*=0.99-0.02*(t%4);}
      slp(&q,0.002*(1+t%5),1e-13,200);double v=value(&q);if(v>best){best=v;B=q;}}
    save(av[7],&B,best);printf("%.10f\n",best);return 0;}
  double cv=-1;int stall=0,runs=0;
  while(now()-t0<T){
    if(cv<0||stall>40+6*N){ /* new trajectory */
      double r=U();stall=0;runs++;
      if(runs>1||sd%4!=0||1){
        if(r<0.45&&load(bf,&cur)==N){}
        else if(r<0.7&&ns){int z=rnd64()%ns;cur=sdv[z];int k=sn[z];
          while(k>N){int i=rnd64()%k,j=rnd64()%k;if(cur.p[j][3]<cur.p[i][3])i=j;cur.p[i][0]=cur.p[k-1][0];cur.p[i][1]=cur.p[k-1][1];cur.p[i][2]=cur.p[k-1][2];cur.p[i][3]=cur.p[k-1][3];k--;}
          while(k<N){randpt(&cur.p[k][0],&cur.p[k][1]);cur.p[k][2]=2*M_PI*U();cur.p[k][3]=0.02;k++;}}
        else{ double bv=-1;Cfg bb;for(int z=0;z<6;z++){rstart(&q);slp(&q,0.05,1e-4,60);double v=value(&q);nl++;if(v>bv){bv=v;bb=q;}}cur=bb;}
      }
      slp(&cur,0.03,1e-6,80);cv=value(&cur);nl++;
    }
    q=cur;move(&q);cutoff=cv*(1-0.02/N);slp(&q,0.04,1e-4,40);cutoff=-1;double v=value(&q);nl++;
    if(v>cv-0.004*cv/N){slp(&q,0.01,1e-7,40);v=value(&q);}
    double Tm=0.03*cv/N*(stall%60<30?0.15:1)*0.1;
    if(v>cv+1e-7){cur=q;cv=v;stall=0;}
    else{stall++;if(v>cv-1e-6||U()<exp((v-cv)/Tm)){cur=q;cv=v;}}
    if(v>best+1e-9){B=q;slp(&B,0.001,1e-13,60);double w=value(&B);if(w>best){best=w;tb=now()-t0;save(bf,&B,best);if(verb)fprintf(stderr,"%.1fs %.10f loc %ld\n",tb,best,nl);}
      if(best>target+1e-5&&0)break;}
  }
  printf("k%d c%d n%d seed %llu best %.12f at %.0fs viol %.1e loc %ld lp %ld\n",K,C,N,sd,best,tb,viol(&B),nl,nlp);return 0;}
