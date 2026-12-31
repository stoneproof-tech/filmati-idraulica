


exec(compile(open('/home/claude/corso/lezioni/O04/mani18.py').read(),'mani18.py','exec'),globals())
ALTRE27=('mano_generale','mano_lavatrice_manopola','mano_lavabo_finisce','e11_cerca','e11_riga','e11_fuga','e11_mattonella','e11_richiudi')
FAL27=('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal')
def c27(i,a,b): return sm(fra1(i,a,b))
def base27(a,b): a=np.array(a,float); a=a/np.linalg.norm(a); b=np.array(b,float); b=b-a*(b@a); b=b/np.linalg.norm(b); return np.c_[a,b,np.cross(a,b)]
def dir27(v): return np.array(dir2(Vector(v).normalized()))
def giray27(g): return Matrix.Rotation(math.radians(g),3,'Y')
def giraz27(g): return Matrix.Rotation(math.radians(g),3,'Z')
class Base27:
    def _scrivi(s,R,q,c,p,b,cm,nascondi):
        Q=np.array(q.to_matrix()); T=np.eye(4); T[:3,:3]=Q*K; T[:3,3]=np.array(v3(*p),float)-Q@np.array(c,float)*K; s.H.piega_braccio=tuple(dir2(b.normalized())); s.H.scrivi(R,T); allunga2(s.H,cm); s.H.mo.hide_render=bool(nascondi)
    def metti(s,A,via=(0,0,0),cm=60.,apre=0.,nascondi=False): s.fra(A,A,0.,via=via,cm=cm,apre=apre,nascondi=nascondi)
    def via(s): s.H.mo.hide_render=True
class Dito27(Base27):
    def __init__(s,lato='right',pieghe=(6,18,12),altre=(64,84,50),pol=(18,34,34,42,8)):
        s.H=mano_sb(lato); s.O=s.H.O; S=s.S=s.H.S; z=1. if s.H.dx else -1.; k='index-finger-phalanx-distal'; R={f+x:rot4('x',-g) for f in DITA for x,g in zip(FAL27,pieghe if f=='index-finger' else altre)}; R.update({'thumb-metacarpal':rot4('y',pol[0]*z)@rot4('x',-pol[1])@rot4('z',pol[4]*z),'thumb-phalanx-proximal':rot4('x',-pol[2]),'thumb-phalanx-distal':rot4('x',-pol[3])}); s.R=R
        j=lambda x: S.nomi.index('index-finger'+x); M=S.posa(R); a,b=M[j('-phalanx-distal')][:3,3]*100,M[j('-tip')][:3,3]*100; t=(b-a)/np.linalg.norm(b-a); v=S.posa({**R,k:R[k]@rot4('x',-12)})[j('-tip')][:3,3]*100-b; v-=t*(v@t); v/=np.linalg.norm(v)
        P=S.pelle(M)*100; q=np.isin(np.array(S.nomi)[S.J[np.arange(len(P)),S.W.argmax(1)]],[k,'index-finger-tip']); P=P[q]-b; y=P@t; s.b,s.t,s.v=b,t,v; s.r=float((P[np.abs(y+.55)<.35]@v).max())+.09; s.rt=float(y.max())+.09
    def stato(s,p,dito,preme,braccio,punta=False): Q=base27(dir27(dito),dir27(preme))@base27(s.t,s.v).T; return dict(Q=Matrix(Q.tolist()).to_quaternion(),c=(s.b+s.t*s.rt) if punta else s.b-s.t*.55+s.v*s.r,p=Vector(p),b=Vector(braccio).normalized())
    def fra(s,A,B,e,arco=(0,0,0),via=(0,0,0),cm=60.,apre=0.,nascondi=False): s._scrivi(s.R,A['Q'].slerp(B['Q'],e) if e>0 else A['Q'],A['c']*(1-e)+B['c']*e,A['p'].lerp(B['p'],e)+Vector(arco)*math.sin(math.pi*e)+Vector(via),A['b'].lerp(B['b'],e),cm,nascondi)
class Due27(Pizzico18,Base27):
    metti=Base27.metti
    def __init__(s,lato):
        super().__init__(lato); import json as _j
        try: P=_j.load(open('/home/claude/corso/lezioni/A02/pizzichi27.json'))
        except Exception: P={}
        for k,(x,y) in P.items():
            l,r=k.split(':'); r=float(r)
            if l==lato: s._p[round(r,2)]=np.array(x); s._p[round(r+.55,2)]=np.array(y)
    def presa(s,p,asse,polso,r,braccio,apre=0.): return dict(p=Vector(p),a=Vector(asse),w=Vector(polso),r=r,b=Vector(braccio).normalized(),ap=apre)
    def _g(s,r,ap):
        k=(round(r,2),round(ap,3)); s._c=getattr(s,'_c',{})
        if k not in s._c: g=s.pizzico(r); g=g*(1-ap)+s.pizzico(r+.55,g)*ap if ap>0 else g; R,c,u=s.due(g)[:3]; w=s.S.posa(R)[s.S.nomi.index('wrist')][:3,3]*100-c; s._c[k]=(g,base27(u,w))
        return s._c[k]
    def fra(s,A,B,e,arco=(0,0,0),via=(0,0,0),cm=60.,apre=0.,nascondi=False):
        L=[]
        for X in (A,B): g,L0=s._g(X['r'],max(X['ap'],apre)); L.append((g,Matrix((base27(dir27(X['a']),dir27(X['w']))@L0.T).tolist()).to_quaternion()))
        g=L[0][0]*(1-e)+L[1][0]*e; R,c=s.due(g)[:2]; Dita5_metti27(s,R,c,L[0][1].slerp(L[1][1],e) if e>0 else L[0][1],A['p'].lerp(B['p'],e)+Vector(arco)*math.sin(math.pi*e)+Vector(via),A['b'].lerp(B['b'],e),cm,nascondi)
def Dita5_metti27(s,R,c,q,p,b,cm,nascondi): Base27._scrivi(s,R,q,c,p,b,cm,nascondi)
# ---------- le leve del quadro, con il dito
def cima27(Q,i,k,sotto=False,z=1.10):
    P=Vector(in_cm(Q.L[i][1])); return P+Matrix.Rotation(math.radians(38-76*k),3,'X')@Vector((0,-.21 if sotto else .21,z))
class Leva27:
    GIU=dict(dito=(-.90,-.17,-.40),preme=(0,-1,-.08),braccio=(.80,-.36,.48),via=(15.,-9.,10.)); SU=dict(dito=(-.16,.84,-.52),preme=(0,-.52,-.84),braccio=(.42,-.74,.52),via=(9.,-17.,9.))
    def __init__(s,Q,lato='right'): s.Q=Q; s.D=Dito27(lato); s.O=s.D.O; s.z=1. if lato=='right' else -1.
    def stato(s,i,k,su=False): G=s.SU if su else s.GIU; m=lambda v: (v[0]*s.z,v[1],v[2]); return s.D.stato(cima27(s.Q,i,k,su)+Vector((0,0,.10)),m(G['dito']),m(G['preme']),m(G['braccio']),punta=su)
    def posa(s,i,k,lontano=0.,su=False,cm=60.): G=s.SU if su else s.GIU; v=G['via']; s.D.metti(s.stato(i,k,su),via=Vector((v[0]*s.z,v[1],v[2]))*lontano+Vector((0,.5*(-1 if su else 1),.35))*min(1.,lontano*8),cm=cm,nascondi=lontano>.985)
def abbassa27(Q,i,H,T,f):
    a0,a1,g0,g1,l0,l1=T; j=f/1.25; k=1-c27(j,g0,g1); Q.leva(i,k); H.posa(i,k,1-c27(j,a0,a1)+c27(j,l0,l1))
@ripresa
def a02_stacca():
    muro_q(C2Q,1.35); Q=Quadro(); H=Leva27(Q); return dict(n=34,anim=lambda f: abbassa27(Q,4,H,(2.2,7.2,7.4,14.2,16.,24.),f),camp=10,lastra=72,mobili=[Q.L[4][3]]+H.O,mar=.03,fuori_no=('mano','inter_boiler'),mio=dict(Q=Q,H=H))
