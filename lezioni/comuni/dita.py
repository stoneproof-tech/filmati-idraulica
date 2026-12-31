

if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
from mathutils import Quaternion
import os,json as _js
from scipy.optimize import least_squares as _lsq
W0N=np.array(W0); DT=('index-finger','middle-finger','ring-finger','pinky-finger'); LG=dict(i=0,m=1,a=2,p=3,t=4)
POLP=dict(t=.86,i=.70,m=.74,a=.74,p=.59)
dB=lambda a: Vector((a[0],-a[2],a[1]))
def tra(x,y=0,z=0): M=np.eye(4); M[:3,3]=(x,y,z) if np.isscalar(x) else x; return M
def rot(ax,g,c=(0,0,0)):
    M=np.eye(4); M[:3,:3]=np.array(Matrix.Rotation(math.radians(g),3,Vector(ax))); return tra(*c)@M@tra(*[-q for q in c])
def pieghe10(g):
    R={}
    for i,f in enumerate(DT): a,b,c,d=g[4*i:4*i+4]; R[f+'-phalanx-proximal']=rot4('y',a)@rot4('x',-b); R[f+'-phalanx-intermediate']=rot4('x',-c); R[f+'-phalanx-distal']=rot4('x',-d)
    y,x,z,c,d=g[16:21]; R['thumb-metacarpal']=rot4('y',y)@rot4('x',-x)@rot4('z',z); R['thumb-phalanx-proximal']=rot4('x',-c); R['thumb-phalanx-distal']=rot4('x',-d); return R
G_MOLLE=np.array([0,18,24,14, 0,22,28,16, 0,26,32,18, 0,30,34,20, 5,8,0,12,10],float)
G_MIN=np.array([-16,-12,0,0]*4+[-45,-30,-40,-12,-12],float); G_MAX=np.array([16,88,104,68]*4+[50,62,45,62,72],float)
PRESE10='/home/claude/corso/lezioni/E10/prese10.json'
if 'allunga10' not in globals():
    def allunga10(H,cm=34.):
        me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); m=len(H.S.orlo) if hasattr(H.S,'orlo') else len(H.orlo); a,b=V[-2*m:-m].mean(0),V[-m:].mean(0); d=(b-a)/np.linalg.norm(b-a); V[-m:]+=d*cm*K; me.vertices.foreach_set('co',V.ravel()); me.update()
if 'cresce' not in globals(): cresce=lambda i,a,b: sm((i-a)/(b-a))
def _prese():
    if not hasattr(_prese,'D'):
        try: _prese.D=_js.load(open(PRESE10))
        except Exception: _prese.D={}
    return _prese.D
