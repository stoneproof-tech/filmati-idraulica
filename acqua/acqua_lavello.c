


#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define F float
#define NM 1300000
enum{X=74,Y=88,Z=62,T=X*Y*Z}; static const F dx=.05f,O[3]={-1.85f,-2.20f,-2.70f};
static F x[NM][3],v[NM][3];static int n;
static F u[3][T],w[3][T],o_[3][T],pr[T],r_[T],d_[T],q_[T],z_[T],rhs[T],dg[T];static signed char ty[T],tasca[T];static int cnt[T],fl[T],pad[T];static F fr[T],frS[T],cap[T],cn2[T];static int padS[T];static char ok[3][T],cup[T],o2[3][T];
#define I(a,b,c) ((a)+X*((b)+Y*(c)))
typedef struct{F x,y,z,inc,g;}Posa; static Posa P0,P1,PO[4000]; static int aperto=0,senza=0;
static const F HW=1.70f,HD=2.02f,RA=.74f,PIANO=.034f,Z1=-1.366f,ZB=-1.806f,ZF=-1.916f,SC=1.1f,ZC=.409f;

static inline F rientra(F z){if(z>=PIANO)return 0;F h=PIANO-z;if(h<.09f){F c=1-h/.09f;return .09f*sqrtf(1-c*c);}if(z>=Z1)return .09f+.055f*(h-.09f)/1.31f;F s=(Z1-z)/.44f;if(s>1)s=1;return .145f+.44f*(1-sqrtf(1-s*s));}
static inline F piletta(F z){if(z>ZF-.10f)return .435f-.015f*(ZF-z)/.10f;if(z>ZF-.42f)return .42f-.01f*(ZF-.10f-z)/.32f;if(z>ZF-.52f)return .41f-.05f*(ZF-.42f-z)/.10f;if(z>ZF-.56f)return .36f-.16f*(ZF-.52f-z)/.04f;return .19f;}
static inline F fondo(F a,F b,F ro){if(ro<.555f)return ZF;if(ro<.60f)return -1.861f-.055f*(.60f-ro)/.045f;F c=fabsf(a)/ro,s=fabsf(b)/ro,e=fminf(1.115f/fmaxf(c,1e-4f),1.435f/fmaxf(s,1e-4f)),t=(e-ro)/(e-.60f);if(t<0)t=0;if(t>1)t=1;return ZB-.055f*t;}

