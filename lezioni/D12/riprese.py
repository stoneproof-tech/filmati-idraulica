
exec(compile(open('/home/claude/corso/lezioni/D11/riprese.py').read(),'/home/claude/corso/lezioni/D11/riprese.py','exec'),globals())
C12_T=((47,111,66),(42,100.2,-10),44,9,(42,101,-10)); C12_R=((60,120,40),(47.5,101.0,-10.5),50,8,(48,102,-10)); C12_M=((60,106.5,26),(57,101.6,-10),64,9,(57,102.8,-10)); C12_G=((30,116,42),(15,97.5,-11),50,8,(16,98,-11))
def nicchia(sc='D12',cam=None,via=(),x=30.):
    Z=importa(sc,togli=('telo','cas'),nomi={'muro_n0':'muro_casa','muro_n1':'muro_casa','muro_n2':'muro_casa','muro_n3':'muro_casa','fondo_nicchia':'muro_casa','pianerottolo':'pavimento'}); luce_stanza('apartment',330,.75,[('davanti',(x*K-5,-9,14),(x*K,1,9.8),(4,4),620,(1,.97,.92)),('lato',(x*K+8,-7,11),(x*K,1,9.8),(4,4),260,(.92,.96,1)),('dentro',(x*K,-1.2,12.2),(x*K,1,9.6),(4,1),46,(1,.98,.95))]); [Z.mostra(i,False) for i in via if i in Z.P]
    if cam: cam_cm(*cam)
    return Z
def testo12(t,h,m,M,nome):
    cu=bpy.data.curves.new('t','FONT'); cu.body=str(t); cu.size=h; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.0006; o=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); q=bpy.data.objects.new('testo',me); me.materials.clear(); me.materials.append(m); bpy.context.scene.collection.objects.link(q); q.matrix_world=M; q['nome']=nome; return q
class Quadrante:
    def __init__(s,c,r=2.62,nome='man_casa',scritta='CASA'):
        s.c,s.r,s.nome=c,r,nome; bi,_=mat('quad12',c=(.90,.90,.87),r=.45); ne,_=mat('nero12',c=(.02,.02,.02),r=.5); ro,_=mat('rosso12',c=(.75,.05,.03),r=.45); ve,_=mat('verde12',c=(.05,.42,.12),r=.45); B=Matrix.Translation(v3(*c))@Matrix.Rotation(math.pi/2,4,'X'); s.B=B; R=r*K; V,F=tornio([(.001,0),(R,0)],72); o=oggetto('q',[(x,y,z) for x,y,z in V],[tuple(reversed(f)) for f in F],bi); o.matrix_world=B; o['nome']=nome; A=lambda b:math.radians(225-27*b)
        for b,col in [(k/10,ve if 2<=k/10<4 else ro if k/10>=5 else None) for k in range(0,100)]:
            if col: a=A(b+.05); q=scatola('ar',(0,0,0),(R*.055,R*.10,.001),col); q.matrix_world=B@Matrix.Rotation(a,4,'Z')@Matrix.Translation((R*.93,0,.0012))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.pi/2,4,'Z'); q['nome']=nome
        for k in range(21): a=A(k/2); g=k%2==0; q=scatola('ta',(0,0,0),(R*(.16 if g else .09),R*.024,.0012),ne); q.matrix_world=B@Matrix.Rotation(a,4,'Z')@Matrix.Translation((R*(.80 if g else .835),0,.002)); q['nome']=nome
        for k in range(0,11,2): a=A(k); testo12(k,R*.27,ne,B@Matrix.Translation((R*.56*math.cos(a),R*.56*math.sin(a),.002)),nome)
        testo12('bar',R*.20,ne,B@Matrix.Translation((0,-R*.42,.002)),nome); testo12(scritta,R*.17,ne,B@Matrix.Translation((0,-R*.66,.002)),nome); V=[(-R*.20,-R*.030,0),(-R*.20,R*.030,0),(R*.74,R*.012,0),(R*.74,-R*.012,0)]; V=V+[(x,y,.004) for x,y,_ in V]; s.l=oggetto('lanc',V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],ro,False); s.l['nome']=nome; V,F=tornio([(.001,.008),(R*.075,.008),(R*.085,.003)],24); q=oggetto('perno',V,F,ne); q.matrix_world=B; q['nome']=nome; s.A=A
    def metti(s,b): s.l.matrix_world=s.B@Matrix.Rotation(s.A(b),4,'Z')@Matrix.Translation((0,0,.004))
