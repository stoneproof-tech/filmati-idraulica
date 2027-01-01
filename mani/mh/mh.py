# LA MANO MAKEHUMAN CHE SI PIEGA (dati CC0, MPFB). Sistema della mano: x = verso le dita, y = verso il pollice, z = dorso; zero = il polso. Misure in cm, gradi.
import numpy as np,os,math
from scipy.sparse import coo_matrix,identity,csr_matrix
Q=os.path.dirname(os.path.abspath(__file__))+'/'
nz=lambda v: np.asarray(v,float)/np.linalg.norm(v)
def rot(w,g):                                             # rotazione di g gradi attorno all'asse w (Rodrigues)
    w=nz(w); a=math.radians(g); K=np.array([[0,-w[2],w[1]],[w[2],0,-w[0]],[-w[1],w[0],0]]); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def rotv(v):                                              # rotazione da un vettore (radianti)
    a=np.linalg.norm(v)
    return np.eye(3) if a<1e-12 else rot(v,math.degrees(a))
def catmull(F,n):                                         # una suddivisione di Catmull-Clark come matrice: punti nuovi = S @ punti vecchi. F: facce (-1 = vuoto). -> S, F nuove
    fs=[[i for i in f if i>=0] for f in F]; nf=len(fs); E={}; fe=[]
    for k,f in enumerate(fs):
        l=[]
        for a,b in zip(f,f[1:]+f[:1]): e=(min(a,b),max(a,b)); j=E.setdefault(e,len(E)); l.append(j)
        fe.append(l)
    ed=np.array(list(E)); ne=len(ed); ef=[[] for _ in range(ne)]
    for k,l in enumerate(fe):
        for j in l: ef[j].append(k)
    r,c,v=[],[],[]
    def p(i,j,w): r.append(i); c.append(j); v.append(w)
    for k,f in enumerate(fs):
        for i in f: p(k,i,1/len(f))
    FP=coo_matrix((v,(r,c)),shape=(nf,n)).tocsr(); r,c,v=[],[],[]
    bordo=np.array([len(x)==1 for x in ef])
    for j,(a,b) in enumerate(ed): p(j,a,.5); p(j,b,.5)
    EM=coo_matrix((v,(r,c)),shape=(ne,n)).tocsr(); r,c,v=[],[],[]
    for j,x in enumerate(ef):
        if len(x)==2: p(j,x[0],.25); p(j,x[1],.25)
    EF=coo_matrix((v,(r,c)),shape=(ne,nf)).tocsr()
    from scipy.sparse import diags,vstack
    EP=diags(np.where(bordo,1.,.5))@EM+EF@FP
    vf=[[] for _ in range(n)]; ve=[[] for _ in range(n)]
    for k,f in enumerate(fs):
        for i in f: vf[i].append(k)
    for j,(a,b) in enumerate(ed): ve[a].append(j); ve[b].append(j)
    r1,c1,v1=[],[],[]; r2,c2,v2=[],[],[]; d=np.zeros(n)
    for i in range(n):
        m=len(ve[i]); bo=[j for j in ve[i] if bordo[j]]
        if bo:
            for j in bo: r2.append(i); c2.append(j); v2.append(.5/len(bo))
            d[i]=.5
        elif m:
            for k in vf[i]: r1.append(i); c1.append(k); v1.append(1/m/len(vf[i]))
            for j in ve[i]: r2.append(i); c2.append(j); v2.append(2/m/m)
            d[i]=(m-3)/m
        else: d[i]=1.
    VP=diags(d)+coo_matrix((v1,(r1,c1)),shape=(n,nf)).tocsr()@FP+coo_matrix((v2,(r2,c2)),shape=(n,ne)).tocsr()@EM
    S=vstack([VP,EP,FP]).tocsr(); G=[]
    for k,(f,l) in enumerate(zip(fs,fe)):
        for q in range(len(f)): G.append((f[q],n+l[q],n+ne+k,n+l[q-1]))
    return S,np.array(G)
