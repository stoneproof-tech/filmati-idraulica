
G9=dict(globals())
for _q9 in ('spaccato.py','viti.py','mani.py'): exec(compile(open('/home/claude/corso/lezioni/comuni/'+_q9).read(),_q9,'exec'),G9)
torn9,vite9,fila9,bl9,tubo9_s,rot9=[G9[k] for k in ('torn_s','vite_s','fila','bl','tubo_s','rot4')]; W9i=W0.inverted()
d9=lambda a: Vector((a[0],-a[2],a[1]))
def posa9(o,M):
    for q in (o if isinstance(o,(list,tuple)) else [o]): q.matrix_world=W0@M@W9i
def bl0(*a,**k):
    o=bl9(*a,**k); bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4); return o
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
def mossa9(H,i,KE,lungo=34.,piu=(0,0,0),rot=None):
    if i<=KE[0]['i']: a=b=KE[0]; e=0.
    elif i>=KE[-1]['i']: a=b=KE[-1]; e=0.
    else: a,b=next((x,y) for x,y in zip(KE,KE[1:]) if x['i']<=i<=y['i']); u=(i-a['i'])/max(1e-6,b['i']-a['i']); e=u if b['lin'] else sm(u)
    p=Vector(piu); c=a['c'].lerp(b['c'],e)+b['arco']*math.sin(math.pi*e)+p; q=a['q'].slerp(b['q'],e); r=a['r'] if a['r']==b['r'] else round(a['r']+(b['r']-a['r'])*e,1); st=a['s']+(b['s']-a['s'])*e; go=a['g'].lerp(b['g'],e)+p; asse=q@Vector((1,0,0)); ve=q@Vector((0,1,0)); asse,ve=(rot@asse,rot@ve) if rot is not None else (asse,ve)
    H.piega_braccio=tuple(d9((go-c).normalized())); H.presa(v3(*c),d9(asse),d9(ve),r,stretta=st,via=a['via']+(b['via']-a['via'])*e); allunga9(H,lungo); return c,asse,ve
def lastra9(a,b,h,rr_=.35):
    def f(u,v,w,r): x,y=np.abs(u-(a+b)/2)-(b-a)/2+rr_,np.abs(v)-h+rr_; return np.hypot(np.maximum(x,0),np.maximum(y,0))+np.minimum(np.maximum(x,y),0)-rr_
    return f
ang9=lambda g,ax='z': {'z':Vector((math.cos(math.radians(g)),math.sin(math.radians(g)),0)),'y':Vector((math.cos(math.radians(g)),0,math.sin(math.radians(g)))),'x':Vector((0,math.sin(math.radians(g)),math.cos(math.radians(g))))}[ax]
# ---------- le prese con la punta delle dita: un coperchio, un anello, un dado piccolo, un dito che preme ----------
NF9={'thumb':('thumb-metacarpal','thumb-phalanx-proximal','thumb-phalanx-distal','thumb-tip'),**{f:tuple(f+x for x in ('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal','-tip')) for f in G9['DITA']}}
def rb9(ax,g):
    a=np.radians(g); c,s_=np.cos(a),np.sin(a); M=np.tile(np.eye(4),(len(a),1,1)); i,j={'x':(1,2),'y':(2,0),'z':(0,1)}[ax]; M[:,i,i]=M[:,j,j]=c; M[:,i,j]=-s_; M[:,j,i]=s_; return M
def giunti9(f,g): return {'thumb-metacarpal':rot9('y',g[0])@rot9('x',-g[1])@rot9('z',g[4]),'thumb-phalanx-proximal':rot9('x',-g[2]),'thumb-phalanx-distal':rot9('x',-g[3])} if f=='thumb' else {f+'-phalanx-proximal':rot9('y',g[1])@rot9('x',-g[0]),f+'-phalanx-intermediate':rot9('x',-g[2]),f+'-phalanx-distal':rot9('x',-g[3])}
def fk9(H,f,G):
    S=H.S; ix=[S.nomi.index(x) for x in NF9[f]]; M=S.posa({})[S.padre[ix[0]]] if not hasattr(H,'_m0') or f not in H._m0 else H._m0[f]; H.__dict__.setdefault('_m0',{})[f]=M; L=[S.L[i] for i in ix]; G=np.atleast_2d(np.asarray(G,float)); J=(rb9('y',G[:,0])@rb9('x',-G[:,1])@rb9('z',G[:,4]),rb9('x',-G[:,2]),rb9('x',-G[:,3])) if f=='thumb' else (rb9('y',G[:,1])@rb9('x',-G[:,0]),rb9('x',-G[:,2]),rb9('x',-G[:,3])); O=[]
    for l,j in zip(L,J): M=M@l@j; O.append(M)
    return O+[M@L[3]]
def polpa9(f,M,zb): return M[...,:3,3]*100+M[...,:3,2]*zb-M[...,:3,1]*(.92 if f=='thumb' else .74)
def cerca9(H,f,T,n,fuori,zb=.55,seme=3,altre=()):
    T,n=np.array(T,float),np.array(n,float); rg=np.random.default_rng(seme); po=f=='thumb'; lo,hi,me=(np.array(x,float) for x in (((-65,-45,-10,-10,-55),(65,60,60,70,55),(0,10,20,20,0)) if po else ((-25,-16,0,0),(92,16,105,68),(30,0,35,18)))); sp=(1.02,.96,.88) if po else [x+.06 for x in G9['DITA'][f]]; pes=np.array((1,1,1,1,1.) if po else (1,3.,1,1.)); al=np.array(altre,float).reshape(-1,3)
    def costo(G):
        G=np.atleast_2d(G); M=fk9(H,f,G); p=polpa9(f,M[3],zb); e=1.6*((p-T)**2).sum(1)+60*np.clip(fuori(p),-2,2)**2+3*(1-(M[3][:,:3,1]@n)); q=[m[:,:3,3]*100 for m in M]
        for a,b,t_,U in ((q[0],q[1],sp[0],(.35,.7)),(q[1],q[2],sp[1],(.15,.5,.85)),(q[2],q[3],sp[2],(.15,.5,.8))):
            for u in U: x=a+(b-a)*u; d=np.minimum(0,fuori(x)-t_); e+=30*d*d
        if len(al): d=np.linalg.norm(q[3][:,None]-al[None],axis=2); e+=(4*np.maximum(0,1.75-d)**2).sum(1)
        return e+.00025*(((G-me)*pes)**2).sum(1)+(0 if po else .004*np.maximum(0,G[:,3]-.8*G[:,2]-14)**2)
    G=np.clip(rg.uniform(lo,hi,(900,len(lo))),lo,hi); c=costo(G); L=[]
    for g in G[np.argsort(c)[:4]]:
        s_=14.; c0=float(costo(g)[0])
        for it in range(26):
            Q=np.clip(g+rg.normal(0,s_,(90,len(lo)))*(rg.uniform(0,1,(90,len(lo)))<.7),lo,hi); c=costo(Q); i=int(c.argmin())
            if c[i]<c0: g,c0=Q[i],float(c[i])
            else: s_*=.72
        L.append((c0,tuple(g)))
    return min(L)
def _presa9(s,centro,asse,verso,r=0.,stretta=1.,via=0.,u0=None,gira=0.):
    q=s.tondo or s.pizzico or s.preme
    if not q: return s._presa0(centro,asse,verso,r,stretta,via,u0,gira)
    G,c,E=s.punte(q); t=1-stretta; R={}
    for f,g in G.items(): g=np.array(g,float); k=s.apre.get(f,(1. if f in q.get('_dita',G) else 0.)) if s.apre else (1. if f in q.get('_dita',G) else 0.); g=g-t*k*(np.array([0,16,6,4,0.]) if f=='thumb' else np.array([19,0,9,5.])); R.update(giunti9(f,g))
    a=np.array(list(asse),float); a/=np.linalg.norm(a); v=np.array(list(verso),float); v-=a*(v@a); v/=np.linalg.norm(v); Q=np.c_[a,v,np.cross(a,v)]@E.T; T=np.eye(4); T[:3,:3]=Q*s.k; T[:3,3]=np.array(list(centro),float)-Q@c*s.k+v*via*s.k; s.scrivi(R,T)
    if q.get('piano'):
        n=np.array(list(d9(q['piano'])),float); n/=np.linalg.norm(n); V=np.empty(len(s.mo.data.vertices)*3,np.float32); s.mo.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)[:len(s.S.V)]; C=np.array(list(centro),float)+v*via*s.k; k=np.linalg.norm(V-C,axis=1)<3.*s.k; T[:3,3]-=n*(((V[k]-C)@n).min() if k.any() else 0.); s.scrivi(R,T)
    return T
def _punte9(s,q):
    key=repr(sorted((k,v) for k,v in q.items() if k!='_dita'))
    if not hasattr(s,'pt'): s.pt={}
    if key in s.pt: G,c,E,d=s.pt[key]; q['_dita']=d; return G,c,E
    P,A,D=s.P,s.A,s.D; G={}; J=s.J; P0=P
    if s.tondo:
        r,h,prof,alto,b=[q.get(k,x) for k,x in (('r',3.),('h',1.),('prof',.5),('alto',2.),('b',1.6))]; c=P*(s.palmo+alto)+np.array([0,s.mcp-b,0])+A*(s.zc+q.get('a',0.)); t=math.radians(q.get('incl',0.)); P,D=P0*math.cos(t)+D*math.sin(t),D*math.cos(t)-P0*math.sin(t); ang=q.get('ang',(-140,-42,-8,24,56))
        def fuori(X): X=X-c; u=X@P; ra=np.linalg.norm(X-u[:,None]*P,axis=1)-r; du=np.maximum(-u,u-h); return np.hypot(np.maximum(ra,0),np.maximum(du,0))+np.minimum(np.maximum(ra,du),0)
        for f,a in zip(NF9,(ang[0],*ang[1:])):
            if a is None: G[f]=q['fermi'][f]; continue
            n=D*math.cos(math.radians(a))+A*math.sin(math.radians(a)); G[f]=cerca9(s,f,c+P*prof+n*r,n,fuori,q.get('zb',.5))[1]
        E=np.c_[-A,-P,np.cross(-A,-P)]
    else:
        gi=q.get('indice',(46,0,40,14) if s.pizzico else (18,0,24,14)); G['index-finger']=gi; M=fk9(s,'index-finger',gi)[3][0]; p=polpa9('index-finger',M,q.get('zb',.5)); n=-M[:3,1]; r=q.get('r',0.); c=p+n*r
        G['middle-finger']=q.get('medio',(50,0,46,20) if s.pizzico else (80,0,92,52)); G['ring-finger']=q.get('anulare',(64,0,72,40) if s.pizzico else (84,0,92,54)); G['pinky-finger']=q.get('mignolo',(68,0,76,42) if s.pizzico else (84,0,90,54))
        if s.pizzico: al=[fk9(s,f,G[f])[3][0][:3,3]*100 for f in ('middle-finger',)]; G['thumb']=cerca9(s,'thumb',c+n*r+A*q.get('pollice_a',0.),n,lambda X: np.linalg.norm(X-c,axis=1)-r,q.get('zp',.7))[1]
        else: m=fk9(s,'middle-finger',G['middle-finger']); x=m[1][0][:3,3]*100; y=m[2][0][:3,3]*100; w=-m[1][0][:3,1]; ce=(x+y)/2; G['thumb']=q.get('pollice') or cerca9(s,'thumb',ce+m[1][0][:3,1]*.9,m[1][0][:3,1],lambda X: np.full(len(X),9.),.7)[1]
        k=(J['index-finger-phalanx-proximal']+J['middle-finger-phalanx-proximal'])/2-c if s.pizzico else J['index-finger-phalanx-proximal']-c; k=k-A*(k@A); k/=np.linalg.norm(k); E=np.c_[-A,k,np.cross(-A,k)]; q['_dita']=('index-finger','thumb','middle-finger') if s.pizzico else ('index-finger',)
    s.pt[key]=(G,c,E,q.get('_dita',tuple(G))); return G,c,E
