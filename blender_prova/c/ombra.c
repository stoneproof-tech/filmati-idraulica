
#include <math.h>

void prof(long nt,const int*T,const float*P,const double*M,int W,int H,float*Z){
  for(long t=0;t<nt;t++){ double x[3],y[3],z[3]; int via=0;
    for(int i=0;i<3;i++){ const float*p=P+3L*T[3*t+i]; z[i]=M[8]*p[0]+M[9]*p[1]+M[10]*p[2]+M[11]; if(z[i]<.05){via=1;break;} double q=1./z[i]; x[i]=(M[0]*p[0]+M[1]*p[1]+M[2]*p[2]+M[3])*q; y[i]=(M[4]*p[0]+M[5]*p[1]+M[6]*p[2]+M[7])*q; }
    if(via)continue;
    double mx=fmin(x[0],fmin(x[1],x[2])),Mx=fmax(x[0],fmax(x[1],x[2])),my=fmin(y[0],fmin(y[1],y[2])),My=fmax(y[0],fmax(y[1],y[2])); if(Mx<0||mx>W||My<0||my>H)continue;
    int x0=(int)fmax(0,ceil(mx-.5)),x1=(int)fmin(W-1,floor(Mx-.5)),y0=(int)fmax(0,ceil(my-.5)),y1=(int)fmin(H-1,floor(My-.5)); if(x0>x1||y0>y1)continue; if(x0<0||y0<0||x1>=W||y1>=H)continue;      
   
    double ar=(x[1]-x[0])*(y[2]-y[0])-(y[1]-y[0])*(x[2]-x[0]); if(fabs(ar)<1e-12)continue; double k=1./ar,i0=1./z[0],i1=1./z[1],i2=1./z[2];
    for(int v=y0;v<=y1;v++){ double py=v+.5; float*R=Z+(long)v*W; for(int u=x0;u<=x1;u++){ double px=u+.5,a=((x[1]-px)*(y[2]-py)-(y[1]-py)*(x[2]-px))*k,b=((x[2]-px)*(y[0]-py)-(y[2]-py)*(x[0]-px))*k,c=1.-a-b; if(a<-1e-9||b<-1e-9||c<-1e-9)continue; float d=(float)(1./(a*i0+b*i1+c*i2)); if(d<R[u])R[u]=d; } } } }

void luce(long n,const float*X,const unsigned char*si,const double*M,int W,int H,const float*Z,double b0,double b1,double peso,float*V){
  for(long i=0;i<n;i++){ if(!si[i])continue; const float*p=X+3*i; double z=M[8]*p[0]+M[9]*p[1]+M[10]*p[2]+M[11]; if(z<.05){V[i]+=peso;continue;} double q=1./z,u=(M[0]*p[0]+M[1]*p[1]+M[2]*p[2]+M[3])*q-.5,v=(M[4]*p[0]+M[5]*p[1]+M[6]*p[2]+M[7])*q-.5; int a=(int)floor(u),b=(int)floor(v); if(a<0||b<0||a>=W-1||b>=H-1){V[i]+=peso;continue;}
    float fu=u-a,fv=v-b,l=(float)(z-b0-b1*z); const float*R=Z+(long)b*W+a; V[i]+=peso*((1-fv)*((1-fu)*(R[0]>=l)+fu*(R[1]>=l))+fv*((1-fu)*(R[W]>=l)+fu*(R[W+1]>=l))); } }