DITA=dict(p=1,i=2,m=3,a=4,g=5)                            # pollice indice medio anulare mignolo
class Mano:
    def __init__(s,sub=2,file='braccio.npz'):
        D=np.load(Q+file,allow_pickle=True); s.oss=[str(o)[:-2] for o in D['ossa']]; i=s.oss.index; te,co=D['te'],D['co']; w=te[i('wrist')]; a=nz(te[i('finger3-1')]-w); b=te[i('finger2-1')]-te[i('finger5-1')]; b=nz(b-a*(b@a)); n=np.cross(a,b); s.A=np.array([a,b,n]); f=lambda P: (np.asarray(P)-w)@s.A.T
        s.V0=f(D['V']); s.F0=D['F']; s.W=D['W']; s.te=f(te); s.co=f(co); s.pa=[int(x) for x in D['pa']]; S=identity(len(s.V0),format='csr'); F=s.F0
        for _ in range(sub): S1,F=catmull(F,S.shape[0]); S=(S1@S).tocsr()
        s.S,s.F=S,F; s.R=S@s.V0                            # forma a riposo, suddivisa
        s.i={k:[i(f'finger{v}-{j}') for j in (1,2,3)] for k,v in DITA.items()}; s.ax={}
        for k,(j1,j2,j3) in s.i.items():
            u=[s.te[j2]-s.te[j1],s.te[j3]-s.te[j2],s.co[j3]-s.te[j3]]; z=np.array([0,0,1.]); base=nz(np.cross(z,u[0]+u[1]+u[2])); pl=np.cross(u[0],u[1])+np.cross(u[1],u[2]); pl=nz(pl) if np.linalg.norm(pl)>.05 else base
            if k!='p' and pl@base<0: pl=-pl
            s.ax[k]=dict(piano=pl,base=base,seno=float(np.linalg.norm(np.cross(nz(u[0]),nz(u[2])))))
        fa=nz(s.te[i('lowerarm01')]-s.te[i('wrist')]); s.fa=fa      # dal polso verso il gomito
        s.L=float(np.linalg.norm(s.te[i('lowerarm01')]-s.te[i('wrist')]))
    def matrici(s,p):                                      # p: dizionario di angoli. -> una matrice per osso, nel sistema della mano (il palmo sta fermo: è l'avambraccio che si piega)
        i=s.oss.index; n=len(s.oss); R=[np.eye(3)]*n; T=[np.zeros(3)]*n
        def gira(o,Rl,padre): j=i(o) if isinstance(o,str) else o; Rp,Tp=(np.eye(3),np.zeros(3)) if padre is None else (R[padre],T[padre]); c=s.te[j]; R[j]=Rp@Rl; T[j]=Rp@(c-Rl@c)+Tp; return j
        pol=p.get('polso',(0,0,0))                         # flessione (+ = verso il palmo), deviazione (+ = verso il mignolo), rotazione dell'avambraccio
        Rw=rot((0,0,1),-pol[1])@rot((0,1,0),pol[0]); Rf=Rw.T; tw=pol[2]
        j2=i('lowerarm02'); j1=i('lowerarm01'); c=s.te[i('wrist')]
        ax=s.fa; R2=Rf@rot(ax,tw*.45); R[j2]=R2; T[j2]=c-R2@c; R1=Rf@rot(ax,tw); R[j1]=R1; T[j1]=c-R1@c; R[i('upperarm02')]=R1; T[i('upperarm02')]=T[j1]
        for k,o in ((4,'metacarpal3'),(5,'metacarpal4')): gira(o,rot(s.ax['m']['base'],p.get('conca',(0,0))[k-4]),None)
        for k,mc in (('i','metacarpal1'),('m','metacarpal2'),('a','metacarpal3'),('g','metacarpal4')):
            ab,f1,f2,f3=p[k]; j1_,j2_,j3_=s.i[k]; w=s.ax[k]['piano']; pd=i(mc); z=np.array([0,0,1.])
            gira(j1_,rot(z,ab)@rot(w,f1),pd); gira(j2_,rot(w,f2),j1_); gira(j3_,rot(w,f3),j2_)
        a,b,c_,f2,f3=p['p']; j1_,j2_,j3_=s.i['p']; w=s.ax['p']['piano']; d=nz(s.te[j2_]-s.te[j1_])
        # pollice: a = si allontana dal palmo (abduzione palmare), b = si avvicina all'indice (flessione), c = ruota su se stesso (opposizione)
        gira(j1_,rot((1,0,0),b)@rot((0,1,0),a)@rot(d,c_),None); gira(j2_,rot(w,f2),j1_); gira(j3_,rot(w,f3),j2_)
        return np.array(R),np.array(T)
    def base(s,p,RT=None):                                 # i punti (non suddivisi) della mano piegata
        R,T=s.matrici(p) if RT is None else RT; return np.einsum('ij,ijk->ik',s.W,np.einsum('jkl,il->ijk',R,s.V0)+T[None])
    def forma(s,p): return s.S@s.base(p)
    def giunti(s,p): R,T=s.matrici(p); return np.einsum('jkl,jl->jk',R,s.te)+T,np.einsum('jkl,jl->jk',R,s.co)+T,R
if __name__=='__main__': m=Mano(1); print('punti',len(m.V0),'->',len(m.R),'avambraccio',np.round(m.fa,2),round(m.L,1))