def _pieghe9(s,r,stretta=1.,u0=None,largo=0.):
    R=s._pieghe0(r,stretta,u0,largo)
    for f,g in (s.alza or {}).items(): R.update({f+x:rot9('x',-v) for x,v in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),g)})
    return R
Mano9.tondo=Mano9.pizzico=Mano9.preme=None; Mano9.apre=None; Mano9._presa0=Mano9.presa; Mano9.presa=_presa9; Mano9.punte=_punte9; Mano9.alza=None; Mano9._pieghe0=Mano9.pieghe; Mano9.pieghe=_pieghe9
# ---------- il sifone vero (sifone_vero.py) nella stanza della E01: una volta sola, e vale per tutte le riprese che partono da bagno_e01 ----------
SV9=dict(G9); exec(compile(open('/home/claude/corso/lezioni/E01/sifone_vero.py').read(),'sifone_vero.py','exec'),SV9)
MS9=Matrix.Translation((0,53,26))@gx9(90,'Y')
PZ9={'sifone.corpo':('corpo','gomma_canotto'),'sifone.fondello':('tazza',),'sifone.canotto':('canotto','gomma_su'),'sifone.ghiera_canotto':('ghiera_canotto',),'sifone.guarnizione':('gomma_tazza',),'sifone.ghiera_alta':('ghiera_alta',),'sifone.tubo':('tubo','gomma_tubo'),'sifone.ghiera_tubo':('ghiera_tubo',),'sifone.rosone':('rosone',)}
def sifone9(Z,segno=65.):
    if getattr(Z,'vero9',None) or 'sifone.corpo' not in Z.P: return Z
    vis={i:any(not o.hide_render for o in Z.O[i]) for i in PZ9 if i in Z.O}; nomi={i:(Z.O[i][0].get('nome') if Z.O[i] else i) for i in PZ9 if i in Z.O}; O=SV9['sifone01'](SV9['mats01'](),26.,0.,False,False); bpy.context.view_layer.update(); cr=materiale(dict(n='cromo')); Q=W0@MS9@W9i
    for i,L in PZ9.items():
        if i not in Z.P: continue
        [bpy.data.objects.remove(o) for o in Z.O[i]]; P=Z.P[i]; Z.O[i]=[]; Pi=P.matrix_world.inverted()
        for k in L:
            o=O[k]; Mw=Q@o.matrix_world; o.parent=P; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=Pi@Mw; Z.O[i].append(o)
            for s in o.material_slots:
                if s.material and s.material.name.split('.')[0]=='cro01': s.link='OBJECT'; s.material=cr
            if not k.startswith('gomma') or i=='sifone.guarnizione': o['nome']=nomi.get(i,i)
            for c in o.children: c.matrix_basis=Matrix.Rotation(math.radians(-(segno-18)),4,'Z')@c.matrix_basis; Z.O[i].append(c)
        [setattr(o,'hide_render',not vis.get(i,True)) for o in Z.O[i]]
    Z.vero9=O; bpy.context.view_layer.update(); return Z
_bagno_e01_prima9=bagno_e01
def bagno_e01(*a,**k): return sifone9(_bagno_e01_prima9(*a,**k))
# ---------- le riprese della E01. I tempi sono in fotogrammi GIRATI (i): in anim f=i*1.25 ----------
C_TAP9=((7,112,58),(0,75.5,24.6),52,6,(0,74,26))
def ciocca9():
    rg=np.random.default_rng(5); L=[]
    for i in range(170):
        n=46; lu=rg.uniform(5.,15.); t=np.linspace(0,1,n); f1,f2=rg.uniform(0,6.28,2); a1=rg.uniform(.10,.55); w=rg.uniform(1.2,3.2); ap=.10+a1*np.sin(np.pi*np.minimum(1,t*lu/9.))**.8; x=ap*np.sin(w*t*3.1+f1)+.22*np.sin(t*9+1.3)*t; z=ap*np.cos(w*t*2.7+f2)+.20*np.cos(t*7+.4)*t; y=-lu*t+(.5*np.sin(t*14+f1) if i%4==0 else 0); L.append([(p*.1,-q*.1,r*.1) for p,r,q in zip(x,y,z)])
    for i in range(46): an=rg.uniform(0,6.28); L.append(ricciolo((.02*math.cos(an),.02*math.sin(an),-.03+rg.uniform(-.02,.03)),(math.cos(an),math.sin(an),.35+rg.uniform(-.2,.5)),rg.uniform(.12,.30),i+60,20,2.6))
    H=capelli(L,'ciocca',.0019); H['nome']='piletta.capelli'
    def posa(q): H.matrix_world=W0@Matrix.Translation((.1*q,72.7,26+.2*q))@Matrix.Diagonal((.35+.65*q,q,.35+.65*q,1))@Matrix.Translation((0,1.9,0))@W9i
    return H,posa
class Tappo9:
    PASSO=.125
    def __init__(s,Z):
        s.Z=Z; Z.mostra('piletta.tappo'); s.T=Z.oggetti('piletta.tappo'); cr=materiale(dict(n='cromo')); bpy.context.view_layer.update(); s.M0=[o.matrix_world.copy() for o in s.T]
        s.pe=vite9('piletta.tappo',[(0,-3.0),(.33,-3.0),(.385,-2.92)]+fila9(-2.9,-1.6,.40,s.PASSO)+[(.36,-1.55),(.36,.15),(0,.15)],cr,dict(passo=s.PASSO,alto=.07))
        nr=mat('segno9',c=(.02,.02,.022),r=.6)[0]; s.sg=bl0('segno',.9,2.32,.835,.866,-.15,.15,nr,.0); s.O=s.T+[s.pe,s.sg]
    def posa(s,su,g=0.,x=0.,z=0.,pende=0.):
        M=Matrix.Translation((x,su-1.,26+z))@gx9(pende,'Z')@gx9(g,'Y')
        for o,m in zip(s.T,s.M0): o.matrix_world=W0@M@Matrix.Translation((0,0,-26))@W9i@m
        posa9(s.pe,M@Matrix.Translation((0,73.6,0))); posa9(s.sg,M@Matrix.Translation((0,73.6,0))@gx9(-52,'Y'))
@ripresa
def e01_tappo():
    Z=bagno_e01(C_TAP9); Z.mostra('piletta.capelli',False); torcia_luce((-8,96,44),(0,72,26),26); T=Tappo9(Z); H_,capo=ciocca9(); D=Mano9('right'); D2=Mano9('right'); U3=(0,1,0); an=lambda g: ang9(g,'y'); yt=73.45
    D.preme=dict(zb=.4,indice=(26,0,14,8),piano=(0,1,0)); D2.tondo=dict(r=2.97,h=.85,prof=.42,alto=2.8,b=3.4,zb=.3,incl=24,ang=(-135,-16,18,None,None),fermi={'ring-finger':(58,0,70,40),'pinky-finger':(62,0,74,42)}); D2.apre={'thumb':1.6,'index-finger':1.,'middle-finger':1.}
    go=(38,115,48); fu=(66,126,60); vd=(.40,.86,.30); p0=(.6,yt,26.6)
    KP=[P9(0,(1.6,yt+2.2,27.6),(-.45,.1,1),vd,0,1.,go),P9(1,p0,(-.45,.1,1),vd,0,1.,go),P9(5.4,p0,(-.45,.1,1),vd,0,1.,go),P9(9,(26,yt+16,34),(-.45,.1,1),vd,0,1.,fu)]
    g3=(36,124,31); f3=(66,130,32); A,B=124,58; ce=(0,yt+1.,26)
    KS=[P9(15.6,(36,yt+15,28),an(100),U3,0,.3,f3),P9(18.6,ce,an(A),U3,0,.3,g3,(0,2.,0)),P9(19.4,ce,an(A),U3,0,1.,g3),P9(25,ce,an(B),U3,0,1.,g3),P9(25.8,ce,an(B),U3,0,.45,g3),P9(28.2,ce,an(A),U3,0,.45,g3),P9(29,ce,an(A),U3,0,1.,g3),P9(34.6,ce,an(B),U3,0,1.,g3),P9(38,ce,an(B-14),U3,0,1.,g3),P9(51,ce,an(B-14),U3,0,1.,g3)]
    def anim(f):
        i=f/1.25; pr=sm(fra(i,1,3))*(1-sm(fra(i,3.4,3.9))); mo=sm(fra(i,3.4,5.2)); g=(A-B)*(sm(fra(i,19.4,25))+sm(fra(i,29,34.6)))+14*sm(fra(i,34.6,38)); fi=g/360*T.PASSO; st=.42*sm(fra(i,34.6,38)); v=sm(fra(i,38,44)); w=sm(fra(i,43,50.4)); q=Vector((36*w,3.2*v+15*w,2*w)); su=-.2*pr+mo+fi+st+q.y; T.posa(su,g,q.x,q.z,-8*w); [setattr(o,'hide_render',bool(i>50.2)) for o in T.O]
        capo(.10+1.15*sm(fra(i,38.4,43.4))-.25*sm(fra(i,43.4,46.5)))
        mossa9(D,i,KP,piu=(0,-.2*pr+mo*(1-sm(fra(i,5.4,6))),0)); [setattr(o,'hide_render',bool(i>8.9)) for o in D.O]
        mossa9(D2,i,KS,piu=q+Vector((0,fi+st,0))); [setattr(o,'hide_render',bool(i<15.7 or i>50.2)) for o in D2.O]
    return dict(n=63,anim=anim,camp=10,lastra=48,mobili=T.O+[H_]+D.O+D2.O,mar=.03,fuori_no=('mano','piletta.tappo','segno','piletta.capelli'))
