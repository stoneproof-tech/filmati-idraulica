


#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define F float
#define NM 900000
enum{X=172,Y=15,Z=104,T=X*Y*Z}; static const F dx=.0325f,O[3]={-1.10f,-.0325f,-5.22f};
static const F ZF=-1.916f,TE=-3.02f,T0=-3.42f,T1=-4.29f,ES=-3.69f,FO=-5.155f,PE=-4.85f,CIMA=-1.93f,FINE_X=4.42f;
static F x[NM][3],v[NM][3];static signed char rg[NM];static int n;
static F u[3][T],w[3][T],o_[3][T],pr[T],r_[T],d_[T],q_[T],z_[T],rhs[T],dg[T],fr[T],cap[T],cn2[T],be[3][T];static signed char ty[T],ok[3][T],o2[3][T],reg[T],ap[3][T];static int cnt[T],fl[T],pad[T];
#define I(a,b,c) ((a)+X*((b)+Y*(c)))
static const int st[3]={1,X,X*Y};
static inline F lin(F z,const F*A,const F*B,int m){if(z<=A[0])return B[0];for(int i=1;i<m;i++)if(z<=A[i])return B[i-1]+(B[i]-B[i-1])*(z-A[i-1])/(A[i]-A[i-1]);return B[m-1];}
static inline F R0(F z){static const F A[7]={-2.50f,-2.476f,-2.436f,-2.336f,-2.016f,-1.946f,-1.9f},B[7]={.17f,.20f,.36f,.41f,.42f,.435f,.45f};return z<-2.50f?(z<TE-.36f?.164f:.17f):lin(z,A,B,7);}
static inline F RC(F z){static const F A[7]={-5.125f,-5.115f,-5.055f,-4.915f,-4.31f,-4.19f,-4.18f},B[7]={.05f,.19f,.30f,.352f,.372f,.385f,.34f};return z>-4.18f?.34f:lin(z,A,B,7);}
static inline F zu(F a){return a<2.70f?ES-.04f*(a-.36f)/2.34f:ES-.04f-.08f*(a-2.7f)/3.9f;}
static inline F ru(F a){return a<2.64f?.17f:.198f;}

static inline void dist(const F*q,F*d){F r=sqrtf(q[0]*q[0]+q[1]*q[1]);d[0]=q[2]<PE?-9:fminf(R0(q[2])-r,CIMA+.05f-q[2]);
 d[1]=(q[0]<.02f&&q[0]>-1.06f)?.17f-sqrtf(q[1]*q[1]+(q[2]-TE+.03f)*(q[2]-TE+.03f)):-9;
 F c=RC(q[2])-r;if(q[2]>PE)c=fminf(c,r-.190f);c=fminf(c,fminf(-3.56f-q[2],q[2]+5.125f));d[2]=c;
 d[3]=q[0]>.28f?ru(q[0])-sqrtf(q[1]*q[1]+(q[2]-zu(q[0]))*(q[2]-zu(q[0]))):-9;}