# ---------- il fermo, il lucchetto con la sua chiave, il cartello: le mani li mettono uno per uno
class Ferma27:
    S0,Q0=2.25,1.65
    def __init__(s,Q,i,B,T,sinistra=False,cartello=True,nomi=False):
        s.Q,s.B,s.T=Q,B,T; s.p=p=Vector(B.p); s.D=Due27('right'); s.S=Due27('left') if sinistra else None; s.cart=cartello; c=B.G[1][0]
        s.corpo=[o for o in B.G[1][1] if not o.material_slots[0].material.name.startswith('acc')]; ac=next(o for o in B.G[1][1] if o not in s.corpo).data.materials[0]; g=cil('gamba27',[(.001,0),(.265,0),(.265,2.3),(.001,2.3)],ac,20); g['nome']='lucchetto'; s._figlio(g,c,Matrix.Translation((-.95,-4.7,0))@W0.inverted()); s.gamba=g
        ni=mat('chiave27',c=(.66,.66,.67),m=1.,r=.24)[0]; a=cil('chiave_a27',[(.36,-.10),(.92,-.10),(.97,-.05),(.97,.05),(.92,.10),(.36,.10)],ni,40,True); b=scatola('chiave_b27',(0,0,0),(.40*K,.17*K,2.5*K),ni,.004); t=scatola('chiave_c27',(0,0,0),(.62*K,.19*K,.50*K),ni,.004); s._figlio(a,c,Matrix.Translation((0,-6.78,0))@Matrix.Rotation(math.pi/2,4,'X')@W0.inverted()); s._figlio(b,c,Matrix.Translation((0,-4.85,0))@W0.inverted()); s._figlio(t,c,Matrix.Translation((0,-5.70,0))@W0.inverted()); s.chiave=[a,b,t]; [o.__setitem__('nome','chiave_q' if nomi else 'lucchetto') for o in s.chiave]
        s.K0={o:o.matrix_basis.copy() for o in s.corpo+s.chiave}; ro=max(B.G[0][1],key=lambda o: min(v.co.y for v in o.data.vertices)); s.ro,s.R0=ro,ro.matrix_basis.copy(); nomi and ro.__setitem__('nome','rotella_q'); s.O=B.oggetti+[g]+s.chiave+s.D.O+(s.S.O if s.S else [])
        if not cartello: [setattr(o,'hide_render',True) for o in B.G[2][1]]
    def _figlio(s,o,c,M): o.parent=c; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=M

    def fermo(s,off): s.B.G[0][0].matrix_basis=W0@Matrix.Translation(s.p+Vector(OB18[0])+Vector(off))
    def rotella(s,g): s.ro.matrix_basis=Matrix.Translation((0,0,.12))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Translation((0,0,-.12))@s.R0
    def lucch(s,a,la,off,q,ps=0.,tira=0.,via=(0,0,0)):
        M=Matrix.Translation(s.p+Vector(OB18[1])+Vector((-la,-.95,0))+Vector(off))@Matrix.Rotation(math.radians(a),4,'Z')@Matrix.Translation((0,.95,0)); s.ML=M; s.B.G[1][0].matrix_basis=W0@M
        for o in s.corpo: o.matrix_basis=Matrix.Translation((0,-q,0))@s.K0[o]
        for o in s.chiave: o.matrix_basis=Matrix.Translation(Vector((0,-q-tira,0))+(M.to_3x3().inverted()@Vector(via)))@Matrix.Rotation(math.radians(ps),4,'Y')@s.K0[o]
    def cartello(s,off): s.B.G[2][0].matrix_world=Matrix.Translation(v3(*(s.p+Vector(OB18[2])+Vector(off))))

    def pr_fermo(s,off,lato=1.,apre=0.): return s.D.presa(s.p+Vector((0,-.62,1.60))+Vector(off),(lato,0,0),(0,-.90,.44),1.55,(.46*lato,-.72,.52) if lato>0 else (.16,-.80,.58),apre)
    def pr_rotella(s,fi,su=0.,apre=0.): return s.D.presa(s.p+Vector((0,.86+su,1.56)),giray27(fi)@Vector((0,0,-1)),(.55,.80,.25),.60,(.80,-.05,.60),apre)
    def pr_lucch(s,q,apre=0.): a=s.ML.to_euler('XYZ').z/(math.pi/2); return s.D.presa(s.ML@Vector((.30,-3.72-q,0)),(0,0,-1),Vector((1,-.05,0)).lerp(Vector((.72,.66,0)),a),.72,Vector((.84,-.16,.52)).lerp(Vector((.74,.28,.61)),a),apre)
    def pr_chiave(s,q,ps,tira,via=(0,0,0),apre=0.): return s.D.presa(s.ML@Vector((.18,-7.05-q-tira,0))+Vector(via),giray27(ps)@Vector((0,0,-1)),giray27(ps*.6)@Vector((.92,-.38,0)),.13,(.80,-.40,.46),apre)
    def pr_cart(s,off,apre=0.): return s.D.presa(s.p+Vector(OB18[2])+Vector((4.35,1.0,0))+Vector(off),(0,0,-1),(.95,-.30,0),.11,(.80,-.42,.44),apre)
    def anim(s,i):
        T=s.T; D=s.D; g=1. if s.S is None else -1.; a0,a1,a2=T['fe']; RO=T['ro']; r0,r1=T['rv']; FF=Vector((9.*g,-19.,15.)); FL=Vector((17.,-11.,17.)); FC=Vector((15.,-17.,15.))
        u,v=c27(i,a0,a1),c27(i,a1,a2); off=FF*(1-u)+Vector((0,-.10,4.6))*(1-v); gi=0.
        if T.get('pr'): c0,c1=T['pr']; gi=.20*abs(math.sin(2*math.pi*fra1(i,c0,c1)))
        s.fermo(off+Vector((0,gi,0))); [setattr(o,'hide_render',i<=a0) for o in s.B.G[0][1]]

        n=0.; fi=25.; ap=0.; su=0.
        for j,(x,y) in enumerate(RO):
            e=c27(i,x,y); n+=e
            if x<=i<=y: fi=25-50*e
            elif i>y:
                fi=-25.
                if j+1<len(RO) and i<RO[j+1][0]: z=fra1(i,y,RO[j+1][0]); fi=-25+50*sm(min(1.,max(0.,(z-.15)/.7))); ap=math.sin(math.pi*z)**.6; su=.5*ap
        s.rotella(-50*n)
        if s.S is not None:
            l0,l1=T['ls']; w=c27(i,l0,l1); s.S.metti(s.pr_fermo(off+Vector((0,gi,0)),-1.,min(1.,w*5)),via=Vector((-10,-20,13))*w,nascondi=i<=a0 or w>.985)
        l=T.get('lu'); mano=None
        if i<r1 or not l:
            if s.S is None and i<=a2: mano=lambda: D.metti(s.pr_fermo(off),nascondi=i<=a0)
            elif s.S is None and i<RO[0][0]: e=c27(i,a2,RO[0][0]); mano=lambda: D.fra(s.pr_fermo(off),s.pr_rotella(25.),e,arco=(3.4,1.6,3.2),apre=math.sin(math.pi*e)**.7)
            elif i<RO[0][0]: e=c27(i,T['rd'],RO[0][0]); mano=lambda: D.metti(s.pr_rotella(25.,0.,1-c27(e,.75,1.)),via=Vector((13,8,13))*(1-e),nascondi=e<.015)
            else: e=c27(i,r0,r1); mano=lambda: D.metti(s.pr_rotella(fi,su,max(ap,min(1.,e*5))),via=Vector((15,-6,15))*e+Vector((0,2.0,0))*min(1.,e*5),nascondi=e>.985)
        if l:
            l0,l1,l2,l3=l; k0,k1=T['cl']; h0,h1,h2,h3=T['ch']; u=c27(i,l0,l1); q=s.Q0*(1-c27(i,k0,k1)); a=90*(1-c27(i,l2,l3)); la=s.S0*(1-c27(i,l1,l2)); ps=-50*c27(i,h0,h1); ti=2.3*c27(i,h1,h2); kv=Vector((16,-14,16))*c27(i,h2,h3); of=FL*(1-u)+Vector((0,0,4.5))*(1-c27(i,l0+.55*(l1-l0),l1))
            s.lucch(a,la,of,q,ps,ti,kv); [setattr(o,'hide_render',i<=l0) for o in s.B.G[1][1]+[s.gamba]]; [setattr(o,'hide_render',i<=l0 or i>h3-.05) for o in s.chiave]
            if i>=r1:
                if i<=k1: mano=lambda: D.metti(s.pr_lucch(q),nascondi=i<=l0)
                elif i<h0: e=c27(i,k1,h0); mano=lambda: D.fra(s.pr_lucch(q),s.pr_chiave(q,0.,0.),e,arco=(2.6,-.6,1.0),apre=math.sin(math.pi*e)**.7)
                else: mano=lambda: D.metti(s.pr_chiave(q,ps,ti,kv),nascondi=i>h3-.05)
        if s.cart:
            m0,m1,m2,m3=T['ca']; o2=FC*(1-c27(i,m0,m1))+Vector((0,-.5,3.2))*(1-c27(i,m1,m2)); s.cartello(o2); [setattr(o,'hide_render',i<=m0) for o in s.B.G[2][1]]
            if i>m0-.05: e=c27(i,m2+.6,m3); mano=lambda: D.metti(s.pr_cart(o2,min(1.,e*5)),via=Vector((15,-12,15))*e,nascondi=i<=m0 or e>.985)
        mano()