# ---------- la tazza del sifone: si svita e si avvita. La SINISTRA tiene fermo il corpo, la DESTRA tiene la tazza da sotto, con la punta delle dita: la riga fra i due pezzi resta libera ----------
PT9T=.25; CORSA9=1.25
A9T,B9T=-58,22
def mani_sifone9():
    L=Mano9('left'); L.alza={'pinky-finger':(20,30,20)}; D=Mano9('right'); D.tondo=dict(r=3.6,h=4.6,prof=2.3,alto=1.0,b=1.4); return L,D
KC9=lambda i,s=1.,via=0.,p=(0,0,0),g=165,go=(-40,34,42),arco=(0,0,0): P9(i,Vector((0,47.3,26))+Vector(p),(0,1,0),ang9(g,'y'),3.42,s,go,arco,via=via)
KT9=lambda i,a,s=1.,via=0.,p=(0,0,0),go=(22,12,66),arco=(0,0,0),lin=False: P9(i,Vector((0,40.2,26))+Vector(p),ang9(a,'y'),(0,-1,0),0,s,go,arco,lin,via)
def porta_tazza9(Z,su,g,guarn=True,M=None):
    for i in ('sifone.fondello',)+(('sifone.guarnizione',) if guarn else ()):
        Z.muovi(i,su=tuple(su),ang=math.radians(g),asse=(0,-1,0))
        if M is not None: Z.metti(i,M@Matrix.Translation(Vector(su))@Z.L0[i]@gx9(-g,'Y'))
@ripresa
def e01_svita():
    Z=bagno_e01(C_FONDO); Z.mostra('sifone.morchia'); [setattr(s,'material',melma_mat()) for o in Z.oggetti('sifone.morchia') for s in o.material_slots]; G=[zolla(rx,ry,rz,30+i,peli=pe,sudd=4) for i,(rx,ry,rz,pe) in enumerate(((.062,.048,.055,2),(.040,.050,.038,0),(.050,.036,.044,1),(.034,.042,.030,0),(.046,.052,.040,2)))]; K_=[(-.5,26.7,47.),(.9,27.2,49.5),(-1.1,27.6,52.5),(.3,28.0,55.),(-.2,28.4,58.5)]; [o.__setitem__('nome','sifone.morchia') for o in G]
    L,D=mani_sifone9(); A,B=A9T,B9T; KL=[KC9(0),KC9(53.5),KC9(54.5,.3,.8),KC9(60,.3,.8,(-34,-8,16),175,(-90,20,60))]
    K1=[KT9(0,A),KT9(.6,A),KT9(7.4,B),KT9(8.4,B),KT9(9.4,B,.3),KT9(12.8,A,.3),KT9(13.8,A),KT9(14.4,A),KT9(21.4,B),KT9(22.2,B),KT9(23.2,B,.3),KT9(26,A,.3)]; K2=[KT9(27.5,-12),KT9(64,-12)]
    def anim(f):
        i=f/1.25; s=sm(fra(f,44,70)); g=(B-A)*(sm(fra(i,.6,7.4))+sm(fra(i,14.4,21.4))) if i<27.2 else 360*CORSA9/PT9T; y=-g/360*PT9T; q=Vector((0,y-15*s,3.*s)); porta_tazza9(Z,q,g,False); orlo=44.85+q.y
        mossa9(L,i,KL); [setattr(o,'hide_render',bool(i>59.8)) for o in L.O]; mossa9(D,i,K1 if i<27.2 else K2,piu=q); [setattr(o,'hide_render',bool(s>.995)) for o in D.O+Z.oggetti('sifone.fondello')]
        for i_,(o,(x,z,t0)) in enumerate(zip(G,K_)):
            u=(f-t0)/24.; y=43.4-.9*min(1,max(0,(f-t0+6)/6.))-(420*u*u if u>0 else 0); o.hide_render=bool(f<t0-6 or y<orlo-.35); o.location=v3(x,y,z); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Matrix.Rotation(max(0,u)*(2.2+i_),3,Vector((1,.4*(i_%3),.5))).to_quaternion(); [setattr(c_,'hide_render',o.hide_render) for c_ in o.children]
    return dict(n=80,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('sifone.fondello')+G+[c_ for o in G for c_ in o.children]+L.O+D.O,mar=.03,fuori_no=('mano','sifone.fondello','segno','sifone.morchia'))
@ripresa
def e01_avvita():
    Z=bagno_e01(C_FONDO); L,D=mani_sifone9(); A,B=A9T,B9T; KL=[KC9(0),KC9(50),KC9(51,.3,.8),KC9(57,.3,.8,(-34,-8,16),175,(-90,20,60))]
    K1=[KT9(0,B),KT9(15.2,B),KT9(22,A),KT9(22.6,A),KT9(23.6,A,.3),KT9(27,B,.3),KT9(28,B),KT9(34.6,A),KT9(35.2,A),KT9(36.2,A,.3),KT9(39.4,B,.3)]; K2=[KT9(39.6,5),KT9(40.6,5),KT9(47,-40),KT9(48,-40),KT9(49,-40,.3,.4),KT9(55,-35,.3,.4,(16,-22,14),(50,-20,80))]
    def anim(f):
        i=f/1.25; s=1-sm(fra(i,.8,14.6)); fi=(B-A)*(sm(fra(i,15.2,22))+sm(fra(i,28,34.6))); g=360*CORSA9/PT9T+55-fi if i<39.5 else 45*(1-sm(fra(i,40.6,47))); q=Vector((0,-g/360*PT9T-15*s,3.*s)); porta_tazza9(Z,q,g); [setattr(o,'hide_render',bool(s>.995)) for o in Z.oggetti('sifone.fondello','sifone.guarnizione')]
        mossa9(L,i,KL); [setattr(o,'hide_render',bool(i>56.8)) for o in L.O]; mossa9(D,i,K1 if i<39.5 else K2,piu=q); [setattr(o,'hide_render',bool(i>54.8 or s>.995)) for o in D.O]
    return dict(n=79,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('sifone.fondello','sifone.guarnizione')+L.O+D.O,mar=.03,fuori_no=('mano','sifone.fondello','segno','sifone.guarnizione'))
@ripresa
def e01_storta():
    Z=bagno_e01(C_FONDO); L,D=mani_sifone9(); A,B=A9T,B9T; KL=[KC9(0),KC9(51)]
    KD=[KT9(0,B),KT9(6.4,B),KT9(13,A),KT9(14.4,A),KT9(16,A-7),KT9(17.2,A),KT9(18.6,A),KT9(20,A-7),KT9(21.2,A),KT9(22.4,A),KT9(28,-20),KT9(33,-20),KT9(39.6,40),KT9(41,40),KT9(49,-50),KT9(51,-50)]; g0=360*CORSA9/PT9T+55
    def anim(f):
        i=f/1.25; a=next((x,y) for x,y in zip(KD,KD[1:]) if x['i']<=min(i,50.99)<=y['i']); an=lambda k: math.degrees(math.atan2((k['q']@Vector((1,0,0))).z,(k['q']@Vector((1,0,0))).x)); ma=an(a[0])+(an(a[1])-an(a[0]))*sm((min(i,50.99)-a[0]['i'])/(a[1]['i']-a[0]['i']))
        sc=sm(fra(i,39.2,39.7)); st=1-sm(fra(i,22.6,29)); g=g0+ma-B; su=-1.36-.5*(1-sm(fra(i,.4,6)))+.056*sm(fra(i,6.4,13))-1.5*sm(fra(i,22.6,28.4))*(1-sm(fra(i,29,33)))+(.0+.10*(1-st))*sm(fra(i,28,33))-.05*sm(fra(i,33,39))+.18*sc+.067*sm(fra(i,41,49))
        c=Vector((-3.35,44.7+su,26)); T=Matrix.Translation(c)@gx9(-5*st,'Z')@Matrix.Translation(-c); porta_tazza9(Z,(0,su,0),g,True,T); [mossa9(L,i,KL)]; mossa9(D,i,KD,piu=(T@Matrix.Translation((0,su,0))@Vector((0,40.2,26)))-Vector((0,40.2,26)),rot=T.to_3x3())
    return dict(n=63,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('sifone.fondello','sifone.guarnizione')+L.O+D.O,mar=.03,fuori_no=('mano','sifone.fondello','segno','sifone.guarnizione'))
# ---------- l'astina della levetta: dietro lo scarico, sotto il lavabo ----------
C_AST9=((40,47,6),(-.6,64.2,18.5),62,8,(0,64.5,21))
class Astina9:
    Y,Z0,IN,PAS=64.5,26.,4.,.15
    def __init__(s,Z):
        cr=materiale(dict(n='cromo')); ac=mat('acc_a9',c=(.62,.63,.65),m=1.,r=.24)[0]; bi=mat('palla9',c=(.86,.86,.84),r=.28,coat=.3)[0]; F=dict(passo=s.PAS,alto=.08)
        s.M=Matrix.Translation((0,s.Y,s.Z0))@gx9(-90+s.IN,'X')
        s.at=vite9('piletta.codolo',[(0,1.6),(1.22,1.6),(1.22,2.35),(1.12,2.45)]+fila9(2.5,3.35,1.12,s.PAS)+[(1.05,3.40),(.66,3.40),(.62,2.7),(0,2.7)],cr,F); posa9(s.at,s.M)
        n=30; pr=[(.34,3.98),(.95,3.98),(1.06,3.9),(1.30,3.85),(1.30,2.75),(1.24,2.68),(1.14,2.68)]; s.da=torn9('dado_astina',[(1.14,2.68),(1.24,2.68),(1.30,2.75),(1.30,3.85),(1.06,3.9),(.95,3.98),(.34,3.98),(.34,3.62),(1.14,3.62)],cr,n=n*4); me=s.da.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); r=np.hypot(V[:,0],V[:,1])/K; a=np.arctan2(V[:,1],V[:,0]); k=np.where(r>1.2,1-.035*(np.cos(a*n)>0),1.); V[:,0]*=k; V[:,1]*=k; me.vertices.foreach_set('co',V.ravel()); me.update()
        s.st=torn9('astina',[(0,-.4),(.20,-.4),(.25,-.32),(.25,18.6),(.20,18.7),(0,18.7)],ac,n=20); s.pa=torn9('astina',[(.0,2.35)]+[(.64*math.sin(t),2.99-.64*math.cos(t)) for t in np.linspace(.2,math.pi-.2,14)]+[(.0,3.63)],bi,n=28)
        zb=17.9; q=s.M@Vector((0,zb,0)); s.q=q; s.ba=tubo9_s([(q.x,q.y-3.2,q.z),(q.x,q.y+13,q.z),(q.x,q.y+19,q.z+1.2)],.24,.05,ac,'barretta',cavo=False,n=16)
        s.mo=[bl0('molletta',-.52,.52,a,a+.07,-.62,.85,ac,.01) for a in (zb-.62,zb+.55)]+[bl0('molletta',-.52,.52,zb-.62,zb+.62,.80,.87,ac,.01)]; posa9(s.mo,s.M); s.nr=mat('segno9',c=(.02,.02,.022),r=.6)[0]; s.sg=bl0('segno',1.285,1.315,2.80,3.80,-.13,.13,s.nr,.0); s.O=[s.da,s.st,s.pa,s.sg]
    def posa(s,g=0.,via=0.,da=0.):
        posa9([s.st,s.pa],s.M@Matrix.Translation((0,via,0))); a=min(g/360*s.PAS,.62)+via+da; posa9(s.da,s.M@Matrix.Translation((0,a,0))@gx9(g,'Y')); posa9(s.sg,s.M@Matrix.Translation((0,a,0))@gx9(g-8,'Y')); return s.M@Vector((0,3.5+a,0))