static inline F raggio(F z){if(z<0)return 0;if(z<.014f)return .579f+.021f*z/.014f;if(z<.036f)return .600f-.011f*(z-.014f)/.022f;if(z<.055f)return .589f-.036f*(z-.036f)/.019f;if(z<ZC){F s=(z-.055f)/(ZC-.055f);return .180f+.373f*powf(sqrtf(fmaxf(0,1-s*s)),.974f);}if(z<.759f)return .171f-.028f*(z-ZC)/.35f;if(z<3.235f)return .125f-.013f*(z-.70f)/2.535f;return 0;}
static inline F fattore(F g){return g>=0?1-.55f*g:1-.12f*g;}
static inline F molla(F z,F g){F s=fattore(g);return z<ZC*s?z/s:z+ZC*(1-s);}           
static inline F preme(F z,F g){F s=fattore(g);return z<ZC?z*s:z-ZC*(1-s);}
static inline void dentro(const Posa*p,const F*q,F*l){F a=(q[0]-p->x)/SC,b=(q[1]-p->y)/SC,c=(q[2]-p->z)/SC,C=cosf(p->inc),S=sinf(p->inc);l[0]=a*C-c*S;l[1]=b;l[2]=a*S+c*C;}
static inline void fuori(const Posa*p,const F*l,F*q){F C=cosf(p->inc),S=sinf(p->inc);q[0]=p->x+SC*(l[0]*C+l[2]*S);q[1]=p->y+SC*l[1];q[2]=p->z+SC*(-l[0]*S+l[2]*C);}
static int coll(F*q){int hit=0;const F mg=.006f;
 if(q[2]>ZB-.02f){F d=rientra(q[2]<ZB?ZB:q[2])+mg,r=fmaxf(.30f,RA-.75f*d),hx=HW-d,hy=HD-d,ax=fabsf(q[0])-(hx-r),ay=fabsf(q[1])-(hy-r);if(q[2]<PIANO+.3f){
  if(ax>0&&ay>0){F k=sqrtf(ax*ax+ay*ay);if(k>r){F s=r/k;q[0]=copysignf(hx-r+ax*s,q[0]);q[1]=copysignf(hy-r+ay*s,q[1]);hit=1;}}else{if(ax>r){q[0]=copysignf(hx,q[0]);hit=1;}if(ay>r){q[1]=copysignf(hy,q[1]);hit=1;}}}}
 F ro=sqrtf(q[0]*q[0]+q[1]*q[1])+1e-6f;
 if(ro<.44f||q[2]<ZF-.02f){if(q[2]<ZF){F R=piletta(q[2])-mg;if(ro>R){q[0]*=R/ro;q[1]*=R/ro;hit=1;}if(!aperto&&q[2]<-2.42f){q[2]=-2.42f;hit=1;}}}
 else{F f=fondo(q[0],q[1],ro)+mg;if(q[2]<f){q[2]=f;hit=1;}}
 if(!senza){F l[3];dentro(&P1,q,l);if(l[2]>0&&l[2]<3.3f&&fabsf(l[0])<.7f&&fabsf(l[1])<.7f){F zm=molla(l[2],P1.g),d=sqrtf(l[0]*l[0]+l[1]*l[1])+1e-6f,R=raggio(zm)*(1+.13f*fmaxf(0,P1.g)*(zm<ZC*.92f?sinf(3.1416f*zm/(ZC*.92f)):0))+.004f;
  if(d<R){F e=R-d;if(l[2]<e&&l[2]<.16f&&P1.z>-1.80f)l[2]=-.004f;else{l[0]*=R/d;l[1]*=R/d;}fuori(&P1,l,q);hit|=2;}}}
 return hit;}

static F quanta(int a,int b,int e){int k=0;for(int m=0;m<64;m++){F q[3]={O[0]+(a+((m&3)+.5f)/4)*dx,O[1]+(b+((m>>2&3)+.5f)/4)*dx,O[2]+(e+((m>>4)+.5f)/4)*dx};k+=!coll(q);}return k/64.f;}
static inline void centro(int a,int b,int e,F*q){q[0]=O[0]+(a+.5f)*dx;q[1]=O[1]+(b+.5f)*dx;q[2]=O[2]+(e+.5f)*dx;}
static void presta(int a0,int a1,int b0,int b1,int e0,int e1){static const int st[3]={1,X,X*Y};
 for(int e=e0;e<e1;e++)for(int b=b0;b<b1;b++)for(int a=a0;a<a1;a++){int i=I(a,b,e);pad[i]=-1;if(fr[i]<=0||fr[i]>=1)continue;F q[3];centro(a,b,e,q);if(!coll(q))continue;F m=0;for(int k=2;k>=0;k--)for(int g=1;g>=-1;g-=2){int j=i+g*st[k];if(fr[j]<=m+.05f)continue;F r[3];centro(a+(k==0)*g,b+(k==1)*g,e+(k==2)*g,r);if(!coll(r)){m=fr[j];pad[i]=j;}}}}