CI27=((-9,168,38),(9.4,148.4,9.4),62,9,(9,149.4,9)); CL27=((-18,152,38),(10.0,145.1,9.4),52,9,(9,146,9))
TB27=dict(fe=(2.4,6.6,8.8),rd=8.,ro=[(12.,15.4),(17.2,20.4)],rv=(20.6,24.6),ls=(20.8,25.4),lu=(24.8,29.6,31.4,34.2),cl=(34.8,36.2),ch=(39.4,41.,42.6,46.),ca=(46.4,51.6,53.2,59.))
@ripresa
def a02_blocca():
    muro_q(((17,150,56),(5.2,143.3,7),46,9,(8,146,9)),1.35); Q=Quadro(); Q.leva(4,0); B=Blocco_q(Q,4); F=Ferma27(Q,4,B,TB27,sinistra=True)
    return dict(n=76,anim=lambda f: F.anim(f/1.25),camp=10,lastra=72,mobili=F.O,mar=.03,fuori_no=('mano','blocco_q','lucchetto','cartello_q'),mio=dict(Q=Q,B=B,F=F),**bozza18(B.G[2][1][0],B.F))
TI27=dict(fe=(1.,8.,13.),rd=13.,ro=[(18.,22.5),(25.5,30.),(33.,37.)],rv=(37.4,43.),pr=(40.,48.5),ls=(900.,901.))
@ripresa
def a02_infila():
    muro_q(CI27,1.35); Q=Quadro(); Q.leva(4,0); B=Blocco_q(Q,4); [setattr(o,'hide_render',True) for g,L in B.G[1:] for o in L]; F=Ferma27(Q,4,B,TI27,sinistra=True,cartello=False,nomi=True); [setattr(o,'hide_render',True) for o in [F.gamba]+F.chiave]
    return dict(n=64,anim=lambda f: F.anim(f/1.25),camp=10,lastra=72,mobili=F.O,mar=.03,fuori_no=('mano','blocco_q','rotella_q'),mio=dict(Q=Q,B=B,F=F))
TL27=dict(fe=(-9.,-8.,-7.),ro=[(-6.,-5.)],rv=(-4.,-3.),lu=(1.,9.,13.,18.),cl=(20.,22.),ch=(26.,29.,32.,39.))
@ripresa
def a02_lucchetto():
    muro_q(CL27,1.35); Q=Quadro(); Q.leva(4,0); B=Blocco_q(Q,4); F=Ferma27(Q,4,B,TL27,cartello=False,nomi=True)
    return dict(n=52,anim=lambda f: F.anim(f/1.25),camp=10,lastra=72,mobili=F.O,mar=.03,fuori_no=('mano','lucchetto','chiave_q'),mio=dict(Q=Q,B=B,F=F))
# ---------- il quadro senza scritte (o con), e accanto lo scaldabagno con la sua lucina. Il quadro sta a destra: così il braccio esce dal bordo, e non passa davanti allo scaldabagno
LUC27=dict(C=(13,92,124),P=(1.5,111.,34),uv=(.245,.50),mm=50,D=58.,largo=32.,centro=(3.4,149.7,0.),luce=22.)
def meta27(D,largo,centro):
    bpy.context.view_layer.update(); c=bpy.context.scene.camera; w=36./c.data.lens; s=.494*w*D/largo; G=c.matrix_world@Matrix.Translation((.253*w*D*K,0,-D*K))@Matrix.Scale(s,4)@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Translation(-v3(*centro))
    m,n=mat('muro_m18',c=(.66,.62,.55),r=.9); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':16.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.14,'Distance':.02}); n.su('Normal',b.outputs[0])
    prima=set(bpy.data.objects); Q=Quadro(); mu=bl('muro',centro[0]-largo/2,centro[0]+largo/2,centro[1]-largo*.60,centro[1]+largo*.60,-1.,0.,m,.0); g=bpy.data.objects.new('meta27',None); bpy.context.scene.collection.objects.link(g); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in prima and o is not g and o.parent is None]: o.parent=g; o.matrix_parent_inverse=Matrix.Identity(4)
    g.matrix_world=G; mu.visible_shadow=False; bi,q=mat('riga18',c=(.9,.9,.9),r=.8); q.su('Emission Color',(1,1,1,1)); q.su('Emission Strength',.55); d=(D-9.*s)*K; r=scatola('riga18',(0,0,0),(.0125*w*d,w*d,.004),bi,.0); r.matrix_world=c.matrix_world@Matrix.Translation((0,0,-d)); r.visible_shadow=False; return Q,g,r
def lucina27(scritte):
    G=LUC27; Z=boiler2((G['C'],mira18(G['C'],G['P'],G['uv'],G['mm']),G['mm'],12,G['P']),aperto=False); S=Lucina18(Z); Q,g,_=meta27(G['D'],G['largo'],G['centro'])
    if not scritte:
        for o in list(Q.O):
            if o.name.startswith('testo') and o.get('nome')=='etichetta_q': Q.O.remove(o); bpy.data.objects.remove(o)
            elif str(o.get('nome','')).startswith('inter_'): o['nome']='inter_vuoto'
    area('meta_l18',g.matrix_world@v3(-30,195,85),g.matrix_world@v3(*G['centro']),(3.,3.),G['luce'],(1,.985,.95)); H=Leva27(Q); [(setattr(o,'parent',g),setattr(o,'matrix_parent_inverse',Matrix.Identity(4))) for o in H.O]; return Z,S,Q,g,H
@ripresa
def a02_lucina():
    Z,S,Q,g,H=lucina27(False)
    def anim(f):
        i=f/1.25; k3=1-c27(i,5.4,9.4)+c27(i,17.6,21.); k4=1-c27(i,28.,32.); Q.leva(3,k3); Q.leva(4,k4); S.accendi(1. if i<31. else 0.)
        if i<14.: H.posa(3,k3,1-c27(i,1.,5.2)+c27(i,10.4,13.6))
        elif i<24.4: H.posa(3,k3,1-c27(i,14.2,17.4)+c27(i,21.2,24.2),su=True)
        else: H.posa(4,k4,1-c27(i,24.6,27.8)+c27(i,34.,40.))
    return dict(n=58,anim=anim,camp=10,lastra=76,mobili=[Q.L[3][3],Q.L[4][3]]+S.O+H.O,mar=.05,ricalco=False,fuori_no=('mano','inter_vuoto'),mio=dict(Q=Q,S=S,Z=Z,g=g,H=H))
@ripresa
def a02_riaccende():
    Z,S,Q,g,H=lucina27(True); Q.leva(4,0)
    def anim(f): i=f/1.25; k=c27(i,6.2,10.4); Q.leva(4,k); S.accendi(1. if i>=10. else 0.); H.posa(4,k,1-c27(i,1.,6.)+c27(i,12.,18.),su=True)
    return dict(n=29,anim=anim,camp=10,lastra=76,mobili=[Q.L[4][3]]+S.O+H.O,mar=.05,ricalco=False,fuori_no=('mano','inter_boiler'),mio=dict(Q=Q,S=S,Z=Z,g=g,H=H))
# ---------- l'interruttore generale, con la mano. E il blocco spostato lì (ferme: il gesto si è già visto da vicino)
CG27=((8,151,66),(-.6,143.6,7),46,9,(0,146,9))
def generale27(boiler,blocco=None):
    muro_q(CG27,1.35); Q=Quadro(); Q.leva(4,boiler); B=Blocco_q(Q,blocco) if blocco is not None else None; return Q,B
@ripresa
def a02_generale():
    Q,B=generale27(0,4); H=Leva27(Q,'left'); return dict(n=27,anim=lambda f: abbassa27(Q,0,H,(1.,6.6,6.8,12.4,13.6,20.4),f),camp=10,lastra=72,mobili=[Q.L[0][3]]+H.O,mar=.03,fuori_no=('mano','generale_q'),mio=dict(Q=Q,B=B,H=H),**bozza18(B.G[2][1][0],B.F))
@ripresa
def a02_sposta():
    Q,B=generale27(0,0); Q.leva(0,0); return dict(n=1,anim=lambda f:None,camp=20,lastra=92,mobili=[B.G[2][1][0]],mio=dict(Q=Q,B=B),**bozza18(B.G[2][1][0],B.F))
@ripresa
def a02_fermo():
    Q,B=generale27(1); H=Leva27(Q,'left'); return dict(n=27,anim=lambda f: abbassa27(Q,0,H,(1.,6.6,6.8,12.4,13.6,20.4),f),camp=10,lastra=72,mobili=[Q.L[0][3]]+H.O,mar=.03,fuori_no=('mano','generale_q'),mio=dict(Q=Q,H=H))
@ripresa
def a02_bloccato():
    Q,B=generale27(1,0); Q.leva(0,0); return dict(n=1,anim=lambda f:None,camp=20,lastra=92,mobili=[B.G[2][1][0]],mio=dict(Q=Q,B=B),**bozza18(B.G[2][1][0],B.F))