class Man10:
    def __init__(s,lato,manica=34.):
        s.H=Mano(lato,k=K); s.S=s.H.S; s.O=s.H.O; s.mo=s.H.mo; s.dx=lato=='right'; s.manica=manica; S=s.S; n=S.nomi; s.ix={k:n.index(k) for k in n}; V=S.V*100; w=np.zeros(len(V)); s.mano0=None
        for q in range(4): w+=S.W[:,q]*np.isin(S.J[:,q],[i for i,x in enumerate(n) if x=='wrist' or ('metacarpal' in x and 'thumb' not in x)])
        p=np.where((w>.85)&(s.H.N0@s.H.P>.5)&(V[:,1]>-3.2)&(V[:,1]<4.6))[0]; s.palmo=V[p[np.linspace(0,len(p)-1,min(len(p),26)).astype(int)]]+s.H.P*.06
        d=np.where((w>.85)&(s.H.N0@s.H.P<-.5)&(V[:,1]>-3.2)&(V[:,1]<4.6))[0]; s.dorso=V[d[np.linspace(0,len(d)-1,12).astype(int)]]
    def giunti(s,g): return s.S.posa(pieghe10(g))
    def punti(s,g,T):
        M=s.giunti(g); P={}; N_={}; C=[]; r=[]
        for k,f in list(zip('imap',DT))+[('t','thumb')]:
            t=M[s.ix[f+'-tip']]; p=t[:3,3]*100; P[k]=p-t[:3,1]*POLP[k]; N_[k]=-t[:3,1]; L=[M[s.ix[f+x]][:3,3]*100 for x in (('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal') if k!='t' else ('-metacarpal','-phalanx-proximal','-phalanx-distal'))]+[p]; H_=DITA.get(f,(1.15,1.05,.92))
            for (a,b),h in zip(zip(L,L[1:]),H_):
                for u in (.35,.7,1.): C.append(a+(b-a)*u); r.append(h-.06)
            C.append(p-t[:3,2]*.62); r.append(.52)
        q=lambda v: T[:3,:3]@v+T[:3,3]; return {k:q(v) for k,v in P.items()},{k:T[:3,:3]@v for k,v in N_.items()},np.array(C)@T[:3,:3].T+T[:3,3],np.array(r)
    def gomito(s,T,go): p=T[:3,:3]@np.array([3.9*(1 if s.dx else -1),5.6,.9])+T[:3,3]; d=np.array(go,float)-p; return d/np.linalg.norm(d)
    def posa(s,g,T,go):
        s.H.piega_braccio=tuple(dB(s.gomito(T,go))); s.g,s.T=np.array(g,float),np.array(T,float); s.H.scrivi(pieghe10(g),W0N@T); s.mo.hide_render=False
        if s.manica: allunga10(s.H,s.manica)
    def via(s): s.mo.hide_render=True
    def vertici(s): n=len(s.S.V); V=np.empty(len(s.mo.data.vertices)*3,np.float32); s.mo.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)[:n]/K; return np.c_[V[:,0],V[:,2],-V[:,1]]
    # ---------- la presa a dita: ogni dito va al suo punto sul pezzo, e nessun pezzo di mano entra nel pezzo
    def prendi(s,cont,T0,sdf=None,go=None,**k):
        import hashlib; a=np.array(T0,float); G=np.array([[x,y,z] for x in (-14.,-5.,-.5,3.,9.) for y in (-9.,-6.,-3.,-.6,.5,4.,9.) for z in (-5.,-.5,.7,4.)]); f=lambda x: 'f' if callable(x) else np.round(np.array(x,float),3).tolist() if isinstance(x,(list,tuple,np.ndarray)) else x
        ch=hashlib.md5(repr([s.dx,[(q,[f(x) for x in c]) for q,c in sorted(cont.items())],f(a),None if sdf is None else np.round(sdf(G),2).tolist(),None if go is None else f(go),sorted((q,f(x)) for q,x in k.items())]).encode()).hexdigest()[:16]; D=_prese()
        if ch in D: g,T=D[ch]; return np.array(g),np.array(T)
        g,T=s._cerca(cont,T0,sdf,go,**k); D[ch]=[np.round(g,3).tolist(),np.round(T,5).tolist()]
        if os.environ.get('PRESE_SCRIVI'):
            try: E_=_js.load(open(PRESE10))
            except Exception: E_={}
            E_.update(D); open(PRESE10+'.n','w').write(_js.dumps(E_)); os.replace(PRESE10+'.n',PRESE10)
        return np.array(D[ch][0]),np.array(D[ch][1])
    def _cerca(s,cont,T0,sdf=None,go=None,g0=None,fermo=.02,storta=.3,seme=1,prove=3,dita=2.,polso=40.,dice=None,nn=.4,tt=2.,braccio=True,ferma=False,pg=None):

        g0=G_MOLLE.copy() if g0 is None else np.array(g0,float); T0=np.array(T0,float); q0=Matrix(T0[:3,:3]).to_quaternion(); rg=np.random.default_rng(seme); best=None; lib=[k for k in 'imapt' if k not in cont]
        def T_(x):
            if ferma: return T0
            e=Vector(x[21:24]); a=e.length; R=np.array((Quaternion(e/a,a) if a>1e-9 else Quaternion()).to_matrix())@T0[:3,:3]; T=np.eye(4); T[:3,:3]=R; T[:3,3]=T0[:3,3]+x[24:27]*10; return T
        def res(x):
            g=x[:21]*50; T=T_(x); P,N_,C,r=s.punti(g,T); e=[]
            for k,c_ in cont.items():
                if len(c_)>2: q_,d=c_[2](P[k]); e+=list((P[k]-q_)*5.); e+=list((P[k]-np.array(c_[0],float))*tt*.30); e+=list((N_[k]-d)*nn)
                else: p,d=c_; d=np.array(d,float); d/=np.linalg.norm(d); v=P[k]-np.array(p,float); a=v@d; e.append(a*5.); e+=list((v-d*a)*tt); e+=list((N_[k]-d)*nn)
            if sdf is not None:
                e+=list(np.minimum(0,sdf(C)-r)*6.); e+=list(np.minimum(0,sdf(np.concatenate([s.palmo,s.dorso])@T[:3,:3].T+T[:3,3]))*6.)
                if braccio and go is not None: b=s.gomito(T,go); w=T[:3,:3]@np.array([3.6*(1 if s.dx else -1),5.2,.9])+T[:3,3]; y=T[:3,1]; e+=list(np.minimum(0,sdf(np.array([w-y*1.5,w+y*.6,w+y+b*3,w+y+b*7,w+y+b*12,w+y+b*18]))-np.array([2.0,2.3,2.7,3.6,4.2,4.6]))*4.)
            G=g.reshape(-1)[:16].reshape(4,4); e+=list((g-g0)*.012*dita*(1. if pg is None else pg)); e+=list((G[:,3]-.6*G[:,2])*.012); e+=list(np.diff(G[:,0])*.01); e+=list(x[21:24]*57.3*.03*storta)+list(x[24:27]*10*fermo)
            if go is not None: b=s.gomito(T,go); c=float(T[:3,1]@b); e.append(max(0,math.degrees(math.acos(max(-1,min(1,c))))-polso)*.06)
            return np.array(e)
        nT=0 if ferma else 6; lo=np.r_[G_MIN/50,-3.2*np.ones(3),-3*np.ones(3)][:21+nT]; hi=np.r_[G_MAX/50,3.2*np.ones(3),3*np.ones(3)][:21+nT]
        for k in range(prove):
            x0=np.r_[np.clip(g0+rg.normal(0,8 if k else 0,21),G_MIN+.1,G_MAX-.1)/50,rg.normal(0,.12 if k else 0,3),rg.normal(0,.05 if k else 0,3)][:21+nT]; o=_lsq(res,x0,bounds=(lo,hi),max_nfev=90,x_scale=1.)
            if best is None or o.cost<best[0]: best=(o.cost,o.x)
        g=best[1][:21]*50; T=T_(best[1])
        if dice:
            P,N_,C,r=s.punti(g,T); print('presa',dice,'costo',round(best[0],3),{k:(round(float(np.linalg.norm(P[k]-np.array(cont[k][0]))),2),)+((round(float(np.linalg.norm(P[k]-cont[k][2](P[k])[0])),2),) if len(cont[k])>2 else ()) for k in cont},'entra',round(float((sdf(C)-r).min()),2) if sdf is not None else '','polso',round(math.degrees(math.acos(max(-1,min(1,float(T[:3,1]@s.gomito(T,go))))))) if go is not None else '','g',g.round().astype(int).tolist(),flush=True)
        return g,T
    def pugno(s,c,asse,verso,r,u0=None,stretta=1.,via=0.):
        H=s.H; H.pieghe(r,1.,u0); cy,cv,_=H.cil; R=H.pieghe(r,stretta,u0); g=np.zeros(21); a_=lambda M: -math.degrees(math.atan2(M[2,1],M[2,2]))
        for i,f in enumerate(DT): g[4*i+1:4*i+4]=[a_(R[f+x]) for x in ('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal')]
        b=H._pl[(round(r,2),round(cy,2))][0]; b=b*stretta+(1-stretta)*np.array([b[0]-12,b[1]-14,8,6,b[4]]); g[16:21]=[b[0],b[1],b[4],b[2],b[3]]
        a=np.array(asse,float); a/=np.linalg.norm(a); v=np.array(verso,float); v=v-a*(v@a); v/=np.linalg.norm(v); eA,eP=-a,-v; eD=np.cross(eA,eP)*(1 if s.dx else -1); Q=np.c_[eA,eP,eD]@np.linalg.inv(np.c_[H.A,H.P,H.D]); T=np.eye(4); T[:3,:3]=Q; T[:3,3]=np.array(c,float)-Q@(H.P*cv+np.array([0,cy,0])+H.A*H.zc)+v*via; return g,T
