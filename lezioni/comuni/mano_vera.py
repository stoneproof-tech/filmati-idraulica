


import json as _jv, math, os
import numpy as np
from scipy.optimize import least_squares as _lv
VERE_='/home/claude/corso/mani/vere/'
_DV=('index-finger','middle-finger','ring-finger','pinky-finger'); _HV={'index-finger':(.86,.76,.68),'middle-finger':(.90,.80,.70),'ring-finger':(.86,.76,.66),'pinky-finger':(.76,.66,.60)}; _SEGNI=np.ones(21); _SEGNI[[0,4,8,12,16,18]]=-1
GV_MIN=np.array([-18,-14,0,0]*4+[-48,-42,-46,-14,-14],float); GV_MAX=np.array([18,92,110,75]*4+[52,64,48,66,76],float)
def vera(nome,lato):
    v=_jv.load(open(VERE_+nome+'.json')); g=np.array(v['g'],float); R=np.array(v['R'],float); q=np.array(v['q']); b=np.array(v['braccio'],float) if v.get('braccio') else np.r_[-(q[9,:2]-q[0,:2])*[1,-1],0.]; b=b/np.linalg.norm(b)
    if v['lato']!=lato: S=np.diag([-1.,1,1]); g=g*_SEGNI; R=S@R@S; b=b*[-1,1,1]
    return g,R,b
def punti_v(m,g):
    M=m.giunti(g); P=[];N_=[];W=[]
    for f in _DV:
        L=[np.array(M[m.ix[f+x]]) for x in ('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal','-tip')]; h=_HV[f]
        for i,(a,b,w) in enumerate(zip(L,L[1:],(.35,.7,1.))): n=-a[:3,1]; P.append((a[:3,3]+b[:3,3])*50*(1. if i<2 else 1.)+n*(h[i]-.05)); N_.append(n); W.append(w)
        t=L[3]; P.append(t[:3,3]*100-t[:3,1]*(h[2]-.03)+0*t[:3,2]); N_.append(-t[:3,1]); W.append(1.2)
    L=[np.array(M[m.ix['thumb'+x]]) for x in ('-phalanx-proximal','-phalanx-distal','-tip')]
    for a,b,h,w in ((L[0],L[1],1.02,.4),(L[1],L[2],.86,.9)): n=-a[:3,1]; P.append((a[:3,3]+b[:3,3])*50+n*h); N_.append(n); W.append(w)
    t=L[2]; P.append(t[:3,3]*100-t[:3,1]*.84); N_.append(-t[:3,1]); W.append(1.3)
    return np.array(P),np.array(N_),np.array(W)
