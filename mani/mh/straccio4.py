# GLI STRACCI DELLA VENTOSA, calcolati davvero: un quadrato di stoffa bagnata legato alla mano al centro (un mucchietto di pieghe), con gli angoli che pendono; tocca le dita, il fondo della vasca, il buco, la parete, e sé stesso.   python3 straccio4.py grande|piccolo DA A ESCE.npz [PROVA]
import sys,math,time; import numpy as np; from scipy.spatial import cKDTree
sys.path.insert(0,'/home/claude/corso/mani/mh'); from gesti04 import *
CHE,DA,A_,ESCE=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; GR=CHE=='grande'; L,n=(30.,64) if GR else (18.,48); h=L/(n-1); rg=np.random.default_rng(5 if GR else 8); SP=.46 if GR else .40; SUB=7
g=np.linspace(-L/2,L/2,n); X,Z=np.meshgrid(g,g,indexing='ij'); RE=np.hypot(X,Z).ravel(); I=np.arange(n*n).reshape(n,n); ri,rj=np.divmod(np.arange(n*n),n)
def coppie(a,b): return np.stack([I[:n-a if a else None,max(0,-b):(n-b if b>0 else None)].ravel(),I[a:,max(0,b):(n+b if b<0 else None)].ravel()],1)
C=[((1,0),1.,1.,0),((0,1),1.,1.,0),((1,1),1.4142,.5,0),((1,-1),1.4142,.5,0),((2,0),2.,.22,.80),((0,2),2.,.22,.80),((4,0),4.,.20,.50),((0,4),4.,.20,.50),((3,3),4.243,.14,.50),((3,-3),4.243,.14,.50)]
IJ=np.concatenate([coppie(*c[0]) for c in C]); nc=[len(coppie(*c[0])) for c in C]; R0=np.concatenate([np.full(m,c[1]*h) for m,c in zip(nc,C)]); K=np.concatenate([np.full(m,c[2]) for m,c in zip(nc,C)]); SO=np.concatenate([np.full(m,c[3]) for m,c in zip(nc,C)])     # SO: se >0, il legame spinge solo quando la piega è troppo stretta
CO=np.zeros(n*n); np.add.at(CO,IJ[:,0],K); np.add.at(CO,IJ[:,1],K)
def lega(P,giri):
    for _ in range(giri):
        d=P[IJ[:,1]]-P[IJ[:,0]]; l=np.linalg.norm(d,axis=1)+1e-9; r=np.where(SO>0,np.maximum(R0*SO,np.minimum(l,1e9)),R0); r=np.where((SO>0)&(l>R0),R0,r); c=d*((l-r)/l*K*.5)[:,None]; D=np.zeros_like(P); np.add.at(D,IJ[:,0],c); np.add.at(D,IJ[:,1],-c); P=P+D/CO[:,None]*3.4
    return P
def tocca(P):
    q=cKDTree(P).query_pairs(SP,output_type='ndarray')
    if len(q)==0: return P
    a,b=q[:,0],q[:,1]; ok=np.maximum(np.abs(ri[a]-ri[b]),np.abs(rj[a]-rj[b]))>1; a,b=a[ok],b[ok]; d=P[b]-P[a]; l=np.linalg.norm(d,axis=1)+1e-9; c=d*((SP-l)/l*.5)[:,None]; D=np.zeros_like(P); m=np.zeros(len(P)); np.add.at(D,a,-c); np.add.at(D,b,c); np.add.at(m,a,1); np.add.at(m,b,1); return P+D/np.maximum(m,1)[:,None]*1.2
def spingi(P,f,k=1.,e=.03,mx=.9):                          # fuori dalla forma (distanza positiva): torna verso il bordo
    d=f(P); q=d>0
    if q.any(): Q=P[q]; G=np.stack([f(Q+np.eye(3)[j]*e)-f(Q-np.eye(3)[j]*e) for j in range(3)],-1); G/=np.linalg.norm(G,axis=1,keepdims=True)+1e-9; P=P.copy(); P[q]=Q-G*np.minimum(d[q]*k,mx)[:,None]
    return P