def orienta(m,D,P):
    D=np.array(D,float); D/=np.linalg.norm(D); P=np.array(P,float); P=P-D*(P@D); P/=np.linalg.norm(P); A=np.cross(P,D)*(1 if m.dx else -1); T=np.eye(4); T[:3,:3]=np.c_[A,P,D]@np.linalg.inv(np.c_[m.H.A,m.H.P,m.H.D]); return T
def palmo_a(m,D,P,c,g=None):
    T=orienta(m,D,P); T[:3,3]=np.array(c,float)-T[:3,:3]@np.array([1.6*(1 if m.dx else -1),-1.2,1.6]); return T
def cil_(p,d,r):
    p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d); return lambda P: np.linalg.norm((P-p)-np.outer((P-p)@d,d),axis=1)-r
def tronco_(p,d,r,a,b):
    p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d)
    def f(P): q=(P-p)@d; ra=np.linalg.norm((P-p)-np.outer(q,d),axis=1)-r; al=np.maximum(a-q,q-b); return np.where((ra>0)&(al>0),np.hypot(np.maximum(ra,0),np.maximum(al,0)),np.maximum(ra,al))
    return f
def unione_(*F): return lambda P: np.min([f(P) for f in F],0)
def slerpT(A,B,u):
    a,b=Matrix(A[:3,:3]).to_quaternion(),Matrix(B[:3,:3]).to_quaternion(); T=np.eye(4); T[:3,:3]=np.array(a.slerp(b,u).to_matrix()); T[:3,3]=A[:3,3]*(1-u)+B[:3,3]*u; return T