def _asse(x): c=np.array([x[0],x[1],x[2]]); a=np.array([math.sin(x[3])*math.cos(x[4]),math.sin(x[3])*math.sin(x[4]),math.cos(x[3])]); return c,a
_CV={}
def presa_cil(m,nome,r,libera=7.,palmo=True,parla=True,dita='imapt'):
    k=(m.dx,nome,round(r,2),libera,palmo,dita)
    if k in _CV: return _CV[k]
    g0,R,b=vera(nome,'right' if m.dx else 'left'); us=np.array([c in dita for c in 'i'*4+'m'*4+'a'*4+'p'*4+'t'*3]); pal=m.palmo[::3]; sg=1 if m.dx else -1
    def errori(x,ang,rr):
        g=ang; P,N_,W=punti_v(m,g); c,a=_asse(x); d=P-c; d=d-np.outer(d@a,a); q=np.linalg.norm(d,axis=1); e=list((q-rr)[us]*W[us]*1.6); e+=list(((N_*(-d/(q[:,None]+1e-9))).sum(1)[us]-1)*W[us]*.5)
        if palmo: dp=pal-c; dp=dp-np.outer(dp@a,a); qp=np.linalg.norm(dp,axis=1); e+=list(np.minimum(0,qp-rr)*2.); e.append((qp.min()-rr)*.8)
        return e
    best=None
    for t0 in (0.,.35):
        for f0 in (-1.6,0.,1.6,3.1):
            for r0 in (1.5,3.2):
                P,_,_=punti_v(m,g0); c0=P.mean(0); o=_lv(lambda x: errori(x[:5],g0,x[5])+[(x[0]-c0[0])*.02,(x[1]-c0[1])*.02,(x[2]-1.6)*.05],np.r_[c0,t0+.01,f0,r0],loss='soft_l1',f_scale=.4,max_nfev=120)
                if .3<o.x[5]<6 and (best is None or o.cost<best.cost): best=o
    r1=best.x[5]; x=best.x[:5]
    def res(y):
        g=y[:21]*50; e=errori(y[21:26],g,r); e+=list((g-g0)/libera*.28); G=g[:16].reshape(4,4); e+=list(np.maximum(0,G[:,3]-.85*G[:,2]-6)*.03); return np.array(e)
    o=_lv(res,np.r_[np.clip(g0,GV_MIN+.1,GV_MAX-.1)/50,x],bounds=(np.r_[GV_MIN/50,-30*np.ones(3),-7,-7],np.r_[GV_MAX/50,30*np.ones(3),7,7]),max_nfev=300); g=o.x[:21]*50; c,a=_asse(o.x[21:26])
    ii=lambda f: np.array(m.giunti(g)[m.ix[f+'-finger-phalanx-proximal']])[:3,3]*100
    if (ii('index')-ii('pinky'))@a<0: a=-a
    w=pal.mean(0)-c; w=w-a*(w@a); w/=np.linalg.norm(w); c=c+a*((pal.mean(0)-c)@a); P,_,_=punti_v(m,g); d=P-c; d=d-np.outer(d@a,a)
    if parla: print('presa vera',nome,'· raggio nella foto',round(float(r1),2),'· qui',r,'· dita cambiate di',round(float(np.abs(g-g0).mean()),1),'gradi (al massimo',round(float(np.abs(g-g0).max()),1),') · distanza dal pezzo',np.round(np.linalg.norm(d,axis=1)-r,2).tolist(),flush=True)
    _CV[k]=(g,c,a,w); return _CV[k]
def metti_cil(pr,centro,asse,verso,scorre=0.):
    g,c,a,w=pr; A=np.array(asse,float); A/=np.linalg.norm(A); V=np.array(verso,float); V=V-A*(V@A); V/=np.linalg.norm(V); B0=np.c_[a,w,np.cross(a,w)]; B1=np.c_[A,V,np.cross(A,V)]; R=B1@B0.T; T=np.eye(4); T[:3,:3]=R; T[:3,3]=np.array(centro,float)+A*scorre-R@c; return T
def braccio_v(m,g,T):
    M=m.giunti(g); w=np.array(M[m.ix['wrist']])[:3,3]*100; k=np.array(M[m.ix['middle-finger-phalanx-proximal']])[:3,3]*100; d=T[:3,:3]@(w-k); return d/np.linalg.norm(d),T[:3,:3]@w+T[:3,3]
def polso_v(m,g,T,go,piega=32.,lato=20.):
    d,w=braccio_v(m,g,T); q=np.array(go,float)-w; L=np.linalg.norm(q); q/=L; n=T[:3,:3]@m.H.P; n=n-d*(n@d); n/=np.linalg.norm(n); s=np.cross(d,n); x,y,z=q@d,q@n,q@s; a,b=math.degrees(math.atan2(y,max(x,1e-6) if x>0 else x)),math.degrees(math.atan2(z,max(x,1e-6) if x>0 else x)); k=max(1.,math.hypot(a/piega,b/lato)); a2,b2=math.radians(a/k),math.radians(b/k); v=d+n*math.tan(a2)+s*math.tan(b2); v/=np.linalg.norm(v); return w+v*L,(round(a),round(b))

