# I PASSAGGI: quando la mano va da un pezzo all'altro non deve attraversare niente. Per ogni passaggio si cercano pochi centimetri di deviazione (lisci) che tengono mano e guanto lontani da tutti i pezzi. -> passa13.pkl
import sys,pickle; from gesti13 import *; from scipy.optimize import least_squares
DT=CT+POSi-GUAi; q=lambda i: i if i<=POS else i+DT; j_=lambda j: POSi+j
PASSI=dict(right=[(GU2,GU2+26),(LAS-6,PRE-3),(CA0,CA1-1),(CA1,CA2),(CA3,VB0),(VB0+1,VB1),(VB3,FO0),(FO2,FO3)],left=[(GU2,SC0),(SC2,BAC0),(LAS-6,PRE-4),(LIB+8,LIB+34),(SCO-4,PRO-6),(FGU,AVV0-3),(CA3,VB0+2),(VB0+2,VB1),('j',1,C1),('j',C1,C2),('j',C3,C4),('j',C5,C6),('j',C6,CT)])
TEMPI={l:[(j_(a[1]),j_(a[2])) if a[0]=='j' else (q(a[0]),q(a[1])) for a in L] for l,L in PASSI.items()}
def basi(k): k=min(1.,max(0.,k)); b=[]; [b.append(max(0.,1-abs(k-c)/w)**1) for c,w in ()]; f=lambda a,c,d: liscio((k-a)/(c-a)) if k<c else liscio((d-k)/(d-c)); return np.array([f(0,.22,.5),f(.15,.5,.85),f(.5,.78,1.)])
def ostacoli(i,lato):
    I=cop(i)[1]; O=mat4(np.eye(3),(0,0,bacinella(i))); S_=np.array([-1.,1,1]); oS=sposta(ORLO,O); L=[sposta(BICV if VERS+10<i<AVV0-8 else BIC,I),CORPO,USCd,SOPRAd,(lambda P: oS(P)),(lambda P: oS(P*S_)),(lambda P: np.maximum(P[...,1]+72.6,P[...,2]-32.))]      # il fondo del mobile c'è solo dentro il mobile
    if i>POS or 0: L.append(TUBO)
    return L
def risolvi(G,lato,a,b,parla=True):
    M=G.M; f=G.D if lato=='right' else G.S; S_=np.array([-1.,1,1]) if lato=='left' else 1.; T=np.linspace(a,b,int(max(9,(b-a)*1.5))+1)[1:-1]; H=[]
    for t in T:
        R,W,v=f(float(t)); P=(M.base(ang_(v))@R.T)*S_; i,j=tempo(float(t)); k=(t-a)/(b-a); H.append((P,W*S_,ostacoli(float(i) if j is None else POS+.01,lato),.10+.35*min(1,k/.2)*min(1,(1-k)/.2),basi(k)))
    lz=lambda d: d
    def res(x,grezzo=False):
        C=x.reshape(3,3); r=[]
        for P,W,L,c,B in H:
            Q=P+W+B@C; d=np.minimum.reduce([F(Q) for F in L]); 
            if grezzo: r.append(d.min()); continue
            m=np.maximum(0,c-d); r+=[3*m.max(),1.2*math.sqrt((m**2).sum())]
        return np.array(r) if grezzo else np.r_[r,.045*x,.03*(C[0]-C[1]),.03*(C[1]-C[2])]
    best=None
    for x0 in (np.zeros(9),np.tile([6.*(1 if lato=='right' else -1),0,3.],3),np.tile([0,-5.,5.],3)):
        s=least_squares(res,x0,diff_step=.05,max_nfev=14,x_scale=3.,bounds=(-14,14)); 
        if best is None or s.cost<best.cost: best=s
    p0,p1=res(np.zeros(9),True),res(best.x,True); print(lato,round(a,1),round(b,1),'prima',round(p0.min()*10,1),'mm dopo',round(p1.min()*10,1),'mm, quando',round(float(T[p1.argmin()]),1),'deviazione',best.x.reshape(3,3).round(1).tolist(),flush=True); return best.x.reshape(3,3)*S_
if __name__=='__main__':
    import os; F='passa13.pkl'; os.path.exists(F) and os.remove(F); M=PresaG(1); M.prepara(); G=Gesti13(M); lati=sys.argv[1:] or ['right','left']; X={l:[(a,b,risolvi(G,l,a,b)) for a,b in TEMPI[l]] for l in lati}; pickle.dump(X,open(F if len(lati)>1 else f'/tmp/passa_{lati[0]}.pkl','wb'))