APRE10=np.array([0,-13,-14,-6]*4+[-8,-12,0,-6,-6],float)

def nel(M): return Matrix(W0N@M@np.linalg.inv(W0N))
def passa10(k,A,B,arco=(0,3.,0),apre=.8,da=0.,a=1.):
    k=min(1.,max(0.,k)); e=k*k*(3-2*k); w=math.sin(math.pi*k); T=slerpT(A[1],B[1],e); T[:3,3]+=np.array(arco,float)*w; o=min(1.,max(0.,(k-da)/.22))*min(1.,max(0.,(a-k)/.22)); return A[0]*(1-e)+B[0]*e+APRE10*apre*o,T,np.array(A[2],float)*(1-e)+np.array(B[2],float)*e

def su_cil_x(r,x0,x1,y,z=0.):
    def f(p): v=np.array([0,p[1]-y,p[2]-z]); v/=np.linalg.norm(v)+1e-9; return np.array([min(x1,max(x0,p[0])),y,z])+v*r,-v
    return f
def su_giro_y(r,y0,y1,x,z=0.,dentro=False):
    def f(p): v=np.array([p[0]-x,0,p[2]-z]); v/=np.linalg.norm(v)+1e-9; return np.array([x,min(y1,max(y0,p[1])),z])+v*r,(v if dentro else -v)
    return f
