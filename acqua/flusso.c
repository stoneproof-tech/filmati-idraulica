


#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define F float
static int X,Y,Z,T,NP,PRE,SS,NB,NS,NK,n,NM,FL;static F dx,O[3],G[3],FP;
#define I(a,b,c) ((a)+X*((b)+Y*(c)))
typedef struct{int d[3];F h,o[3];F*s;F*P;F A[12],B[12],Ai[12],Bi[12];}Corpo;static Corpo*C;
typedef struct{F p[3],r,v[3],a,b,k,e;}Fonte;static Fonte*S;typedef struct{F q[8];}Buco;static Buco*K;typedef struct{F t,q[11];}Forza;static Forza*W;static int NW;static F ADE;
static F(*x)[3],(*v)[3],*sd,*u[3],*w[3],*o_[3],*pr,*r_,*d_,*q_,*z_,*rhs,*dg,*fr,*cap,*cn2,*co;static signed char*ty,*bd,*ok[3],*o2[3];static int*cnt,*fl,*pad,*lab,*cda;
static int st[3];
static void*A_(size_t k){void*p=calloc(k,1);if(!p){fprintf(stderr,"memoria\n");exit(3);}return p;}
static inline F tri(const F*s,const int*D,F a,F b,F c){int i=floorf(a),j=floorf(b),k=floorf(c);if(i<0)i=0,a=0;if(j<0)j=0,b=0;if(k<0)k=0,c=0;if(i>D[0]-2){i=D[0]-2;if(a>i+1)a=i+1;}if(j>D[1]-2){j=D[1]-2;if(b>j+1)b=j+1;}if(k>D[2]-2){k=D[2]-2;if(c>k+1)c=k+1;}F f=a-i,g=b-j,h=c-k;const F*p=s+i+D[0]*(j+D[1]*(size_t)k);int X_=D[0],Y_=D[0]*D[1];
 return (1-h)*((1-g)*((1-f)*p[0]+f*p[1])+g*((1-f)*p[X_]+f*p[X_+1]))+h*((1-g)*((1-f)*p[Y_]+f*p[Y_+1])+g*((1-f)*p[Y_+X_]+f*p[Y_+X_+1]));}
static int DD[3];
static inline F ds(const F*q){return tri(sd,DD,(q[0]-O[0])/dx-.5f,(q[1]-O[1])/dx-.5f,(q[2]-O[2])/dx-.5f);}
static inline void app(const F*M,const F*q,F*r){for(int k=0;k<3;k++)r[k]=M[4*k]*q[0]+M[4*k+1]*q[1]+M[4*k+2]*q[2]+M[4*k+3];}
static void inv(const F*M,F*R){F s=M[0]*M[0]+M[4]*M[4]+M[8]*M[8];if(s<1e-12f)s=1e-12f;for(int i=0;i<3;i++){for(int j=0;j<3;j++)R[4*i+j]=M[4*j+i]/s;R[4*i+3]=0;for(int j=0;j<3;j++)R[4*i+3]-=M[4*j+i]*M[4*j+3]/s;}}
static inline F dc(const Corpo*c,const F*q,F*l){app(c->Bi,q,l);F a=(l[0]-c->o[0])/c->h-.5f,b=(l[1]-c->o[1])/c->h-.5f,d=(l[2]-c->o[2])/c->h-.5f;if(a<-1||b<-1||d<-1||a>c->d[0]||b>c->d[1]||d>c->d[2])return 9;F sc=sqrtf(c->B[0]*c->B[0]+c->B[4]*c->B[4]+c->B[8]*c->B[8]);return sc*tri(c->s,c->d,a,b,d);}
static inline F dist(const F*q,int*chi){F l[3],m=ds(q);*chi=0;for(int i=0;i<NB;i++){F d=dc(C+i,q,l);if(d<m){m=d;*chi=i+1;}}return m;}
static int coll(F*q,F*vv,F dt){int hit=0;const F mg=.12f*dx,e=.5f*dx;for(int g=0;g<3;g++){int c;F d=dist(q,&c);if(d>=mg)break;hit=1;F n_[3],L=0,l[3];for(int k=0;k<3;k++){F a[3]={q[0],q[1],q[2]},b[3]={q[0],q[1],q[2]};a[k]+=e;b[k]-=e;n_[k]=c?dc(C+c-1,a,l)-dc(C+c-1,b,l):ds(a)-ds(b);L+=n_[k]*n_[k];}L=sqrtf(L);if(L<1e-6f)break;F m=mg-d+1e-4f;if(m>1.5f*dx)m=1.5f*dx;for(int k=0;k<3;k++)n_[k]/=L;
  if(vv){F vs[3]={0,0,0};if(c){Corpo*B=C+c-1;F p[3];app(B->Bi,q,l);app(B->A,l,p);for(int k=0;k<3;k++)vs[k]=(q[k]-p[k])/dt;}F r=0;for(int k=0;k<3;k++)r+=(vv[k]-vs[k])*n_[k];if(r<0)for(int k=0;k<3;k++)vv[k]-=r*n_[k];}
  for(int k=0;k<3;k++)q[k]+=m*n_[k];}return hit;}