def vasca(P):                                              # dove NON si può andare: positivo = dentro l'acciaio
    x,y,z=P[:,0],P[:,1],P[:,2]
    if GR: x=x-39.; r=np.hypot(x,z); fo=FONDO_+.12; buco=np.where(r<4.25,np.maximum(fo-3.6-y,np.where(y<fo,r-(4.1-.45*(fo-y)),-1.)),fo-y); w=_w(x,z,0.); return np.where(y<.3,np.maximum(buco,.15-w),-1.)
    sl=np.maximum(np.abs(x)-2.5,np.abs(y+4.2)-.55); pz=-HD_+1.42+.12; par=np.where(z<pz,np.where(sl<0,np.maximum(pz-2.2-z,sl),np.minimum(pz-z,sl+.02)),-1.); return par
from lavello4 import _w
RC=(9.6 if GR else 5.6); cu=RE<RC; on=.93+.13*np.sin(X.ravel()*1.3+1.)*np.cos(Z.ravel()*1.1)+.07*np.sin(X.ravel()*2.9+Z.ravel()*2.3)
G0=GP if GR else GB; c_=np.array([0,-15.5,0]) if GR else np.array([0,-4.3,-16.3]); ra=np.array([4.6,3.4,4.6]) if GR else np.array([3.3,1.45,3.9])      # il mucchietto, come lo vede la mano nella presa
M=PresaG(1); M.prepara()
def mano_sfere(t):
    R,W,v,q=mano_('C',1 if GR else 0,t); p=dict(i=v[:4],m=v[4:8],a=v[8:12],g=v[12:16],p=v[16:21],conca=v[21:23],polso=(0,0,0)); RT=M.matrici(p); ce=[];ra_=[]
    for k,(c,r,J) in M.palle.items(): ce.append((np.einsum('nij,nj->ni',RT[0][J],c)+RT[1][J])@R.T+W); ra_.append(r)
    pal=[]                                                  # il palmo: poche palline grosse
    for a,b in ((3.5,-1.8),(3.5,1.8),(6.5,-2.2),(6.5,0.),(6.5,2.2)): pal.append(R@np.array([a,b,.15])+W)
    return np.concatenate(ce+[np.array(pal)]),np.concatenate(ra_+[np.full(5,1.35)]),R,W
def nucleo(t):                                             # dove la mano vuole il mucchietto: posizione e giro
    R,W,v,q=mano_('C',1 if GR else 0,t); Q=R@G0[0].T; return Q,W+Q@(c_-G0[1]),q
def nel_buco(t):                                           # lo straccio piccolo, quando la mano lo lascia, resta incastrato nel buco: dove sta il suo centro, e quanto è schiacciato
    T=TC; c0=nucleo(T['s_dep'])[1]; c1=np.array([0,-4.25,-17.5]); c2=np.array([0,-4.25,-18.1]); c3=np.array([0,-4.25,-18.8]); a=ss(fr_(t,T['s_dep'],T['s_apre'])); b=ss(fr_(t,T['p_vic']+.1,T['p1'])); d=ss(fr_(t,T['p_ind']+.1,T['p2'])); return c0*(1-a)+c1*a+(c2-c1)*b+(c3-c2)*d,np.array([1.,1-.18*a,1-.12*a-.06*b-.08*d])
