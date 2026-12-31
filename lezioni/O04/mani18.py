

G9=globals()
if 'Mano' not in G9: exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),G9)
rot9=rot4; W9i=W0.inverted()
d9=lambda a: Vector((a[0],-a[2],a[1]))
def posa9(o,M):
    for q in (o if isinstance(o,(list,tuple)) else [o]): q.matrix_world=W0@M@W9i
def gx9(g,ax): return Matrix.Rotation(math.radians(g),4,ax)
# ---------- le mani ----------
def ricorda9(k,v=None):
    import json as J,os as O; f='/tmp/mani9.json'
    try: D=J.load(open(f))
    except Exception: D={}
    k=repr(k)+' v5'
    if v is None: q=D.get(k); return {tuple(q[0]):(np.array(q[1]),q[2])} if q else None
    D[k]=[list(v[0]),[float(x) for x in v[1]],float(v[2])]; t=f+str(O.getpid())
    try: J.dump(D,open(t,'w')); O.replace(t,f)
    except Exception: pass
class Mano9(G9['Mano']):
    pmin=0.; pz=None; pa=155; gioco=.03
    def __init__(s,*a,**k):
        super().__init__(*a,**k); S=s.S; q=np.array([S.nomi[j] for j in S.J[np.arange(len(S.V)),S.W.argmax(1)]]); i=lambda *n: np.where(np.isin(q,n))[0]; s.ix={f:(i(f+'-phalanx-proximal'),i(f+'-phalanx-intermediate'),i(f+'-phalanx-distal',f+'-tip')) for f in G9['DITA']}; s.ip=(i('thumb-metacarpal','thumb-phalanx-proximal','index-finger-metacarpal','middle-finger-metacarpal'),i('thumb-phalanx-distal','thumb-tip')); s.pg={}; s.pp={}
    vuoto=0.; u0=None; forma=None; fid=''
    def dist9(s,M,ix,cy,cv,r): S=s.S; T=np.stack([m@b for m,b in zip(M,S.IB)]); Q=np.einsum('nk,nkij,nj->ni',S.W[ix],T[S.J[ix]],np.c_[S.V[ix],np.ones(len(ix))])[:,:3]*100; return s.fuori9(Q@s.P-cv,cy-Q[:,1],Q[:,2]-s.zc,r)-.10
    def fuori9(s,u,v,w,r): return s.forma(u,v,w,r) if s.forma else np.hypot(u,v)-r
    def pieghe(s,r,stretta=1.,u0=None,largo=0.):
        u0=u0 if u0 is not None else s.u0 if s.u0 is not None else (.7 if r<2.2 else -1.2); key=(round(r,2),round(u0,2),round(s.vuoto,2),s.fid); X=('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal')
        if key not in s.pg:
            S=s.S; cy=s.mcp+u0; V=S.V*100; w=np.zeros(len(V)); [np.add.at(w,np.arange(len(V)),S.W[:,q]*np.isin(S.J[:,q],[i for i,n in enumerate(S.nomi) if n=='wrist' or ('metacarpal' in n and 'thumb' not in n)])) for q in range(4)]; q=np.where(w>.6)[0]; lo,hi=-3.,12.
            for _ in range(22):
                m=(lo+hi)/2; d_=float((s.fuori9(V[q]@s.P-m,cy-V[q,1],V[q,2]-s.zc,r)).min()); lo,hi=(lo,m) if d_>.12 else (m,hi)
            cv=hi+s.vuoto; M0=S.posa({}); cv+=max(0.,-min(float(s.dist9(M0,s.ix[f][0],cy,cv,r).min()) for f in s.ix)); G={}
            for f,I in s.ix.items():
                R={}; g_=[]
                for x,ix,mx in zip(X,I,(80,98,64)):
                    def d(g): R[f+x]=rot9('x',-g); return float(s.dist9(S.posa(R),ix,cy,cv,r).min())
                    lo=0.; hi=None
                    for g in range(4,mx+1,4):
                        if d(g)<s.gioco: hi=float(g); break
                        lo=float(g)
                    if hi is not None:
                        for _ in range(5): m=(lo+hi)/2; lo,hi=(m,hi) if d(m)>=s.gioco else (lo,m)
                    d(lo); g_.append(lo)
                G[f]=g_
            s.pg[key]=(cy,cv,G)
        cy,cv,G=s.pg[key]; s.cil=(cy,cv,r); s.dita9=G; R={f+x:rot9('x',-(g*stretta+(1-stretta)*min(g,14))) for f,g_ in G.items() for x,g in zip(X,g_)}; R.update(s.pollice(r,stretta)); return R
    def pollice(s,r,stretta):
        cy,cv,_=s.cil; an0=s.pa; pz=s.pz if s.pz is not None else (-3.3 if r<2.2 else -2.4); key=(round(r,2),round(cy,2),round(pz,2),round(an0),round(s.vuoto,2),s.fid)
        if key not in s.pp: s.pp.update(ricorda9((s.dx,*key,s.gioco)) or {})
        if key not in s.pp:
            S=s.S; RD={f+x:rot9('x',-g) for f,g_ in s.dita9.items() for x,g in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),g_)}; M=S.posa(RD); PU=[M[S.nomi.index(n)][:3,3]*100 for f in s.dita9 for n in (f+'-tip',f+'-phalanx-distal')]; it_=S.nomi.index('thumb-tip'); rg=np.random.default_rng(3); fa=lambda g: {'thumb-metacarpal':rot9('y',g[0])@rot9('x',-g[1])@rot9('z',g[4]),'thumb-phalanx-proximal':rot9('x',-g[2]),'thumb-phalanx-distal':rot9('x',-g[3])}
            def costo(g):
                M=S.posa(fa(g)); a,b=[float(s.dist9(M,i,cy,cv,r).min())-s.gioco for i in s.ip]; e=(60*a*a if a<0 else .15*a*a)+(60 if b<0 else 5)*b*b; p=M[it_][:3,3]*100; an=math.degrees(math.atan2(p@s.P-cv,-(p[1]-cy))); e+=.0011*((an-an0+180)%360-180)**2+.25*(p[2]-s.zc-pz)**2+.0002*sum(q*q for q in g); return e+sum(6*max(0.,1.75-np.linalg.norm(p-q))**2 for q in PU)
            lo,hi=np.array([-65,-45,-10,-10,-55.]),np.array([65,60,60,70,55.]); L=[]
            for y in (-50.,-25.,0.,25.,50.):
                for z in (-35.,0.,35.):
                    for x in (-20.,20.):
                        g=np.array([y,x,20.,20.,z]); c0=costo(g)
                        for it in range(36):
                            q=np.clip(g+rg.normal(0,16.,5)*(rg.uniform(0,1,5)<.6),lo,hi); c1=costo(q)
                            if c1<c0: g,c0=q,c1
                        L.append((c0,tuple(g)))
            L=sorted(L)[:3]; F_=[]
            for c0,g in L:
                g=np.array(g); s_=9.
                for it in range(330):
                    q=np.clip(g+rg.normal(0,s_,5)*(rg.uniform(0,1,5)<.6),lo,hi); c1=costo(q)
                    if c1<c0: g,c0=q,c1
                    if it%60==59: s_*=.6
                F_.append((c0,tuple(g)))
            c0,g=min(F_); g=np.array(g)
            s.pp[key]=(g,c0); ricorda9((s.dx,*key,s.gioco),(key,g,c0))
        g=s.pp[key][0]; stretta=max(stretta,s.pmin); a=g*stretta+(1-stretta)*np.array([g[0]-12*np.sign(g[0]),g[1]-14,8,6,g[4]]); return {'thumb-metacarpal':rot9('y',a[0])@rot9('x',-a[1])@rot9('z',a[4]),'thumb-phalanx-proximal':rot9('x',-a[2]),'thumb-phalanx-distal':rot9('x',-a[3])}