# ---------- pezzi presi da altre lezioni, senza coprire i nomi di questa
_SP27={}
def a_parte27(nome,*F,funzioni=()):
    if nome not in _SP27:
        import re as _re; d={a:b for a,b in globals().items() if not a.startswith(('_SP27','_SP18'))}; d['ripresa']=lambda f: f
        for q,k in funzioni: exec(compile(_re.search(r'(?:def|class) %s\b.*?\n(?=\S)'%k,open('/home/claude/corso/lezioni/'+q).read(),_re.S)[0],q,'exec'),d)
        for q in F: exec(compile(open('/home/claude/corso/lezioni/'+q).read(),q,'exec'),d)
        _SP27[nome]=d
    return _SP27[nome]
# ---------- gli attrezzi in fila: come prima, ma il lucchetto ha le sue due chiavi, e la torcia è quella da testa (con il tester e lo scalpello le mani sono occupate)
def chiave27(M,ni=None):
    ni=ni or mat('chiave27',c=(.66,.66,.67),m=1.,r=.24)[0]; a=cil('chiave_a27',[(.36,-.10),(.92,-.10),(.97,-.05),(.97,.05),(.92,.10),(.36,.10)],ni,40,True); b=scatola('chiave_b27',(0,0,0),(.40*K,.17*K,2.5*K),ni,.004); t=scatola('chiave_c27',(0,0,0),(.62*K,.19*K,.50*K),ni,.004); I=W0.inverted()
    for o,m in ((a,Matrix.Rotation(math.pi/2,4,'X')),(b,Matrix.Translation((0,1.93,0))),(t,Matrix.Translation((0,1.08,0)))): o.matrix_world=W0@M@m@I; o['nome']='chiave_q'
    return [a,b,t]
def lucch27():
    uno18('lucch9')(); c=(1.45,-7.75); chiave27(Matrix.Translation((0,-6.78,0))); chiave27(Matrix.Translation((2.35,-8.55,.02))@Matrix.Rotation(math.radians(-128),4,'Z')); o=tubo([v3(c[0]+1.62*math.cos(a),c[1]+1.62*math.sin(a),.13*math.sin(2*a)) for a in np.linspace(0,2*math.pi*.985,40)],.055*K,10,mat('anello27',c=(.62,.62,.63),m=1.,r=.22)[0],'chiave_q'); o['nome']='chiave_q'
def testa27(): return a_parte27('torcia27',funzioni=(('E11/nuove18.py','torcia11'),))['torcia11']()
fila_attrezzi('a02_attrezzi',[('blocco_q',uno18('blocco9'),dict(lato='z',scala=1.25)),('lucchetto',lucch27,dict(lato='z',scala=1.25)),('cartello_q',cartello18,dict(lato='z')),('nastro_isolante',nastro18,dict(dritto=True)),'cacciavite_croce',('torcia11',testa27,dict(dritto=True,gira=20)),('tester',due18,dict(dritto=True))],dove='tavolo',telo=(.56,.55,.51))
if globals().get('CHE')=='esegui':
    _fila27=R['a02_attrezzi']
    def _attrezzi27(): d=_fila27(); return {**d,**bozza18(*CART18)}
    R['a02_attrezzi']=_attrezzi27
# ---------- la porta: la destra la tira per la maniglia; poi due mani attaccano il cartello, già con il suo nastro

CP27=((17,142,108),(4,122,0),20,12,(0,128,0)); CF27=((26,162,175),(0,150,0),28,12,(0,150,0))
@ripresa
def a02_porta():
    exec(compile(open('/home/claude/corso/lezioni/comuni/porta.py').read(),'porta.py','exec'),globals()); A,F,gira=porta_c(CP27,True); H=Pugno18('right',1.07); D=Due27('right'); S=Due27('left')
    def anim(f):
        i=f/1.25; k=.74*(1-c27(i,6.,28.5)); gira(k); M=Matrix.Translation((-40.2,0,-1.))@Matrix.Rotation(math.radians(78*k),4,'Y'); G=M.to_3x3(); p=M@Vector((66.5,104,5.35)); e=1-c27(i,.8,5.8)+c27(i,29.3,33.9); via=Vector((20,-46,46))*e; go=p+Vector((30,-22,84)).lerp(Vector((-8,-30,78)),1-k/.74); H.tiene(p+via,G@Vector((-1,0,0)),G@Vector((0,.74,.67)),(go-p).normalized(),None if e<.02 else H.H.pieghe(H.r,1-.55*min(1.,e*4)),150.); H.H.mo.hide_render=e>.985
        q=1-c27(i,36.,45.4); F[-1].matrix_world=Matrix.Translation(v3(12*q,150-78*q,.16+66*q))@Matrix.Rotation(math.pi/2-.5*q,4,'X'); [setattr(o,'hide_render',i<36.1) for o in F[:-1]]; c=Vector((12*q,150-78*q,.3+66*q)); w=c27(i,49.5,57.)
        for X,s_ in ((D,1.),(S,-1.)): X.metti(X.presa(c+Vector((10.3*s_,-3.6,0)),(0,0,-1),(.80*s_,-.56,.30),.14,(.30,-.44,.85) if s_>0 else (.08,-.46,.88),min(1.,w*4)),via=Vector((14*s_,-58,44))*w,cm=120.,nascondi=i<36.1 or w>.985)
    return dict(n=78,anim=anim,camp=8,lastra=56,mobili=A+F[:-1]+H.O+D.O+S.O,mar=.02,fuori_no=('mano','porta9','maniglia9','cartello9'),**bozza18(F[0],None,lambda f: cartello_non_entrare()))
# ---------- la finestra: la destra gira la maniglia e tira la sua anta; poi prende il bordo dell'altra, e apre anche quella (con la sinistra il polso si piegherebbe al contrario)
@ripresa
def a02_finestra():
    apri,O=finestra2(CF27); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='cielo' or o.name.startswith('cielo')]; f_=Figura('fuori9',1200,1200); f_.metti(fuori9()); m=bpy.data.materials.new('fuori_m'); n=N(m); n.su('Base Color',(0,0,0,1)); n.su('Roughness',1.); t=f_.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Emission Color',t.outputs[0]); n.su('Emission Strength',1.25); V=[tuple(v3(x,y,-91)) for x,y in ((-137,27),(113,27),(113,277),(-137,277))]; o=oggetto('cielo_foto',V,[(0,1,2,3)],m,False); o['nome']='cielo'; u=o.data.uv_layers.new(name='UV'); [setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
    h=next(o for o in O if o.get('nome')=='maniglia'); gR=h.parent; gL=next(o.parent for o in O if o.parent is not gR); ma=h.data.materials[0]; X0=-5.4; ro=cil('maniglia',[(.001,0),(1.7,0),(1.7,.45),(1.35,.75),(.55,.80),(.55,2.2),(.001,2.2)],ma,36); ro.parent=gR; ro.matrix_parent_inverse=Matrix.Identity(4); ro.matrix_basis=Matrix.Translation((X0,-.21,6.5))@Matrix.Rotation(math.pi/2,4,'X'); D=Due27('right')
    def anim(f):
        i=f/1.25; g=c27(i,8.4,11.4); kR,kL=c27(i,11.2,22.6),c27(i,27.,38.); fR,fL=math.radians(96)*kR,-math.radians(96)*kL; gR.matrix_world=Matrix.Translation(v3(57,93,-5))@Matrix.Rotation(fR,4,'Z'); gL.matrix_world=Matrix.Translation(v3(-57,93,-5))@Matrix.Rotation(fL,4,'Z'); h.matrix_basis=Matrix.Translation((X0,-.42,6.5))@Matrix.Rotation(math.radians(-90*g),4,'Y')@Matrix.Translation((0,0,-.5))
        a=math.radians(90*g); G=Matrix.Rotation(fR,3,'Y'); p=Vector((57,93,-5))+G@Vector((-54+8.0*math.sin(a),65-8.0*math.cos(a),4.2)); A=D.presa(p,G@Vector((.45,0,-.89)).lerp(Vector((0,1,0)),g),Vector((.55,-.70,.46)).lerp(Vector((.62,-.12,.78)),g).lerp(Vector((.30,-.15,.94)),kR),.86,(Vector((42+20*kR,104,112+34*kR))-p).normalized())
        G=Matrix.Rotation(fL,3,'Y'); p=Vector((-57,93,-5))+G@Vector((55.6,52,0)); B=D.presa(p,G@Vector((0,0,-1)),G@Vector((.80,-.45,0)),2.2,(Vector((42-52*kL,100,112+34*kL))-p).normalized())
        if i<22.6: e=1-c27(i,4.4,8.2); D.metti(A,via=Vector((26,-74,40))*e,cm=130.,apre=1-c27(i,7.4,8.6),nascondi=e>.985)
        elif i<27.: e=c27(i,22.6,27.); D.fra(A,B,e,arco=(4,-4,22),cm=130.,apre=math.sin(math.pi*e)**.6)
        else: e=c27(i,38.4,42.8); D.metti(B,via=Vector((18,-84,34))*e,cm=130.,apre=min(1.,e*4),nascondi=e>.985)
    return dict(n=54,anim=anim,camp=10,lastra=64,mobili=O+[ro]+D.O,mar=.04,fuori_no=('mano','finestra','maniglia'),**bozza18(o,None,lambda f: fuori9()))