@ripresa
def e01_astina():
    Z=bagno_e01(C_AST9); torcia_luce((44,40,30),(0,65,20),26); S=Astina9(Z); D=Mano9('left'); D.pizzico=dict(r=1.30,indice=(48,0,42,16),medio=(54,0,50,22)); N=(S.M.to_3x3()@Vector((0,-1,0))); A,B=216,166; go=(-46,55,38); fu=(-70,36,60); O_=(0,0,0)
    vr=lambda g: ang9(g); KD=[P9(0,(-26,-14,20),N,vr(200),0,.3,fu),P9(5,O_,N,vr(A),0,.3,go),P9(6,O_,N,vr(A),0,1.,go),P9(12.4,O_,N,vr(B),0,1.,go),P9(13.2,O_,N,vr(B),0,.4,go),P9(16.2,O_,N,vr(A),0,.4,go),P9(17,O_,N,vr(A),0,1.,go),P9(23.6,O_,N,vr(B),0,1.,go),P9(51,O_,N,vr(B),0,1.,go)]
    def anim(f):
        i=f/1.25; g=(A-B)*(sm(fra(i,6,12.4))+sm(fra(i,17,23.6))) if i<25.5 else 360*4.; mossa9(D,i,KD,piu=S.posa(g,4.5*sm(fra(i,30,39)),1.7*sm(fra(i,26.5,29.6)))); [setattr(o,'hide_render',bool(i<.1)) for o in D.O]
    return dict(n=63,anim=anim,camp=10,lastra=52,mobili=S.O+D.O,mar=.03,fuori_no=('mano','dado_astina','astina','segno'))
# ---------- la chiave a nastro: una cinghia di gomma con il manico ----------
class Nastro9:
    R,AL,SP=3.62,2.0,.30
    def __init__(s):
        go=mat('cinghia9',c=(.030,.030,.033),r=.62)[0]; pl=mat('manico_n9',c=(.62,.10,.025),r=.38,coat=.2)[0]; ne=mat('presa_n9',c=(.045,.046,.05),r=.7)[0]; s.n=150; k=s.k=8
        s.c=oggetto('chiave_nastro',[(0,0,0)]*(s.n*k),[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(s.n-1) for j in range(k)]+[tuple(range(k)),tuple((s.n-1)*k+j for j in range(k))],go,False); s.c['nome']='chiave_nastro'
        te=[bl0('chiave_nastro',4.75,6.1,-1.45,1.45,-1.75,-.55,pl,.22),bl0('chiave_nastro',4.75,6.1,-1.45,1.45,.95,1.75,pl,.22),bl0('chiave_nastro',5.95,8.0,-1.45,1.45,-1.75,1.75,pl,.35),bl0('chiave_nastro',4.75,6.6,-1.45,-1.12,-1.5,1.5,pl,.10),bl0('chiave_nastro',4.75,6.6,1.12,1.45,-1.5,1.5,pl,.10)]
        A=[(7.6,1.40,1.60),(9.0,1.05,1.30),(11.,.95,1.30),(12.5,1.05,1.45),(16.5,1.10,1.55),(20.5,1.05,1.45),(22.2,1.15,1.60),(23.0,.95,1.35),(23.3,.5,.8)]; V=[]; q=28
        for x,a,b in A: V+=[tuple(v3(x,a*math.copysign(abs(math.sin(t))**.75,math.sin(t)),b*math.copysign(abs(math.cos(t))**.75,math.cos(t)))) for t in [2*math.pi*j/q for j in range(q)]]
        m=oggetto('chiave_nastro',V,[(i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j) for i in range(len(A)-1) for j in range(q)]+[tuple(range(q)),tuple((len(A)-1)*q+j for j in range(q))],pl); te.append(m)
        s.te=te; s.O=[s.c]+te; [o.__setitem__('nome','chiave_nastro') for o in s.O]
    def posa(s,M,lento=0.):
        r=s.R+.40*lento; h=s.SP; xt,zt=4.95,1.02; d=math.hypot(xt,zt); al=math.atan2(zt,xt); t0=al+math.acos((r+h/2)/d)
        P=[(6.4,-1.02),(5.6,-1.02),(xt,-zt)]; P+=[((r+h/2)*math.cos(a),(r+h/2)*math.sin(a)) for a in np.linspace(-t0,-(2*math.pi-t0),70)]; P+=[(xt,zt-.16),(5.5,.22),(6.05,.20)]; co=[(6.5,.45),(7.2,2.3),(7.7,4.2),(7.9,6.2-1.6*lento)]; P+=co; P=np.array(P); l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=np.linspace(0,l[-1],s.n); X,Z_=np.interp(q,l,P[:,0]),np.interp(q,l,P[:,1])
        for _ in range(3): X[1:-1],Z_[1:-1]=(X[:-2]+2*X[1:-1]+X[2:])/4,(Z_[:-2]+2*Z_[1:-1]+Z_[2:])/4
        tx,tz=np.gradient(X),np.gradient(Z_); n=np.hypot(tx,tz)+1e-9; nx,nz=-tz/n,tx/n; y0=-np.clip((q-l[-5])/4.,0,2)**2*.55; w=s.AL/2; V=[]
        for a,b in ((-.5,-1),(-.5,-.8),(-.5,.8),(-.5,1),(.5,1),(.5,.8),(.5,-.8),(.5,-1)): V.append(np.stack([X+nx*h*a,y0+w*b,Z_+nz*h*a],-1))
        V=np.stack(V,1).reshape(-1,3); s.c.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.c.data.update(); posa9(s.O,M)
@ripresa
def e01_nastro():
    Z=bagno_e01(C_SIF); L,_=mani_sifone9(); bpy.data.objects.remove(_.mo); D=Mano9('right'); S=Nastro9(); KL=[KC9(0),KC9(45)]; yn=42.15; rm=17.2; D.pz=-2.4; go=lambda a: (26+10*math.cos(math.radians(a)),16,62)
    def anim(f):
        i=f/1.25; e=sm(fra(i,.6,8)); pr=sm(fra(i,9,14)); g=45*sm(fra(i,14,34)); a=-14+16*pr+g; y=yn-7.3*(1-e); M=Matrix.Translation((0,y,26))@gx9(-a,'Y'); S.posa(M,1-pr); porta_tazza9(Z,(0,-g/360*PT9T,0),g); u=ang9(a,'y'); c=Vector((0,y,26))+u*rm; D.piega_braccio=tuple(d9((Vector(go(a))-c).normalized())); D.presa(v3(*c),d9(-u),d9(Vector((-u.z*.0,-.25,1.))-u*(u.z)),1.30); allunga9(D); mossa9(L,i,KL)
    return dict(n=56,anim=anim,camp=10,lastra=48,mobili=S.O+Z.oggetti('sifone.fondello','sifone.guarnizione')+L.O+D.O,mar=.03,fuori_no=('mano','chiave_nastro','sifone.fondello','segno'))
# ---------- lo spazzolino sul filetto, la carta sul bordo ----------
C_GUA9=((15,31,70),(.4,41.5,25),58,7,(0,42,27))
def sporco9(n=64,seme=6):
    rg=np.random.default_rng(seme); L=[]
    for i in range(n):
        a=rg.uniform(28,152); y=43.58+.25*rg.integers(0,6)+rg.uniform(-.03,.03); w=rg.uniform(.10,.30); o=zolla(w*K,.055*K,.05*K,seme*40+i,peli=0,sudd=2); A=math.radians(a); o.matrix_world=W0@Matrix.Translation((3.27*math.cos(A),min(y,44.86),26+3.27*math.sin(A)))@gx9(90-a,'Y')@W9i; o['nome']='melma'; L.append((o,a))
    return L
@ripresa
def e01_filetto():
    Z=bagno_e01(C_GUA9,tub=TUB); [Z.mostra(i,False) for i in ('sifone.fondello','sifone.guarnizione','sifone.acqua')]; D=Mano9('right'); D2=Mano9('right'); E_,OS=spazzolino(); G=sporco9(); ca=carta_stropicciata(.16,7,44); ca['nome']='carta'
    D2.preme=dict(zb=.55,indice=(34,0,14,8),medio=(36,-2,15,8)); T1=[(3,138),(9,46),(15,138),(21,46),(27,120)]; T2=[(34.5,132),(40.5,48),(47,128)]
    go=[(goccia_mesh('acqua'),a) for a in (58,71,80,97,108,121)]; [o.__setitem__('nome','acqua') for o,_ in go]
    def dove(T,i):
        if i<=T[0][0]: return T[0][1]
        if i>=T[-1][0]: return T[-1][1]
        (a,x),(b,y)=next((p,q) for p,q in zip(T,T[1:]) if p[0]<=i<=q[0]); return x+(y-x)*sm((i-a)/(b-a))
    tk={}
    for o,a in G+go:
        T=T1 if o['nome']=='melma' else T2; v=[i/10. for i in range(0,560) if T[0][0]<=i/10.<=T[-1][0] and abs(dove(T,i/10.)-a)<9]; tk[o.name]=(v[0] if a%3>1 or T is T2 else next((q for q in v if q>v[0]+5),v[0])) if v else 99
    H0=Vector((.55,-.72,.35))
    def anim(f):
        i=f/1.25; a=dove(T1,i); A=math.radians(a); n=Vector((math.cos(A),0,math.sin(A))); e=1-sm(fra(i,0,3))+sm(fra(i,27,30)); h=(H0-n*H0.dot(n)).normalized(); u=math.sin(i*2.2)*.22*(1-e); p=Vector((0,44.05+u,26))+n*(3.30+2.2*e)+Vector((9,-20,8))*e; E_.matrix_basis=W0@Matrix.Translation(p)@Matrix((h,n,h.cross(n))).transposed().to_4x4()@W9i
        c=p+h*12.5+n*2.8; D.piega_braccio=tuple(d9((Vector((36,8,62))-c).normalized())); D.presa(v3(*c),d9(-h),d9(Vector((-.45,-.5,.7))),.62); allunga9(D); [setattr(o,'hide_render',bool(i>29.8)) for o in D.O+OS]
        a=dove(T2,i); A=math.radians(a); e=1-sm(fra(i,30.5,34.5))+sm(fra(i,47.4,51)); q=Vector((3.12*math.cos(A),43.46,26+3.12*math.sin(A)))+Vector((12,-20,9))*e; ca.matrix_world=W0@Matrix.Translation(q+Vector((0,-.60,.12)))@gx9(a*.8,'Y')@Matrix.Diagonal((1.28,.40,1.0,1))@W9i; D2.piega_braccio=tuple(d9((Vector((34,2,56))-q).normalized())); D2.presa(v3(*(q+Vector((0,-.62,0)))),d9((.8,.5,.3)),d9((.4,-.8,.5))); allunga9(D2); [setattr(o,'hide_render',bool(i<30.6 or i>50.9)) for o in D2.O+[ca]]
        for o,a in G: o.hide_render=bool(i>=tk[o.name])
        for o,a in go: A=math.radians(a); o.location=v3(3.1*math.cos(A),43.44,26+3.1*math.sin(A)); o.scale=(.011,.011,.013); o.hide_render=bool(i>=tk[o.name])
    return dict(n=71,anim=anim,camp=10,lastra=48,mobili=D.O+D2.O+OS+[ca]+[o for o,_ in G+go],mar=.03,fuori_no=('mano','spazzolino','carta','melma','acqua'))
