# quali dita entrano in quale pezzo, e se si vede: si cammina dal dito verso la telecamera; se dopo poco si esce dal pezzo il difetto si vede
from attra13 import *
def vede(Z,da=0,a=10**9,passo=2,M=None,soglia=-.12,parla=True):
    M=M or PresaG(1)
    if not hasattr(M,'ssf_'): M.prepara()
    G=Gesti13(M); S_=np.array([-1.,1,1]); C_=np.array([1.,-10.5,89.5]); D_=nz(np.array([-1.2,-53.6,4.5])-C_); Rr=nz(np.cross(D_,(0,1.,0))); Uu=np.cross(Rr,D_); f_=41.5/18; w=M.W if hasattr(M,'W') else None; out=[]
    PZ=lambda I,i: (('tazza',sposta(BIC,I)),('corpo',CORPO),('uscita',USCd),('tubo',TUBO))
    for k in range(da,min(a,len(Z['t'])),passo):
        t=k/2.; i,j=tempo(t); i=float(i); I=cop(i)[1]
        for h in (0,1):
            R,W,v=Z['R'][h][k],Z['W'][h][k],Z['v'][h][k]; P=M.base(ang_(v,Z['po'][h][k]))@R.T+W; P=P*S_ if h else P
            for n,F in PZ(I,i):
                if n=='tazza' and 1170<=k<=1640 and h==0: continue
                d=F(P); q=np.flatnonzero(d<soglia)
                if not len(q): continue
                V=P[q]; dr=C_-V; dr/=np.linalg.norm(dr,axis=1)[:,None]; es=np.full(len(q),9.)
                T_=[sposta(BIC,I),CORPO,USCd,TUBO]
                for s in np.arange(.2,9.,.3):
                    X=V+dr*s; lib=np.minimum.reduce([g(X) for g in T_])>0; es=np.where(lib&(es>8.9),s,es)
                # dopo l'uscita il raggio deve restare libero
                fin=np.array([all(np.minimum.reduce([g(V[x][None]+dr[x]*s) for g in T_])[0]>0 for s in np.arange(es[x]+.3,12,.6)) if es[x]<8.9 else False for x in range(len(q))]); vi=fin&(es<1.8)
                x=(V-C_)@Rr/((V-C_)@D_)*f_; y=(V-C_)@Uu/((V-C_)@D_)*f_*16/9; vi&=(abs(x)<1)&(abs(y)<1)
                if vi.sum()>=2: m=q[vi]; out.append((k,h,n,int(vi.sum()),round(float(d[m].min()*10),1),x[vi].mean().round(2),y[vi].mean().round(2)))
    if parla:
        for h in (0,1):
            for n in ('tazza','corpo','uscita','tubo'):
                o=[x for x in out if x[1]==h and x[2]==n]; g=[]
                for x in o:
                    if g and x[0]-g[-1][1]<=2*passo: g[-1][1]=x[0]; g[-1][2]=max(g[-1][2],x[3]); g[-1][3]=min(g[-1][3],x[4])
                    else: g.append([x[0],x[0],x[3],x[4],x[5],x[6]])
                if g: print(('destra','sinistra')[h],n,'| da a punti mm dove:',[tuple(y) for y in g])
    return out
if __name__=='__main__': vede(np.load('pose13.npz'))