def giro_comodo(m,pr,centro,asse,go,prima=None,passo=6,piega=46.,lato=28.):
    A=np.array(asse,float); A/=np.linalg.norm(A); u=np.cross(A,(0.,1.,.2)); u=u if np.linalg.norm(u)>.1 else np.cross(A,(1.,0,0)); u/=np.linalg.norm(u); v=np.cross(A,u); best=None
    for k in range(0,360,passo):
        a=math.radians(k); w=u*math.cos(a)+v*math.sin(a); T=metti_cil(pr,centro,A,w); d,p=braccio_v(m,pr[0],T); q=np.array(go,float)-p; q/=np.linalg.norm(q); n=T[:3,:3]@m.H.P; n=n-d*(n@d); n/=np.linalg.norm(n); s_=np.cross(d,n); x,y,z=q@d,q@n,q@s_; a1,b1=math.degrees(math.atan2(y,x)),math.degrees(math.atan2(z,x)); e=(a1/piega)**2+(b1/lato)**2+(0 if prima is None else .25*(1-float(w@np.array(prima,float)/np.linalg.norm(prima))))
        if best is None or e<best[0]: best=(e,w,(round(a1),round(b1)))

    def costo(w):
        T=metti_cil(pr,centro,A,w); d,p=braccio_v(m,pr[0],T); q=np.array(go,float)-p; q/=np.linalg.norm(q); n=T[:3,:3]@m.H.P; n=n-d*(n@d); n/=np.linalg.norm(n); s_=np.cross(d,n); x,y,z=q@d,q@n,q@s_; return (math.degrees(math.atan2(y,x))/piega)**2+(math.degrees(math.atan2(z,x))/lato)**2+(0 if prima is None else .25*(1-float(w@np.array(prima,float)/np.linalg.norm(prima))))
    w0=best[1]; t_=np.cross(A,w0); f=lambda g: costo(w0*math.cos(g)+t_*math.sin(g)); h=math.radians(passo); a0,b0,c0=f(-h),f(0),f(h); g=0. if a0+c0-2*b0<1e-9 else max(-h,min(h,.5*h*(a0-c0)/(a0+c0-2*b0))); return w0*math.cos(g)+t_*math.sin(g),best[2]

# ---------- IL BRACCIO INTERO (31/12): la spalla sta ferma, il gomito si piega. Così il braccio viene sempre da dove viene un braccio vero, e il polso non si piega mai più di un polso
BRA_,AVA_=30.,28.
def gomiti(m,g,T,S,fuori,n=72,piega=(-12.,42.),lato=(7.,21.),peso=.35,prima=None,muro=None):
    d,w=braccio_v(m,g,T); S=np.array(S,float); D=S-w; L=np.linalg.norm(D); L1,L2=BRA_,AVA_
    if L>L1+L2-.3: S=w+D/L*(L1+L2-.3); D=S-w; L=np.linalg.norm(D)
    if L<abs(L1-L2)+1: S=w+D/L*(abs(L1-L2)+1); D=S-w; L=np.linalg.norm(D)
    u=D/L; x=(L*L+L2*L2-L1*L1)/(2*L); r=math.sqrt(max(0,L2*L2-x*x)); f=np.array(fuori,float); f=f-u*(f@u); f/=np.linalg.norm(f); h=np.cross(u,f); n_=T[:3,:3]@m.H.P; n_=n_-d*(n_@d); n_/=np.linalg.norm(n_); s_=np.cross(d,n_)*(1 if m.dx else -1); best=None
    for k in range(n):
        a=2*math.pi*k/n; E=w+u*x+(f*math.cos(a)+h*math.sin(a))*r; q=(E-w)/L2; X,Y,Z=q@d,q@n_,q@s_; p1,p2=math.degrees(math.atan2(Y,X)),math.degrees(math.atan2(Z,math.hypot(X,Y))); c=((p1-piega[0])/piega[1])**2+((p2-lato[0])/lato[1])**2+peso*(1-math.cos(a))
        if muro is not None: c+=40*max(0,muro(E))**2
        if prima is not None: c+=.02*float(((E-prima)**2).sum())
        if best is None or c<best[2]: best=(E,(round(p1),round(p2)),c,S)
    return best