def allunga9(H,cm=34.):
    me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); m=len(H.S.orlo) if hasattr(H.S,'orlo') else len(H.orlo); a,b=V[-2*m:-m].mean(0),V[-m:].mean(0); d=(b-a)/np.linalg.norm(b-a); V[-m:]+=d*cm*K; me.vertices.foreach_set('co',V.ravel()); me.update()
def quat9(a,v): a=Vector(a).normalized(); v=Vector(v); v=(v-a*v.dot(a)).normalized(); return Matrix((a,v,a.cross(v))).transposed().to_quaternion()
def P9(i,c,asse,verso,r,stretta,gomito,arco=(0,0,0),lin=False,via=0.): return dict(i=i,c=Vector(c),q=quat9(asse,verso),r=r,s=stretta,g=Vector(gomito),arco=Vector(arco),lin=lin,via=via)
def mossa9(H,i,KE,lungo=34.,piu=(0,0,0)):
    if i<=KE[0]['i']: a=b=KE[0]; e=0.
    elif i>=KE[-1]['i']: a=b=KE[-1]; e=0.
    else: a,b=next((x,y) for x,y in zip(KE,KE[1:]) if x['i']<=i<=y['i']); u=(i-a['i'])/max(1e-6,b['i']-a['i']); e=u if b['lin'] else sm(u)
    p=Vector(piu); c=a['c'].lerp(b['c'],e)+b['arco']*math.sin(math.pi*e)+p; q=a['q'].slerp(b['q'],e); r=a['r'] if a['r']==b['r'] else round(a['r']+(b['r']-a['r'])*e,1); st=a['s']+(b['s']-a['s'])*e; go=a['g'].lerp(b['g'],e)+p; asse=q@Vector((1,0,0)); ve=q@Vector((0,1,0))
    H.piega_braccio=tuple(d9((go-c).normalized())); H.presa(v3(*c),d9(asse),d9(ve),r,stretta=st,via=a['via']+(b['via']-a['via'])*e); allunga9(H,lungo); return c,asse,ve