# ---------- il rubinetto del gas: la mano prende la leva in cima, pollice davanti e dita dietro, e la gira di un quarto
@ripresa
def a02_gas():
    S=generale(((17,113,57),(1.2,99.8,5.5),50,8,(0,98,7)),contatore=False); cala5(); giallo2(S); globals().get('CHE')=='esegui' and [setattr(s_,'material',mat('leva_g27',c=(.85,.55,.03),r=.4)[0]) for s_ in S.leva.material_slots]; bpy.context.view_layer.update(); V=np.array([in_cm(S.leva.matrix_world@v.co) for v in S.leva.data.vertices]); q=V[(V[:,1]>98+6.4)&(V[:,1]<98+10.2)]; zc,r=float(q[:,2].max()+q[:,2].min())/2,float(q[:,2].max()-q[:,2].min())/2; print('leva del gas: lunga',round(float(V[:,1].max()-98),1),'z',round(zc,2),'mezzo spessore',round(r,2),flush=True); H=Due27('right')
    def anim(f):
        i=f/1.25; t=c27(i,12.4,25.); S.posa(t); G=giraz27(-90*t); e=1-c27(i,6.6,11.6)+c27(i,26.8,33.6); H.metti(H.presa(Vector((0,98,zc))+G@Vector((.35,8.3,0)),(0,0,-1),G@Vector((1,-.12,.10)),r+.05,Vector((.84,-.30,.45)).lerp(Vector((.40,-.78,.48)),t),max(1-c27(i,10.6,12.2),c27(i,25.4,27.))),via=(Vector((20,-9,15))*(1-t)+Vector((13,-20,15))*t)*e,nascondi=e>.985)
    return dict(n=44,anim=anim,camp=8,lastra=60,mobili=[S.leva]+H.O,mar=.03,fuori_no=('mano','leva_gas'))
# ---------- il 112, in strada: la sinistra tiene il telefono, l'indice della destra scrive 1, 1, 2 e preme il tasto verde (lezioni/comuni/mano_telefono.py). Dietro, sfocata, la casa di fronte
@ripresa
def a02_112():
    if 'telefono_mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mano_telefono.py').read(),'mano_telefono.py','exec'),globals())
    luce_stanza('apartment',330,.85,[('cielo',(-9,-10,22),(0,0,1.5),(9,9),2300,(.96,.98,1)),('riempi',(10,-12,8),(0,0,1.5),(8,8),620,(1,.98,.95))]); T1,T2,OK=(143.,582.),(343.,582.),(343.,1298.); PASSI27=((0,'',None,None),(6,'1','1',None),(8.6,'1',None,None),(16,'11','1',None),(18.6,'11',None,None),(28,'112','2',None),(30.6,'112',None,None),(42,'112','ok',None),(44.8,'112',None,0),(58,'112',None,1),(72,'112',None,2))
    cam_cm(*C_T112); d=telefono_mano(80,lambda f: schermo_112(*[q for q in PASSI27 if f>=q[0]][-1][1:]),tocca=[(3,6.3,T1),(13,16.3,T1),(25,28.3,T2),(39,42.4,OK)],sfondo=False,camp=12,lastra=64,vedi=(7.85,-7.35))
    c=bpy.context.scene.camera; D=17.; w=36./c.data.lens*D*1.12; I=fuori9(1600,1600).crop((60,330,1540,1162)).filter(ImageFilter.GaussianBlur(5)); F=Figura('strada27',I.width,I.height); F.metti(I); m=bpy.data.materials.new('strada27'); n=N(m); n.su('Base Color',(.30,.36,.40,1) if globals().get('CHE')=='esegui' else (0,0,0,1)); n.su('Roughness',1.); t=F.nodo(n('ShaderNodeTexImage',extension='EXTEND')); n.su('Emission Color',t.outputs[0]); n.su('Emission Strength',1.); h=w*I.height/I.width; o=oggetto('strada27',[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],m,False); u=o.data.uv_layers.new(name='UV'); [setattr(u.data[k],'uv',q) for k,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]; bpy.context.view_layer.update(); o.matrix_world=c.matrix_world@Matrix.Translation((0,0,-D)); o['nome']='strada27'; o.visible_shadow=False; return d
# ---------- la calotta: come prima, ma il cacciavite lo tiene la destra, a pugno, e gira a corse corte: gira, lascia, torna. La vite resta sulla punta e se ne va con lui (così all'indietro è già pronta per essere riavvitata)
CAM27C=_ev9('CAM27C','((15,68,101),(.6,97.2,28.),53,12,(2,100,29))')
CACC27=dict(L=14.3,r=1.08,verso=(.848,.06,-.53),go=(40,46,76),giro=21.)
@ripresa
def a02_calotta():
    Z=boiler2(CAM27C,aperto=False); NF=fili9(Z)[3]; Z.libera('boil.vite_calotta'); c=Vector(in_cm(Z.centro('boil.vite_calotta'))); A_,u=attrezzo('cacciavite_croce'); H=Mano('left',k=K); G=CAL9; y0=[None]; D=Pugno18('right',CACC27['r']); RO=[(15.,18.2),(19.6,22.8),(24.2,27.4),(28.6,30.6)]
    def anim(f):
        i=f/1.25; m=1-sm(fra(i,1,9)); e=1-sm(fra(i,8,14)); v=c27(i,31.,38.5); s=sm(fra(i,39,64)); giu=Vector((-3*s,-31*s,5*s)); W=CACC27['giro']; n=0.; a=W; ap=0.
        for j,(x,y) in enumerate(RO):
            q=c27(i,x,y); n+=q
            if x<=i<=y: a=W-2*W*q
            elif i>y:
                a=-W
                if j+1<len(RO) and i<RO[j+1][0]: z=fra1(i,y,RO[j+1][0]); a=-W+2*W*sm(z); ap=math.sin(math.pi*z)
        t=n/len(RO); via=Vector((12*e+34*v,-34*e-30*v,14*e+40*v)); P=c+Vector((0,-.6-.8*t,0))+via; g=-2*W*n
        u.matrix_basis=W0@Matrix.Translation(P)@Matrix.Rotation(math.pi,4,'X')@Matrix.Rotation(math.radians(-g),4,'Y'); M=Matrix.Translation(c+Vector((0,-.8*t,0))+via*(1. if n>=len(RO)-.01 else 0.))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Translation(-c)@Z.MW['boil.vite_calotta']; Z.metti('boil.vite_calotta',M); [setattr(o,'hide_render',v>.985) for o in Z.oggetti('boil.vite_calotta')]; [setattr(o,'hide_render',v>.985 or e>.985) for o in A_.oggetti('a.cacciavite_croce')]
        p=P+Vector((0,-CACC27['L'],0)); vv=Matrix.Rotation(math.radians(a),3,'Y')@Vector(CACC27['verso']); D.tiene(p,(0,1,0),vv,(Vector(CACC27['go'])+via*.6-p).normalized(),None if ap<.03 else D.H.pieghe(D.r,1-.5*ap),70.); D.H.mo.hide_render=e>.985 or v>.985
        Z.metti('boil.calotta',Matrix.Translation(giu)@Z.MW['boil.calotta']); w=Vector((-12,-26,12))*m**1.2
        if y0[0] is None: V=palmo9(H,G['centro'],G['dita'],pieghe=G['pieghe'],poll=G['poll'],avanti=G['avanti'],gomito=G['gomito']); q=np.hypot(V[:,0],V[:,2]-25)<7.9; y0[0]=float(V[q,1].max()-101.99)
        palmo9(H,Vector(G['centro'])-Vector((0,y0[0],0))+giu+w,G['dita'],pieghe=G['pieghe'],poll=G['poll'],avanti=G['avanti'],gomito=Vector(G['gomito'])+giu*.6+w*.6)
    return dict(n=86,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('boil.calotta','boil.vite_calotta')+A_.oggetti('a.cacciavite_croce')+H.O+D.O,mar=.03,fuori_no=('mano','boil.calotta','boil.vite_calotta','cacciavite_croce'),mio=dict(H=H,D=D,Z=Z,y0=y0))
