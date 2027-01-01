# IL GUANTO DI GOMMA GIALLO, costruito sulla mano MakeHuman già piegata. Spessore vero (1,3 mm), polsino largo e aperto con il bordo grosso, grinze solo al polso.
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from presa import *
from scipy.sparse import vstack as sv, coo_matrix as coo, diags
from scipy.ndimage import gaussian_filter1d as g1
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
SP=.13                                                     # spessore della gomma (cm)
def normali(P,F):                                          # normali ai punti (facce di 3-6 lati, -1 = vuoto)
    N=np.zeros_like(P); a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; n=np.cross(b-a,c-a); q=F[:,3]>=0; d=P[np.where(q,F[:,3],F[:,2])]; n=n+np.cross(c-a,d-a)*q[:,None]
    for k in range(F.shape[1]): m=F[:,k]>=0; np.add.at(N,F[m,k],n[m])
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def triang(F): t=[F[:,[0,1,2]]]; [t.append(F[F[:,k]>=0][:,[0,k-1,k]]) for k in range(3,F.shape[1])]; return np.concatenate(t)
def vicini(F,n):                                           # media dei vicini (matrice)
    r=[];c=[]
    for k in range(F.shape[1]):
        a=F[:,k]; nx=np.full(len(F),-1)
        for j in range(1,F.shape[1]+1):
            q=F[:,(k+j)%F.shape[1]]; m=(nx<0)&(q>=0); nx[m]=q[m]
        m=(a>=0)&(nx>=0)&(a!=nx); r+=[a[m],nx[m]]; c+=[nx[m],a[m]]
    A=coo((np.ones(sum(map(len,r))),(np.concatenate(r),np.concatenate(c))),shape=(n,n)).tocsr(); A.data[:]=1.; return diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
class Pelle:                                               # distanza con il verso da una superficie chiusa o quasi (positiva = fuori)
    def __init__(s,P,F): s.P=P; s.T=triang(F); s.b=BVHTree.FromPolygons(P.tolist(),s.T.tolist()); s.n=normali(P,F)
    def dist(s,X,mx=6.):
        D=np.full(len(X),mx); N=np.zeros_like(X); C=np.zeros_like(X)
        for k,x in enumerate(X):
            c,n,i,d=s.b.find_nearest(Vector(x),mx)
            if c is None: continue
            t=s.T[i]; nn=s.n[t].mean(0); v=x-np.array(c); sg=1. if v@np.array(n)>=0 else -1.; D[k]=sg*d; C[k]=c; N[k]=nz(v)*sg if d>1e-6 else nn
        return D,N,C