# ---------- la tazza si lava nel secchio ----------
C_LAV9=((22,66,104),(4,18.5,47),42,9,(4,20,48))
def schiuma9():
    m,_=mat('schiuma_l',c=(.93,.93,.91),r=.3,sss=.3); me=bpy.data.meshes.new('bl'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return me
@ripresa
def e01_lava():
    Z=bagno_e01(C_LAV9,tub=(-34,0,40)); Z.mostra('sifone.acqua',False); s=secchio('#2f6fb0'); s.location=v3(4,0,48); D=Mano9('right'); D.u0=.3; D.pz=-2.4; LV=16.2
    w=Specchio([s],4,48,1.0,20.,acqua(sporca=.30,nome='acqua_lv',tinta=(.70,.80,.82)),nome='acqua'); rg=np.random.default_rng(8); me=schiuma9(); B=[]
    for i in range(150):
        c=((-6.6,-4.6),(6.9,-3.2),(-2.5,8.2),(5.6,6.4))[i%4]; a,b=c[0]+rg.normal()*1.5,c[1]+rg.normal()*1.3; r=math.hypot(a,b); k=min(1.,9.9/max(r,1e-6)); q=abs(rg.normal())*.30+.16; o=bpy.data.objects.new('schiuma',me); bpy.context.scene.collection.objects.link(o); o['nome']='schiuma'; o.scale=(q*K,q*K,q*K*.75); B.append((o,a*k,b*k,q))
    pa=oggetto('patina',*tornio([(.001,.0395),(.2445,.0395),(.3005,.0695),(.3300,.1085),(.3300,.2425),(.2865,.2865)],72),melma_vera()); pa['nome']='melma'
    gg=[goccia_mesh('acqua') for _ in range(9)]; [o.__setitem__('nome','acqua') for o in gg]; KP=[(0,(9,31,50),20,0),(1,(9,31,50),20,0),(8,(3.6,11.4,48),4,12),(11,(7.4,11.0,46.5),-10,-22),(14,(1.4,11.0,49.5),16,24),(17,(7.0,11.0,46.5),-10,-22),(20,(4.0,11.4,48),4,10),(27,(6.5,29.5,49.5),-34,0),(46,(6.5,29.8,49.5),-34,0)]
    def posa_t(i):
        a,b=next(((x,y) for x,y in zip(KP,KP[1:]) if x[0]<=i<=y[0]),(KP[-1],KP[-1])); e=sm((i-a[0])/max(1e-6,b[0]-a[0])) if b is not a else 0.; p=Vector(a[1]).lerp(Vector(b[1]),e); return p,a[2]+(b[2]-a[2])*e,a[3]+(b[3]-a[3])*e
    def anim(f):
        i=f/1.25; p,gi,ro=posa_t(i); ax=(Vector((-.64,.10,.76)).normalized()); ax=gx9(gi,'X').to_3x3()@ax; ax=(gx9(ro*.35,'Y').to_3x3()@ax).normalized(); y=ax; x=Vector((0,1,0)).cross(y).normalized(); z=x.cross(y); M=Matrix.Translation(p)@Matrix((x,y,z)).transposed().to_4x4()@gx9(ro,'Y'); Z.metti('sifone.fondello',M@Matrix.Translation((0,-42.6,-26))@Z.MW['sifone.fondello']); T=M@Matrix.Translation((0,-2.4,0)); posa9(pa,T); pa.hide_render=bool(i>13)

        ve=ax.cross(Vector((0,1,0))).normalized(); ve=ve if ve.z<0 else -ve; D.piega_braccio=tuple(d9(Vector((.42,.88,-.10)).normalized())); D.presa(v3(*(p-ax*.2)),d9(ax),d9(ve),3.62); allunga9(D)
        n=sm(fra(i,6,8.5))*(1-sm(fra(i,21,30))); w.posa(LV+.35*n,f,getto=(p.x,p.z) if n>.02 else None,forza=1.2*n,mare=.05+.22*n)
        for o,a,b,q in B: o.location=v3(4+a+.25*n*math.sin(f*.5+a),LV+.35*n+q*.25+.22*n*math.sin(f*.45+b*.7),48+b)
        for k,o in enumerate(gg):
            t=(f-(29.+k*2.6)*1.25)/24.; h=p.y-3.7; yy=h-490*t*t; o.hide_render=not(t>=0 and yy>LV); o.location=v3(p.x-1.4+.5*math.sin(k*2.1),yy,p.z+1.6+.4*math.cos(k*1.7)); o.scale=(.012,.012,.017)
    return dict(n=58,anim=anim,camp=12,lastra=52,mobili=Z.oggetti('sifone.fondello')+[w.o,pa]+[q[0] for q in B]+gg+D.O,mar=.03,fuori_no=('mano','sifone.fondello','acqua','melma','segno'))
# ---------- la guarnizione: si stacca, si piega per vedere se è morbida, e torna nella tazza, sul gradino ----------
def lerp9(A,B,k): p,q,_=A.decompose(); P,Q,_=B.decompose(); return Matrix.Translation(p.lerp(P,k))@q.slerp(Q,k).to_matrix().to_4x4()
def assi9(c,n,x=(1,0,0)): n=Vector(n).normalized(); x=Vector(x); x=(x-n*x.dot(n)).normalized(); return Matrix.Translation(Vector(c))@Matrix((x,n,x.cross(n))).transposed().to_4x4()
@ripresa
def e01_guarnizione():
    Z=bagno_e01(C_GUA9,tub=TUB); [Z.mostra(i,False) for i in ('sifone.acqua','sifone.fondello')]; Q0=Matrix.Translation((0,-43.36,-26))@Z.MW['sifone.guarnizione']; T0=Matrix.Translation((0,-43.36,-26))@Z.MW['sifone.fondello']; go=Z.oggetti('sifone.guarnizione'); ta=[o for o in Z.oggetti('sifone.fondello') if 'morchia' not in o.name]
    D,D2=Mano9('right'),Mano9('right'); L,L2=Mano9('left'),Mano9('left'); [setattr(H,'pizzico',dict(r=.17,indice=(50,0,38,12),medio=(58,0,54,24),zb=.45)) for H in (D,L)]; D2.preme=dict(zb=.4,indice=(30,0,16,8)); L2.pz=-2.6
    P0=assi9((0,43.36,26),(0,1,0)); P1=assi9((-.35,42.0,26.9),(-.10,.94,.30)); P2=assi9((.6,38.0,34.5),(.10,.52,.85)); NC=Vector((.26,.47,.84)).normalized(); CC=Vector((-.6,36.6,36.)); P3=assi9(CC+NC*4.6+Vector((1.2,.4,0)),NC+Vector((-.12,.10,0))); P4=assi9(CC+NC*.75,NC+Vector((-.17,.04,0))); P5=assi9(CC,NC)
    KG=[(0,P0),(8,P0),(13,P1),(21,P2),(44,P2),(51,P3),(57,P4),(60,P5),(80,P5)]; ps,pl=math.radians(34),math.radians(146); bo=lambda a,r=3.08: Vector((r*math.cos(a),0,r*math.sin(a)))
    def gomma(i): a,b=next((x,y) for x,y in zip(KG,KG[1:]) if x[0]<=i<=y[0]); return lerp9(a[1],b[1],sm((i-a[0])/(b[0]-a[0])))
    vR,aR=Vector((.45,-.86,.24)),Vector((.80,.10,-.60)); vL,aL=Vector((-.45,-.86,.24)),Vector((-.80,.10,-.60)); fR,fL=Vector((14,-22,8)),Vector((-22,-16,16)); zero=Vector((0,0,0))
    KD=[P9(0,fR,aR,vR,0,.2,(34,-24,48)),P9(5.6,zero,aR,vR,0,.2,(34,-20,44),(0,-2,0)),P9(7.4,zero,aR,vR,0,1.,(34,-20,44)),P9(60.2,zero,aR,vR,0,1.,(34,-20,44)),P9(61.2,zero,aR,vR,0,.1,(34,-20,44),via=.6),P9(65,fR,aR,vR,0,.2,(34,-24,48))]
    KL=[P9(24.4,fL,aL,vL,0,.2,(-40,-20,50)),P9(28.4,zero,aL,vL,0,.2,(-36,-14,46)),P9(29.6,zero,aL,vL,0,1.,(-36,-14,46)),P9(37.4,zero,aL,vL,0,1.,(-36,-14,46)),P9(38.4,zero,aL,vL,0,.1,(-36,-14,46),via=.6),P9(43,fL,aL,vL,0,.2,(-40,-20,50))]
    def anim(f):
        i=f/1.25; M=gomma(i); st=sm(fra(i,30,33))*(1-sm(fra(i,34.4,37.2))); u=(bo(ps)-bo(pl)).normalized(); an=math.atan2(u.z,u.x); S=gx9(-math.degrees(an),'Y')@Matrix.Diagonal((1-.20*st,1,1+.13*st,1))@gx9(math.degrees(an),'Y'); Z.metti('sifone.guarnizione',M@S@Q0)
        e=1-sm(fra(i,43.5,51)); C=Vector((-26*e,-14*e,4*e)); MT=Matrix.Translation(C)@P5; Z.metti('sifone.fondello',MT@T0); [setattr(o,'hide_render',bool(i<43.6)) for o in ta+L2.O]
        R_=M.to_3x3(); R0=Matrix.Rotation(0,3,'X') if i<8 else R_@P0.to_3x3().inverted(); q=M@(S@bo(ps)); mossa9(D,i,KD,piu=q,rot=R0 if 0<i<61.5 else R0); [setattr(o,'hide_render',bool(i<.1 or i>64.8)) for o in D.O]
        q=M@(S@bo(pl)); mossa9(L,i,KL,piu=q,rot=R0); [setattr(o,'hide_render',bool(i<24.5 or i>42.8)) for o in L.O]
        c=CC+C-NC*1.0; L2.piega_braccio=tuple(d9(Vector((-.80,-.45,.30)).normalized())); L2.presa(v3(*c),d9(NC),d9(Vector((-.85,-.40,-.30))),3.62); allunga9(L2)
        a=math.radians(60+190*sm(fra(i,67,73.4))); w=sm(fra(i,62.4,65.6))*(1-sm(fra(i,73.6,77))); pr=P5@bo(a,3.05); out=NC*(7*(1-w))+Vector((14,-6,6))*(1-w); D2.piega_braccio=tuple(d9(Vector((.93,-.25,.28)).normalized())); D2.presa(v3(*(pr+NC*.14+out)),d9(Vector((.10,-.88,.45))),d9(Vector((.90,.12,.42)))); allunga9(D2); [setattr(o,'hide_render',bool(i<62.5 or i>76.9)) for o in D2.O]
    return dict(n=100,anim=anim,camp=10,lastra=48,mobili=go+ta+D.O+D2.O+L.O+L2.O,mar=.03,fuori_no=('mano','sifone.guarnizione','sifone.fondello','segno'))
# ---------- la tazza si pulisce con la carta: dentro, poi sul filetto ----------
PAR9=((.38,2.40),(.68,2.96),(1.08,3.24),(2.43,3.24),(2.87,2.82),(3.02,2.82),(3.04,3.30),(9.,3.30))
def nella9(V,q=.10,fondo=.42):
    V=V.copy(); y=V[:,1]; y=np.where(y<fondo+q,fondo+q*np.exp((y-fondo-q)/1.2),y); r=np.hypot(V[:,0],V[:,2]); Rm=np.interp(y,[a for a,_ in PAR9],[b for _,b in PAR9])-.04; k=np.where(y<4.7,np.where(r>Rm-.35,(Rm-.35+.35*(1-np.exp(-(r-Rm+.35)/.35)))/np.maximum(r,1e-6),1.),1.); V[:,0]*=k; V[:,2]*=k; V[:,1]=y; return V
C_CAR9=((17,27,70),(12.8,4.0,47),63,8,(13,5,47))
@ripresa
def e01_carta():
    Z=bagno_e01(C_CAR9,tub=(-30,0,40)); Z.mostra('sifone.acqua',False); fond_banco(Z,rx=16); o=carta_stropicciata(.235,4); n_=(Matrix.Rotation(math.radians(16),3,'X')@Vector((0,1,0))); m=o.data.materials[0]; k=N(m); L=k.t.links; b=k.b; col=b.inputs['Base Color']; tc=k('ShaderNodeTexCoord').outputs['Object']; nz=k('ShaderNodeTexNoise',{'Vector':tc,'Scale':6.,'Detail':5.}); so=k('ShaderNodeValue'); a_=k('ShaderNodeMath',{0:nz.outputs[0],1:so.outputs[0]},operation='ADD'); r_=k('ShaderNodeMapRange',{'Value':a_.outputs[0],'From Min':1.02,'From Max':1.16,'To Min':0.,'To Max':.80}); mx=k('ShaderNodeMix',{0:r_.outputs[0]},data_type='RGBA'); mx.inputs[6].default_value=(.90,.895,.87,1); mx.inputs[7].default_value=(.13,.105,.070,1); L.new(mx.outputs[2],col)
    pm=melma_vera().copy(); q=N(pm); v_=q.o.inputs[0].links[0].from_socket; ob=q('ShaderNodeNewGeometry').outputs['Position']; z2=q('ShaderNodeTexNoise',{'Vector':ob,'Scale':11.,'Detail':6.}); so2=q('ShaderNodeValue'); s2=q('ShaderNodeMath',{0:z2.outputs[0],1:so2.outputs[0]},operation='SUBTRACT'); g2=q('ShaderNodeMapRange',{'Value':s2.outputs[0],'From Min':0.,'From Max':.10,'To Min':0.,'To Max':.93}); tr=q('ShaderNodeBsdfTransparent'); x2=q('ShaderNodeMixShader',{0:g2.outputs[0]}); q.t.links.new(tr.outputs[0],x2.inputs[1]); q.t.links.new(v_,x2.inputs[2]); q.t.links.new(x2.outputs[0],q.o.inputs[0])
    V,F=tornio([(.001,.0395),(.16,.040),(.2445,.0395),(.3005,.0695),(.3305,.1085),(.3305,.2425),(.2865,.2865),(.2865,.3035),(.3405,.3035),(.3245,.34),(.3245,.455)],96); pa=oggetto('patina',V,F,pm); pa['nome']='melma'; pa.matrix_world=tazza_banco_M(16)
    Vb=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',Vb); Vb=Vb.reshape(-1,3).astype(float); Vc=np.c_[Vb[:,0],Vb[:,2],-Vb[:,1]]/K; TB=W9i@tazza_banco_M(16)@W0; TBi=TB.inverted(); o.matrix_world=tazza_banco_M(16); D=Mano9('right'); D.preme=dict(zb=.4,indice=(30,0,22,10),medio=(34,-2,24,11)); H=Mano9('left'); H.pz=-2.4
    ct=TB@Vector((0,2.1,0))
    def anim(f):
        e=sm(fra(f,2,14)); u=min(1,max(0,fra(f,63,77)))**1.7; a=max(0,min(f,70)-14)*.42; s_=sm(fra(f,42,48)); r=mix(1.25,2.95,s_); d=(1-e)*9+(1.5 if f<42 else mix(1.5,3.6,s_)); via=Vector((20*u,24*u,-3*u)); p=Vector((13,2.2,47.2))+n_*d; rd=Vector((r*math.cos(a),0,r*math.sin(a))); Mo=np.array(TBi@Matrix.Translation(p+rd)@Matrix.Rotation(a*1.3,4,'Y')); Vt=nella9(Vc@Mo[:3,:3].T+Mo[:3,3]); Vt=Vt+np.array(TBi.to_3x3())@np.array(list(via)); o.data.vertices.foreach_set('co',(np.c_[Vt[:,0],-Vt[:,2],Vt[:,1]]*K).astype(np.float32).ravel()); o.data.update(); so.outputs[0].default_value=.34+.27*sm(fra(f,15,50)); so2.outputs[0].default_value=.36+.42*sm(fra(f,16,44)); pa.hide_render=bool(f>45)
        c=p+rd*(.72 if f<48 else .80)+n_*(1.15-.35*s_)+via; D.piega_braccio=tuple(d9(Vector((.62,.70,-.05)).normalized())); D.presa(v3(*c),d9(Vector((-.30,-.10,.95))),d9(Vector((.55,.80,.10)))); allunga9(D); [setattr(q_,'hide_render',bool(u>.97)) for q_ in D.O+[o]]
        H.piega_braccio=tuple(d9(Vector((-.80,.28,.45)).normalized())); H.presa(v3(*ct),d9(n_),d9(Vector((-.92,0,.38))),3.62); allunga9(H)
    return dict(n=78,anim=anim,camp=10,lastra=48,mobili=[o,pa]+D.O+H.O,mar=.03,fuori_no=('mano','carta','melma'))
# ---------- il sifone tagliato a metà, con i pezzi veri. Vale per tutte le riprese che chiamano sifone_taglio (anche quelle della E05) ----------
TAG9={'corpo':(.66,.47,.19),'tazza':(.50,.33,.12),'canotto':(.52,.44,.30),'ghiera_canotto':(.80,.66,.36),'ghiera_alta':(.80,.66,.36),'ghiera_tubo':(.80,.66,.36),'tubo':(.52,.44,.30),'rosone':(.66,.54,.32)}
NOM9={'corpo':'sifone.corpo','tazza':'sifone.fondello','canotto':'canotto','ghiera_canotto':'sifone.ghiera_canotto','ghiera_alta':'sifone.ghiera_alta','ghiera_tubo':'sifone.ghiera_tubo','tubo':'sifone.tubo','rosone':'rosone','gomma_tazza':'sifone.guarnizione'}
def mezzo9(o,asse,q,mt):
    n=Vector((0,-1,0)) if asse=='z' else Vector((1,0,0)); p=v3(q,0,0) if asse=='x' else v3(0,0,q); o.data.materials.append(mt); k=len(o.data.materials)-1; bm=bmesh.new(); bm.from_mesh(o.data); g=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-6,plane_co=p,plane_no=n,clear_outer=True); ed=[e for e in g['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]; r=bmesh.ops.triangle_fill(bm,use_beauty=True,use_dissolve=False,edges=ed,normal=n)
    for f in [x for x in r['geom'] if isinstance(x,bmesh.types.BMFace)]:
        f.material_index=k; f.smooth=False
        if f.normal.dot(n)<0: f.normal_flip()
    [setattr(e,'smooth',False) for e in ed if e.is_valid]; bm.to_mesh(o.data); bm.free(); o.data.update(); return o
def pezzi_mezzi9(asse,chi):
    O=SV9['sifone01'](SV9['mats01'](),26.,0.,False,False); bpy.context.view_layer.update(); Q=W0@MS9@W9i; de=mat('sif_dentro9',c=(.60,.61,.62),m=.6,r=.34)[0]; go=mat('gomma_t9',c=(.028,.028,.030),r=.6)[0]; R_={}
    for k,o in O.items():
        [bpy.data.objects.remove(c) for c in list(o.children)]
        if k not in chi: bpy.data.objects.remove(o); continue
        o.data.transform(Q@o.matrix_world); o.matrix_world=Matrix.Identity(4); g=k.startswith('gomma'); o.data.materials.clear(); o.data.materials.append(go if g else de); mezzo9(o,asse,26. if asse=='z' else 0.,go if g else mat('tag9_'+k,c=TAG9[k],r=.55)[0]); o['nome']=NOM9.get(k,k); R_[k]=o
    return R_
class Cumulo9(Cumulo):
    def z(s,x,y): r=math.hypot(x,y); z=Cumulo.z(s,x,y); return min(z,4.258+max(0.,.332-r)) if r>.284 else z
class Strato9(Strato):
    def __init__(s,*a,giro=0.,**k):
        s.libero=k.pop('libero',.172); super().__init__(*a,**k); s.Rz=np.interp(s.Z,(4.50,4.53),(.2945,.3205))[:,None]; s.T=np.minimum(s.T,s.Rz-s.libero); s.posa(1.); [setattr(o,'matrix_world',Matrix.Translation((s.cx,s.cy,0))@Matrix.Rotation(giro,4,'Z')@Matrix.Translation((-s.cx,-s.cy,0))) for o in s.O]
    def posa(s,k):
        if not hasattr(s,'Rz'): return
        k=np.broadcast_to(np.asarray(k,float) if np.ndim(k)==2 else np.broadcast_to(np.asarray(k,float),(s.nz+1,))[:,None],s.T.shape); T=s.T*k-.007*np.clip(1-k/.12,0,1); r=s.Rz-T; X=s.cx+r*np.cos(s.A)[None,:]; Y=s.cy+r*np.sin(s.A)[None,:]; C=np.stack([X,Y,np.repeat(s.Z[:,None],s.nt+1,1)],2).reshape(-1,3).astype(np.float32); s.o.data.vertices.foreach_set('co',C.ravel()); s.o.data.update()
        for o,j,v in zip(s.lati,(0,s.nt),(1,-1)): a=np.stack([s.cx+v*(s.Rz[:,0]-np.minimum(0,T[:,j])),np.full(s.nz+1,s.cy-.0015),s.Z],1); b=np.stack([s.cx+v*(s.Rz[:,0]-T[:,j]),np.full(s.nz+1,s.cy-.0015),s.Z],1); o.data.vertices.foreach_set('co',np.r_[a,b].astype(np.float32).ravel()); o.data.update()
        [setattr(o,'hide_render',bool(k.max()<.03)) for o in s.O]
    posa2=posa
def sifone_taglio(Z,melma=1.0,liv=5.155,fondello=True,x=0.0,y=-2.6):
    from types import SimpleNamespace; S=SimpleNamespace(); Z and [Z.mostra(i,False) for i in ('sifone.corpo','sifone.fondello','sifone.canotto','sifone.ghiera_canotto','sifone.guarnizione','sifone.acqua','sifone.morchia','sifone.morchia_corpo') if i in Z.O]
    P=pezzi_mezzi9('z',('corpo','canotto','ghiera_canotto','gomma_canotto')+(('tazza','gomma_tazza') if fondello else ())); S.P=P; S.can,S.ghi,S.cor,S.fon,S.gua=P['canotto'],P['ghiera_canotto'],P['corpo'],P.get('tazza'),P.get('gomma_tazza'); S.mel=[]
    if melma>0:
        S.str=Strato9(R=.3205,za=4.352,zb=5.11,sp=.098*melma,seme=5,cx=x,cy=y,nz=68); S.mel+=S.str.O; H=[]
        if fondello: S.cum=Cumulo9(R=.327,z0=4.0605,h=.10+.185*melma,seme=3,cx=x,cy=y,crat=.13*melma,rc=.150,spigolo=.05); S.mel+=S.cum.O; H=[ricciolo((x+a,y+.004,S.cum.z(a,0)-.015),(b,.15,.6),.20+.12*abs(a),i,pav=None) for i,(a,b) in enumerate(((-.25,.4),(-.20,-.2),(.19,.3),(.23,-.4),(.27,.1)))] if melma>.6 else []
        H+=[ricciolo((x+s_*.27,y+.01,z_),(-s_*.7,.1,-.5),.20,20+i) for i,(s_,z_) in enumerate(((1,4.86),(-1,4.95),(1,4.66),(-1,4.60)))] if melma>.6 else []
        if H: S.cap=capelli(H); S.mel.append(S.cap)
    if liv:
        S.am=acqua_tagliata_l(); a=mezzo_tornio('acqua_s',([(0.,4.0605),(.2440,4.0605),(.3005,4.0905),(.3310,4.131),(.3310,4.261),(.2870,4.305),(.2870,4.321),(.2890,4.323),(.2890,4.351)] if fondello else [(0.,4.352),(.2890,4.352)])+[(.2950,4.353),(.2950,4.502),(.3210,4.530),(.3210,liv),(.1607,liv),(.1607,4.279),(.1443,4.279),(.1443,liv),(0.,liv)],S.am,S.am,48); a.location=(x,y+.006,0); a['nome']='acqua'; S.acq=a
        bm=bmesh.new(); bm.from_mesh(a.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.delete(bm,geom=[q for q in bm.faces if not(q.normal.y<-.9 or q.normal.z>.75)],context='FACES'); bm.to_mesh(a.data); bm.free()
    return S
class Scovolo9:
    def __init__(s,L=8.0,r=1.35,n=1700,seme=3,lungo=34.):
        rg=np.random.default_rng(seme); s.L,s.n,s.lungo=L,n,lungo; s.u=np.sort(rg.uniform(.15,L,n)); s.th=s.u*2*math.pi/.62+rg.normal(0,.22,n)+math.pi*(np.arange(n)%2); s.r=r*np.clip(np.minimum(s.u/1.3,(L+.25-s.u)/.6),.25,1)**.6*(1+rg.normal(0,.05,n)); s.sb=rg.normal(0,.10,n); k=3
        se=mat('setole9',c=(.62,.66,.70),r=.45,sss=.1)[0]; fi=mat('filo_s9',c=(.55,.56,.58),m=1.,r=.32)[0]; F=[(i*9+a*3+b,i*9+a*3+(b+1)%3,i*9+(a+1)*3+(b+1)%3,i*9+(a+1)*3+b) for i in range(n) for a in range(2) for b in range(3)]; s.o=oggetto('scovolino',[(0,0,0)]*(n*9),F,se,False); s.o['nome']='scovolino'; s.m,s.q=150,8
        s.f=[oggetto('scovolino',[(0,0,0)]*(s.m*s.q),[(i*s.q+j,i*s.q+(j+1)%s.q,(i+1)*s.q+(j+1)%s.q,(i+1)*s.q+j) for i in range(s.m-1) for j in range(s.q)]+[tuple(range(s.q)),tuple((s.m-1)*s.q+j for j in range(s.q))],fi) for _ in range(2)]; [o.__setitem__('nome','scovolino') for o in s.f]; s.O=[s.o]+s.f
    def posa(s,P,giro,libero=None):
        P=np.array(P,float); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; g=np.linspace(0,min(l[-1],s.lungo),s.m); C=np.stack([np.interp(g,l,P[:,k]) for k in range(3)],1)
        for _ in range(4): C[1:-1]=(C[:-2]+2*C[1:-1]+C[2:])/4
        T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N_=np.zeros_like(T); v=np.cross(T[0],(.31,.2,.93)); N_[0]=v/np.linalg.norm(v)
        for i in range(1,s.m): v=N_[i-1]-T[i]*(N_[i-1]@T[i]); N_[i]=v/np.linalg.norm(v)
        B=np.cross(T,N_); a=np.linspace(0,2*math.pi,s.q,endpoint=False)
        for k,o in enumerate(s.f):
            w=g*2*math.pi/.75+math.pi*k+giro; c=C+.075*(np.cos(w)[:,None]*N_+np.sin(w)[:,None]*B); V=(c[:,None]+.085*(np.cos(a)[None,:,None]*N_[:,None]+np.sin(a)[None,:,None]*B[:,None])).reshape(-1,3); o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); o.data.update()
        i=lambda M: np.stack([np.interp(s.u,g,M[:,k]) for k in range(3)],1); c,t,n_,b=i(C),i(T),i(N_),i(B); th=s.th+giro; d=np.cos(th)[:,None]*n_+np.sin(th)[:,None]*b; d+=t*s.sb[:,None]; r=s.r.copy()
        if libero is not None:
            q=np.linspace(.12,1,12); ok=np.stack([libero(c+d*(s.r*x)[:,None]) for x in q],1); fin=np.where(ok.all(1),1.,q[np.maximum(0,np.argmin(ok,1)-1)]*(ok[:,0])); r=np.maximum(.10,s.r*np.where(ok.all(1),1.,fin))
        pi=np.sqrt(np.maximum(0,s.r**2-r**2))*.55; P0=c+d*.06; P1=c+d*(r*.62)[:,None]+t*(pi*.25)[:,None]; P2=c+d*(r*.97)[:,None]+t*pi[:,None]; e=np.cross(d,t); e/=np.linalg.norm(e,axis=1)[:,None]+1e-9; h=np.cross(d,e); V=[]
        for p,w in ((P0,.020),(P1,.017),(P2,.011)):
            for x in range(3): V.append(p+w*(math.cos(2.0944*x)*e+math.sin(2.0944*x)*h))
        V=np.stack(V,1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def libero9(X,sporco=None):
    ro=np.hypot(X[:,0],X[:,2]-26); y=X[:,1]; ou=np.hypot(X[:,0],y-53); pa=np.where(y>45.25,3.19,2.93); return (y<43.35)|((ro>1.64)&(ro<pa)&(y<54.9))|((ro<1.41)&(y>42.8))|((ou<1.42)&(X[:,2]<23.4)&(X[:,2]>-6))|((y<43.6)&(ro<2.93)&(ro>1.64))
def curva9(P,n=60,r=.0):
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); return np.array([.5*((2*Q[i])+(Q[i+1]-Q[i-1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(3*Q[i]-Q[i-1]-3*Q[i+1]+Q[i+2])*t**3) for i in range(1,len(Q)-2) for t in np.linspace(0,1,n,endpoint=False)]+[P[-1]])
def cadono9(n,seme,x,y,z,t0,dt):
    rg=np.random.default_rng(seme); L=[]
    for i in range(n): o=zolla(.026+.020*(i%4),.020+.012*(i%3),.022+.016*(i%4),i+seme*10,peli=1 if i%5==0 else 0,sudd=4); L.append((o,rg.uniform(*x),rg.uniform(*y),rg.uniform(*z),t0+i*dt+rg.uniform(-.8,.8)))
    return L
def posa_cadono9(L,f,giu=16.):
    for i,(o,x,y,z,t0) in enumerate(L):
        u=(f-t0)/24.; yy=y-490*u*u if u>0 else y; v=not(0<=u and yy>giu); o.hide_render=v; [setattr(c,'hide_render',v) for c in o.children]; o.location=v3(x,yy,z+1.5*max(0,u)); o.rotation_quaternion=Matrix.Rotation(u*(3+i%5)*2,3,Vector((1,.3*(i%3),.6))).to_quaternion()
@ripresa
def e01_dentro():
    Z=bagno_e01(((9,49.5,80),(0,48.6,24),58,9,(0,48,27))); S=sifone_taglio(Z,1.0); m,_=mat('part_l',c=(.93,.96,.96),r=.3); me=bpy.data.meshes.new('pl'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); rg=np.random.default_rng(4); O=[]; W=curva9([(0,60,0),(0,50,0),(0,44,0),(.35,42.45,0),(1.55,42.35,0),(2.15,43.6,0),(2.05,46,0),(2.0,49,0),(1.98,51.2,.1),(1.7,51.45,1.4),(.6,51.6,2.8)],30); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(W,axis=0),axis=1))]
    for i in range(22): o=bpy.data.objects.new('particella',me); r=rg.uniform(.0055,.0085); o.scale=(r,r*.8,r); bpy.context.scene.collection.objects.link(o); O.append((o,(i+rg.uniform(-.3,.3))/22,rg.uniform(-.8,.8),1 if i%2 else -1))
    def anim(f):
        for o,s0,l,la in O: q=(s0+f/110.)%1*L[-1]; x,y,z=[np.interp(q,L,W[:,k]) for k in range(3)]; o.location=v3((x+l*(.9 if q<17 else .32))*la,y,26.12-z); o['nome']='acqua'
    return dict(n=60,anim=anim,camp=8,lastra=24,mobili=[q[0] for q in O],mar=.02)
@ripresa
def e01_scovolo():
    Z=bagno_e01(((9,45.5,82),(0,45.6,24),58,9,(0,47,27)),tub=TUB); S=sifone_taglio(Z,1.0,liv=0,fondello=False); B=Scovolo9(); G=cadono9(26,4,(-2.4,2.4),(43.2,43.6),(24.6,27.),12,2.6); A=S.str.A; H_=S.str.Z*10
    PS=[(6,14,6,1),(16,23,52,2),(25,32,128,3),(34,42,174,4)]
    def stato(i):
        an=[(0,6),(14,6),(16,52),(23,52),(25,128),(32,128),(34,174),(42,174),(80,174)]; ph=float(np.interp(i,[a for a,_ in an],[sm(0)*0+b for _,b in an])); yt=[(0,34.),(2,34.),(6,44.2)]
        for a,b,_,_ in PS: yt+=[(a,44.2),((a+b)/2,54.3),(b,44.2)]
        yt+=[(46,40.5),(48,41.8),(55,57.5),(62,42.0),(64,40.5),(71,24.),(80,24.)]; a,b=next((p,q) for p,q in zip(yt,yt[1:]) if p[0]<=i<=q[0]); y=a[1]+(b[1]-a[1])*sm((i-a[0])/max(1e-6,b[0]-a[0])); return math.radians(ph),2.42*(1-sm(fra(i,42.5,47))),y
    def anim(f):
        i=f/1.25; ph,ro,y=stato(i); x,z=ro*math.cos(ph),26-ro*math.sin(ph); B.posa([(x,y,z),(x,y-4,z),(x,min(y-9,41.),z),(x*.7+.3,min(y-16,33.),26.4+(z-26)*.6),(x*.3+1.2,min(y-28,20.),28.)] if ro>.05 else [(x,y,z),(x,y-6,z),(x,y-14,z+.1),(.6,y-24,26.5),(1.2,y-36,28.)],i*.9,libero9)
        Ka=np.ones((len(H_),len(A)))*(1-sm(fra(i,39,43)))
        for a,b,g,_ in PS:
            t=np.clip((i-a)/(b-a),0,1); lar=np.exp(-((np.degrees(A)-g)/36.)**4)[None,:]; su=np.clip((i-(a+(b-a)*.5*np.clip((H_-44.2)/10.1,0,1)))/3.2,0,1)[:,None]; Ka*=1-su*lar
        S.str.posa2(Ka); S.cap.hide_render=bool(i>27); posa_cadono9(G,f)
    return dict(n=91,anim=anim,camp=8,lastra=24,mobili=B.O+S.str.O+[S.cap]+[g[0] for g in G]+[c for g in G for c in g[0].children],mar=.03)
class Letto9:
    def __init__(s,z0=22.9,z1=5.,R=1.445,sp=.72,seme=6,nz=90,nt=26):
        s.Zz=np.linspace(z0,z1,nz+1); s.A=np.radians(np.linspace(-90,-200,nt+1)); s.R=R; T=np.zeros((nz+1,nt+1))
        for i,z in enumerate(s.Zz):
            en=sm(fra(z,z1+.1,z1+3.8))*sm(fra(z0-z,-.05,.9)); su=min(1.,max(.02,en*(.70+.50*rum(z*.55+seme,2.1,seme,3)+.18*rum(z*2.1,seme,.7,3))))
            for j,a in enumerate(s.A): T[i,j]=-.05 if j/nt>=su else max(.006,sp*en**.7*(.80+.20*math.cos(z*.7))*max(0,1-(j/nt)/su)**.75*(1+.45*rum(z*.35+seme,math.cos(a)*1.6,math.sin(a)*1.6,4)+.20*rum(z*1.3,math.cos(a)*5+seme,math.sin(a)*5,3)))
        s.T=np.minimum(T,1.15); na=nt+1; s.nz,s.nt=nz,nt; m=melma_vera(); s.o=nm(oggetto('melma_u',[(0,0,0)]*((nz+1)*na),[(i*na+j,i*na+j+1,(i+1)*na+j+1,(i+1)*na+j) for i in range(nz) for j in range(nt)],m),'melma'); s.t=nm(oggetto('melma_t',[(0,0,0)]*(2*(nz+1)),[(i,i+1,nz+2+i,nz+1+i) for i in range(nz)],m,False),'melma'); s.O=[s.o,s.t]; s.posa(np.ones(nz+1))
    def posa(s,k):
        k=np.asarray(k,float)[:,None]; T=s.T*k-.09*np.clip(1-k/.10,0,1); r=s.R-T; X=r*np.cos(s.A)[None,:]; Y=53+r*np.sin(s.A)[None,:]; Q=np.stack([X-.004,Y,np.repeat(s.Zz[:,None],s.nt+1,1)],2).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[Q[:,0],-Q[:,2],Q[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
        a=np.stack([np.full(s.nz+1,.012),np.full(s.nz+1,53-s.R),s.Zz],1); b=np.stack([np.full(s.nz+1,.012),53-s.R+np.maximum(T[:,0],-.002),s.Zz],1); Q=np.r_[a,b]; s.t.data.vertices.foreach_set('co',(np.c_[Q[:,0],-Q[:,2],Q[:,1]]*K).astype(np.float32).ravel()); s.t.data.update()
C_LAT9=((88,57,17),(0,50.4,18.2),96,10,(0,51,21))
@ripresa
def e01_lato():
    Z=bagno_e01(C_LAT9); [Z.mostra(i,False) for i in Z.O if i.startswith(('sifone','arresto_f','flex_f','presa_f'))]; [Z.mostra(i,False) for i in ('piletta.codolo',)]; S=pezzi_mezzi9('x',('corpo','canotto','ghiera_canotto','gomma_canotto','ghiera_alta','gomma_su','gomma_tubo','ghiera_tubo','tubo','rosone')); torcia_luce((70,66,40),(0,51,18),30); U=Letto9(); B=Scovolo9(L=6.5,r=1.4); G=cadono9(20,7,(-1.4,.3),(50.9,51.5),(22.7,23.9),14*1.25,1.15)
    zu=23.55; PA=curva9([(0,-20,25.5),(0,20,25.2),(0,38,24.4),(0,46,zu),(0,49.6,zu),(0,51.6,23.2),(0,52.75,22.0),(0,53.0,20.0),(0,53.0,14.),(0,53.,4.)],24); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PA,axis=0),axis=1))]; l0=float(np.interp(43.,PA[:200,1],l[:200])); lz=lambda z: float(np.interp(-z,-PA[-80:,2],l[-80:])); TT=[(0,l0-7),(1,l0-7),(6,l0+7.5),(14,lz(8.0)),(22,l0+5.0),(30,lz(6.5)),(38,l0+2.0),(44,l0-9.)]
    def anim(f):
        i=f/1.25; a,b=next((p,q) for p,q in zip(TT,TT[1:]) if p[0]<=min(i,43.99)<=q[0]); s_=a[1]+(b[1]-a[1])*sm((min(i,43.99)-a[0])/(b[0]-a[0])); g=np.linspace(s_,max(0,s_-34),90); B.posa(np.stack([np.interp(g,l,PA[:,k]) for k in range(3)],1),i*1.1,libero9); zp=float(np.interp(s_,l,PA[:,2]))
        k=np.ones(len(U.Zz)) if i<14 else np.clip((U.Zz-zp+1.2)/2.2,0,1) if i<22 else np.zeros(len(U.Zz)); k=np.where(U.Zz<8.3,np.maximum(k,.55 if i<30 else (.55*np.clip((U.Zz-zp+1.)/2,0,1) if i<38 else 0.)),k); U.posa(k); posa_cadono9(G,f,30.)
    return dict(n=56,anim=anim,camp=10,lastra=44,mobili=B.O+U.O+[g[0] for g in G]+[c for g in G for c in g[0].children],mar=.03)