# ---------- il rilevatore: già appeso, ferma (prima saliva da solo lungo il muro)
if '_dove9' not in globals(): _dove9=R['a02_dove']
@ripresa
def a02_dove(): d=_dove9(); d['anim'](36*1.25); return dict(n=1,anim=lambda f:None,camp=20,lastra=92,mobili=[d['mio']['R_'].O[0]])
@ripresa
def a02_co():
    muro_q(CAM18R); R_=Ril18(); P=((0,0),(5,9),(9,23),(12,41),(16,62),(20,78),(24,85)); num=lambda f: next(n for t,n in P[::-1] if f/1.25>=t-.01)
    def anim(f): i=f/1.25; R_.segna(num(f)); R_.suona(1. if i>=11.99 and (i-12+.01)%8.6<5. else 0.)
    return dict(n=48,anim=anim,camp=10,lastra=64,mobili=[R_.sp[0],R_.lcd],mar=.10,ricalco=False,mio=dict(R_=R_),**bozza18(R_.lcd,R_.F,lambda f: schermo18(num(f))))
# ---------- la caldaia con la fiamma gialla si spegne: il dito preme lo zero, e la fiamma non c'è più
@ripresa
def a02_fiamma():
    luce_stanza('apartment',330,.42,[('finestra',(-11,-24,20),(0,-1,13),(7,7),1500,(1,.985,.95)),('riempi',(13,-22,16),(0,-1,13),(7,7),500,(.95,.975,1))]); bl('muro',-120,120,60,220,-6,0,M_PARETE((.70,.67,.60)),.0); caldaia18(-24.,True); caldaia18(24.,False); cam_cm((2,Y18+20,178),(0,Y18+14.5,16),52,12,(0,Y18,26)); bpy.context.view_layer.update()
    FI=[(o,o.matrix_world.copy()) for o in bpy.data.objects if o.get('nome')=='fiamma_male']; l=min((o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT'),key=lambda o:(o.location-v3(24,Y18+1.5,22)).length); e0=l.data.energy; T=[o for o in bpy.data.objects if o.get('nome')=='tasto_cald' and o.type=='MESH' and in_cm(o.matrix_world@Vector(o.bound_box[0]))[0]>24]; T.remove(max(T,key=lambda o:o.dimensions.x*o.dimensions.z)); T=[(o,o.matrix_world.copy()) for o in T]; c=Vector((38.9,Y18+.9,28.5)); H=Dito27('right')
    def anim(f):
        i=f/1.25; k=c27(i,8.,9.8); q=Matrix.Translation(v3(*c))@Matrix.Rotation(math.radians(-18*k),4,'X')@Matrix.Translation(-v3(*c)); [setattr(o,'matrix_world',q@m) for o,m in T]; z=1-c27(i,9.,10.4); l.data.energy=e0*z
        for o,m in FI: o.hide_render=z<.02; o.matrix_world=m@Matrix.Diagonal((max(.05,z)**.5,max(.05,z)**.5,max(.05,z),1))
        e=1-c27(i,.8,7.6)+c27(i,11.6,19.); H.metti(H.stato(c+Vector((.2,-.95,.62-.30*k)),(-.46,.56,-.69),(0,-.12,-1),(.62,-.62,.48)),via=Vector((22,-34,24))*e+Vector((0,0,1.4))*min(1.,e*6),cm=80.,nascondi=e>.985)
    return dict(n=26,anim=anim,camp=14,lastra=84,mobili=[o for o,_ in FI+T]+H.O,mar=.06,ricalco=False,fuori_no=('mano','fiamma_male'))
# ---------- la stessa prova, ma nella presa delle scale: muro verniciato a metà, la placca grigia, il tasto della luce con la lucina, la targhetta
def scale27(cam):
    luce_stanza('apartment',330,.62,[('finestra',(-8,-14,20),(0,0,11.4),(6,6),1250,(.96,.98,1)),('riempi',(11,-12,14),(0,0,11.4),(6,6),560,(1,.97,.90))]); ve,n=mat('vernice27',c=(.20,.33,.29),r=.22,coat=.35); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':5.,'Detail':5.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.20,'Distance':.03}); n.su('Normal',b.outputs[0]); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.36; e[0].color=(.165,.285,.25,1); e[1].position=.66; e[1].color=(.215,.35,.305,1); n.su('Base Color',q.outputs[0])
    bl('muro',-80,80,40,106.5,-6,0,ve,.0); bl('muro',-80,80,106.5,107.5,-6,.03,mat('riga_s27',c=(.05,.075,.07),r=.4)[0],.0); bl('muro',-80,80,107.5,190,-6,-.02,M_PARETE((.78,.76,.70)),.0)
    ma=m_spac('marmo27',(.56,.54,.50),(.72,.70,.66),.24,.55,.05,.01); gn=mat('gola27',c=(.30,.29,.27),r=.6)[0]
    for x0,x1,y in ((-80,5.,79.),(3.2,34.,96.),(32.2,90,113.)): g=bl('gradino27',x0,x1,y-3,y,-.5,130,ma,.35); bl('gradino27',x0+1.8,x1,y-17,y-3,-.5,130,gn,.0)
    gr=mat('placca27',c=(.42,.43,.43),r=.38)[0]; bi=mat('tasto27',c=(.80,.79,.74),r=.32)[0]; x,y=-11.8,114.; [scat('luce_scale27',*a,m,s) for a,m,s in (((x-3.9,x+3.9,y-3.9,y+3.9,0,.9),gr,.25),((x-2.4,x+2.4,y-2.5,y+2.5,.7,1.35),bi,.2))]; lu,k=mat('spia27',c=(1.,.42,.05),r=.3); k.su('Emission Color',(1.,.36,.03,1)); k.su('Emission Strength',5.); s=cil('luce_scale27',[(.001,0),(.42,0),(.40,.12),(.001,.16)],lu,28); s.matrix_world=Matrix.Translation(v3(x,y-1.45,1.35))@Matrix.Rotation(math.pi/2,4,'X')
    ot=mat('targa27',c=(.66,.52,.24),m=1.,r=.30)[0]; scat('targa27',11.6,22.8,113.4,117.4,0,.35,ot,.1); testo12('SCALA A',.17,mat('nero12',c=(.02,.02,.02),r=.5)[0],Matrix.Translation(v3(17.2,115.4,.37))@Matrix.Rotation(math.pi/2,4,'X'),'targa27'); cam_cm(*cam)
@ripresa
def a02_scale():
    X,Y=0.,116.; scale27(CAM9P); O=presa9(X,Y); [m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].__setattr__('default_value',(*c,1)) for n_,c in (('presa_b2',(.40,.41,.42)),('presa_d2',(.33,.34,.35))) for m in (bpy.data.materials.get(n_),) if m]; T=TesterDue(); R_,L_=Mano('right',k=K),Mano('left',k=K); P0,P1=Vector((X,Y+1.3,-.15)),Vector((X,Y-1.3,-.15)); cam=Vector(CAM9P[0]); G=PRESA9
    def anim(f):
        i=f/1.25; a=1-sm(fra(i,2,11)); b=1-sm(fra(i,14,21)); s=1.55*b+G['via']*a; w=Vector((1.2,.6,0))*a
        for k,P,d,q in ((0,P0,G['d0'],1),(1,P1,G['d1'],-1)): d=Vector(d).normalized(); p=P+d*s+w*q; T.metti(k,p,d,cam-(p+d*10))
        T.accendi(sum(1 for t in (24,25,26,27,28) if i>=t-.01)); T.tira_cavo(quanto=15,giu=(.1,-1,.35)); T.mano(R_,0,G['bR'],G['gR'],obl=G['obl']); T.mano(L_,1,G['bL'],G['gL'],obl=G['obl'])
    return dict(n=46,anim=anim,camp=10,lastra=76,mobili=T.O+R_.O+L_.O,mar=.03,fuori_no=MANI9,mio=dict(T=T,R_=R_,L_=L_))
# ---------- la cantina di una casa vecchia: il tubo grigio si vede, scende dal soffitto e corre lungo il muro. Ferma
def gruppo27(fa,M):
    pr=set(bpy.data.objects); fa(); bpy.context.view_layer.update(); N_=[o for o in bpy.data.objects if o not in pr]; g=bpy.data.objects.new('gruppo27',None); bpy.context.scene.collection.objects.link(g)
    for o in N_:
        if o.parent is None: o.parent=g; o.matrix_parent_inverse=Matrix.Identity(4)
    g.matrix_world=W0@M@W0.inverted(); return [o for o in N_ if o.type=='MESH']
def m_grigio27():
    m,n=mat('fibro27',c=(.40,.41,.40),r=.95); mp=n('ShaderNodeMapping',{'Vector':n('ShaderNodeTexCoord').outputs['Object']}); mp.inputs['Scale'].default_value=(1,1,.8); t=n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':1.7,'Detail':11.,'Roughness':.70}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.30; e[0].color=(.31,.315,.30,1); e[1].position=.70; e[1].color=(.47,.475,.455,1); n.su('Base Color',q.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.20,'Distance':.03}); n.su('Normal',b.outputs[0]); return m
@ripresa
def a02_cantina():
    a_parte27('cantina27','comuni/cantina.py')['cantina'](((38,128,330),(6,124,0),31,11,(0,140,8)),.62); m=m_grigio27(); bl('cantina27',-260,260,222,232,-10,330,m_spac('sof27',(.50,.48,.44),(.60,.58,.53),.93,1.1,.3,.03),.0)
    def tubo(L,bicchieri):
        o=cil('amianto2',[(4.9,0),(6.0,0),(6.0,L),(4.9,L)],m,56,True); O=[o]
        for y in bicchieri: O.append(cil('amianto2',[(6.0,y-.2),(7.6,y),(7.7,y+.6),(7.7,y+10.5),(7.3,y+11.4),(6.05,y+11.4)],m,56))
        [x.__setitem__('nome','amianto2') for x in O]; return O
    fe=mat('fascia27',c=(.20,.13,.09),m=.6,r=.7)[0]; z=11.
    def fascia(y): q=cil('fascia27',[(6.05,y),(6.35,y),(6.35,y+3.),(6.05,y+3.)],fe,48,True); q['nome']='cantina27'
    gruppo27(lambda: (tubo(222,(96.,)),fascia(168.),fascia(40.)),Matrix.Translation((-46,0,z))); gruppo27(lambda: (tubo(230,(88.,)),fascia(52.),fascia(170.)),Matrix.Translation((-39,154,z))@Matrix.Rotation(math.radians(-88.),4,'Z')); gruppo27(lambda: tubo(17,()),Matrix.Translation((-46,144,z))@Matrix.Rotation(math.radians(-46.),4,'Z'))
    le=legno_c('asse27',(.26,.17,.09),(.44,.31,.18),0,.6,.02); fr=mat('ferro27',c=(.12,.13,.13),r=.5)[0]
    for y in (46.,88.): bl('cantina27',70,176,y,y+2.6,3,38,le,.2)
    for x in (72.,172.):
        for zz in (5.,35.): bl('cantina27',x,x+2.,0,112,zz,zz+2.,fr,.1)
    rg=np.random.default_rng(4); ve,k=mat('cantina27',c=(.55,.70,.62),r=.06); k.b.inputs['Transmission Weight'].default_value=.55; co=[(.42,.10,.05),(.55,.38,.10),(.30,.34,.12)]
    for j in range(6): x=80+j*11.5; h=rg.uniform(11,15); cil('cantina27',[(.001,0),(4.1,0),(4.2,h*.8),(3.4,h*.92),(3.4,h),(.001,h)],mat('conserva%d'%(j%3),c=co[j%3],r=.12,coat=.7)[0],32).matrix_world=Matrix.Translation(v3(x,90.6,20+rg.uniform(-3,3))); c=cil('cantina27',[(.001,h),(3.7,h),(3.7,h+1.2),(.001,h+1.2)],mat('coperchio27',c=(.55,.42,.12),m=1.,r=.35)[0],32); c.matrix_world=Matrix.Translation(v3(x,90.6,20))
    for x,w,h,c in ((84,24,20,(.46,.33,.19)),(118,30,24,(.50,.37,.22)),(154,22,17,(.44,.32,.19))): bl('cantina27',x-w/2,x+w/2,48.6,48.6+h,7,32,mat('cartone27',c=c,r=.95)[0],.25)
    bl('cantina27',-190,-120,0,52,12,70,le,.3); [bl('cantina27',-191,-119,y,y+1.2,11,71,fr,.1) for y in (14.,36.)]
    l=cil('cantina27',[(.001,0),(2.2,.8),(3.,2.6),(2.6,5.),(1.3,6.6),(1.3,8.4),(.001,8.4)],mat('lampo27',c=(1,.9,.7),r=.3)[0],32); n=N(l.data.materials[0]); n.su('Emission Color',(1.,.86,.62,1)); n.su('Emission Strength',9.); l.matrix_world=Matrix.Translation(v3(30,196,120)); f_=cil('cantina27',[(.001,0),(.25,0),(.25,20),(.001,20)],fr,12); f_.matrix_world=Matrix.Translation(v3(30,204,120)); q=luce_p((30,193,120),260.,(1,.86,.66),.3); return dict(n=1,anim=lambda f:None,camp=22,lastra=96)
# ---------- dove non si rompe: lavabo e doccia sulla stessa parete. Le strisce rosse crescono da ogni rubinetto fino al pavimento e al soffitto, e poi da un rubinetto all'altro (è uno schema: niente mani)
XD27=132.
def striscia27(x0,x1,y0,y1,z=.16):
    v,n=mat('striscia_v27',c=(.80,.05,.03),r=.6); n.su('Alpha',.40); n.su('Emission Color',(.9,.06,.03,1)); n.su('Emission Strength',.18); p=mat('striscia_p27',c=(.72,.03,.02),r=.55)[0]; O=[scatola('striscia27',(0,0,0),(1,1,1),v,.0)]+[scatola('striscia27',(0,0,0),(1,1,1),p,.0) for _ in range(4)]; [o.__setitem__('nome','striscia27') for o in O]; [setattr(o,'visible_shadow',False) for o in O]; s=1.1
    def metti(a,b,c,d,vedi=True):
        for o,(x,y,w,h,dz) in zip(O,(((a+b)/2,(c+d)/2,b-a,d-c,0.),(a+s/2,(c+d)/2,s,d-c,.05),(b-s/2,(c+d)/2,s,d-c,.05),((a+b)/2,c+s/2,b-a,s,.06),((a+b)/2,d-s/2,b-a,s,.06))): o.matrix_world=Matrix.Translation(v3(x,y,z+dz))@Matrix.Diagonal((max(.01,w)*K,.05*K,max(.01,h)*K,1)); o.hide_render=not vedi
    return O,metti
@ripresa
def a02_strisce():
    luce_stanza('apartment',330,.62,[('finestra',v3(-120,230,330),v3(60,110,0),(12,10),6200,(1,.985,.95)),('riempi',v3(290,180,330),v3(60,110,0),(10,10),2300,(.95,.975,1))]); mattonelle(-180,320,0,240,0,20,smalto_s((.42,.58,.62),'smalto_s27'),.3,1.,'piastrelle',True,0.); scat('pavimento',-190,330,-3,0,-1,420,m_spac('pav27',(.44,.40,.35),(.52,.48,.42),.4,.5,.1,.01),.0); bl('soffitto27',-190,330,240,250,-6,330,m_spac('sof27b',(.80,.79,.76),(.84,.83,.80),.92,1.5,.15,.01),.0)
    Z=importa('D02',solo=('lavabo','piletta','piletta.sotto','sifone','arresto_c','arresto_f','flex_c','flex_f','mix','specchio')); [Z.mostra(k,False) for k in list(Z.P) if k.startswith('sifone.carta') or k in ('sifone.morchia','sifone.morchia_corpo','piletta.capelli','lavabo.acqua','lavabo.mulinello','mix.calcare','mix.incrostazione')]; gruppo27(lambda: importa('D08',solo=('ecc_c','rosone_c','ghiera_c','ecc_f','rosone_f','ghiera_f','misc','asta','doccetta','tubo_doccia','piatto')),Matrix.Translation((XD27,0,0))); cam_cm((66,126,452),(66,119,0),36,14,(66,110,10))
    (O1,m1),(O2,m2),(O3,m3)=[striscia27(0,1,0,1,z) for z in (.16,.17,.12)]; h=20.
    def anim(f): i=f/1.25; a,b,c=c27(i,1.,10.),c27(i,9.,18.),c27(i,18.,27.); m1(-h,h,55-55*a,55+185*a,a>.01); m2(XD27-h,XD27+h,110-110*b,110+130*b,b>.01); m3(h,h+(XD27-2*h)*c,55-h,55+h,c>.01)
    return dict(n=36,anim=anim,camp=12,lastra=72,mobili=O1+O2+O3,mar=.02,fuori_no=('striscia27',))
# ---------- hai colpito un tubo: il muro aperto, il buco nel rame, il secchio sotto. L'acqua è chiusa: cadono solo le ultime gocce. Ferma
@ripresa
def a02_colpito():
    d=a_parte27('c05','C05/riprese.py'); P,T=d['muro5'](((33,64,112),(-2.5,39,-1),40,9,(-4,55,-3))); [o.__setitem__('nome','foro27') for o in d['foro5'](59.)]; [o.__setitem__('nome','tubo_rame') for o in (T or [])]; O=gruppo27(lambda: secchio('#26282b'),Matrix.Translation((-4.,0,17.))); [o.__setitem__('nome','secchio') for o in O]
    for x,y,z,s in ((-4.,58.1,PZ+1.15,.32),(-3.9,49.,PZ+1.5,.30),(-4.1,36.5,1.4,.34),(-3.9,31.,2.6,.30)): g=goccia_mesh(); g.location=v3(x,y,z); g.scale=(s*K,s*K,s*1.35*K); g['nome']='goccia'
    return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
# ---------- mazzetta e scalpello sul muro, con le due mani: la sinistra stringe lo scalpello sotto il salvamano, la destra batte
MZ27=dict(d=(.50,.30,.81),b=(-.25,.95,-.15),h=(.62,-.74,.26),vl=(-.62,-.62,.48),ol=0.,vr=10.,obl=38.,gomL=(-34,20,66),gomR=(58,24,64),lunga=5.)
CAP27=_ev9('CAP27','((-25,79,92),(3.5,61,-3),42,8,(1,61,-2))')
def nebbia27(D,f):
    D.metti(f); globals().get('CHE')=='esegui' and [setattr(o,'hide_render',True) for o in D.oggetti]
class Mazza27:
    def __init__(s):
        s.A,s.c=attrezzo('mazzetta'); O=s.A.oggetti('a.mazzetta'); s.ma=[o for o in O if o.material_slots[0].material.name.split('.')[0] in ('acciaio_scuro','legno')]; s.sc=[o for o in O if o not in s.ma]; s.E=bpy.data.objects.new('martello',None); bpy.context.scene.collection.objects.link(s.E); LU=MZ27['lunga']
        for h in s.ma: b=h.matrix_basis.copy(); h.parent=s.E; h.matrix_parent_inverse=Matrix.Identity(4); h.matrix_basis=b; h['nome']='mazzetta'
        for h in s.sc:
            h['nome']='scalpello'
            if h.matrix_basis.translation.y>4.5: h.matrix_basis=Matrix.Translation((0,LU,0))@h.matrix_basis; continue
            h.data=h.data.copy(); V=np.empty(len(h.data.vertices)*3,np.float32); h.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); V[:,1]+=np.where(V[:,1]>4.6,LU,0); h.data.vertices.foreach_set('co',V.ravel()); h.data.update()
        s.L=Mano('left',k=K); s.R=Mano('right',k=K); s.O=O+s.L.O+s.R.O
    def posa(s,p,g=0.,via=(0,0,0),nascondi=False):
        Q=MZ27; LU=Q['lunga']; via=Vector(via); p=Vector(p)+via; d=Vector(Q['d']).normalized(); b=Vector(Q['b']); b=(b-d*b.dot(d)).normalized(); z=b.cross(d); s.c.matrix_basis=W0@Matrix.Translation(p)@Matrix((b,d,z)).transposed().to_4x4(); h=Vector(Q['h']); h=(h-d*h.dot(d)).normalized(); x=-h; z=x.cross(d); P_=Vector((-38.,24.4,0)); E=Matrix.Translation(p+d*LU)@Matrix((x,d,z)).transposed().to_4x4()@Matrix.Translation(P_)@Matrix.Rotation(math.radians(g),4,'Z')@Matrix.Translation(-P_); s.E.matrix_basis=W0@E
        cl=p+d*(9.9+LU); v=Vector(Q['vl']); v=(v-d*v.dot(d)).normalized(); s.L.piega_braccio=tuple(dir2((Vector(Q['gomL'])+via*.7-cl).normalized())); s.L.presa(v3(*cl),dir2(Matrix.Rotation(math.radians(Q['ol']),3,v)@d),dir2(v),1.15)
        q=E@Vector((-20,24.4,0)); R3=E.to_3x3(); a=math.radians(Q['vr']); w=R3@Vector((0,math.sin(a),math.cos(a))); t=R3@Vector((1,0,0)); s.R.piega_braccio=tuple(dir2((Vector(Q['gomR'])+via*.7-q).normalized())); s.R.presa(v3(*q),dir2(Matrix.Rotation(math.radians(Q['obl']),3,w)@t),dir2(w),1.75); allunga2(s.L,60.); allunga2(s.R,60.); [setattr(o,'hide_render',bool(nascondi)) for o in s.O]