def quanto_buco(t): T=TC; return ss(fr_(t,T['s_dep']-.1,T['s_dep']+.15))*(1-ss(fr_(t,T['r_pr'],T['r_pr']+.25)))
def forma(Q,c,s): return lambda P: ellisse((0,0,0),ra*s)((P-c)@Q)
LT=[None]; QB=nucleo(TC['s_dep'])[0]
def passo(P,V,t,dt,lega_mano=1.,s=1.,peso=1.,core=True,preme=0.):
    giu=P[:,1]<LIV4; gr=np.where(giu,-60.,-981.)[:,None]*np.array([0,1.,0])*peso; gr[cu,1]-=preme*2500.*(peso if GR else 0.); V=V*np.where(giu,.90,.985)[:,None]+gr*dt; v=np.linalg.norm(V,axis=1,keepdims=True); V=V*np.minimum(1,160/np.maximum(v,1e-6)); Q0=P; P=P+V*dt; B,rb_,R,W=mano_sfere(t); Qn,c,q=nucleo(t); T_=cKDTree(B)
    for _ in range(2):
        P=lega(P,5); P=tocca(P)
        if core and lega_mano>0 and (GR or quanto_buco(t)<.5): f=ellisse((0,0,0),ra*s); g_=lambda Y: f(Y); Y=(P[cu]-c)@Qn/on[cu][:,None]; Y=spingi(Y,g_,.5*lega_mano,mx=1.5); P=P.copy(); P[cu]=(Y*on[cu][:,None])@Qn.T+c
        if LT[0] is not None and (lega_mano>0 or not GR):
            P=P.copy()
            if GR: P[cu]+=(LT[0]@Qn.T+c-P[cu])*(.35*lega_mano)
            else: qb=quanto_buco(t); cb,sb=nel_buco(t); P[cu]+=((LT[0]@Qn.T+c)*(1-qb)+((LT[0]@QB.T)*sb+cb)*qb-P[cu])*.35
        d,i=T_.query(P,k=4); 
        for j in range(4): de=P-B[i[:,j]]; l=np.linalg.norm(de,axis=1)+1e-9; pe=rb_[i[:,j]]+.16-l; m=pe>0; P[m]+=de[m]/l[m][:,None]*np.minimum(pe[m],.5)[:,None]
        P=spingi(P,vasca,1.)
    return P,(P-Q0)/dt
t0=time.time(); t=DA/24.; Qn,c,q=nucleo(t); Y=np.stack([X,sum(rg.uniform(.3,.9)*np.sin(X*rg.uniform(.15,.5)+Z*rg.uniform(-.5,.5)+rg.uniform(0,6)) for _ in range(5)),Z],-1).reshape(-1,3); P=Y@Qn.T+c; V=0*P; dt=1/24/SUB
if len(sys.argv)>5 and sys.argv[5].endswith('.npz'): Z_=np.load(sys.argv[5]); P=Z_['F'][-1].astype(float); V=0*P; LT[0]=Z_['LT'].astype(float)
else:
    for k in range(300): s=3.2-2.2*ss(k/190.); P,V=passo(P,V*.93,t,dt*.6,s=max(1.,s),peso=ss((k-200)/60.))
    Qn,c,_=nucleo(t); LT[0]=(P[cu]-c)@Qn
F=[];KK=[]
for k in range(DA,A_):
    for u in range(SUB):
        t=(k+u/SUB)/24.; q=mano_('C',1 if GR else 0,t)[3]; 
        if GR: pr=ss(fr_(t,TC['l_toc']-.1,TC['l_pre']))*(1-ss(fr_(t,TC['l_su0']-.1,TC['l_su0']+.3))); ten=1-.93*pr; co_=True
        else: pr=0.; ten=1-ss(q*2.); co_=q<.5
        P,V=passo(P,V,t,dt,lega_mano=ten,core=co_,preme=pr)
    F.append(P.astype(np.float32)); KK.append(k)
    if k%12==0: print(CHE,k,round(time.time()-t0),'s','stira',round(float((np.linalg.norm(P[IJ[:nc[0],1]]-P[IJ[:nc[0],0]],axis=1)/h).mean()),2),'scatola',P.min(0).round(1),P.max(0).round(1),flush=True)
np.savez_compressed(ESCE,F=np.array(F),k=np.array(KK),n=n,h=h,LT=LT[0].astype(np.float32)); print('scritto',len(F))