def lastra9(a,b,h,rr_=.35):
    def f(u,v,w,r): x,y=np.abs(u-(a+b)/2)-(b-a)/2+rr_,np.abs(v)-h+rr_; return np.hypot(np.maximum(x,0),np.maximum(y,0))+np.minimum(np.maximum(x,y),0)-rr_
    return f
ang9=lambda g,ax='z': {'z':Vector((math.cos(math.radians(g)),math.sin(math.radians(g)),0)),'y':Vector((math.cos(math.radians(g)),0,math.sin(math.radians(g)))),'x':Vector((0,math.sin(math.radians(g)),math.cos(math.radians(g))))}[ax]
# ---------- da M05: presa a palla, pizzico su una lama
from scipy.optimize import least_squares as _ls_sb
_FA_SB=('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal','-tip'); _dB_sb=lambda a: Vector((a[0],-a[2],a[1]))
def pieghe_sb(H,q):
    s=1 if H.dx else -1; R={}
    for f,v in q.items():
        if f=='thumb': R['thumb-metacarpal']=rot4('y',s*v[0])@rot4('x',-v[1])@rot4('z',s*v[2]); R['thumb-phalanx-proximal']=rot4('x',-v[3]); R['thumb-phalanx-distal']=rot4('x',-v[4])
        else: R[f+_FA_SB[0]]=rot4('y',s*v[0])@rot4('x',-v[1]); R[f+_FA_SB[1]]=rot4('x',-v[2]); R[f+_FA_SB[2]]=rot4('x',-v[3])
    return R
def _punti_sb(H,q): M=H.S.posa(pieghe_sb(H,q)); N_=H.S.nomi; return lambda n: M[N_.index(n)][:3,3]*100
def mescola_sb(a,b,k): return {f:tuple(x*(1-k)+y*k for x,y in zip(a[f],b[f])) for f in a}
def _pelle_sb(H,q):
    S=H.S; V=S.pelle(S.posa(pieghe_sb(H,q)))*100; F=S.F; N_=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*H.seg; [np.add.at(N_,F[:,i],a) for i in range(3)]; N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-9; j=S.J[np.arange(len(V)),S.W.argmax(1)]; g=np.array([next((f for f in list(DITA)+['thumb'] if n.startswith(f) and ('metacarpal' not in n)),'palmo') for n in S.nomi])[j]; return V+N_*.06,g
def palla_sb(H,r,u0=.6,w0=0.,apre=(9.,2.,-5.,-12.),pol=None,giri=5):
    S=H.S; V=S.V*100; cy,cz=H.mcp+u0,H.zc+w0; w=np.zeros(len(V))
    for k in range(4): np.add.at(w,np.arange(len(V)),S.W[:,k]*np.isin(S.J[:,k],[i for i,n in enumerate(S.nomi) if n=='wrist' or ('metacarpal' in n and 'thumb' not in n)]))
    d2=r*r-(V[:,1]-cy)**2-(V[:,2]-cz)**2; ok=(w>.6)&(d2>0); cv=float((V[ok]@H.P+np.sqrt(d2[ok])).max())+.12; Q={}; piu={f:0. for f in list(DITA)+['thumb']}; tv=np.array(pol if pol is not None else H.P*.35-H.A*.9+np.array([0,-.25,0]),float); tv/=np.linalg.norm(tv)
    for giro in range(giri):
        c=H.P*cv+np.array([0,cy,0])+H.A*cz
        def res(P,T_,pesi):
            L=[]
            for a,b,t,w_ in zip(P,P[1:],T_,pesi):
                for u in (.25,.6,.95): e=float(np.linalg.norm(a+(b-a)*u-c)-(r+t)); L.append(w_*e if e>0 else 5.*e)
            return L
        for f,a0 in zip(DITA,apre):
            T_=[t+piu[f] for t in DITA[f]]; fun=lambda g,f=f,a0=a0,T_=T_: (lambda J: res([J(f+x) for x in _FA_SB],T_,(.12,.8,1.2)))(_punti_sb(H,{f:g}))+[.03*(g[0]-a0),.006*(g[1]-g[2]),.012*(g[3]-.55*g[2])]
            Q[f]=tuple(_ls_sb(fun,Q.get(f,(a0,35.,35.,18.)),bounds=((a0-14,-10,0,0),(a0+14,88,100,62))).x)
        tp=piu['thumb']
        def fp(g): J=_punti_sb(H,{'thumb':g}); P=[J(n) for n in ('thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip')]; d=P[3]-c; return res(P[1:],(1.05+tp,.95+tp),(.5,1.3))+res(P[:2],(1.35,),(.0,))+list(1.1*(d/np.linalg.norm(d)-tv))+[.006*v for v in g]
        Q['thumb']=tuple(min((_ls_sb(fp,g0,bounds=((-50,-30,-45,-10,-12),(50,62,45,62,72))) for g0 in ([Q['thumb']] if giro else ((0,10,0,20,20),(20,20,10,20,20),(-20,20,-10,20,20),(10,40,0,10,10)))),key=lambda z:z.cost).x)
        X,g_=_pelle_sb(H,Q); e=np.linalg.norm(X-c,axis=1)-r; m={f:float(e[g_==f].min()) for f in piu}; mp=float(e[g_=='palmo'].min())
        for f in piu: piu[f]+=np.clip(-.05-m[f],-.4,.4)*.8
        cv+=max(-.3,-.05-mp)*.9 if giro<giri-1 else 0.
    H.misura=(mp,m); return c,Q
