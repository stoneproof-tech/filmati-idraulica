import sys,math,numpy as np; sys.path.insert(0,'/home/claude/corso/mani/mh'); import tappi as TP; from mh import nz as _nz, rot as _rot
src=open('/home/claude/corso/lezioni/E13/mani13.py').read(); i=src.index('_th='); j=src.index('class ManoPezzo'); exec(src[i:j])
z=np.load('/home/claude/corso/mani/mh/pose13.npz'); C=np.array([1.,-10.5,89.5]); D=_nz(np.array([-1.2,-53.6,4.5])-C); R_=_nz(np.cross(D,(0,1.,0))); U_=np.cross(R_,D); f=41.5/18
for k,h in ((190,0),(230,0),(740,1),(1160,1),(1380,1)):
    W,E,S,do=[z[n][h][k] for n in ('W','E','Sp','do')]; V,F,rip,n,nt=manica_base(W,E,S,do); s=np.array([-1.,1,1]) if h else np.ones(3); P=V*s-C; d=P@D; x=P@R_/d*f; y=P@U_/d*f*16/9; m=(d>1)&(abs(x)<1)&(abs(y)<1); ri=rip[:,1]; ce=V.reshape(n,nt,3).mean(1)
    print(k,'mano',h,'W',W.round(),'E',E.round(),'S',S.round(),'| dentro il quadro da s=',ri[m].min().round(1) if m.any() else None,'a',ri[m].max().round(1) if m.any() else None,'| asse a s=10,26,40,44,50,56:',[ce[min(n-1,int(round((q-15.4)/.36*len(ce)/155)))].round() .tolist() for q in (16,26,40,50,59,70)])