static inline int quale(const F*d){int k=0;for(int i=1;i<4;i++)if(d[i]>d[k])k=i;return k;}
static int coll(F*q,int rr){int hit=0;const F mg=.004f;if(q[1]<mg){q[1]=mg;hit=1;}F d[4];
 for(int g=0;g<3;g++){dist(q,d);if(rr==1&&q[2]>PE+.004f){d[2]=d[3]=-9;}if(rr==2&&q[2]>PE+.004f&&fabsf(q[0])<.33f){d[0]=d[1]=-9;}int k=quale(d);if(d[k]>=mg)return hit;hit=1;F r=sqrtf(q[0]*q[0]+q[1]*q[1])+1e-7f,m=mg-d[k]+1e-4f;
  if(k==0){if(CIMA+.05f-q[2]<R0(q[2])-r)q[2]-=m;else{q[0]-=m*q[0]/r;q[1]-=m*q[1]/r;}}
  else if(k==1){F a=q[2]-TE+.03f,s=sqrtf(q[1]*q[1]+a*a)+1e-7f;q[1]-=m*q[1]/s;q[2]-=m*a/s;}
  else if(k==2){F a=RC(q[2])-r,b=q[2]>PE?r-.190f:9,c=-3.56f-q[2],e=q[2]+5.125f;if(e<=a&&e<=b&&e<=c)q[2]+=m;else if(c<=a&&c<=b)q[2]-=m;else if(b<a){q[0]+=m*q[0]/r;q[1]+=m*q[1]/r;}else{q[0]-=m*q[0]/r;q[1]-=m*q[1]/r;if(q[2]<-4.9f)q[2]+=.6f*m;}}
  else{F a=q[2]-zu(q[0]),s=sqrtf(q[1]*q[1]+a*a)+1e-7f;q[1]-=m*q[1]/s;q[2]-=m*a/s;}
  if(q[1]<mg)q[1]=mg;}
 return 1;}
static inline int lato(const F*q){if(q[2]<=PE)return 0;F r=sqrtf(q[0]*q[0]+q[1]*q[1]);if(q[2]>-3.56f)return 1;return (r<.1775f)?1:2;}        
static inline int grasso(const F*q,F dz){F r=sqrtf(q[0]*q[0]+q[1]*q[1]),z=q[2]-dz;if(z<-5.13f)return 0;if(r<.172f)return z<-4.42f-.25f*r;return z<-4.43f+.12f*sinf(r*19.f)&&z<-4.40f;}   
static inline F samp(F*g,F*q,int k,int*ix,F*wt){F f[3];int c[3];const int D[3]={X,Y,Z};for(int a=0;a<3;a++){F s=(q[a]-O[a])/dx-(a==k?0:.5f);int i=floorf(s);if(i<0)i=0;if(i>D[a]-2)i=D[a]-2;c[a]=i;f[a]=s-i;if(f[a]<0)f[a]=0;if(f[a]>1)f[a]=1;}
 F s=0;for(int m=0;m<8;m++){int A=m&1,B=m>>1&1,C=m>>2;ix[m]=I(c[0]+A,c[1]+B,c[2]+C);wt[m]=(A?f[0]:1-f[0])*(B?f[1]:1-f[1])*(C?f[2]:1-f[2]);if(g)s+=wt[m]*g[ix[m]];}return s;}