APERTA_SB={'index-finger':(6,12,14,8),'middle-finger':(1,10,14,8),'ring-finger':(-5,12,16,9),'pinky-finger':(-11,14,18,10),'thumb':(0,-6,0,6,6)}
def mano_sb(lato):
    H=Mano(lato); H.piega_braccio=None; H.scrivi({},np.diag([H.k,H.k,H.k,1.])); me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); at=me.attributes.new('riposo5','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',V); H.gia=None
    for m in me.materials:
        t=m.node_tree; n=t.nodes.new('ShaderNodeAttribute'); n.attribute_name='riposo5'
        for l in [l for l in t.links if l.from_node.type=='NEW_GEOMETRY' and l.from_socket.name=='Position']: q=l.to_socket; t.links.remove(l); t.links.new(n.outputs['Vector'],q)
    return H
def _posa_sb(H,q,ch,E,M,braccio,cm=40.):
    b=None if braccio is None else (M.to_3x3().inverted()@_dB_sb(Vector(braccio).normalized())); k=(cm,id(q['R']) if 'R' in q else tuple(sorted((f,tuple(round(x,3) for x in v)) for f,v in q.items())),None if b is None else tuple(round(x,3) for x in b))
    if k!=H.gia:
        Q_=np.linalg.inv(E); T=np.eye(4); T[:3,:3]=Q_*H.k; T[:3,3]=-Q_@np.array(ch)*H.k; H.piega_braccio=None if b is None else tuple(b); H.scrivi(q['R'] if 'R' in q else pieghe_sb(H,q),T); H.gia=k
        me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); m=len(H.S.orlo) if hasattr(H.S,'orlo') else len(H.orlo); x,y=V[-2*m:-m].mean(0),V[-m:].mean(0); d=(y-x)/np.linalg.norm(y-x); V[-m:]+=d*cm*K; me.vertices.foreach_set('co',V.ravel()); me.update()
    H.mo.matrix_world=M
def metti_sb(H,q,ch,cs,dita,palmo,braccio=None,cm=40.):
    p=Vector(palmo).normalized(); d=Vector(dita); d=(d-p*d.dot(p)).normalized(); a=p.cross(d) if H.dx else d.cross(p); M=Matrix([_dB_sb(v) for v in (a,p,d)]).transposed().to_4x4(); M.translation=v3(*cs)
    if M.to_3x3().determinant()<0: M=Matrix([_dB_sb(v) for v in (-a,p,d)]).transposed().to_4x4(); M.translation=v3(*cs); return _posa_sb(H,q,ch,np.c_[-H.A,H.P,H.D],M,braccio,cm)
    return _posa_sb(H,q,ch,np.c_[H.A,H.P,H.D],M,braccio,cm)
def posa_presa_sb(H,q,ch,centro,asse,verso,braccio=None,cm=40.):
    a=-Vector(asse).normalized(); p=-Vector(verso); p=(p-a*p.dot(a)).normalized(); d=a.cross(p) if H.dx else p.cross(a); M=Matrix([_dB_sb(v) for v in (a,p,d)]).transposed().to_4x4(); E=np.c_[H.A,H.P,H.D]
    if M.to_3x3().determinant()<0: M=Matrix([_dB_sb(v) for v in (-a,p,d)]).transposed().to_4x4(); E=np.c_[-H.A,H.P,H.D]
    M.translation=v3(*centro); H.mo.hide_render=False; k={'R':q}; _posa_sb(H,k,ch,E,M,braccio,cm)