def due12(Z,rete=6.5,casa=6.4):
    a=Quadrante((27,102.8,-9.93),nome='man_rete',scritta='RETE'); b=Quadrante((57,102.8,-9.93)); a.metti(rete); b.metti(casa); Z.mostra('man_rete.lancetta',False); Z.mostra('man_casa.lancetta',False); return a,b
@ripresa
def d12_guarda():
    Z=nicchia(cam=C12_T); due12(Z); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def d12_tara():
    Z=nicchia(cam=C12_R); a,b=due12(Z); A_,c=attrezzo('cacciavite_taglio')
    def anim(f):
        e=sm(fra(f,2,14)); u=sm(fra(f,86,98)); g=sum(sm(fra(f,p,p+12)) for p in (18,38,58))/3; q=1-e+u; c.matrix_basis=W0@Matrix.Translation((42+2*q,106.0+.35*g+20*q,-11+7*q))@Matrix.Rotation(g*2*math.pi*.75,4,'Y'); Z.muovi('riduttore.vite',giri=.75*g,su=(0,.35*g,0)); b.metti(6.4-1.15*sm(fra(f,30,38))-1.15*sm(fra(f,50,58))-1.10*sm(fra(f,70,82)))
    return dict(n=102,anim=anim,camp=8,lastra=48,mobili=lambda f:A_.oggetti('a.cacciavite_taglio')+[b.l],mar=.03)
@ripresa
def d12_sale():
    Z=nicchia(cam=C12_M); a,b=due12(Z,casa=3)
    def anim(f): t=fra(min(56,max(6,f)),6,56); b.metti(3+3.4*(1-(1-t)**1.6))
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[b.l],mar=.03)
@ripresa
def d12_zero():
    Z=nicchia(cam=C12_M); a,b=due12(Z,casa=6.4)
    def anim(f): t=fra(min(46,max(5,f)),5,46); b.metti(6.4*(1-t)**1.5)
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=[b.l],mar=.03)
@ripresa
def d12_fermo(): Z=nicchia(cam=C12_M); due12(Z,casa=3); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def d12_chiudi():
    Z=nicchia(cam=C12_G); due12(Z)
    def anim(f): Z.muovi('comando_generale',ang=-math.pi/2*sm(fra(f,4,32)))
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('comando_generale'),mar=.03)
@ripresa
def d12_riapri():
    Z=nicchia(cam=C12_G); a,b=due12(Z,rete=0,casa=0)
    def anim(f): t=sm(fra(f,4,58)); Z.muovi('comando_generale',ang=-math.pi/2*(1-t)); a.metti(6.5*sm(fra(f,12,66)))
    return dict(n=76,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('comando_generale')+[a.l],mar=.03)
@ripresa
def d12_scarica():
    Z=nicchia(cam=((55,118,26),(42.4,103.4,-10.8),62,8,(42,105,-11))); due12(Z,rete=0,casa=0); A_,c=attrezzo('cacciavite_taglio')
    def anim(f): e=sm(fra(f,2,12)); g=fra(min(60,max(14,f)),14,60); u=sm(fra(f,62,74)); q=1-e+u; c.matrix_basis=W0@Matrix.Translation((42+2*q,106.0+1.1*g+20*q,-11+7*q))@Matrix.Rotation(g*2*math.pi*3.5,4,'Y'); Z.muovi('riduttore.vite',giri=3.5*g,su=(0,1.1*g,0))
    return dict(n=78,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('riduttore.vite'),mar=.03)
def retina12(sporca):
    re,_=mat('retina1',c=(.42,.43,.44),m=.9,r=.35); O=[]
    for k in range(24): a=2*math.pi*k/24; O.append(tubo([Vector((.082*math.cos(a),.082*math.sin(a),z)) for z in (.02,.13,.24)],.0016,5,re,'ret'))
    for j in range(12): z=.02+.02*j; O.append(tubo([Vector((.082*math.cos(a),.082*math.sin(a),z)) for a in np.linspace(0,2*math.pi,32)],.0016,5,re,'ret'))
    if sporca:
        sa,_=mat('ruggine10',c=(.30,.13,.05),r=.9); ca,_=mat('sabbia12',c=(.52,.42,.27),r=.95); rg=np.random.default_rng(6)
        for i in range(190): a=rg.uniform(0,6.28); g=grumo(rg.uniform(.004,.013),i*1.3,'sabbia'); g.data.materials[0]=ca if i%3 else sa; g.location=(.088*math.cos(a),.088*math.sin(a),rg.uniform(.02,.22)); g.hide_render=False; O.append(g)
    [o.__setitem__('nome','riduttore.filtro') for o in O]; return gruppo(O),O