static F dot(F*a,F*b,int m){double s=0;for(int i=0;i<m;i++)s+=(double)a[fl[i]]*b[fl[i]];return s;}
static F U(void){return (rand()%2001-1000)*1e-3f;}
static inline void centro(int a,int b,int e,F*q){q[0]=O[0]+(a+.5f)*dx;q[1]=O[1]+(b+.5f)*dx;q[2]=O[2]+(e+.5f)*dx;}
static int dentro(const F*q){F d[4];if(q[1]<0)return 0;dist(q,d);return d[quale(d)]>0;}
static const F h=.01625f;
int main(int c,char**av){FILE*sf=fopen(av[1],"r");int NP,PRE,SS,ROMPE;static F VT[4000],SP[4000],FRE[4000];if(fscanf(sf,"%d %d %d %d",&NP,&PRE,&SS,&ROMPE)!=4)return 1;for(int i=0;i<NP;i++)if(fscanf(sf,"%f %f %f",VT+i,SP+i,FRE+i)!=3)return 2;fclose(sf);
 F dt=1.f/24/SS,em=0;srand(3);
 for(int e=0;e<Z;e++)for(int b=0;b<Y;b++)for(int a=0;a<X;a++){int i=I(a,b,e),k=0;F q[3];for(int m=0;m<64;m++){F p[3]={O[0]+(a+((m&3)+.5f)/4)*dx,O[1]+(b+((m>>2&3)+.5f)/4)*dx,O[2]+(e+((m>>4)+.5f)/4)*dx};k+=dentro(p);}fr[i]=k/64.f;centro(a,b,e,q);ty[i]=dentro(q)?0:2;reg[i]=lato(q);pad[i]=-1;}
 static signed char base[T];memcpy(base,ty,T);
 for(int k=0;k<3;k++)for(int i=0;i<T;i++){int j=i-st[k];ap[k][i]=0;if(j<0)continue;int a=i%X,b=i/X%Y,e=i/(X*Y);if((k==0&&a<1)||(k==1&&b<1)||(k==2&&e<1))continue;int A=reg[i],B=reg[j];ap[k][i]=base[i]!=2&&base[j]!=2&&!((A==1&&B==2)||(A==2&&B==1));}
 memcpy(cap,fr,sizeof cap);for(int e=1;e<Z-1;e++)for(int b=1;b<Y-1;b++)for(int a=1;a<X-1;a++){int i=I(a,b,e);if(base[i]!=2||fr[i]<=0)continue;F m=0;for(int k=2;k>=0;k--)for(int g=1;g>=-1;g-=2){int j=i+g*st[k];if(base[j]!=2&&fr[j]>m+.05f){m=fr[j];pad[i]=j;}}if(pad[i]>=0)cap[pad[i]]+=fr[i];}
 
 for(F a=-1.05f;a<.9f;a+=h)for(F b=.5f*h;b<.46f;b+=h)for(F e=-5.12f;e<CIMA;e+=h){F q[3]={a+U()*.003f,b+U()*.003f,e+U()*.003f};if(!dentro(q))continue;int L=lato(q);F d[4];dist(q,d);if(L==2&&q[2]>-3.855f)continue;if(n<NM-9000){memcpy(x[n],q,12);rg[n]=L;n++;}}
 fprintf(stderr,"particelle %d\n",n);
 
 enum{NB=190,NG=62};static F tb[NB][3],tg[NG][3],vg[NG][3],rgz[NG],vt_[NB];static int lb[NB],lg[NG];int rotto=0;
 for(int i=0;i<NB;i++){F q[3];int g=0;do{if(i%4==0){q[0]=U()*.16f;q[2]=-1.95f-(rand()%1000)*1e-3f*.5f;}else if(i%4<3){q[0]=U()*.16f;q[2]=-2.5f-(rand()%1000)*1e-3f*1.9f;}else{q[0]=U()*.33f;q[2]=-3.9f-(rand()%1000)*1e-3f*.45f;}q[1]=.012f+(rand()%1000)*1e-5f*4;g++;}while(!dentro(q)&&g<99);memcpy(tb[i],q,12);lb[i]=lato(q);vt_[i]=.02f+.05f*(rand()%1000)*1e-3f;}
 for(int i=0;i<NG;i++){F q[3];int g=0;rgz[i]=i<20?.056f+.016f*(rand()%1000)*1e-3f:.026f+.030f*(rand()%1000)*1e-3f;do{q[0]=U()*.31f;q[2]=-5.05f+(rand()%1000)*1e-3f*.62f;q[1]=.02f+(rand()%1000)*1e-3f*.16f;g++;}while((!dentro(q)||!grasso(q,0))&&g<199);memcpy(tg[i],q,12);lg[i]=lato(q);}
 for(int f=-PRE;f<NP;f++){int its=0;int f1=f<0?0:f,f0=f1>0?f1-1:0;for(int s=0;s<SS;s++){F t=(F)(s+1)/SS,VI=VT[f0]+(VT[f1]-VT[f0])*t,DZ=SP[f0]+(SP[f1]-SP[f0])*t,VC=(SP[f1]-SP[f0])*24.f,KF=FRE[f0]+(FRE[f1]-FRE[f0])*t;if(f<=0){VI=0;VC=0;}
  
  em+=-VI*dt;while(em>=h){em-=h;for(F a=-.44f;a<.44f;a+=h)for(F b=.5f*h;b<.44f;b+=h){F q[3]={a+U()*.003f,b+U()*.003f,CIMA-em-.002f};if(a*a+b*b<.41f*.41f&&n<NM-10){memcpy(x[n],q,12);v[n][0]=v[n][1]=0;v[n][2]=VI;rg[n]=1;n++;}}}
  if(em<0&&em<-h)em=-h;
  memset(u,0,sizeof u);memset(w,0,sizeof w);memset(cnt,0,sizeof cnt);
  
  for(int k=0;k<3;k++){int ix[8];F wt[8];for(int i=0;i<n;i++){samp(0,x[i],k,ix,wt);for(int m=0;m<8;m++){int j=ix[m],A=reg[j];if(rg[i]&&A&&A!=rg[i]&&x[i][2]>PE)continue;u[k][j]+=wt[m]*v[i][k];w[k][j]+=wt[m];}}for(int i=0;i<T;i++){ok[k][i]=w[k][i]>1e-4f;if(ok[k][i])u[k][i]/=w[k][i];}}
  memcpy(o_,u,sizeof u);
  for(int i=0;i<n;i++){int a=(x[i][0]-O[0])/dx,b=(x[i][1]-O[1])/dx,e=(x[i][2]-O[2])/dx;if(a>=0&&b>=0&&e>=0&&a<X&&b<Y&&e<Z)cnt[I(a,b,e)]++;}
  for(int i=0;i<T;i++){ty[i]=base[i]==2?2:cnt[i]?1:0;cn2[i]=cnt[i];}for(int i=0;i<T;i++)if(pad[i]>=0)cn2[pad[i]]+=cnt[i];
  for(int e=0;e<Z;e++)for(int b=0;b<Y;b++)for(int a=X-3;a<X;a++)if(ty[I(a,b,e)]==1)ty[I(a,b,e)]=0;
  int ec=(int)((CIMA-O[2])/dx);                       
  for(int b=0;b<Y;b++)for(int a=0;a<X;a++)for(int e=ec;e<Z;e++)ty[I(a,b,e)]=2;
  for(int i=0;i<T;i++)u[2][i]-=98.1f*dt;
  
  for(int k=0;k<3;k++)for(int i=0;i<T;i++)be[k][i]=1;
  for(int e=1;e<Z;e++)for(int b=1;b<Y;b++)for(int a=1;a<X;a++){int i=I(a,b,e);F q[3];centro(a,b,e,q);if(rotto){if(reg[i]==1&&q[2]<-2.40f){F S=expf(-dt*9.5f);for(int k=0;k<3;k++)u[k][i]*=S;}continue;}
   if(q[2]>-4.1f||q[2]<-5.2f)continue;for(int k=0;k<3;k++){F p[3]={q[0]-(k==0)*.5f*dx,q[1]-(k==1)*.5f*dx,q[2]-(k==2)*.5f*dx};if(grasso(p,DZ)){be[k][i]=KF;u[k][i]=(k==2?VC:0)*(1-KF)+KF*u[k][i];}}}
  int m=0;for(int e=1;e<Z;e++)for(int b=1;b<Y;b++)for(int a=1;a<X;a++){int i=I(a,b,e);for(int k=0;k<3;k++){int alto=k==2&&e==ec&&base[i-st[2]]!=2;if(!ap[k][i]||alto||ty[i]==2||ty[i-st[k]]==2){u[k][i]=alto?VI:0;ok[k][i]=1;}}}
  #define AP(k,i) (ap[k][i]&&ty[i]!=2&&ty[(i)-st[k]]!=2)
  for(int i=0;i<T;i++)if(ty[i]==1){int a=i%X,b=i/X%Y,e=i/(X*Y);if(a<1||b<1||e<1||a>X-2||b>Y-2||e>Z-2){ty[i]=0;continue;}fl[m++]=i;}
  for(int j=0;j<m;j++){int i=fl[j],in=1;F dv=0,g=0;for(int k=0;k<3;k++){dv+=u[k][i+st[k]]-u[k][i];int A=AP(k,i+st[k]),B=AP(k,i);g+=A*be[k][i+st[k]]+B*be[k][i];if(A&&ty[i+st[k]]==0)in=0;if(B&&ty[i-st[k]]==0)in=0;}dg[i]=(g>0?g:1)+1e-6f;F ex=(cn2[i]-8*cap[i])/8.f;if(ex>1)ex=1;if(!in&&ex<0)ex=0;if(ex<-.5f)ex=-.5f;rhs[i]=-dv+ex*.12f*dx/dt;r_[i]=rhs[i];pr[i]=0;d_[i]=z_[i]=r_[i]/dg[i];}
  F rz=dot(r_,z_,m),r0=rz;int it=0;for(;it<500&&rz>1e-7f*r0+1e-9f;it++){for(int j=0;j<m;j++){int i=fl[j];F a=dg[i]*d_[i];for(int k=0;k<3;k++){int p=i+st[k],q=i-st[k];if(ty[p]==1&&ap[k][p])a-=be[k][p]*d_[p];if(ty[q]==1&&ap[k][i])a-=be[k][i]*d_[q];}q_[i]=a;}
   F al=rz/(dot(d_,q_,m)+1e-20f);for(int j=0;j<m;j++){int i=fl[j];pr[i]+=al*d_[i];r_[i]-=al*q_[i];z_[i]=r_[i]/dg[i];}F rn=dot(r_,z_,m),be=rn/rz;rz=rn;for(int j=0;j<m;j++){int i=fl[j];d_[i]=z_[i]+be*d_[i];}}its+=it;
  for(int i=0;i<T;i++)if(ty[i]!=1)pr[i]=0;
  for(int e=1;e<Z;e++)for(int b=1;b<Y;b++)for(int a=1;a<X;a++){int i=I(a,b,e);for(int k=0;k<3;k++)if(AP(k,i)&&(ty[i]==1||ty[i-st[k]]==1))u[k][i]-=be[k][i]*(pr[i]-pr[i-st[k]]);}
  for(int k=0;k<3;k++)for(int l=0;l<3;l++){memcpy(o2[k],ok[k],T);for(int e=1;e<Z-1;e++)for(int b=1;b<Y-1;b++)for(int a=1;a<X-1;a++){int i=I(a,b,e);if(ok[k][i])continue;F S=0;int N=0;for(int g=0;g<3;g++){if(ok[k][i+st[g]]){S+=u[k][i+st[g]];N++;}if(ok[k][i-st[g]]){S+=u[k][i-st[g]];N++;}}if(N){u[k][i]=S/N;o2[k][i]=1;}}memcpy(ok[k],o2[k],T);}
  for(int i=0;i<n;i++){int ix[8];F wt[8],pv[3],q[3];int R=rg[i];for(int k=0;k<3;k++){samp(0,x[i],k,ix,wt);F a=0,b=0,sw=0;for(int g=0;g<8;g++){int A=reg[ix[g]];if(R&&A&&A!=R&&x[i][2]>PE)continue;a+=wt[g]*u[k][ix[g]];b+=wt[g]*o_[k][ix[g]];sw+=wt[g];}if(sw>1e-3f){a/=sw;b/=sw;}pv[k]=a;v[i][k]=.90f*(v[i][k]+a-b)+.10f*a;}
   F vm=sqrtf(v[i][0]*v[i][0]+v[i][1]*v[i][1]+v[i][2]*v[i][2]);if(vm>40){F s=40/vm;for(int k=0;k<3;k++)v[i][k]*=s;}
   for(int k=0;k<3;k++)q[k]=x[i][k]+dt*pv[k];F zv=x[i][2];int R2=lato(q);if(zv>PE&&q[2]>PE&&R&&R2&&R!=R2){F r=sqrtf(q[0]*q[0]+q[1]*q[1])+1e-7f,s=(R==1?.158f:.196f)/r;if(q[2]<-3.56f){q[0]*=s;q[1]*=s;}R2=R;}
   coll(q,R2);rg[i]=lato(q);memcpy(x[i],q,12);}
  {int j=0;for(int i=0;i<n;i++)if(x[i][2]<CIMA+.004f&&x[i][0]<FINE_X-.06f){if(j!=i){memcpy(x[j],x[i],12);memcpy(v[j],v[i],12);rg[j]=rg[i];}j++;}n=j;}
  
  #define PORTA(P,L,EX) {int ix[8];F wt[8],q[3];for(int k=0;k<3;k++){samp(0,P,k,ix,wt);F a=0,sw=0;for(int g=0;g<8;g++){int A=reg[ix[g]];if(L&&A&&A!=L&&P[2]>PE)continue;if(!ok[k][ix[g]])continue;a+=wt[g]*u[k][ix[g]];sw+=wt[g];}q[k]=P[k]+dt*(sw>1e-3f?a/sw:0)*(k==1&&!rotto?.25f:1);}EX;int R2=lato(q);if(P[2]>PE&&q[2]>PE&&L&&R2&&L!=R2&&q[2]<-3.56f){F r=sqrtf(q[0]*q[0]+q[1]*q[1])+1e-7f,s=(L==1?.150f:.205f)/r;q[0]*=s;q[1]*=s;R2=L;}coll(q,R2);L=lato(q);memcpy(P,q,12);}
  for(int i=0;i<NB;i++){if(tb[i][0]>FINE_X-.1f||tb[i][0]<-8)continue;if(!rotto&&grasso(tb[i],DZ)){tb[i][2]+=VC*dt;continue;}PORTA(tb[i],lb[i],q[2]-=vt_[i]*dt)if(!rotto&&tb[i][1]>.09f)tb[i][1]=.09f;if(tb[i][2]>CIMA)tb[i][2]=CIMA;}
  if(!rotto)for(int i=0;i<NG;i++)tg[i][2]+=VC*dt;
  else for(int i=0;i<NG;i++){if(tg[i][0]>FINE_X-.1f)continue;PORTA(tg[i],lg[i],q[2]-=.10f*dt)for(int j=0;j<i;j++){F d[3]={tg[i][0]-tg[j][0],tg[i][1]-tg[j][1],tg[i][2]-tg[j][2]},l=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])+1e-6f,mm=(rgz[i]+rgz[j])*.9f-l;if(mm>0&&lg[i]==lg[j])for(int k=0;k<3;k++){tg[i][k]+=.4f*mm*d[k]/l;tg[j][k]-=.4f*mm*d[k]/l;}}coll(tg[i],lg[i]);}
  }
  if(f==ROMPE)rotto=1;
  if(f>=0){char b[200];sprintf(b,"%s/%04d.bin",av[2],f);FILE*o=fopen(b,"wb");fwrite(x,12,n,o);fclose(o);sprintf(b,"%s/%04d.pez",av[2],f);o=fopen(b,"wb");fwrite(tb,12,NB,o);fwrite(tg,12,NG,o);fwrite(rgz,4,NG,o);fclose(o);}
  if(f%8==0){double z=0;F M=0;for(int i=0;i<n;i++){z+=x[i][2];F s=0;for(int k=0;k<3;k++)s+=v[i][k]*v[i][k];if(s>M)M=s;}int us=0;for(int i=0;i<n;i++)us+=x[i][0]>.6f;fprintf(stderr,"passo %d particelle %d altezza %.3f velocita massima %.1f nell'uscita %d giri %d\n",f,n,z/(n+1),sqrtf(M),us,its/SS);}
 }}