def pizzico_sb(H,largo=2.2,uscita=0.,piega=(28.,0.,0.),passo=2.05,tocca=.0,foglio=0.):

    B=np.c_[-H.P,H.A,-H.D]; w=largo/2; t_={'index-finger':.66,'middle-finger':.68,'thumb':.86}; g0=dict(i=(2.,42.,42.,24.),m=(0.,45.,44.,25.),t=(0.,14.,0.,14.,20.))
    def rot(v): v=np.array(v,float); a=np.linalg.norm(v); return np.eye(3) if a<1e-9 else np.array(Matrix.Rotation(a,3,Vector(v/a)))
    r0=np.radians(piega)
    def scomponi(x): return x[:4],x[4:8],x[8:13],x[13:16],rot(np.array(r0)+x[16:19])@B
    def fun(x):
        gi,gm,gt,O,E=scomponi(x); J=_punti_sb(H,{'index-finger':gi,'middle-finger':gm,'thumb':gt}); L=[]
        for n,lato,e2 in (('index-finger',1,-passo/2),('middle-finger',1,passo/2),('thumb',-1,-.25)):
            t=t_[n]; a,b=J(n+'-phalanx-distal'),J(n+'-tip'); p=a+(b-a)*(.62 if lato>0 else .55); q=(p-O)@E; L+=[3*(q[0]-lato*(w+t)),1.2*(q[1]-e2),2*(q[2]-uscita)]; d=((b-a)@E)/np.linalg.norm(b-a); L+=[.5*max(0.,d[2]+.25)]
            e=(b-O)@E; L.append((9 if foglio else 3)*min(0.,lato*e[0]-w-t*(1. if foglio else .8)))
        return L+list(.020*(gi-g0['i']))+list(.020*(gm-g0['m']))+list(.022*(gt-g0['t']))+list(.35*x[16:19])
    x=np.r_[g0['i'],g0['m'],g0['t'],H.P*4.2+np.array([0,H.mcp-5.,0])+H.A*(H.zc-1.6),0,0,0]
    x=_ls_sb(fun,x,max_nfev=200).x; gi,gm,gt,O,E=scomponi(x); q={'index-finger':tuple(gi),'middle-finger':tuple(gm),'thumb':tuple(gt),'ring-finger':(-3.,gm[1]+6,gm[2]+8,gm[3]+4),'pinky-finger':(-7.,gm[1]+8,gm[2]+10,gm[3]+4)}; m={}
    def quanto(f,lato,g): X,g_=_pelle_sb(H,{**q,f:tuple(g)}); Y=(X-O)@E; Y=Y[g_==f]; z=np.exp(-(Y[:,2]/.35)**2); z=np.where((Y[:,2]<0)&(Y[:,2]>-foglio),1.,z); d=lato*Y[:,0]-w; return float((d+1.2*(1-z)).min())
    for f,lato in (('index-finger',1),('middle-finger',1),('thumb',-1)):
        g0_=np.array(q[f]); p0=_punti_sb(H,q)(f+'-tip'); r=_ls_sb(lambda g: [6*(quanto(f,lato,g)-tocca)]+list(.8*((_punti_sb(H,{**q,f:tuple(g)})(f+'-tip')-p0)@E)[1:])+list(.03*(g-g0_)),g0_,diff_step=.02,x_scale=10.,max_nfev=40); q[f]=tuple(r.x); m[f]=quanto(f,lato,r.x)
    H.misura=m; return O,E,q
def metti_lama_sb(H,q,O,E,cs,e1,e2,e3,braccio=None,cm=40.):
    g=-1. if H.dx else 1.; M=Matrix([_dB_sb(Vector(v).normalized()) for v in (g*Vector(e1),e2,e3)]).transposed().to_4x4(); M.translation=v3(*cs); _posa_sb(H,q,O,np.c_[g*E[:,0],E[:,1],E[:,2]],M,braccio,cm)