class Manica:
    def __init__(s,m,mat_):
        s.m=m; m.H.corto=True; pe=getattr(m.H,'pe4',None)
        if pe is not None: pe.visible_glossy=False; pe.visible_shadow=False; pe.visible_diffuse=False
        s.n=28; s.k=40; V=[(0,0,0)]*(s.n*s.k); F=[(i*s.k+j,i*s.k+(j+1)%s.k,(i+1)*s.k+(j+1)%s.k,(i+1)*s.k+j) for i in range(s.n-1) for j in range(s.k)]; import bpy as _b
        me=_b.data.meshes.new('manica_v'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(mat_); a=me.attributes.new('riposo4','FLOAT_VECTOR','POINT'); th=np.linspace(0,2*math.pi,s.k,endpoint=False); s.q=np.r_[20.6,20.5,20.55,20.9,21.3,21.7,21.75,22.0,np.linspace(22.8,76,s.n-10),76.6,76.8]; a.data.foreach_set('vector',np.array([(5.*math.cos(t),q,5.*math.sin(t)) for q in s.q for t in th],np.float32).ravel()*.1); s.o=_b.data.objects.new('manica_v',me); s.o['nome']='mano'; _b.context.scene.collection.objects.link(s.o); m.O.append(s.o)
    def posa(s,E,W,S):
        E,W,S=[np.array(v,float) for v in (E,W,S)]; f=(E-W)/np.linalg.norm(E-W); u=(S-E)/np.linalg.norm(S-E); a=math.acos(float(np.clip(f@u,-1,1))); la=u-f*(u@f); la=la/(np.linalg.norm(la)+1e-9) if np.linalg.norm(la)>1e-4 else np.array([0,1.,0]); k=np.cross(f,la); th=np.linspace(0,2*math.pi,s.k,endpoint=False); P=[]; p=W+f*s.q[0]; q0=s.q[0]; L0=np.linalg.norm(E-W); e=lambda x: (lambda y: y*y*(3-2*y))(min(1.,max(0.,x)))
        for i,q in enumerate(s.q):
            x=a*e((.5*(q+q0)-L0+3.5)/8.); p=p+(f*math.cos(x)+la*math.sin(x))*(q-q0); q0=q; y=a*e((q-L0+3.5)/8.); v=f*math.cos(y)+la*math.sin(y); x1=la*math.cos(y)-f*math.sin(y); r=[4.45,4.75,5.0,5.12,5.02,4.8,4.85,4.95][i] if i<8 else 5.0+.030*(q-22)+.45*math.exp(-((q-L0-1.5)/4.)**2)
            if i>=s.n-2: r=[3.4,.2][i-s.n+2]
            R=r*(1+.018*np.sin(3*th+q*.7)+.014*np.sin(5*th-q*1.1+1.)+(.020*np.sin(q*2.1+2*th)*math.exp(-((q-L0-2)/6.)**2) if i>=8 else 0)); P.append(p+np.outer(R*np.cos(th),x1)+np.outer(R*np.sin(th),k))
        import bpy as _b; X=np.concatenate(P); s.o.data.vertices.foreach_set('co',(np.c_[X[:,0],-X[:,2],X[:,1]]*.1+s.O0).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=s.m.mo.hide_render

def strada_gomito(m,L,fuori,n=60,piega=(-12.,42.),lato=(7.,21.),muro=None,lega=.035):
    N=len(L); C=np.zeros((N,n)); E=np.zeros((N,n,3)); PO=np.zeros((N,n,2)); A=2*math.pi*np.arange(n)/n
    for j,(g,T,S) in enumerate(L):
        d,w=braccio_v(m,g,T); S=np.array(S,float); D=S-w; l=np.linalg.norm(D); L1,L2=BRA_,AVA_; l_=min(max(l,abs(L1-L2)+4),L1+L2-.3); S=w+D/l*l_; u=D/l; x=(l_*l_+L2*L2-L1*L1)/(2*l_); r=math.sqrt(max(0,L2*L2-x*x)); f,pe=fuori(j); f=np.array(f,float); f=f-u*(f@u); f/=np.linalg.norm(f); h=np.cross(u,f); n_=T[:3,:3]@m.H.P; n_=n_-d*(n_@d); n_/=np.linalg.norm(n_); s_=np.cross(d,n_)*(1 if m.dx else -1)
        E[j]=w+u*x+(np.outer(np.cos(A),f)+np.outer(np.sin(A),h))*r; q=(E[j]-w)/L2; X,Y,Z=q@d,q@n_,q@s_; p1,p2=np.degrees(np.arctan2(Y,X)),np.degrees(np.arctan2(Z,np.hypot(X,Y))); PO[j]=np.c_[p1,p2]; C[j]=((p1-piega[0])/piega[1])**2+((p2-lato[0])/lato[1])**2+pe*(1-np.cos(A))
        if muro is not None: C[j]+=np.array([muro(e) for e in E[j]])
    V=C[0].copy(); da=np.zeros((N,n),int)
    for j in range(1,N): M=V[:,None]+lega*((E[j-1][:,None]-E[j][None])**2).sum(2); da[j]=M.argmin(0); V=M.min(0)+C[j]
    k=np.zeros(N,int); k[-1]=V.argmin()
    for j in range(N-1,0,-1): k[j-1]=da[j][k[j]]
    i=np.arange(N); return E[i,k],PO[i,k]

def appoggia(m,nome,R0,cont,c0,libera=7.,gira=25.,palmo=None,giri=((0,0,0),),polso=None,g0=None):
    if g0 is None: g0,_,_=vera(nome,'right' if m.dx else 'left')
    from scipy.spatial.transform import Rotation as Ro; K_=list(cont); X=np.array([cont[k][0] for k in K_],float); W=np.array([cont[k][1] for k in K_],float); best=None
    for e in giri:
        Rb=Ro.from_euler('yxz',e,degrees=True).as_matrix()@R0; P,_,_,_=m.punti(g0,np.eye(4)); t0=X.mean(0)-Rb@np.mean([P[k] for k in K_],0) if c0 is None else np.array(c0,float)
        def sci(x): T=np.eye(4); T[:3,:3]=Ro.from_rotvec(x[21:24]).as_matrix()@Rb; T[:3,3]=t0+x[24:27]*5; return g0+x[:21]*50,T
        def res(x):
            g,T=sci(x); P,N_,C,r=m.punti(g,T); e_=list((x[:21]*50/libera*.35))+list(x[21:24]/math.radians(gira)*.6)
            for k,a,w in zip(K_,X,W):
                e_+=list((np.array(P[k])-a)*w); n=cont[k][2]
                if n is not None: e_.append((1-float(np.array(N_[k])@np.array(n,float)/np.linalg.norm(n)))*.7)
            if palmo is not None: e_+=list(np.minimum(0,palmo(np.array(C))-np.array(r)*.92)*1.2)+list(np.minimum(0,palmo(m.palmo@T[:3,:3].T+T[:3,3]))*1.2)
            if polso is not None: e_.append(.30*math.sqrt(max(0,polso(g,T))))
            G=g[:16].reshape(4,4); e_+=list(np.maximum(0,G[:,3]-.85*G[:,2]-6)*.03)+list(np.maximum(0,g-GV_MAX)*.05)+list(np.maximum(0,GV_MIN-g)*.05); return np.array(e_)
        o=_lv(res,np.zeros(27),max_nfev=60)
        if best is None or o.cost<best[0]: best=(o.cost,o.x.copy(),e,sci(o.x))
    g,T=best[3]; P,_,_,_=m.punti(g,T); return g,T,dict(costo=round(float(best[0]),2),giro=best[2],pieghe=(round(float(np.abs(best[1][:21]*50).mean()),1),round(float(np.abs(best[1][:21]*50).max()),1)),lontano={k:np.round(np.array(P[k])-a,1).tolist() for k,a in zip(K_,X)})