VIA27=Vector((30.,-22.,44.))
@ripresa
def a02_scava():
    P=parete2(CAP27,(1,2,3,4),um=None); X,Y=P.C.X,P.C.Y; tubo_fibro2(18,102); T=(9.,13.,20.,24.); c0=(-1.2,62.); n1,n2,n3=P.n; d=np.hypot((X-c0[0])*.92,Y-c0[1])+1.9*n1*2+.7*n2*2; ST=[P.H1]
    for r,h in ((3.4,.60),(5.0,1.05),(6.7,1.75),(8.4,2.7)): k=np.clip((r-d)/(1.1+.10*r),0,1); k=k*k*(3-2*k); ST.append(np.maximum(np.minimum(ST[-1],P.H1-h*k*(1+.16*n2*2)+.10*n1*k),P.Hf-.4))
    CO=[P.colori(H) for H in ST]; M=Mazza27(); CH=Schegge(46,lambda t:(c0[0]+1.,c0[1]-1.,-1.4),T[0]*1.25,T[3]*1.25+2,(.08,.42),6,1.,((.55,.52,.47),(.48,.45,.40),(.60,.58,.54)),'macerie',(20,70)); D=Polvere2(12,(c0[0],c0[1],-.5),T[0]*1.25,T[3]*1.25+3,(1.,5.),3,(.80,.76,.70),.12,(8,6,14),(2.2,2.2,.6)); PU=((-3.6,63.2,-1.0),(-3.2,60.6,-1.5),(-3.4,64.2,-1.9),(-3.8,60.2,-2.3))
    rg=np.random.default_rng(3); CH.L=[(o,T[k%4]*1.25+rg.uniform(0,1.4),*q) for k,(o,_,*q) in enumerate(CH.L)]; D.O=[(o,T[k%4]*1.25+rg.uniform(0,2.),*q) for k,(o,_,*q) in enumerate(D.O)]
    def anim(f):
        i=f/1.25; n=sum(1 for t in T if i>=t-.01); P.C.metti(ST[n],CO[n]); j=min(3,n); a=Vector(PU[max(0,j-1)]) if n else Vector(PU[0]); u=c27(i,(T[n-1]+1.2) if n else 0,(T[n-1]+3.) if n else 1) if 0<n<4 else (1. if n==0 else 0.); p=a.lerp(Vector(PU[j]),u if n else 1.); e=1-c27(i,.8,7.)+c27(i,27.,34.); v=c27(i,14.4,16.4)*(1-c27(i,17.6,19.)); M.posa(p+Vector((2.6,1.8,4.2))*v,max(colpi(f,[t*1.25 for t in T],20,3.6),14*v,26*min(1.,e*3)),VIA27*e,e>.985); CH.metti(f); nebbia27(D,f)
    return dict(n=45,anim=anim,camp=8,lastra=56,mobili=M.O+CH.oggetti+D.oggetti+[P.C.o],mar=.02,ricalco=False,fuori_no=('mano','mazzetta','scalpello','macerie','polvere2'),mio=dict(P=P,M=M))