# ---------- da M05: il pollice che preme, e la presa con la punta delle dita
class Dita5:
    def __init__(s,lato): s.H=Mano(lato,k=K); s.S=s.H.S; s.O=s.H.O; s._p={}
    def polpastrello(s,R,d):
        S=s.S; j=lambda x: S.nomi.index(d+x); M=S.posa(R); a,b=M[j('-phalanx-distal')][:3,3]*100,M[j('-tip')][:3,3]*100; t=(b-a)/np.linalg.norm(b-a); k=d+'-phalanx-distal'; v=S.posa({**R,k:R.get(k,np.eye(4))@rot4('x',-12)})[j('-tip')][:3,3]*100-b; v-=t*(v@t); v/=np.linalg.norm(v); return b-t*.45+v*(.88 if d=='thumb' else .66),t,v
    def metti(s,R,c,n,t,cw,nw,tw,braccio=None):
        def base(n,t): n=np.array(n,float); n/=np.linalg.norm(n); t=np.array(t,float); t=t-n*(t@n); t/=np.linalg.norm(t); return np.c_[n,t,np.cross(n,t)]
        Q=base(nw,tw)@base(n,t).T; T=np.eye(4); T[:3,:3]=Q*K; T[:3,3]=np.array(cw,float)-Q@np.array(c)*K; s.H.piega_braccio=braccio; s.H.scrivi(R,T)
    def pugno(s,g=(62,78,45),pol=(0,0,0,0,0)): R={}; [R.update({f+x:rot4('x',-a) for x,a in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),g)}) for f in DITA]; R.update({'thumb-metacarpal':rot4('y',pol[0])@rot4('x',-pol[1])@rot4('z',pol[4]),'thumb-phalanx-proximal':rot4('x',-pol[2]),'thumb-phalanx-distal':rot4('x',-pol[3])}); return R
    def preme(s,p,verso,dito,braccio,via=(0,0,0),chiuso=(62,78,45),pol=(0,0,0,8,0)):
        R=s.pugno(chiuso,pol); c,t,v=s.polpastrello(R,'thumb'); w=Vector(verso).normalized(); s.metti(R,c,v,t,Vector(p)+v3(*via),w,dito,braccio)
    def due(s,g):
        R=s.pugno((78,82,48),g[:5]); R.update({f+x:rot4('x',-a) for f,q in (('index-finger',g[5:8]),('middle-finger',g[8:11])) for x,a in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),q)}); (a,ta,va),(b,tb,vb),(m,tm,vm)=[s.polpastrello(R,d) for d in ('thumb','index-finger','middle-finger')]; e=b*.6+m*.4; L=np.linalg.norm(e-a); u=(e-a)/L; t=ta+tb+tm; t-=u*(t@u); return R,(a+e)/2,u,t/np.linalg.norm(t),L,(va@u,vb@u,vm@u,(m-b)@u,ta@tb)
    def pizzico(s,r,da=None):
        if round(r,2) in s._p: return s._p[round(r,2)]
        rg=np.random.default_rng(5); lo=np.array([-40,-25,-10,-10,-40,20,8,2,20,8,2.]); hi=np.array([45,60,50,55,40,85,75,45,85,75,45.]); g=np.array([5.,15,15,15,0,52,38,18,54,40,18]) if da is None else da.copy(); g_=g.copy()
        def costo(g): _,_,_,_,L,(a,b,m,k,q)=s.due(g); return 6*(L-2*r)**2+3*(1-a)+2*(1+b)+1*(1+m)+.5*max(0,abs(k)-.1)+.18*(1-abs(q))+.0002*((g-np.clip(g,lo+5,hi-5))**2).sum()+.00006*(g[7]**2+g[3]**2)+(0 if da is None else .0008*((g-g_)**2).sum())
        c0=costo(g); q=22. if da is None else 6.
        for i in range(1500 if da is None else 700):
            h=np.clip(g+rg.normal(0,q,11)*(rg.random(11)<.45),lo,hi); c1=costo(h)
            if c1<c0: g,c0=h,c1
            if i%250==249: q*=.55
        s._p[round(r,2)]=g; print('pizzico',round(r,2),'costo',round(c0,3),'distanza',round(float(s.due(g)[4]),2)); return g
    def prende(s,p,asse,dito,r,braccio,via=(0,0,0),apre=0.):
        g=s.pizzico(r); g=g*(1-apre)+s.pizzico(r+.55,g)*apre if apre>0 else g; R,c,u,t=s.due(g)[:4]; s.metti(R,c,u,t,Vector(p)+v3(*via),asse,Vector(dito).normalized(),braccio)