static void tagli(void){memcpy(fr,frS,sizeof fr);memcpy(pad,padS,sizeof pad);if(!senza&&P1.z<.4f){int a0=(P1.x-1.1f-O[0])/dx,a1=a0+44,b0=(P1.y-.95f-O[1])/dx,b1=b0+38,e0=(P1.z-.45f-O[2])/dx,e1=e0+36;if(a0<1)a0=1;if(b0<1)b0=1;if(e0<1)e0=1;if(a1>X-1)a1=X-1;if(b1>Y-1)b1=Y-1;if(e1>Z-1)e1=Z-1;
 #pragma omp parallel for schedule(dynamic,2)
 for(int e=e0;e<e1;e++)for(int b=b0;b<b1;b++)for(int a=a0;a<a1;a++){int i=I(a,b,e);if(frS[i]<=0)continue;F q[3],l[3];centro(a,b,e,q);dentro(&P1,q,l);if(l[2]<-.09f||l[2]>3.3f)continue;F zm=molla(l[2],P1.g),d=sqrtf(l[0]*l[0]+l[1]*l[1]),R=raggio(zm<0?0:zm);if(l[2]<.09f?d>R+.10f+.13f:d>R*(1+.13f*fmaxf(0,P1.g))+.09f)continue;if(l[2]>.09f&&d<R-.09f){fr[i]=0;continue;}fr[i]=quanta(a,b,e);}
 presta(a0,a1,b0,b1,e0,e1);}
 memcpy(cap,fr,sizeof cap);for(int i=0;i<T;i++)if(pad[i]>=0)cap[pad[i]]+=fr[i];}
static inline void velsol(const F*q,F dt,F*s){F l[3],m[3];dentro(&P0,q,l);l[2]=preme(molla(l[2],P0.g),P1.g);fuori(&P1,l,m);for(int k=0;k<3;k++)s[k]=(m[k]-q[k])/dt;}
static inline F samp(F*g,F*q,int k,int*ix,F*wt){F f[3];int c[3];const int D[3]={X,Y,Z};for(int a=0;a<3;a++){F s=(q[a]-O[a])/dx-(a==k?0:.5f);int i=floorf(s);if(i<0)i=0;if(i>D[a]-2)i=D[a]-2;c[a]=i;f[a]=s-i;if(f[a]<0)f[a]=0;if(f[a]>1)f[a]=1;}
 F s=0;for(int m=0;m<8;m++){int A=m&1,B=m>>1&1,C=m>>2;ix[m]=I(c[0]+A,c[1]+B,c[2]+C);wt[m]=(A?f[0]:1-f[0])*(B?f[1]:1-f[1])*(C?f[2]:1-f[2]);if(g)s+=wt[m]*g[ix[m]];}return s;}
static F dot(F*a,F*b,int m){double s=0;
#pragma omp parallel for reduction(+:s)
 for(int i=0;i<m;i++)s+=(double)a[fl[i]]*b[fl[i]];return s;}
