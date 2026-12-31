
if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
# ---------- LE MANI DI QUESTE SCENE: presa a palla (dall'alto) e presa con la punta delle dita (una leva piatta). Si parte da Mano (mani.py): qui si cercano le pieghe che appoggiano le dita al pezzo senza entrarci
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
def metti_sb(H,q,ch,cs,dita,palmo,braccio=None):
    p=Vector(palmo).normalized(); d=Vector(dita); d=(d-p*d.dot(p)).normalized(); a=p.cross(d) if H.dx else d.cross(p); M=Matrix([_dB_sb(v) for v in (a,p,d)]).transposed().to_4x4(); M.translation=v3(*cs)
    if M.to_3x3().determinant()<0: M=Matrix([_dB_sb(v) for v in (-a,p,d)]).transposed().to_4x4(); M.translation=v3(*cs); return _posa_sb(H,q,ch,np.c_[-H.A,H.P,H.D],M,braccio)
    return _posa_sb(H,q,ch,np.c_[H.A,H.P,H.D],M,braccio)
def posa_presa_sb(H,q,ch,centro,asse,verso,braccio=None):
    a=-Vector(asse).normalized(); p=-Vector(verso); p=(p-a*p.dot(a)).normalized(); d=a.cross(p) if H.dx else p.cross(a); M=Matrix([_dB_sb(v) for v in (a,p,d)]).transposed().to_4x4(); E=np.c_[H.A,H.P,H.D]
    if M.to_3x3().determinant()<0: M=Matrix([_dB_sb(v) for v in (-a,p,d)]).transposed().to_4x4(); E=np.c_[-H.A,H.P,H.D]
    M.translation=v3(*centro); H.mo.hide_render=False; k={'R':q}; _posa_sb(H,k,ch,E,M,braccio)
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
# ---------- i polpastrelli dove diciamo (26/12, per la A10): si dà il posto e la faccia di ogni dito, e la mano trova da sola le pieghe, senza entrare nel pezzo
_NAT10={'index-finger':(3.,30.,35.,18.),'middle-finger':(0.,32.,38.,20.),'ring-finger':(-4.,36.,42.,22.),'pinky-finger':(-9.,40.,44.,24.),'thumb':(5.,12.,0.,14.,18.)}
def tocca10(H,C,dita,palmo,cs,nat=None,lib=(6.,14.),giri=5,peso=.02):
    nat={**_NAT10,**(nat or {})}; ch=np.array([0,H.mcp,H.zc]); E1=np.linalg.inv(np.c_[H.A,H.P,H.D]); p0=np.array(palmo,float); p0/=np.linalg.norm(p0); d0=np.array(dita,float); d0=d0-p0*(d0@p0); d0/=np.linalg.norm(d0); a0=np.cross(p0,d0) if H.dx else np.cross(d0,p0); R0=np.c_[a0,p0,d0]; F=list(C); t_={'index-finger':.70,'middle-finger':.72,'ring-finger':.68,'pinky-finger':.62,'thumb':.90}; piu={f:0. for f in F}
    lo={f:((-16,-20,0,0) if f!='thumb' else (-50,-30,-45,-12,-14)) for f in nat}; hi={f:((16,88,104,64) if f!='thumb' else (50,62,45,62,72)) for f in nat}
    def giro(w):
        a=float(np.linalg.norm(w)); x,y,z=np.array(w,float)/max(a,1e-12); Q=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]); return np.eye(3)+math.sin(a)*Q+(1-math.cos(a))*Q@Q
    def apri(x):
        q=dict(nat); i=6
        for f in F: n=len(nat[f]); q[f]=tuple(x[i:i+n]); i+=n
        return np.array(cs,float)+x[:3],giro(x[3:6])@R0,q
    def fun(x):
        c,R,q=apri(x); J=_punti_sb(H,{f:q[f] for f in F}); T=lambda v: c+R@(E1@(v-ch)); L=[]
        for f in F:
            P,n=np.array(C[f][0],float),np.array(C[f][1],float); a,b=T(J(f+('-phalanx-distal'))),T(J(f+'-tip')); t=t_[f]+piu[f]; m=a+(b-a)*(.62 if f!='thumb' else .55); u=(b-a)/np.linalg.norm(b-a); L+=list(3.*(m-P-n*t)); s=float(u@n); L+=[1.2*max(0.,s+.12),1.2*min(0.,s+.70),4.*min(0.,float((b-P)@n)-t*.72)]
            L+=[peso*(g-h) for g,h in zip(q[f],nat[f])]
        return L+[v/lib[0] for v in x[:3]]+[v*57.3/lib[1] for v in x[3:6]]
    l=np.r_[[-9]*3,[-.9]*3]; h=-l; x=np.zeros(6)
    for f in F: l=np.r_[l,lo[f]]; h=np.r_[h,hi[f]]; x=np.r_[x,nat[f]]
    for g_ in range(giri):
        r=_ls_sb(fun,x,bounds=(l,h),max_nfev=120); x=r.x; c,R,q=apri(x); X,g=_pelle_sb(H,q); X=c+(X-ch)@E1.T@R.T; m={}
        for f in F: P,n=np.array(C[f][0],float),np.array(C[f][1],float); v=X[g==f]-P; k=v@n; w=np.linalg.norm(v-np.outer(k,n),axis=1); m[f]=float(k[w<1.5].min()) if (w<1.5).any() else 9.; piu[f]+=float(np.clip(-.03-m[f],-.4,.4))*.85
    H.misura=m
    return ch,tuple(c),tuple(R[:,2]),tuple(R[:,1]),q