# ---------- cose nuove (26/12 sera)
class Pizzico18(Dita5):
    def __init__(s,lato,nuda=False): s.H=mano_sb(lato); s.S=s.H.S; s.O=s.H.O; s._p={}; nuda and nuda18(s.H)
    def pugno(s,g=(62,78,45),pol=(0,0,0,0,0)): z=1. if s.H.dx else -1.; return Dita5.pugno(s,g,(pol[0]*z,pol[1],pol[2],pol[3],pol[4]*z))
    def tieni(s,p,asse,dito,r,braccio,via=(0,0,0),apre=0.,lungo=40.):
        s.H.mo.hide_render=bool(Vector(via).length>95.); s.prende(v3(*p),_dB_sb(Vector(asse).normalized()),_dB_sb(Vector(dito)),r,tuple(_dB_sb(Vector(braccio).normalized())),via=via,apre=apre); allunga9(s.H,lungo)
    def calcola(s,p,asse,dito,r,braccio,apre=0.):
        g=s.pizzico(r); g=g*(1-apre)+s.pizzico(r+.55,g)*apre if apre>0 else g; R,c,u,t=s.due(g)[:4]
        def base(n,t): n=np.array(n,float); n/=np.linalg.norm(n); t=np.array(t,float); t=t-n*(t@n); t/=np.linalg.norm(t); return np.c_[n,t,np.cross(n,t)]
        a=np.array(_dB_sb(Vector(asse).normalized())); d=np.array(_dB_sb(Vector(dito))); Q=base(a,d)@base(u,t).T; return dict(R=R,Q=Matrix(Q.tolist()).to_quaternion(),c=np.array(c,float),p=Vector(p),b=Vector(braccio).normalized())
    def metti_fra(s,A,B,e,arco=(0,0,0),via=(0,0,0),lungo=40.):
        q=A['Q'].slerp(B['Q'],e) if e>0 else A['Q']; Q=np.array(q.to_matrix()); k=0 if e<.5 else 1; X=(A,B)[k]; c=A['c']*(1-e)+B['c']*e; p=A['p'].lerp(B['p'],e)+Vector(arco)*math.sin(math.pi*e)+Vector(via); T=np.eye(4); T[:3,:3]=Q*K; T[:3,3]=np.array(v3(*p),float)-Q@c*K; b=A['b'].lerp(B['b'],e); s.H.mo.hide_render=bool(Vector(via).length>95.); s.H.piega_braccio=tuple(_dB_sb(b.normalized())); s.H.scrivi(X['R'],T); allunga9(s.H,lungo)