# ---------- la prova: il tappo si apre con un dito, e resta alto un centimetro ----------
@ripresa
def e01_mulinello():
    Z=bagno_e01(C_ALTO); w=specchio1(Z,.36); bo=Bolle(w); spi=Spirali(w); Z.mostra('piletta.tappo'); Z.mostra('piletta.capelli',False); D=Mano9('right'); D.preme=dict(zb=.4,indice=(26,0,14,8),piano=(0,1,0)); vd=(.40,.86,.30); p0=(.6,73.45,26.6)
    KP=[P9(0,p0,(-.45,.1,1),vd,0,1.,(38,115,48)),P9(3.6,p0,(-.45,.1,1),vd,0,1.,(38,115,48)),P9(9,(30,97,36),(-.45,.1,1),vd,0,1.,(60,118,60)),P9(12,(56,116,44),(-.45,.1,1),vd,0,1.,(90,130,60))]
    def anim(f):
        i=f/1.25; pr=sm(fra(i,.4,2.2)); mo=sm(fra(i,2.6,4.4)); Z.muovi('piletta.tappo',su=(0,-1.0-.2*pr*(1-mo)+mo,0)); mossa9(D,i,KP,piu=(0,-.2*pr*(1-mo)+mo*(1-sm(fra(i,4,5))),0)); [setattr(o,'hide_render',bool(i>11.8)) for o in D.O]
        k=fra(min(100,max(8,f)),8,100); y=79.3-6.75*k**1.12; vo=.97*sm(fra(f,13,32)); w.posa(y,f,vort=vo,fondo=max(min(74.8,y-.04),y-2.6),r0=2.4+.5*k,mare=.06*(1-k)); bo.posa(f); spi.posa(f,.97*sm(fra(f,16,34))*min(1.,max(0.,(y-74.4)/1.2)))
        for o in bo.o:
            if y<75.2 and math.hypot(o.location.x/K,-o.location.y/K-26)<3.15: o.hide_render=True
    return dict(n=MUL,anim=anim,camp=10,lastra=52,mobili=Z.oggetti('piletta.tappo')+[w.o]+list(bo.o)+list(spi.o)+D.O,mar=.03,fuori_no=('mano',))