class Guanto:
    def __init__(s,M,q0=-1.3):
        s.M=M; q=M.R@M.fa; F=M.F; n=len(M.R); new={}; ra,rb,rt=[],[],[]; G=[]; bo=[]
        def ta(a,b):
            e=(min(a,b),max(a,b))
            if e not in new: new[e]=n+len(new); ra.append(e[0]); rb.append(e[1]); rt.append((q0-q[e[0]])/(q[e[1]]-q[e[0]]))
            return new[e]
        for f in F:
            sg=q[f]<=q0
            if sg.all(): G.append(list(f)+[-1,-1]); continue
            if not sg.any(): continue
            p=[]; cu=[]
            for k in range(4):
                a,b=f[k],f[(k+1)%4]
                if sg[k]: p.append(a)
                if sg[k]!=sg[(k+1)%4]: x=ta(a,b); p.append(x); cu.append(x)
            G.append(p+[-1]*(6-len(p)))
            if len(cu)==2: bo.append(cu)
        G=np.array(G); k=np.arange(len(rt)); rt=np.array(rt); C=coo((np.r_[1-rt,rt],(np.r_[k,k],np.r_[ra,rb])),shape=(len(rt),n)).tocsr(); Sg=sv([identity(n,format='csr'),C]).tocsr(); us=np.unique(G[G>=0]); nu=np.full(n+len(rt),-1); nu[us]=np.arange(len(us)); s.F=np.where(G>=0,nu[G],-1); s.C=Sg[us]; s.S=(s.C@M.S).tocsr(); s.R=s.S@M.V0
        nx={}
        for a,b in bo: nx.setdefault(a,[]).append(b); nx.setdefault(b,[]).append(a)
        a=bo[0][0]; L=[a]; pr=None
        while True:
            y=[z for z in nx[L[-1]] if z!=pr]; pr=L[-1]
            if not y or y[0]==a: break
            L.append(y[0])
        s.bordo=nu[np.array(L)]; s.L=vicini(s.F,len(s.R)); s.q0=q0; W=s.S@M.W; s.WG=W; s.dita={k:W[:,M.i[k]].sum(1) for k in M.i}
        c=s.R[s.bordo]; ar=np.cross(c-c.mean(0),np.roll(c,-1,0)-c.mean(0)).sum(0)@M.fa
        if ar<0: s.bordo=s.bordo[::-1]                     # sempre lo stesso verso attorno al braccio
    def fai(s,p,seme=3,rig=1.,contatto=True,q1=9.6):       # p: angoli della presa, nel sistema della mano; il pomello deve essere già portato lì (s.pom: funzione distanza)
        M=s.M; RT=M.matrici(p); B=M.base(p,RT); PE=M.S@B; NE=normali(PE,M.F); pelle=Pelle(PE,M.F); X=s.S@B; N=s.C@NE; N/=np.linalg.norm(N,axis=1,keepdims=True); X=X+N*(SP+.02); fis=np.zeros(len(X)); fis[s.bordo]=1.; w=np.where(fis>0,0.,1.)[:,None]
        for _ in range(12): X=X+.5*(s.L@X-X)*w
        for giro in range(3):
            d,n,_=pelle.dist(X); X=X+np.maximum(0,SP-d)[:,None]*n*w
            for _ in range(2): X=X+.35*(s.L@X-X)*w
        d,n,_=pelle.dist(X); X=X+np.maximum(0,SP-.01-d)[:,None]*n*w
        # il contatto: la gomma si appoggia al pezzo, il polpastrello si schiaccia
        if contatto and getattr(s,'pom',None):
            for _ in range(5):
                D,G=s.pom(X); m=np.maximum(0,.002-D); X=X+m[:,None]*G; k=(m>0).astype(float)
                for _ in range(4): k=np.maximum(k,.8*(s.L@k))
                k=np.where(D<.004,0,k); X=X+.5*(s.L@X-X)*np.clip(k,0,1)[:,None]*w
            D,G=s.pom(X); X=X+np.maximum(0,.001-D)[:,None]*G
            D,G=s.pom(PE); PE=PE+np.maximum(0,SP-.012-D)[:,None]*G
        # il polso e il polsino: un tubo che parte dal taglio e segue l'avambraccio
        lb=X[s.bordo]; c0=lb.mean(0); Rf=RT[0][M.oss.index('lowerarm02')]; u1=nz(Rf@M.fa); u0=nz(M.fa); Q=np.arange(s.q0,q1+.001,.066); nq=len(Q); st=lambda x: x*x*(3-2*x); e=[st(min(1,max(0,(q+1.6)/4.2))) for q in Q]; ang=math.acos(np.clip(u0@u1,-1,1)); ass=nz(np.cross(u0,u1)) if ang>1e-3 else np.array([0,0,1.]); fr=[rot(ass,math.degrees(ang)*x) for x in e]; ce=[c0]
        for k in range(1,nq): ce.append(ce[-1]+(fr[k]@u0+fr[k-1]@u0)/2*(Q[k]-Q[k-1]))
        ce=np.array(ce); wy=nz(np.array([0,1.,0])-u0*u0[1]); wz=np.cross(u0,wy); wz=wz if wz[2]>0 else -wz
        v=lb-c0; th=np.arctan2(v@wz,v@wy); r0=np.hypot(v@wz,v@wy); al=v@u0; nt=len(lb)
        ra=np.zeros((nq,nt))                               # la pelle vera attorno a ogni anello
        for k in range(nq):
            y,z=fr[k]@wy,fr[k]@wz
            for j in range(nt):
                d_=math.cos(th[j])*y+math.sin(th[j])*z; h=pelle.b.ray_cast(Vector(ce[k]+d_*7.),Vector(-d_),9.); ra[k,j]=7.-h[3] if h[0] is not None else np.nan
        for k in range(nq):
            m=np.isnan(ra[k])
            if m.any(): ra[k,m]=np.interp(np.where(m)[0],np.where(~m)[0],ra[k,~m]) if (~m).any() else ra[k-1]
        ra=g1(g1(ra,2.5,axis=1,mode='wrap'),5.,axis=0,mode='nearest'); s.ra=ra
        gap=np.interp(Q,[-1.3,-.3,1.,2.2,3.6,5.2,7.2,8.8,9.6],[0,.03,.10,.17,.34,.66,1.08,1.42,1.62])
        md=ra.mean(1,keepdims=True); k=np.interp(Q,[1.5,8.],[0,1.])[:,None]; tondo=ra*(1-k*.75)+md*k*.75      # verso il bordo il polsino diventa quasi tondo
        rho=tondo+SP+gap[:,None]; g_=fr[-1].T@getattr(s,'giu',np.array([0,0,0.])); sc=(np.cos(th)*(g_@wy)+np.sin(th)*(g_@wz))[None]*np.interp(Q,[2.,9.6],[0,.42])[:,None]; rho=rho+sc      # la gomma pende verso il basso
        f=np.clip((Q-s.q0)/1.6,0,1); f=(f*f*(3-2*f))[:,None]; rho=r0[None]*(1-f)+rho*f
        # le grinze: pieghe strette fra due rigonfi, solo attorno al polso, più forti dalla parte dove il polso si piega
        rg=np.random.default_rng(seme); lato=-(fr[-1]@u0-u0); lato=lato-u0*(lato@u0); fl=math.atan2(-(lato@wz),-(lato@wy)) if getattr(s,'fl',None) is None else s.fl; s.fl_=fl; fo=min(1.,ang/math.radians(18)) if getattr(s,'fl',None) is None else float(np.clip(math.degrees(ang)*(-(lato@wz)*math.sin(s.fl)-(lato@wy)*math.cos(s.fl))/max(1e-6,np.linalg.norm(lato))/18.,-.8,1.)); H=np.zeros_like(rho)
        for q_,A,la in ((-.75,.10,75),(.02,.17,120),(.70,.13,95),(1.42,.20,130),(2.15,.14,85),(2.95,.17,115),(3.85,.11,90),(4.8,.07,80)):
            a0=fl+math.radians(rg.uniform(-60,60) if rg.uniform()<.65 else rg.uniform(110,250)); dl=(th-a0+math.pi)%(2*math.pi)-math.pi; lw=math.radians(la*rg.uniform(.85,1.2)); en=np.where(np.abs(dl)<lw,np.maximum(0,np.cos(dl/lw*math.pi/2))**1.3,0); qk=q_+rg.uniform(-.12,.12)+math.tan(math.radians(rg.uniform(-13,13)))*3.*np.sin(dl)+.10*np.sin(2*dl+rg.uniform(0,6)); x=Q[:,None]-qk[None]; la_=rg.uniform(.23,.32); co=.75+.5*fo*np.cos(th-fl)
            H+=A*rig*en*co*(np.exp(-((x-la_*1.12)/la_)**2)+.75*np.exp(-((x+la_*1.12)/la_)**2)-.95*np.exp(-(np.abs(x)/.115)**1.35))
        H+=.016*rig*np.sin(3*th[None]+Q[:,None]*2.2)*np.exp(-((Q[:,None]-1.8)/2.2)**2)+.03*np.sin(2*th[None]+1.)*np.interp(Q,[4,9.6],[0,1])[:,None]+.02*np.sin(3*th[None]-1.4)*np.interp(Q,[5,9.6],[0,1])[:,None]
        H*=np.clip((Q-s.q0-.10)/.5,0,1)[:,None]; H=np.maximum(H,-(gap[:,None]+.03)*np.clip((Q[:,None]-s.q0)/1.,0,1)-.02); rho=rho+H; rho=np.maximum(rho,ra+SP-.02); rho[0]=r0
        on=.12*np.sin(2*th+.6)+.07*np.sin(3*th+2.); Y=[]
        for k in range(1,nq):
            y,z=fr[k]@wy,fr[k]@wz; t=np.interp(Q[k],[6.5,q1],[0,1]); a_=al*max(0,1-(Q[k]-s.q0)/1.2); Y.append(ce[k]+np.outer(np.cos(th)*rho[k],y)+np.outer(np.sin(th)*rho[k],z)+np.outer(a_+on*t*t,fr[k]@u0))
        Y=np.array(Y); n=len(X); idx=np.vstack([s.bordo,n+np.arange((nq-1)*nt).reshape(nq-1,nt)]); j2=np.roll(np.arange(nt),-1); T=np.stack([idx[:-1],idx[:-1][:,j2],idx[1:][:,j2],idx[1:]],-1).reshape(-1,4); T=np.c_[T,np.full((len(T),2),-1)]
        P=np.vstack([X,Y.reshape(-1,3)]); FF=np.vstack([s.F,T])
        # coordinate ferme sulla gomma (per il disegno in rilievo) e zone. r0 e th a riposo: sempre gli stessi, così la gomma non «scivola» da un fotogramma all'altro
        if not hasattr(s,'rip0'): rb=s.R[s.bordo]; cb=rb.mean(0); vb=rb-cb; s.rip0=(np.hypot(vb@wz,vb@wy)*np.cos(np.arctan2(vb@wz,vb@wy)),np.hypot(vb@wz,vb@wy)*np.sin(np.arctan2(vb@wz,vb@wy)))
        rip=np.vstack([s.R,np.stack([np.repeat((-Q[1:])[:,None],nt,1),np.repeat(s.rip0[0][None],nq-1,0),np.repeat(s.rip0[1][None],nq-1,0)],-1).reshape(-1,3)]); qq=np.r_[np.full(n,-9.),np.repeat(Q[1:],nt)]
        s.idx=idx; s.PE=PE; s.pelle=pelle; s.RT=RT; s.B=B; s.Q=Q; s.th=th; s.ce=ce; s.fr=fr; s.u0=u0; s.wy=wy; s.wz=wz; s.ang=math.degrees(ang)
        # il dentro del polsino, il bordo grosso
        NN=normali(P,FF); den=P[idx]-NN[idx]*SP; k0=np.searchsorted(Q,2.2); den=den[k0:]; ni=len(den); id2=np.arange(ni*nt).reshape(ni,nt); TD=np.stack([id2[1:],id2[1:][:,j2],id2[:-1][:,j2],id2[:-1]],-1).reshape(-1,4)
        s.dentro=(den.reshape(-1,3),TD); m_=(P[idx[-1]]+den[-1])/2; tg=np.roll(m_,-1,0)-np.roll(m_,1,0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); fu=P[idx[-1]]-den[-1]; fu/=np.linalg.norm(fu,axis=1,keepdims=True); av=np.cross(tg,fu); av*=np.sign((av@(fr[-1]@u0)).mean()); rb=.155; nb=12; an=np.linspace(0,2*math.pi,nb,endpoint=False); BO=np.array([m_+av*.03+rb*(math.cos(a)*fu+math.sin(a)*av*.9) for a in an]); ib=np.arange(nb*nt).reshape(nb,nt); i2=np.roll(np.arange(nb),-1); TB=np.stack([ib,ib[:,j2],ib[i2][:,j2],ib[i2]],-1).reshape(-1,4); s.bordo_g=(BO.reshape(-1,3),TB)
        return P,FF,rip,qq
