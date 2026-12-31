
#include <math.h>
typedef struct {double x,y,z,p[3];} V;                     
static void tri(const V*a,const V*b,const V*c,int W,int H,const int*R,float*zb,unsigned short*id,float*pos,int ident){
  double ax=a->x/a->z,ay=a->y/a->z,bx=b->x/b->z,by=b->y/b->z,cx=c->x/c->z,cy=c->y/c->z,ar=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax); if(fabs(ar)<1e-12)return;
  double mx=fmin(ax,fmin(bx,cx)),Mx=fmax(ax,fmax(bx,cx)),my=fmin(ay,fmin(by,cy)),My=fmax(ay,fmax(by,cy)); if(Mx<R[0]||mx>R[1]||My<R[2]||my>R[3])return;
  int x0=(int)fmax(R[0],ceil(mx-.5)),x1=(int)fmin(R[1]-1,floor(Mx-.5)),y0=(int)fmax(R[2],ceil(my-.5)),y1=(int)fmin(R[3]-1,floor(My-.5)); if(x0>x1||y0>y1)return; if(x0<0||y0<0||x1>=W||y0<R[2]||y1>=R[3])return;
  double k=1./ar,za=1./a->z,zc=1./c->z,zq=1./b->z;
  for(int y=y0;y<=y1;y++){ double py=y+.5; float*Z=zb+(long)y*W; unsigned short*I=id+(long)y*W; float*Q=pos+(long)y*W*3;
    for(int x=x0;x<=x1;x++){ double px=x+.5,wa=((bx-px)*(cy-py)-(by-py)*(cx-px))*k,wb=((cx-px)*(ay-py)-(cy-py)*(ax-px))*k,wc=1.-wa-wb; if(wa<-1e-9||wb<-1e-9||wc<-1e-9)continue;
      double iz=wa*za+wb*zq+wc*zc,z=1./iz; if(z<Z[x]){ Z[x]=(float)z; I[x]=(unsigned short)ident; if(ident){ double u=wa*za*z,v=wb*zq*z,w=wc*zc*z; for(int j=0;j<3;j++)Q[x*3+j]=(float)(u*a->p[j]+v*b->p[j]+w*c->p[j]); } } } } }
void rast(long nt,const int*T,const float*P,const double*M,int W,int H,const int*R,float*zb,unsigned short*id,float*pos,int ident,double vicino){
  for(long t=0;t<nt;t++){ V v[3],o[4]; int dentro=0;
    for(int i=0;i<3;i++){ const float*p=P+3L*T[3*t+i]; for(int j=0;j<3;j++)v[i].p[j]=p[j]; v[i].x=M[0]*p[0]+M[1]*p[1]+M[2]*p[2]+M[3]; v[i].y=M[4]*p[0]+M[5]*p[1]+M[6]*p[2]+M[7]; v[i].z=M[8]*p[0]+M[9]*p[1]+M[10]*p[2]+M[11]; dentro+=v[i].z>vicino; }
    if(!dentro)continue; if(dentro==3){tri(v,v+1,v+2,W,H,R,zb,id,pos,ident);continue;}
    int n=0; for(int i=0;i<3;i++){ const V*a=v+i,*b=v+(i+1)%3; int A=a->z>vicino,B=b->z>vicino; if(A)o[n++]=*a; if(A!=B){ double s=(vicino-a->z)/(b->z-a->z); V q; q.x=a->x+s*(b->x-a->x); q.y=a->y+s*(b->y-a->y); q.z=vicino*1.0000001; for(int j=0;j<3;j++)q.p[j]=a->p[j]+s*(b->p[j]-a->p[j]); o[n++]=q; } }
    if(n>=3)tri(o,o+1,o+2,W,H,R,zb,id,pos,ident); if(n==4)tri(o,o+2,o+3,W,H,R,zb,id,pos,ident); } }