def _filtro12(sporca):
    Z=nicchia(cam=((58,96,34),(42.6,93.6,-9),54,8,(42,93,-10))); due12(Z,rete=0,casa=0); A_,c=attrezzo('chiave_rullino'); G,O=retina12(sporca); T=[(12,24),(34,46)]; D=via_q((42,90,-11),(.3,-1),9)
    def anim(f):
        f=f if sporca else 111-f; g=sum(sm(fra(f,a,b)) for a,b in T); r=sm(fra(f,24,34)); q=1-sm(fra(f,1,10))+sm(fra(f,48,58)); m=min(1,max(0,fra(f,58,84))); gi=g*52/360+2.2*m; y=-.40*gi; e=sm(fra(f,84,106)); c.matrix_basis=W0@Matrix.Translation((42+13*q,92.7-17*q,-11+12*q))@Matrix.Rotation(math.radians(150-52*g+52*r),4,'Y'); M=Matrix.Translation((D[0]*e,y+D[1]*e,D[2]*e))@Matrix.Translation((42,93.2,-11))@Matrix.Rotation(math.radians(-34*e),4,'Z')@Matrix.Rotation(-gi*2*math.pi,4,'Y')@Matrix.Translation((-42,-93.2,11)); Z.metti('riduttore.filtro',M@Z.MW['riduttore.filtro']) if Z.P['riduttore.filtro'].parent is None else None; G.matrix_world=W0@M@Matrix.Translation((42,94.3,-11))@W0.inverted()
    Z.libera('riduttore.filtro'); return dict(n=112,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.chiave_rullino')+Z.oggetti('riduttore.filtro')+O,mar=.03)
@ripresa
def d12_filtro(): return _filtro12(True)
@ripresa
def d12_rimetti(): return _filtro12(False)
@ripresa
def d12_lava():
    banco_panno(((8,15,25),(-.4,1.2,0),62,10,(0,2,0))); G,O=retina12(True); ot,_=mat('ottone_t',c=(.72,.50,.19),m=1.,r=.28); V,F=tornio([(.001,-.17),(.135,-.17),(.150,-.155),(.150,-.02),(.115,.0),(.115,.03),(.001,.03)],6); q=oggetto('tappo12',[(x,y,z) for x,y,z in V],F,ot,False); q['nome']='riduttore.filtro'; O2=O+[q]; q.parent=G
    B=Matrix.Translation(v3(-2.2,1.25,0))@Matrix.Rotation(math.radians(82),4,'Y'); G.matrix_world=B; bpy.context.view_layer.update(); gr=[o for o in O if o.name.startswith('grumo') or o.get('nome')=='riduttore.filtro' and len(o.data.vertices)<700 and max(o.dimensions)<.05]; P0=[np.array(o.matrix_world.translation) for o in gr]; E_,OS=spazzolino(); rg=np.random.default_rng(4); T0=[16+40*rg.uniform(0,1)**.8 for _ in gr]; M0=[o.matrix_basis.copy() for o in gr]
    def anim(f):
        e=sm(fra(f,1,14)); u=sm(fra(f,60,74)); x=.35+.75*math.sin(max(0,min(f,60)-14)*.55); E_.matrix_world=Matrix.Translation(v3(x+19*(1-e)+20*u,2.22+5*(1-e)+5*u,.15+3*(1-e)+3*u))@Matrix.Rotation(math.radians(24),4,'Z')@Matrix.Rotation(math.radians(-8),4,'Y'); gi=.9*sm(fra(f,14,60))*2*math.pi
        G.matrix_world=B@Matrix.Rotation(gi,4,'Z')
        for o,p0,t0,m0 in zip(gr,P0,T0,M0): o.hide_render=bool(f>t0)
    return dict(n=78,anim=anim,camp=8,lastra=52,mobili=OS+O2,mar=.04)
# ---------- come funziona ----------
def sez12(sporco=False):
    from types import SimpleNamespace; S=SimpleNamespace(); sala_sez(((0,2.2,36),(0,1.6,0),62,12,(0,1.5,0))); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; to=T('tg_ott',(.80,.58,.20)); m,_=mat('ottone_o',c=(.40,.27,.10),m=.7,r=.55); b=lambda Q,n='riduttore': polig(P,Q,to,0,n)
    b([(-8,-2.9),(2.2,-2.9),(2.2,-2.3),(-8,-2.3)]); b([(-8,-.55),(-.75,-.55),(-.75,.05),(-1.05,.05),(-1.05,-.05),(-2.5,-.05),(-2.5,1.9),(-3.1,1.9),(-3.1,.05),(-8,.05)]); b([(.75,-.55),(1.6,-.55),(1.6,-2.3),(2.2,-2.3),(2.2,-.55),(8,-.55),(8,.05),(1.05,.05),(.75,.05)]); b([(2.5,1.4),(8,1.4),(8,2.0),(3.1,2.0),(3.1,1.9),(2.5,1.9)]); b([(-3.1,2.12),(-2.5,2.12),(-2.0,6.6),(-.55,6.6),(-.55,7.2),(-2.6,7.2)]); b([(3.1,2.12),(2.5,2.12),(2.0,6.6),(.55,6.6),(.55,7.2),(2.6,7.2)]); polig(P,[(-8,-2.9),(2.2,-2.9),(2.2,-.55),(8,-.55),(8,2.0),(3.1,2.0),(2.6,7.2),(-2.6,7.2),(-3.1,1.9),(-3.1,.05),(-8,.05)],m,1.2,'riduttore')
    hi=acqua_tagliata_l('acqua_alta',1.9,(.02,.10,.34),(.20,.42,.72)); lo=acqua_tagliata_l('acqua_bassa',1.1,(.10,.34,.46),(.58,.80,.88)); S.FA=Faccia(P,-8,2,-2.4,.2,.03,hi,nome='acqua_rete'); S.FB=Faccia(P,-2.6,8,-.1,2.2,.03,lo,nome='acqua_casa'); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.30); S.mo=[giro(P,[(.001,-1.30),(.20,-1.30),(.20,2.4),(.001,2.4)],0,0,0,ot,T('tg_ste',(.62,.44,.14)),'stelo12',32),giro(P,[(.001,-1.05),(1.02,-1.05),(1.02,-.60),(.001,-.60)],0,0,0,go,T('tg_gom',TG['gom']),'gomma12',48),giro(P,[(.001,2.2),(1.7,2.2),(1.7,2.42),(.001,2.42)],0,0,0,ot,T('tg_ste',(.62,.44,.14)),'stelo12',48)]; S.M=[o.matrix_world.copy() for o in S.mo]; S.me=None; ac,_=mat('acciaio12',c=(.62,.63,.65),m=1.,r=.25); S.mol=Molla([P(0,2.45+4.0*k/10,.55) for k in range(11)],r=.105,filo=.018,passo=.062,nome='molla12',m=ac); S.mol.punta(1.); S.mol.o['nome']='molla12'; vi=[giro(P,[(.001,6.3),(1.25,6.3),(1.25,6.5),(.001,6.5)],0,0,0,ot,T('tg_ste',(.62,.44,.14)),'vite12',48),giro(P,[(.001,6.5),(.53,6.5),(.53,8.2),(.001,8.2)],0,0,0,ot,T('tg_ste',(.62,.44,.14)),'vite12',32)]
    S.mb=oggetto('membr',[tuple(P(u,2.0,d)) for d in (0,1.1) for u in np.linspace(-2.8,2.8,41)]+[tuple(P(u,2.12,d)) for d in (0,1.1) for u in np.linspace(-2.8,2.8,41)],[(i,i+1,42+i,41+i) for i in range(40)]+[(82+i,123+i,124+i,83+i) for i in range(40)]+[(i,82+i,83+i,i+1) for i in range(40)],mat('gom_mem',c=(.70,.24,.12),r=.6)[0],False); S.mb['nome']='membrana12'
    if sporco: g=grumo(.030,2.2,'granello'); g.data.materials[0]=mat('sabbia12',c=(.52,.42,.27),r=.95)[0]; g.location=P(.86,-.62,-.02); g.hide_render=False; g['nome']='granello'
    def posa(s,casa=1.):
        P_=S.P; [setattr(o,'matrix_world',Matrix.Translation(P_.asse(P_.v)*(-s*K))@m0) for o,m0 in zip(S.mo,S.M)]; b0=P_(0,6.3,.55); k=(3.85+s)/3.85; S.mol.o.matrix_world=Matrix.Translation(b0)@Matrix.Diagonal((1,1,k,1))@Matrix.Translation(-b0); V=[]
        for y in (2.0,2.12):
            for d in (0,1.1):
                for u in np.linspace(-2.8,2.8,41): w=1 if abs(u)<1.7 else max(0,1-(abs(u)-1.7)/1.0); w=w*w*(3-2*w); V.append(P_(u,y-s*w,d))
        S.mb.data.vertices.foreach_set('co',np.array([v[:] for v in V],np.float32).ravel()); S.mb.data.update(); za=S.FA.zona([np.array([(-8,-2.28),(1.58,-2.28),(1.58,-.57),(-8,-.57)]),np.array([(-.73,-.6),(-.22,-.6),(-.22,.0),(-.73,.0)]),np.array([(.22,-.6),(.73,-.6),(.73,.0),(.22,.0)])]); L=[(-2.48,-.03),(-1.03,-.03),(-1.03,.03),(1.03,.03),(1.03,.07),(8,.07),(8,1.38),(2.48,1.38),(2.48,1.98-s*0)]; U=[(u,1.98-s*(1 if abs(u)<1.7 else max(0,1-(abs(u)-1.7)/1.0))) for u in np.linspace(2.48,-2.48,30)]; zb=S.FB.zona([np.array(L+U)]); S.FA.mostra(S.FA.livello(za,9)); S.FB.mostra(S.FB.livello(zb,9)*casa)
    S.posa=posa; S.tutti=S.mo+[S.mol.o,S.mb,S.FA.o,S.FB.o]; return S