def fuori(P,F,pom,m=.003,giri=20):                         # la gomma si appoggia al pezzo e non ci entra MAI: si guardano anche i centri delle facce e i mezzi spigoli, non solo i punti
    P=P.copy(); D,_=pom(P); Q=F; Q=Q[(D[Q]<.12).any(1)]; W=np.array([((1-u)*(1-v),u*(1-v),u*v,(1-u)*v) for u in (0,.25,.5,.75,1) for v in (0,.25,.5,.75,1)])
    if not len(Q): return P
    for _ in range(giri):
        X=np.einsum('kj,fjc->fkc',W,P[Q]); D,G=pom(X.reshape(-1,3)); D=D.reshape(len(Q),-1); G=G.reshape(len(Q),-1,3); d=m-D
        if d.max()<=1e-5: break
        j=d.argmax(1); f=np.arange(len(Q)); b=np.maximum(0,d[f,j]); v=G[f,j]*b[:,None]; A=np.zeros_like(P); z=np.zeros(len(P))
        for k in range(4): w=b*(1.0+W[j,k]); np.add.at(A,Q[:,k],v*(w>0)[:,None]*(w/np.maximum(b,1e-12))[:,None]*b[:,None]); np.add.at(z,Q[:,k],b)
        P+=A/np.maximum(z,1e-9)[:,None]
    return P
def pom_mano(R,t):                                         # il pomello visto dalla mano: distanza e verso (R,t: dalla mano al pomello)
    def f(X):
        Y=X@R.T+t; D=sdf_pom(Y); e=1e-3; G=np.stack([sdf_pom(Y+np.eye(3)[k]*e)-sdf_pom(Y-np.eye(3)[k]*e) for k in range(3)],-1)/(2*e); G/=np.linalg.norm(G,axis=1,keepdims=True)+1e-9; return D,G@R
    return f