typedef struct {double x,y,z,p[2];} Q_;
static void tri2(const Q_*a,const Q_*b,const Q_*c,int W,int H,float*zb,unsigned short*id,float*pos,int ident,long t){
  double ax=a->x/a->z,ay=a->y/a->z,bx=b->x/b->z,by=b->y/b->z,cx=c->x/c->z,cy=c->y/c->z,ar=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax); if(fabs(ar)<1e-12)return; double mx=fmin(ax,fmin(bx,cx)),Mx=fmax(ax,fmax(bx,cx)),my=fmin(ay,fmin(by,cy)),My=fmax(ay,fmax(by,cy)); if(Mx<0||mx>W||My<0||my>H)return;
  int x0=(int)fmax(0,ceil(mx-.5)),x1=(int)fmin(W-1,floor(Mx-.5)),y0=(int)fmax(0,ceil(my-.5)),y1=(int)fmin(H-1,floor(My-.5)); if(x0>x1||y0>y1)return; if(x0<0||y0<0||x1>=W||y1>=H)return; double k=1./ar,za=1./a->z,zc=1./c->z,zq=1./b->z;
  for(int y=y0;y<=y1;y++){ double py=y+.5; float*Z=zb+(long)y*W; unsigned short*I=id+(long)y*W; float*Q=pos+(long)y*W*3; for(int x=x0;x<=x1;x++){ double px=x+.5,wa=((bx-px)*(cy-py)-(by-py)*(cx-px))*k,wb=((cx-px)*(ay-py)-(cy-py)*(ax-px))*k,wc=1.-wa-wb; if(wa<-1e-9||wb<-1e-9||wc<-1e-9)continue; double z=1./(wa*za+wb*zq+wc*zc); if(z<Z[x]){ Z[x]=(float)z; I[x]=(unsigned short)ident; double u=wa*za*z,v=wb*zq*z,w=wc*zc*z; Q[x*3]=(float)t; Q[x*3+1]=(float)(u*a->p[0]+v*b->p[0]+w*c->p[0]); Q[x*3+2]=(float)(u*a->p[1]+v*b->p[1]+w*c->p[1]); } } } }
void rast_t(long nt,const int*T,const float*P,const double*M,int W,int H,float*zb,unsigned short*id,float*pos,int ident,double vicino){
  for(long t=0;t<nt;t++){ Q_ v[3],o[4]; int d=0; for(int i=0;i<3;i++){ const float*p=P+3L*T[3*t+i]; v[i].p[0]=i==0; v[i].p[1]=i==1; v[i].x=M[0]*p[0]+M[1]*p[1]+M[2]*p[2]+M[3]; v[i].y=M[4]*p[0]+M[5]*p[1]+M[6]*p[2]+M[7]; v[i].z=M[8]*p[0]+M[9]*p[1]+M[10]*p[2]+M[11]; d+=v[i].z>vicino; }
    if(!d)continue; if(d==3){tri2(v,v+1,v+2,W,H,zb,id,pos,ident,t);continue;} int n=0; for(int i=0;i<3;i++){ const Q_*a=v+i,*b=v+(i+1)%3; int A=a->z>vicino,B=b->z>vicino; if(A)o[n++]=*a; if(A!=B){ double s=(vicino-a->z)/(b->z-a->z); Q_ q; q.x=a->x+s*(b->x-a->x); q.y=a->y+s*(b->y-a->y); q.z=vicino*1.0000001; for(int j=0;j<2;j++)q.p[j]=a->p[j]+s*(b->p[j]-a->p[j]); o[n++]=q; } }
    if(n>=3)tri2(o,o+1,o+2,W,H,zb,id,pos,ident,t); if(n==4)tri2(o,o+2,o+3,W,H,zb,id,pos,ident,t); } }

void segui(long n,const float*tuv,const int*T,const float*P,const double*M,double*q){
  for(long i=0;i<n;i++){ long t=(long)(tuv[3*i]+.5); double u=tuv[3*i+1],v=tuv[3*i+2],w=1.-u-v,p[3]; const float*a=P+3L*T[3*t],*b=P+3L*T[3*t+1],*c=P+3L*T[3*t+2]; for(int j=0;j<3;j++)p[j]=u*a[j]+v*b[j]+w*c[j]; for(int j=0;j<3;j++)q[3*i+j]=M[4*j]*p[0]+M[4*j+1]*p[1]+M[4*j+2]*p[2]+M[4*j+3]; } }