@ripresa
def d12_dentro():
    S=sez12(); ap=lambda f: sm(fra(f,6,22))-sm(fra(f,44,64)); m,_=mat('bollina12',c=(.93,.97,1),r=.3); rg=np.random.default_rng(3); L=np.array([(-7.8,-1.5),(-2.4,-1.5),(-.9,-1.25),(-.47,-.62),(-.47,-.10),(-.60,.10),(-.2,.62),(1.6,.80),(4.2,.74),(7.8,.74)]); D_=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]; stretto=np.interp(np.arange(0,D_[-1],.05),D_,[1,1,.75,.12,.10,.45,.8,.55,.52,.52]); n_=46; s0=rg.uniform(0,D_[-1],n_); la=rg.uniform(-1,1,n_); lato=np.where(rg.uniform(0,1,n_)<.5,1,-1); O=[]
    for k in range(n_): bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1); q=bpy.context.object; q.data.materials.append(m); [setattr(p,'use_smooth',True) for p in q.data.polygons]; q['nome']='acqua_casa'; q.scale=(.0068,)*3; O.append(q)
    corsa=np.cumsum([0]+[max(0,ap(f)) for f in range(1,140)])*.30
    def anim(f):
        S.posa(.02+.42*ap(f)); x=np.interp(f,np.arange(len(corsa)),corsa)
        for k,q in enumerate(O):
            z=(s0[k]+x)%D_[-1]; u=float(np.interp(z,D_,L[:,0])); v=float(np.interp(z,D_,L[:,1])); w=float(np.interp(z,np.arange(len(stretto))*.05,stretto))*la[k]
            if D_[2]<z<D_[5] and lato[k]>0: u=-u
            a=(D_[3]-.2<z<D_[5]); q.location=S.P(u+(w if a else 0),v+(0 if a else w*.72),-.05); q['nome']='acqua_rete' if v<-.3 else 'acqua_casa'
    return dict(n=74,anim=anim,camp=8,lastra=40,mobili=S.tutti+O,mar=.03)
@ripresa
def d12_granello(): S=sez12(True); S.posa(.14); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
exec(compile(open('/home/claude/corso/lezioni/D12/cambio12.py').read(),'cambio12.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/D12/cambio12a.py').read(),'cambio12a.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/D12/cambio12_b.py').read(),'cambio12_b.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/D12/cambio12c.py').read(),'cambio12c.py','exec'),globals())