@ripresa
def a02_rompe():
    P=parete2(CAP27,(1,2,3,4),um=None); P.C.metti(P.Hf,P.colori(P.Hf)); B1,B2=(60.,2),(73.,5); I=tubo_fibro2(18,102); G=[tubo_fibro2(18,B1),tubo_fibro2(B2,102)]+fibre2(*B1,1)+fibre2(*B2,-1); C=cocci_fibro2(B1,B2); rg=np.random.default_rng(9); T=[20,36]; tr=T[1]; L=[]
    for o,p,a in C: d=Vector((math.cos(a),0,-math.sin(a))); L.append((o,p,tr+rg.uniform(0,3),(d.x*rg.uniform(10,40)+rg.normal(0,8),rg.uniform(-10,30),max(12,d.z*50+rg.uniform(20,60))),rg.uniform(-6,6,3)))
    K_=Cade(L,1.); M=Mazza27(); S=Schegge(60,lambda t:(XA,67,-1.8),tr,tr+5,(.05,.40),4,1.,((.48,.49,.47),(.66,.67,.64)),'amianto2',(20,90)); D=Polvere2(44,(XA,66.5,-2.),tr,tr+8,(1.8,10.5),6,(.84,.84,.81),.46,(16,13,24),(2.2,3.6,1.4))
    def anim(f):
        rot=f>=tr; I.hide_render=rot; [setattr(o,'hide_render',not rot) for o in G+[o for o,*_ in C]]; K_.metti(f); k=sum(1 for t in T if f>=t); v=1-sm(fra(f,2,14))+sm(fra(f,43,56)); w=.8*(1-min(1,max(0,f-T[0])/2.)) if k<2 else -1.2*min(1,(f-tr)/2.); M.posa((XA-.8,67.2,-1.62+w*.4),max(colpi(f,T,24,8),26*min(1.,v*3)),VIA27*v,v>.985); S.metti(f); nebbia27(D,f)
    return dict(n=88,anim=anim,camp=10,lastra=48,mobili=M.O+[I]+G+[o for o,*_ in C]+S.oggetti+D.oggetti,mar=.02,fuori_no=('mano','mazzetta','scalpello','amianto2','polvere2'))
