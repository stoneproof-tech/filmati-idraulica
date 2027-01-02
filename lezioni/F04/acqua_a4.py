# L'ACQUA DELLE TRE BROCCHE che cade nel secchio (24 fotogrammi al secondo). Il getto nasce sul bordo della brocca, dov'è in quel momento.   cd acqua && python3 ../lezioni/F04/acqua_a4.py
import sys,os,math,numpy as np; sys.path[:0]=['/home/claude/corso/acqua','/home/claude/corso/mani/mh']; import flusso as FX; from gesti_a4 import *
KA=int((TA['b0']+3.25)*24); NA=int(TA['fine']*24)+2-KA; Y0=SEC[1]*.1; cx,cz=SEC[0]*.1,SEC[2]*.1; H=2.6; K0=12
rin=lambda z: np.interp(z,[.05,.06,2.56,2.6],[.90,.93,1.24,1.28])
def forma(B):
    r=np.hypot(B[:,0]-cx,B[:,1]+cz); z=B[:,2]-Y0; d=np.minimum((rin(z)-r)*.99,z-.055); q=np.hypot(np.maximum(r-rin(H),0),z-H); return np.where(z<H,d,np.where(r<rin(H)-.02,np.minimum(9.,np.maximum(d,.3)),q)).astype(np.float32)
fl=FX.Flusso('f04_bro',(cx-1.40,-cz-1.40,0.),(cx+1.75,-cz+1.40,5.6),dx=.048,passi=NA,assesta=2,ss=5,flip=.90,nmax=900000); fl.forma(forma)
SP=float(os.environ.get('SPRUZZO','1.'))
for k in range(KA,KA+NA):
    t=k/24.; n,v=versa(t); n2,v2=versa(t+1/24.); dv=(v2-v)*24 if n==n2 else 0.
    if dv<.04: continue
    R,p=M_brocca(t); g=brocca(t)[1]; lip=p+R@np.array([-RBR(HBR)-.5,HBR-.3,0]); q=min(1.,dv/1.35)
    for j in (-2,-1,0,1,2): P=lip+R@np.array([.16*j*j,0,0])+np.array([0,.3-.05*j*j,j*1.35*(.40+.60*q)]); fl.fonte((P[0]*.1,-P[2]*.1,P[1]*.1),.120*SP*(.45+.55*q)*(1-.06*j*j),(-5.0-1.2*q,.0,-2.2),da=k-KA,a=k-KA+1,apre=0,agita=.10)
print('fotogrammi',KA,NA,'fonti',len(fl.S)); fl.lancia(); FX.pelli('f04_bro',ogni=1,tieni=True)
for f in range(0,NA,24): print(f,len(np.fromfile(FX.D+f'f04_bro/{f:04d}.bin',np.float32))//3*(.048**3/8),'litri',end=' ')
[os.remove(FX.D+'f04_bro/'+f) for f in os.listdir(FX.D+'f04_bro') if f.endswith('.bin')]