static inline F samp(F*g,F*q,int k,int*ix,F*wt){F f[3];int c[3];const int D[3]={X,Y,Z};for(int a=0;a<3;a++){F s=(q[a]-O[a])/dx-(a==k?0:.5f);int i=floorf(s);if(i<0)i=0;if(i>D[a]-2)i=D[a]-2;c[a]=i;f[a]=s-i;if(f[a]<0)f[a]=0;if(f[a]>1)f[a]=1;}
 F s=0;for(int m=0;m<8;m++){int A=m&1,B=m>>1&1,E=m>>2;ix[m]=I(c[0]+A,c[1]+B,c[2]+E);wt[m]=(A?f[0]:1-f[0])*(B?f[1]:1-f[1])*(E?f[2]:1-f[2]);if(g)s+=wt[m]*g[ix[m]];}return s;}
static F dot(F*a,F*b,int m){double s=0;
#pragma omp parallel for reduction(+:s)
 for(int i=0;i<m;i++)s+=(double)a[fl[i]]*b[fl[i]];return s;}
static F U(void){return (rand()%2001-1000)*1e-3f;}
#define RD(p,s,k) if(fread(p,s,k,f_)!=(size_t)(k)){fprintf(stderr,"scena incompleta\n");return 4;}
int main(int c_,char**av){FILE*f_=fopen(av[1],"rb");int H[14];F HF[10];RD(H,4,14)RD(HF,4,10)X=H[1];Y=H[2];Z=H[3];NP=H[4];PRE=H[5];SS=H[6];NB=H[7];NS=H[8];NK=H[9];n=H[10];NM=H[11];FL=H[12];NW=H[13];ADE=HF[9];T=X*Y*Z;dx=HF[0];for(int k=0;k<3;k++){O[k]=HF[1+k];G[k]=HF[4+k];}FP=HF[7];F OGNI=HF[8];st[0]=1;st[1]=X;st[2]=X*Y;DD[0]=X;DD[1]=Y;DD[2]=Z;
 sd=A_(4L*T);RD(sd,4,T)C=A_(sizeof(Corpo)*(NB+1));for(int i=0;i<NB;i++){Corpo*c=C+i;RD(c->d,4,3)RD(&c->h,4,1)RD(c->o,4,3)size_t m=(size_t)c->d[0]*c->d[1]*c->d[2];c->s=A_(4*m);RD(c->s,4,m)c->P=A_(48L*NP);RD(c->P,4,12L*NP)}
 S=A_(sizeof(Fonte)*(NS+1));if(NS)RD(S,sizeof(Fonte),NS)K=A_(sizeof(Buco)*(NK+1));if(NK)RD(K,sizeof(Buco),NK)
 W=A_(sizeof(Forza)*(NW+1));if(NW)RD(W,sizeof(Forza),NW)
 x=A_(12L*NM);v=A_(12L*NM);RD(x,12,n)if(FL&2){RD(v,12,n)}fclose(f_);
 for(int k=0;k<3;k++){u[k]=A_(4L*T);w[k]=A_(4L*T);o_[k]=A_(4L*T);ok[k]=A_(T);o2[k]=A_(T);}pr=A_(4L*T);r_=A_(4L*T);d_=A_(4L*T);q_=A_(4L*T);z_=A_(4L*T);rhs=A_(4L*T);dg=A_(4L*T);fr=A_(4L*T);cap=A_(4L*T);cn2=A_(4L*T);co=A_(4L*T);ty=A_(T);bd=A_(T);cnt=A_(4L*T);fl=A_(4L*T);pad=A_(4L*T);lab=A_(4L*T);cda=A_(4L*T);
 F dt=1.f/24*OGNI/SS;F*em=A_(4L*(NS+1));srand(1);const F h=.5f*dx;fprintf(stderr,"griglia %dx%dx%d particelle %d corpi %d fonti %d\n",X,Y,Z,n,NB,NS);
 for(int i=0;i<NB;i++){memcpy(C[i].B,C[i].P,48);inv(C[i].B,C[i].Bi);}
 for(int f=-PRE;f<NP;f++){int its=0;for(int s=0;s<SS;s++){F t=(F)(s+1)/SS;
  for(int i=0;i<NB;i++){Corpo*c=C+i;memcpy(c->A,c->B,48);memcpy(c->Ai,c->Bi,48);if(f>=1)for(int k=0;k<12;k++)c->B[k]=c->P[12L*(f-1)+k]+(c->P[12L*f+k]-c->P[12L*(f-1)+k])*t;inv(c->B,c->Bi);}
  
  for(int i=0;i<NS;i++){Fonte*q=S+i;if(f+t<q->a||f+t>=q->b)continue;F V=sqrtf(q->v[0]*q->v[0]+q->v[1]*q->v[1]+q->v[2]*q->v[2]);if(V<1e-4f)continue;F apre=q->k>0?fminf(1,(f+t-q->a)/q->k):1;F D[3]={q->v[0]/V,q->v[1]/V,q->v[2]/V},a[3]={fabsf(D[0])<.9f,fabsf(D[0])>=.9f,0},b[3];F s_=a[0]*D[0]+a[1]*D[1]+a[2]*D[2];for(int k=0;k<3;k++)a[k]-=s_*D[k];s_=sqrtf(a[0]*a[0]+a[1]*a[1]+a[2]*a[2]);for(int k=0;k<3;k++)a[k]/=s_;b[0]=D[1]*a[2]-D[2]*a[1];b[1]=D[2]*a[0]-D[0]*a[2];b[2]=D[0]*a[1]-D[1]*a[0];
   em[i]+=V*apre*dt;while(em[i]>=h){em[i]-=h;int m=q->r/h+1;for(int A=-m;A<=m;A++)for(int B=-m;B<=m;B++){F A1=A*h,B1=B*h;if(A1*A1+B1*B1>q->r*q->r||n>=NM-2)continue;for(int k=0;k<3;k++){x[n][k]=q->p[k]+a[k]*(A1+U()*.05f*h)+b[k]*(B1+U()*.05f*h)+D[k]*em[i];v[n][k]=q->v[k]*(.4f+.6f*apre)+U()*q->e*V;}n++;}}}
  for(int k=0;k<3;k++){memset(u[k],0,4L*T);memset(w[k],0,4L*T);}memset(cnt,0,4L*T);
  int a0=X,a1=0,b0=Y,b1=0,e0=Z,e1=0;for(int i=0;i<n;i++){int a=(x[i][0]-O[0])/dx,b=(x[i][1]-O[1])/dx,e=(x[i][2]-O[2])/dx;if(a<a0)a0=a;if(a>a1)a1=a;if(b<b0)b0=b;if(b>b1)b1=b;if(e<e0)e0=e;if(e>e1)e1=e;}a0-=4;b0-=4;e0-=4;a1+=5;b1+=5;e1+=5;if(a0<1)a0=1;if(b0<1)b0=1;if(e0<1)e0=1;if(a1>X-1)a1=X-1;if(b1>Y-1)b1=Y-1;if(e1>Z-1)e1=Z-1;if(a1<=a0||b1<=b0||e1<=e0){a0=b0=e0=1;a1=b1=e1=2;}int uno=f==-PRE&&s==0;
  #pragma omp parallel for schedule(static,1)
  for(int k=0;k<3;k++){int ix[8];F wt[8];for(int i=0;i<n;i++){samp(0,x[i],k,ix,wt);for(int m=0;m<8;m++){u[k][ix[m]]+=wt[m]*v[i][k];w[k][ix[m]]+=wt[m];}}for(int e=e0-1;e<=e1;e++)for(int b=b0-1;b<=b1;b++)for(int a=a0-1;a<=a1;a++){int i=I(a,b,e);ok[k][i]=w[k][i]>1e-4f;if(ok[k][i])u[k][i]/=w[k][i];}memcpy(o_[k],u[k],4L*T);}
  for(int i=0;i<n;i++){int a=(x[i][0]-O[0])/dx,b=(x[i][1]-O[1])/dx,e=(x[i][2]-O[2])/dx;if(a>=0&&b>=0&&e>=0&&a<X&&b<Y&&e<Z)cnt[I(a,b,e)]++;}
  if(NB||uno){int A0=uno?0:a0-1,A1=uno?X:a1+1,B0=uno?0:b0-1,B1=uno?Y:b1+1,E0=uno?0:e0-1,E1=uno?Z:e1+1;
  #pragma omp parallel for
  for(int e=E0;e<E1;e++)for(int b=B0;b<B1;b++)for(int a=A0;a<A1;a++){int i=I(a,b,e),chi=0;F q[3]={O[0]+(a+.5f)*dx,O[1]+(b+.5f)*dx,O[2]+(e+.5f)*dx},D=NB?dist(q,&chi):sd[i];bd[i]=D<=0?1+chi:0;F g=.5f+D/dx;fr[i]=g<0?0:g>1?1:g;}
  #pragma omp parallel for
  for(int e=uno?1:e0;e<(uno?Z-1:e1);e++)for(int b=uno?1:b0;b<(uno?Y-1:b1);b++)for(int a=uno?1:a0;a<(uno?X-1:a1);a++){int i=I(a,b,e);pad[i]=-1;if(!bd[i]||fr[i]<=0)continue;F m=0;for(int k=2;k>=0;k--)for(int g=1;g>=-1;g-=2){int j=i+g*st[k];if(!bd[j]&&fr[j]>m+.05f){m=fr[j];pad[i]=j;}}}
  for(int e=E0;e<E1;e++)memcpy(cap+(size_t)X*Y*e,fr+(size_t)X*Y*e,4L*X*Y);for(int e=uno?1:e0;e<(uno?Z-1:e1);e++)for(int b=uno?1:b0;b<(uno?Y-1:b1);b++)for(int a=uno?1:a0;a<(uno?X-1:a1);a++){int i=I(a,b,e);if(pad[i]>=0)cap[pad[i]]+=fr[i];}}
  int m=0;memset(ty,0,T);for(int e=e0-1;e<=e1;e++)for(int b=b0-1;b<=b1;b++)for(int a=a0-1;a<=a1;a++){int i=I(a,b,e);ty[i]=bd[i]?2:(a<1||b<1||e<1||a>X-2||b>Y-2||e>Z-2)?0:cnt[i]?1:0;cn2[i]=cnt[i];if(ty[i]==1)fl[m++]=i;}
  for(int e=e0;e<e1;e++)for(int b=b0;b<b1;b++)for(int a=a0;a<a1;a++){int i=I(a,b,e);if(pad[i]>=0&&cnt[i]){cn2[pad[i]]+=cnt[i];if(ty[pad[i]]==0){ty[pad[i]]=1;fl[m++]=pad[i];}}}
  for(int k=0;k<3;k++)if(G[k]!=0)for(int e=e0-1;e<=e1;e++)for(int b=b0-1;b<=b1;b++)for(int a=a0-1;a<=a1;a++)u[k][I(a,b,e)]+=G[k]*dt;
  
  for(int b_=0;b_<NW;b_++){F*q=W[b_].q;int tp=W[b_].t+.5f;if(tp==1&&(f<q[7]||f>q[8]))continue;if(tp>1&&(f<q[6]||f>q[7]))continue;F E=expf(-q[6]*dt);
   #pragma omp parallel for
   for(int e=e0;e<=e1;e++)for(int b=b0;b<=b1;b++)for(int a=a0;a<=a1;a++){int i=I(a,b,e);F p[3]={O[0]+(a+.5f)*dx,O[1]+(b+.5f)*dx,O[2]+(e+.5f)*dx};
    if(tp==1){if(p[0]>q[0]&&p[1]>q[1]&&p[2]>q[2]&&p[0]<q[3]&&p[1]<q[4]&&p[2]<q[5])for(int k=0;k<3;k++)u[k][i]*=E;continue;}
    if(p[2]<q[3]||p[2]>q[4])continue;F xx=p[0]-q[0],yy=p[1]-q[1],r2=xx*xx+yy*yy,R2=q[2]*q[2];if(r2>4*R2)continue;F g=exp(-r2/R2);if(tp==2){F d2=.06f*R2+r2,ru=sqrtf(d2);u[0][i]-=dt*q[5]*g*yy/ru;u[1][i]+=dt*q[5]*g*xx/ru;}else if(tp==3)u[2][i]+=dt*q[5]*g*(.6f+.4f*sinf(f*2.3f));}}
  
  for(int j=0;j<m;j++)lab[fl[j]]=-1;for(int j=0;j<m;j++){if(lab[fl[j]]!=-1)continue;int h0=0,h1=0,aria=0;cda[h1++]=fl[j];lab[fl[j]]=0;while(h0<h1){int i=cda[h0++];for(int k=0;k<3;k++)for(int g=-1;g<2;g+=2){int p=i+g*st[k];if(ty[p]==0)aria=1;else if(ty[p]==1&&lab[p]==-1){lab[p]=0;cda[h1++]=p;}}}for(int q=0;q<h1;q++)co[cda[q]]=aria?1e-6f:.08f;}
  #pragma omp parallel for
  for(int e=e0;e<=e1;e++)for(int b=b0;b<=b1;b++)for(int a=a0;a<=a1;a++){int i=I(a,b,e);for(int k=0;k<3;k++)if(ty[i]==2||ty[i-st[k]]==2){F sv=0;int B_=bd[i]>bd[i-st[k]]?bd[i]:bd[i-st[k]];if(B_>1){Corpo*c=C+B_-2;F q[3]={O[0]+(a+(k!=0)*.5f)*dx,O[1]+(b+(k!=1)*.5f)*dx,O[2]+(e+(k!=2)*.5f)*dx},l[3],p[3];app(c->Ai,q,l);app(c->B,l,p);sv=(p[k]-q[k])/dt;}u[k][i]=sv;ok[k][i]=1;}}
  #pragma omp parallel for
  for(int j=0;j<m;j++){int i=fl[j],in=1;F dv=0,g=0;for(int k=0;k<3;k++){dv+=u[k][i+st[k]]-u[k][i];g+=(ty[i+st[k]]!=2)+(ty[i-st[k]]!=2);in&=ty[i+st[k]]!=0&&ty[i-st[k]]!=0;}dg[i]=(g>0?g:1)+co[i];F ex=(cn2[i]-8*cap[i])/8.f;if(ex>1)ex=1;if(!in&&ex<0)ex=0;if(ex<-.5f)ex=-.5f;rhs[i]=-dv+ex*.12f*dx/dt;r_[i]=rhs[i];pr[i]=0;d_[i]=z_[i]=r_[i]/dg[i];}
  F rz=m?dot(r_,z_,m):0,r0=rz;int it=0;for(;it<300&&rz>1e-7f*r0+1e-9f;it++){
   #pragma omp parallel for
   for(int j=0;j<m;j++){int i=fl[j];F a=dg[i]*d_[i];for(int k=0;k<3;k++){if(ty[i+st[k]]==1)a-=d_[i+st[k]];if(ty[i-st[k]]==1)a-=d_[i-st[k]];}q_[i]=a;}
   F al=rz/(dot(d_,q_,m)+1e-20f);
   #pragma omp parallel for
   for(int j=0;j<m;j++){int i=fl[j];pr[i]+=al*d_[i];r_[i]-=al*q_[i];z_[i]=r_[i]/dg[i];}
   F rn=dot(r_,z_,m),be=rn/rz;rz=rn;
   #pragma omp parallel for
   for(int j=0;j<m;j++){int i=fl[j];d_[i]=z_[i]+be*d_[i];}}its+=it;
  #pragma omp parallel for
  for(int e=e0-1;e<=e1;e++)for(int b=b0-1;b<=b1;b++)for(int a=a0-1;a<=a1;a++){int i=I(a,b,e);if(ty[i]!=1)pr[i]=0;}
  #pragma omp parallel for
  for(int e=e0;e<=e1;e++)for(int b=b0;b<=b1;b++)for(int a=a0;a<=a1;a++){int i=I(a,b,e);for(int k=0;k<3;k++)if(ty[i]!=2&&ty[i-st[k]]!=2&&(ty[i]==1||ty[i-st[k]]==1))u[k][i]-=pr[i]-pr[i-st[k]];}
  #pragma omp parallel for
  for(int k=0;k<3;k++)for(int l=0;l<3;l++){memcpy(o2[k],ok[k],T);for(int e=e0;e<e1;e++)for(int b=b0;b<b1;b++)for(int a=a0;a<a1;a++){int i=I(a,b,e);if(ok[k][i])continue;F Q=0;int N=0;for(int g=0;g<3;g++){if(ok[k][i+st[g]]){Q+=u[k][i+st[g]];N++;}if(ok[k][i-st[g]]){Q+=u[k][i-st[g]];N++;}}if(N){u[k][i]=Q/N;o2[k][i]=1;}}memcpy(ok[k],o2[k],T);}
  #pragma omp parallel for
  for(int i=0;i<n;i++){int ix[8];F wt[8],pv[3],q[3];for(int k=0;k<3;k++){F a=samp(u[k],x[i],k,ix,wt),b=0;for(int g=0;g<8;g++)b+=wt[g]*o_[k][ix[g]];pv[k]=a;v[i][k]=FP*(v[i][k]+a-b)+(1-FP)*a;if(f<-4)v[i][k]*=.92f;}
   if(ADE>0){int c;F d=dist(x[i],&c);if(d<1.6f*dx){F n_[3],L=0,l[3],e=.5f*dx;for(int k=0;k<3;k++){F a[3]={x[i][0],x[i][1],x[i][2]},b[3]={x[i][0],x[i][1],x[i][2]};a[k]+=e;b[k]-=e;n_[k]=c?dc(C+c-1,a,l)-dc(C+c-1,b,l):ds(a)-ds(b);L+=n_[k]*n_[k];}L=sqrtf(L)+1e-9f;for(int k=0;k<3;k++){F A=-ADE*dt*n_[k]/L;v[i][k]+=A;pv[k]+=A;}}}   
   F sp=sqrtf(pv[0]*pv[0]+pv[1]*pv[1]+pv[2]*pv[2]);int N=1+(int)(sp*dt/(.55f*dx));if(N>14)N=14;F h_=dt/N;for(int j=0;j<N;j++){if(j)for(int k=0;k<3;k++)pv[k]=samp(u[k],x[i],k,ix,wt);for(int k=0;k<3;k++)q[k]=x[i][k]+.5f*h_*pv[k];for(int k=0;k<3;k++){F a=samp(u[k],q,k,ix,wt);x[i][k]+=h_*a;}coll(x[i],v[i],dt);}   
   F vm=v[i][0]*v[i][0]+v[i][1]*v[i][1]+v[i][2]*v[i][2];if(vm>3600)for(int k=0;k<3;k++)v[i][k]*=60/sqrtf(vm);}
  {int j=0;for(int i=0;i<n;i++){int via=0;for(int k=0;k<3&&!via;k++)via=x[i][k]<O[k]+1.02f*dx||x[i][k]>O[k]+DD[k]*dx-1.02f*dx;for(int b=0;b<NK&&!via;b++){F*q=K[b].q;via=f>=q[6]&&f<=q[7]&&x[i][0]>q[0]&&x[i][0]<q[3]&&x[i][1]>q[1]&&x[i][1]<q[4]&&x[i][2]>q[2]&&x[i][2]<q[5];}if(via)continue;if(j!=i){memcpy(x[j],x[i],12);memcpy(v[j],v[i],12);}j++;}n=j;}
  }
  if(f>=0){char b[300];sprintf(b,"%s/%04d.bin",av[2],f);FILE*o=fopen(b,"wb");fwrite(x,12,n,o);fclose(o);if(FL&1){sprintf(b,"%s/%04d.vel",av[2],f);o=fopen(b,"wb");fwrite(v,12,n,o);fclose(o);}}
  if(f%12==0){double z=0;F M=0;for(int i=0;i<n;i++){z+=x[i][2];F q=v[i][0]*v[i][0]+v[i][1]*v[i][1]+v[i][2]*v[i][2];if(q>M)M=q;}fprintf(stderr,"passo %d particelle %d altezza media %.3f velocita massima %.1f giri %d\n",f,n,z/(n+1),sqrtf(M),its/SS);}
 }}