def nuda18(H,manica=(.075,.16,.19),unghie=True):
    S=H.S; me=H.mo.data; n=len(S.V); N_=getattr(H,'N0',None); V=S.V*100; u=np.zeros(len(me.vertices))
    if unghie and N_ is not None:
        M=S.posa({})
        for f in list(DITA)+['thumb']:
            a,b=M[S.nomi.index(f+'-phalanx-distal')],M[S.nomi.index(f+'-tip')]; p,q=a[:3,3]*100,b[:3,3]*100; d=q-p; l=np.linalg.norm(d); d=d/l; su=b[:3,1]/np.linalg.norm(b[:3,1]); t=((V-p)@d)/l; la=np.cross(d,su); k=np.clip((t-.42)/.14,0,1)*np.clip((1.30-t)/.10,0,1)*np.clip(((N_@su)-.55)/.25,0,1)*(np.abs((V-q)@la)<.75)*(np.linalg.norm(V-q,axis=1)<2.2); u[:n]=np.maximum(u[:n],k)
    a_=me.attributes.new('unghia','FLOAT','POINT'); a_.data.foreach_set('value',u.astype(np.float32))
    m,n_=mat('pelle18',r=.5,sss=.10,spec=.4); at=lambda k_: n_('ShaderNodeAttribute',attribute_name=k_).outputs['Fac']; g=n_('ShaderNodeAttribute',attribute_name='riposo5').outputs['Vector']; mx=lambda k_,a,b: (lambda x: ([setattr(x.inputs[6],'default_value',(*a,1)) if isinstance(a,tuple) else n_.t.links.new(a,x.inputs[6]),setattr(x.inputs[7],'default_value',(*b,1)) if isinstance(b,tuple) else n_.t.links.new(b,x.inputs[7])],x.outputs[2])[1])(n_('ShaderNodeMix',{0:k_},data_type='RGBA'))
    t=n_('ShaderNodeTexNoise',{'Vector':g,'Scale':5.,'Detail':6.,'Roughness':.6}).outputs[0]; f=n_('ShaderNodeTexVoronoi',{'Vector':g,'Scale':52.}).outputs[0]; w=n_('ShaderNodeTexNoise',{'Vector':g,'Scale':30.,'Detail':4.}).outputs[0]
    c=mx(t,(.50,.265,.175),(.66,.395,.285)); c=mx(n_('ShaderNodeMath',{0:at('palmo'),1:.55},operation='MULTIPLY').outputs[0],c,(.68,.345,.265)); c=mx(at('unghia'),c,(.74,.50,.42))
    lana=mx(w,tuple(x*.62 for x in manica),tuple(min(1,x*1.45) for x in manica)); q=n_('ShaderNodeMapRange',{'Value':at('manica'),'From Min':.50,'From Max':.505}).outputs[0]; n_.su('Base Color',mx(q,c,lana))
    ro=n_('ShaderNodeMix',{0:q,2:.50,3:.95},data_type='FLOAT').outputs[0]; ro=n_('ShaderNodeMix',{0:at('unghia'),3:.24},data_type='FLOAT'); n_.t.links.new(n_('ShaderNodeMix',{0:q,2:.50,3:.95},data_type='FLOAT').outputs[0],ro.inputs[2]); n_.su('Roughness',ro.outputs[0])
    h=n_('ShaderNodeMix',{0:q},data_type='FLOAT'); n_.t.links.new(f,h.inputs[2]); n_.t.links.new(w,h.inputs[3]); b=n_('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.22,'Distance':.006}); n_.su('Normal',b.outputs[0]); sw=n_('ShaderNodeMix',{0:q,2:.10,3:0.},data_type='FLOAT'); n_.su('Subsurface Weight',sw.outputs[0])
    me.materials.clear(); me.materials.append(m); return H
PIATTA18={'index-finger':(5.,6.,8.,5.),'middle-finger':(1.,6.,8.,5.),'ring-finger':(-4.,7.,9.,5.),'pinky-finger':(-10.,9.,10.,6.),'thumb':(14.,4.,-6.,8.,8.)}
def piatta18(H,p,dita,palmo,braccio,cm=40.,q=None,su=0.):
    ch=H.P*(H.palmo+.02+su)+np.array([0,H.mcp*.62,0])+H.A*H.zc; pp=_pelle_sb(H,q or PIATTA18)[0]; b=float((pp@H.P).max()); ch=H.P*(b+.02+su)+np.array([0,H.mcp*.62,0])+H.A*H.zc; metti_sb(H,q or PIATTA18,ch,p,dita,palmo,braccio,cm)
def dita18(asse,polso,dx=True,g=107.):
    a=Vector(asse).normalized(); d=-Vector(polso); d=(d-a*d.dot(a)).normalized(); t=math.radians(-g if dx else g); return d*math.cos(t)+a.cross(d)*math.sin(t)
class Pugno18(Pizzico18):
    def __init__(s,lato,r=1.0,stretta=1.,nuda=False): super().__init__(lato,nuda); s.r=r; s.R0=s.H.pieghe(r,stretta); s.ch=s.H.P*s.H.cil[1]+np.array([0,s.H.cil[0],0])+s.H.A*s.H.zc; s._g={}
    def giro(s,asse,verso):
        a=-Vector(asse).normalized(); p=-Vector(verso); p=(p-a*p.dot(a)).normalized(); d=a.cross(p) if s.H.dx else p.cross(a); return np.array([tuple(a),tuple(p),tuple(d)]).T
    def pollice(s,centro,asse,verso,p,preme,chiave=None,peso=.7):
        W=s.giro(asse,verso); E=np.c_[s.H.A,s.H.P,s.H.D]; Q=E@np.linalg.inv(W); t=s.ch+Q@(np.array(p,float)-np.array(centro,float)); n=Q@(np.array(preme,float)/np.linalg.norm(preme)); k=chiave or tuple(np.round(np.r_[t,n],2)); z=1. if s.H.dx else -1.
        if k in s._g: return s._g[k]
        def R_(g): R=dict(s.R0); R.update({'thumb-metacarpal':rot4('y',g[0]*z)@rot4('x',-g[1])@rot4('z',g[4]*z),'thumb-phalanx-proximal':rot4('x',-g[2]),'thumb-phalanx-distal':rot4('x',-g[3])}); return R
        def fun(g): c,tt,v=s.polpastrello(R_(g),'thumb'); return list(2.2*(c-t))+list(peso*(v-n))+list(.004*np.array(g))
        b=min((_ls_sb(fun,g0,bounds=((-55,-35,-15,-12,-50),(55,62,50,55,50))) for g0 in ((0,10,5,5,0),(25,20,5,5,10),(-25,20,5,5,-10),(0,35,10,5,20))),key=lambda q:q.cost); s._g[k]=R_(b.x); s.errore=float(np.linalg.norm(s.polpastrello(R_(b.x),'thumb')[0]-t)); s.errore>.25 and print('il pollice non arriva: mancano',round(s.errore,2),'cm'); return s._g[k]
    def tiene(s,centro,asse,verso,braccio,R=None,lungo=40.): posa_presa_sb(s.H,R or s.R0,s.ch,tuple(centro),tuple(asse),tuple(verso),tuple(braccio),lungo)