static F U(void){return (rand()%2001-1000)*1e-3f;}
int main(int c,char**av){FILE*sf=fopen(av[1],"r");F LIV,VU,GI,BX=0,BY=0,BA=0;int B0=0,B1=-1;int NP,PRE,APRI,RUB;if(fscanf(sf,"%f %d %d %d %d %f %f %f %f %d %d %f",&LIV,&NP,&PRE,&APRI,&RUB,&VU,&GI,&BX,&BY,&B0,&B1,&BA)!=12)return 1;for(int i=0;i<NP;i++)if(fscanf(sf,"%f %f %f %f %f",&PO[i].x,&PO[i].y,&PO[i].z,&PO[i].inc,&PO[i].g)!=5)return 2;fclose(sf);
 int SS=c>3?atoi(av[3]):4;const F RX=-.75f,RY=.35f;F dt=1.f/24/SS,em=0;srand(1);P0=P1=PO[0];
 for(F a=-1.7f;a<1.7f;a+=.025f)for(F b=-2.0f;b<2.0f;b+=.025f)for(F e=-2.41f;e<LIV;e+=.025f){F q[3]={a+U()*.006f,b+U()*.006f,e+U()*.006f},k[3];memcpy(k,q,12);if(!coll(k)&&n<NM-20000)memcpy(x[n++],q,12);}
 int st[3]={1,X,X*Y};
 {int vs=senza;senza=1;
  #pragma omp parallel for
  for(int e=0;e<Z;e++)for(int b=0;b<Y;b++)for(int a=0;a<X;a++)frS[I(a,b,e)]=quanta(a,b,e);
  memcpy(fr,frS,sizeof fr);presta(1,X-1,1,Y-1,1,Z-1);memcpy(padS,pad,sizeof pad);senza=vs;}fprintf(stderr,"particelle %d\n",n);
 for(int f=-PRE;f<NP;f++){int its=0;for(int s=0;s<SS;s++){F t=(F)(s+1)/SS;P0=P1;if(f>=1){Posa*A=&PO[f-1],*B=&PO[f];
    #define M_(k) P1.k=A->k+(B->k-A->k)*t
    M_(x);M_(y);M_(z);M_(inc);M_(g);}
  aperto=APRI>=0&&f>=APRI;
  if(f>=1&&f<RUB){em+=6.5f*dt;while(em>=.025f){em-=.025f;for(int a=-5;a<6;a++)for(int b=-5;b<6;b++){F A=a*.024f,B=b*.024f;if(A*A+B*B>.0125f||n>=NM-200)continue;x[n][0]=RX+A+U()*.05f*dx;x[n][1]=RY+B+U()*.05f*dx;x[n][2]=.34f-em;v[n][0]=v[n][1]=0;v[n][2]=-13.f;n++;}}}
  memset(u,0,sizeof u);memset(w,0,sizeof w);memset(cnt,0,sizeof cnt);
  #pragma omp parallel for schedule(static,1)
  for(int k=0;k<3;k++){int ix[8];F wt[8];for(int i=0;i<n;i++){samp(0,x[i],k,ix,wt);for(int m=0;m<8;m++){u[k][ix[m]]+=wt[m]*v[i][k];w[k][ix[m]]+=wt[m];}}for(int i=0;i<T;i++){ok[k][i]=w[k][i]>1e-4f;if(ok[k][i])u[k][i]/=w[k][i];}}
  memcpy(o_,u,sizeof u);
  for(int i=0;i<n;i++){int a=(x[i][0]-O[0])/dx,b=(x[i][1]-O[1])/dx,e=(x[i][2]-O[2])/dx;if(a>=0&&b>=0&&e>=0&&a<X&&b<Y&&e<Z)cnt[I(a,b,e)]++;}
  #pragma omp parallel for
  for(int e=0;e<Z;e++)for(int b=0;b<Y;b++)for(int a=0;a<X;a++){int i=I(a,b,e);F q[3]={O[0]+(a+.5f)*dx,O[1]+(b+.5f)*dx,O[2]+(e+.5f)*dx};int h=coll(q);cup[i]=h&2;ty[i]=(h||a<1||b<1||a>X-2||b>Y-2)?2:cnt[i]?1:0;tasca[i]=!senza&&P1.z<-1.72f&&q[2]<P1.z+.06f&&q[0]*q[0]+q[1]*q[1]<.348f;if(e<1)ty[i]=2;if(e>Z-2&&ty[i]==1)ty[i]=0;}
  for(int i=0;i<T;i++)u[2][i]-=98.1f*dt;
  if(f>=B0&&f<B1){F yb=BY+.34f*sinf(f*2.1f)*cosf(f*.7f),xb=BX+.05f*sinf(f*3.3f),am=BA*(.55f+.45f*sinf(f*1.9f));      
   for(int i=0;i<T;i++){int a=i%X,b=i/X%Y,e=i/(X*Y);F q0=O[0]+(a+.5f)*dx-xb,q1=O[1]+(b+.5f)*dx-yb,q2=O[2]+e*dx;if(q0*q0+q1*q1<.05f&&q2>-1.80f)u[2][i]+=dt*am*exp(-(q0*q0+q1*q1)/.012f);}}
  if(aperto&&GI!=0&&f<APRI+30){
  #pragma omp parallel for
  for(int e=1;e<Z;e++)for(int b=1;b<Y;b++)for(int a=1;a<X;a++){int i=I(a,b,e);F xu=O[0]+a*dx,yu=O[1]+(b+.5f)*dx,xv=O[0]+(a+.5f)*dx,yv=O[1]+b*dx,ru=xu*xu+yu*yu,rv=xv*xv+yv*yv;u[0][i]-=dt*GI*yu/(.25f+ru)*exp(-ru/1.8f)*1.2f;u[1][i]+=dt*GI*xv/(.25f+rv)*exp(-rv/1.8f)*1.2f;}}   
  tagli();
  int m=0;for(int i=0;i<T;i++)cn2[i]=cnt[i];for(int i=0;i<T;i++)if(pad[i]>=0&&cnt[i])cn2[pad[i]]+=cnt[i];
  #pragma omp parallel for
  for(int e=1;e<Z;e++)for(int b=1;b<Y;b++)for(int a=1;a<X;a++){int i=I(a,b,e);for(int k=0;k<3;k++)if(ty[i]==2||ty[i-st[k]]==2){F sv=0;if(cup[i]||cup[i-st[k]]){F q[3]={O[0]+(a+(k!=0)*.5f)*dx,O[1]+(b+(k!=1)*.5f)*dx,O[2]+(e+(k!=2)*.5f)*dx},V[3];velsol(q,dt,V);sv=V[k];}if(k==2&&e==1&&aperto){F X_=O[0]+(a+.5f)*dx,Y_=O[1]+(b+.5f)*dx;if(X_*X_+Y_*Y_<.036f)sv=-VU*fminf(1,(f-APRI)/10.f+.15f);}u[k][i]=sv;ok[k][i]=1;}}
  for(int i=0;i<T;i++)if(ty[i]==1)fl[m++]=i;
  #pragma omp parallel for
  for(int j=0;j<m;j++){int i=fl[j];F dv=0,g=0;for(int k=0;k<3;k++){dv+=u[k][i+st[k]]-u[k][i];g+=(ty[i+st[k]]!=2)+(ty[i-st[k]]!=2);}dg[i]=(g>0?g:1)+(tasca[i]?.10f:0);int in=1;for(int k=0;k<3;k++)in&=ty[i+st[k]]!=0&&ty[i-st[k]]!=0;F ex=(cn2[i]-8*cap[i])/8.f;if(ex>1)ex=1;if(!in&&ex<0)ex=0;if(ex<-.5f)ex=-.5f;rhs[i]=-dv+ex*.12f*dx/dt;r_[i]=rhs[i];pr[i]=0;d_[i]=z_[i]=r_[i]/dg[i];}
  F rz=dot(r_,z_,m),r0=rz;int it=0;for(;it<250&&rz>1e-7f*r0+1e-9f;it++){
   #pragma omp parallel for
   for(int j=0;j<m;j++){int i=fl[j];F a=dg[i]*d_[i];for(int k=0;k<3;k++){if(ty[i+st[k]]==1)a-=d_[i+st[k]];if(ty[i-st[k]]==1)a-=d_[i-st[k]];}q_[i]=a;}
   F al=rz/(dot(d_,q_,m)+1e-20f);
   #pragma omp parallel for
   for(int j=0;j<m;j++){int i=fl[j];pr[i]+=al*d_[i];r_[i]-=al*q_[i];z_[i]=r_[i]/dg[i];}
   F rn=dot(r_,z_,m),be=rn/rz;rz=rn;
   #pragma omp parallel for
   for(int j=0;j<m;j++){int i=fl[j];d_[i]=z_[i]+be*d_[i];}}its+=it;
  for(int i=0;i<T;i++)if(ty[i]!=1)pr[i]=0;
  #pragma omp parallel for
  for(int e=1;e<Z;e++)for(int b=1;b<Y;b++)for(int a=1;a<X;a++){int i=I(a,b,e);for(int k=0;k<3;k++)if(ty[i]!=2&&ty[i-st[k]]!=2&&(ty[i]==1||ty[i-st[k]]==1))u[k][i]-=pr[i]-pr[i-st[k]];}
  #pragma omp parallel for
  for(int k=0;k<3;k++)for(int l=0;l<3;l++){memcpy(o2[k],ok[k],T);for(int e=1;e<Z-1;e++)for(int b=1;b<Y-1;b++)for(int a=1;a<X-1;a++){int i=I(a,b,e);if(ok[k][i])continue;F S=0;int N=0;for(int g=0;g<3;g++){if(ok[k][i+st[g]]){S+=u[k][i+st[g]];N++;}if(ok[k][i-st[g]]){S+=u[k][i-st[g]];N++;}}if(N){u[k][i]=S/N;o2[k][i]=1;}}memcpy(ok[k],o2[k],T);}
  #pragma omp parallel for
  for(int i=0;i<n;i++){int ix[8];F wt[8],pv[3],q[3];for(int k=0;k<3;k++){F a=samp(u[k],x[i],k,ix,wt),b=0;for(int g=0;g<8;g++)b+=wt[g]*o_[k][ix[g]];pv[k]=a;v[i][k]=.86f*(v[i][k]+a-b)+.14f*a;if(f<-4)v[i][k]*=.90f;}
   for(int k=0;k<3;k++)q[k]=x[i][k]+.5f*dt*pv[k];for(int k=0;k<3;k++){F a=samp(u[k],q,k,ix,wt);x[i][k]+=dt*a;}coll(x[i]);}
  if(aperto){int j=0;for(int i=0;i<n;i++)if(x[i][2]>-2.66f){if(j!=i){memcpy(x[j],x[i],12);memcpy(v[j],v[i],12);}j++;}n=j;}
  }
  if(f>=0){char b[200];sprintf(b,"%s/%04d.bin",av[2],f);FILE*o=fopen(b,"wb");{static unsigned short Q16[NM*3];for(int i=0;i<n;i++)for(int k=0;k<3;k++){F t_=(x[i][k]-O[k])/4.6f*65535.f;Q16[3*i+k]=t_<0?0:t_>65535?65535:(unsigned short)(t_+.5f);}fwrite(Q16,6,n,o);}fclose(o);
   static F sv_[X*Y*3];static F tz[X*Y];for(int i=0;i<X*Y;i++){tz[i]=-9;sv_[3*i]=sv_[3*i+1]=sv_[3*i+2]=0;}
   for(int i=0;i<n;i++){int a=(x[i][0]-O[0])/dx,b_=(x[i][1]-O[1])/dx;if(a<0||b_<0||a>=X||b_>=Y)continue;int j=a+X*b_;if(x[i][2]>tz[j])tz[j]=x[i][2];}
   for(int i=0;i<n;i++){int a=(x[i][0]-O[0])/dx,b_=(x[i][1]-O[1])/dx;if(a<0||b_<0||a>=X||b_>=Y)continue;int j=a+X*b_;if(x[i][2]>tz[j]-.08f){sv_[3*j]+=v[i][0];sv_[3*j+1]+=v[i][1];sv_[3*j+2]+=1;}}
   sprintf(b,"%s/%04d.vel",av[2],f);o=fopen(b,"wb");fwrite(tz,4,X*Y,o);fwrite(sv_,4,X*Y*3,o);fclose(o);}
  if(f%12==0){double z=0;F M=-9;for(int i=0;i<n;i++){z+=x[i][2];if(x[i][2]>M)M=x[i][2];}fprintf(stderr,"passo %d particelle %d altezza media %.3f massima %.2f giri %d\n",f,n,z/(n+1),M,its/SS);}
 }}
