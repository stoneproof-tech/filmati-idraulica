import numpy as np; src=open('/tmp/dl/tubo.py').read(); i=src.index('for k,h in'); exec(src[:i])
for h in (0,1):
    L=[]
    for k in range(0,len(z['t']),2):
        W,E,S,do=[z[n][h][k] for n in ('W','E','Sp','do')]; V,F,rip,n,nt=manica_base(W,E,S,do); V=V[::7]; s=np.array([-1.,1,1]) if h else np.ones(3); P=V*s-C; d=P@D; x=P@R_/d*f; y=P@U_/d*f*16/9; L.append(int(((d>1)&(abs(x)<1.02)&(abs(y)<1.02)).sum()))
    L=np.array(L); v=L>0; e=np.flatnonzero(np.diff(v.astype(int))); b=[0]+[int(q)+1 for q in e]+[len(v)]; print('mano',h,[(b[i]*2,b[i+1]*2,'si vede' if v[b[i]] else 'fuori',int(L[b[i]:b[i+1]].max())) for i in range(len(b)-1)])
