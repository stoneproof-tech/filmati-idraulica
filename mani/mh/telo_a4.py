# L'ASCIUGAMANO steso davanti al water, calcolato davvero: le due mani tengono gli angoli vicini, il telo pende, si apre in avanti, si posa per terra e resta lì. Poi il secchio ci si appoggia sopra.   python3 telo_a4.py ESCE.npz
import sys,math,time; import numpy as np; from scipy.spatial import cKDTree
sys.path.insert(0,'/home/claude/corso/mani/mh'); from gesti_a4 import *
LX_,LZ_,h=70.,50.,1.25; nx,nz_=int(LX_/h)+1,int(LZ_/h)+1; gx,gz=np.linspace(-LX_/2,LX_/2,nx),np.linspace(0,-LZ_,nz_); X,Z=np.meshgrid(gx,gz,indexing='ij'); N=nx*nz_; I=np.arange(N).reshape(nx,nz_); ri,rj=np.divmod(np.arange(N),nz_); rg=np.random.default_rng(4); SP=.75
def cop(a,b): return np.stack([I[:nx-a if a else None,max(0,-b):(nz_-b if b>0 else None)].ravel(),I[a:,max(0,b):(nz_+b if b<0 else None)].ravel()],1)
C=[((1,0),1.,1.,0),((0,1),1.,1.,0),((1,1),1.4142,.5,0),((1,-1),1.4142,.5,0),((2,0),2.,.40,.93),((0,2),2.,.40,.93),((4,0),4.,.45,.84),((0,4),4.,.45,.84)]
IJ=np.concatenate([cop(*c[0]) for c in C]); nc=[len(cop(*c[0])) for c in C]; R0=np.concatenate([np.full(m,c[1]*h) for m,c in zip(nc,C)]); K=np.concatenate([np.full(m,c[2]) for m,c in zip(nc,C)]); SO=np.concatenate([np.full(m,c[3]) for m,c in zip(nc,C)]); CO=np.zeros(N); np.add.at(CO,IJ[:,0],K); np.add.at(CO,IJ[:,1],K)
def perni(t):                                              # i punti stretti dalle dita: dove devono stare
    O=[]
    for s in (1,-1):
        tt=t-(0. if s>0 else .04); p,g=lembo(min(tt,TA['apre'])); q=np.array([s*p[0],p[1],p[2]]); d=(np.abs(X-s*LX)<2.4)&(Z>-5.); A=np.stack([X-s*LX,0*X,Z+2.6],-1)[d]; Q=RX(-g*.55); O.append((I[d],q+A@Q.T,tt<=TA['apre']+.06))
    return O
def piede(P): x,y,z=P[:,0],P[:,1],P[:,2]; w=np.interp(y,[0,12,20,30,38,41],[11.,10.5,12.3,16.7,18.7,18.7]); zf=np.interp(y,[0,12,20,30,38,41],[52.4,51.5,54.6,61.9,64.9,64.9]); a=np.hypot(np.maximum(np.abs(x)-(w-7.),0),np.maximum(z-(zf-7.5),0)); return np.where(y<41,8.1-a,-1.)     # la base del water (positivo = dentro)
P=np.stack([X,0*X,Z],-1).reshape(-1,3)
t=TA['ent']; p,g=lembo(t); P=np.c_[P[:,0]*.9,p[1]+Z.ravel()*.99,np.full(N,p[2]-3.)+.6*np.sin(X.ravel()*.23+1)+.3*np.sin(Z.ravel()*.3)]; V=0*P; SUB=8; dt=1/24/SUB; F=[]; t0=time.time()
def passo(P,V,t,dt):
    V=V*.992; V[:,1]-=981*dt; so=ss((t-TA['su']-.25)/.3)*(1-ss((t-TA['giu']-.15)/.3)); V[:,2]-=1500*so*(-Z.ravel()/LZ_)**1.3*dt; V[:,1]+=430*so*(-Z.ravel()/LZ_)*dt; 
    terra=P[:,1]<.75; V[terra,0]*=.55; V[terra,2]*=.55; v=np.linalg.norm(V,axis=1,keepdims=True); V*=np.minimum(1,260/np.maximum(v,1e-6)); V*=(1-.0035*np.minimum(v,200)*.25) ; Q0=P; P=P+V*dt; pe=perni(t)
    for it in range(7):
        d=P[IJ[:,1]]-P[IJ[:,0]]; l=np.linalg.norm(d,axis=1)+1e-9; r=np.where(SO>0,np.clip(l,R0*SO,R0),R0); c=d*((l-r)/l*K*.5)[:,None]; D=np.zeros_like(P); np.add.at(D,IJ[:,0],c); np.add.at(D,IJ[:,1],-c); P=P+D/CO[:,None]*3.4
        for i,q,on in pe:
            if on: P[i]=q
        P[:,1]=np.maximum(P[:,1],.35)
        b=piede(P); q=b>0
        if q.any(): g=P[q]-np.array([0,0,45.]); g[:,1]=0; g/=np.linalg.norm(g,axis=1,keepdims=True); P[q]+=g*b[q][:,None]
    q=cKDTree(P).query_pairs(SP,output_type='ndarray')
    if len(q):
        a,b=q[:,0],q[:,1]; ok=np.maximum(np.abs(ri[a]-ri[b]),np.abs(rj[a]-rj[b]))>1; a,b=a[ok],b[ok]; d=P[b]-P[a]; l=np.linalg.norm(d,axis=1)+1e-9; c=d*((SP-l)/l*.4)[:,None]; np.add.at(P,a,-c); np.add.at(P,b,c)
    P[:,1]=np.maximum(P[:,1],.35); return P,(P-Q0)/dt
for k in range(60): P,V=passo(P,V*.9,t,dt)
V*=0; NF=int((TA['via']+1.3)*24)
for k in range(int(TA['ent']*24),NF):
    for u in range(SUB): P,V=passo(P,V,(k+u/SUB)/24.,dt)
    F.append(P.astype(np.float32))
    if k%16==0: print(k,round(time.time()-t0),'s',P.min(0).round(1),P.max(0).round(1),flush=True)
np.savez_compressed(sys.argv[1],F=np.array(F),k0=int(TA['ent']*24),nx=nx,nz=nz_); print('scritto',len(F))
