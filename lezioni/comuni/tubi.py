
def estrudi(nome,G,w0,w1,m,sm=.05,buchi=()):
    bm=bmesh.new(); V=[bm.verts.new((u*K,-v*K,w0*K)) for u,v in G]; f=bm.faces.new(V); r=bmesh.ops.extrude_face_region(bm,geom=[f]); vs=[e for e in r['geom'] if isinstance(e,bmesh.types.BMVert)]; bmesh.ops.translate(bm,verts=vs,vec=(0,0,(w1-w0)*K)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if sm: ed=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.6]; bmesh.ops.bevel(bm,geom=ed,offset=sm*K,segments=2,affect='EDGES',profile=.6,clamp_overlap=True)
    me=bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
def arco(r,a0,a1,n=24,c=(0,0)): return [(c[0]+r*math.cos(math.radians(a)),c[1]+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
def gruppo_t(O,nome=None):
    e=bpy.data.objects.new('grt',None); bpy.context.scene.collection.objects.link(e)
    for o in O:
        if o.parent is None: o.parent=e
        if nome: o['nome']=nome
    return e
class Cesoia:
    def __init__(s):
        def prendi_(q): A_,c=attrezzo(q); c.matrix_basis=W0.copy(); return unisci_b(A_.oggetti('a.'+q),'forbice_tubi')
        s.g=prendi_('cesoia_g'); s.b=prendi_('cesoia_l'); s.P=bpy.data.objects.new('perno',None); bpy.context.scene.collection.objects.link(s.P); s.P.location=(-3.45*K,.40*K,0); T=Matrix.Translation((3.45*K,-.40*K,0)); s.b.parent=s.P; s.b.matrix_parent_inverse=Matrix.Identity(4); s.b.matrix_basis=T; s.E=gruppo_t([s.g,s.P],None); s.oggetti=[s.g,s.b]; s.apri(40)
    def apri(s,g): s.P.rotation_euler=(0,0,-math.radians(g))
    def posa(s,x,y,z,giro=0.,rx=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(giro),4,'Z')@Matrix.Rotation(math.radians(rx),4,'Y')
class Calibratore:
    def __init__(s,r=.80):
        ac,_=mat('cal_a',c=(.62,.63,.64),m=1.,r=.26); sc,_=mat('cal_s',c=(.10,.10,.11),m=1.,r=.42); bl,_=mat('cal_b',c=(.02,.13,.42),r=.42,coat=.2); gr,_=mat('cal_g',c=(.35,.36,.38),r=.5); O=[cil('calibratore',[(.001,0),(r*.62,.0),(r*.92,.34),(r*.975,.7),(r*.975,2.75),(.001,2.75)],ac,48)]
        for k in range(4): q=scatola('cava',(0,0,0),(.05,.02,.20),sc,.004); a=k*math.pi/2+.4; q.matrix_world=Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,-r*.965*K,.165)); q['nome']='calibratore'; O.append(q)
        V,F=tornio([(r*.98*K,2.62*K),(r*1.02*K,2.74*K),(r*1.52*K,2.42*K),(r*1.62*K,2.50*K),(r*1.62*K,3.5*K),(.001,3.5*K)],24); O.append(nm(oggetto('corona',V,F,sc,False),'calibratore'))
        for k in range(6): q=scatola('dente',(0,0,0),(.030,.055,.05),ac,.004); a=k*math.pi/3; q.matrix_world=Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,-r*1.28*K,.258))@Matrix.Rotation(-.55,4,'X'); q['nome']='calibratore'; O.append(q)
        O.append(cil('calibratore',[(.001,3.4),(1.55,3.4),(1.75,3.7),(1.75,5.2),(1.5,5.6),(.001,5.6)],bl,40)); G=[(-4.6,-.75),(-4.9,0),(-4.6,.75),(-1.2,1.05),(1.2,1.05),(4.6,.75),(4.9,0),(4.6,-.75),(1.2,-1.05),(-1.2,-1.05)]; m_=estrudi('calibratore',G,5.0,7.0,bl,.25); O.append(m_)
        for x in (-3.6,3.6): O.append(cil('calibratore',[(.001,7.0),(.55,7.0),(.55,7.35),(.001,7.4)],gr,24)); O[-1].location=(x*K,0,0)
        s.E=gruppo_t(O,'calibratore'); s.oggetti=O; [o.__setitem__('nome','calibratore') for o in O]
    def posa(s,x,y,z,giro=0.,rx=0.,ry=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(giro),4,'Z')
class Telescopico:
    def __init__(s,r=1.0,nome='telescopico'):
        D=mats_tubo(); ot,_=mat('ottone_r',c=(.70,.50,.20),m=1.,r=.26); s.r=r; s.fin=[mat('fin_s',c=(.012,.012,.012),r=.8)[0],mat('fin_b',c=(.86,.87,.87),r=.35)[0]]; s.su=[]; s.giu=[]; s.W={0:[],1:[]}; s.B={0:[],1:[]}
        def lato(L,sg,k):
            q=lambda P: [(a,sg*b) for a,b in P][::sg]
            for pr in (0,1):
                P=[(r+.03,.12),(r+.17,.12)]
                if pr: P+=[(r+.17,.52),(r+.06,.60),(r+.06,1.02),(r+.17,1.10),(r+.17,1.60),(r+.06,1.68),(r+.06,2.08),(r+.17,2.16)]
                P+=[(r+.17,2.35),(r+.24,2.45),(r+.24,2.58),(r+.19,2.65),(r+.03,2.65)]; o=cil(nome,q(P),D['inox'],56,True); o.hide_render=bool(pr); L.append(o); s.B[k].append(o)
            L.append(cil(nome,q([(r+.02,-.42),(r+.30,-.42),(r+.36,-.36),(r+.36,.05),(r+.30,.11),(r+.02,.11)]),ot,56,True)); L.append(cil(nome,q([(.72,-1.35),(r+.26,-1.35),(r+.30,-1.29),(r+.30,-.50),(r+.26,-.44),(.72,-.44)]),ot,6,True,False))
            for j in range(4):
                a=j*math.pi/2+.30
                for q_,(la,al_,ra) in enumerate(((.84,.40,.330),(.68,.28,.345))): w=scatola('finestra',(0,0,0),(la*K,.10*K,al_*K),s.fin[0],.001); w.matrix_basis=Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,-(r+ra)*K,sg*-.155*K)); w['nome']='finestrella'; L.append(w); q_ and s.W[k].append(w)
        lato(s.su,1,0); lato(s.giu,-1,1); s.su.append(cil(nome,[(.98,-5.55),(1.30,-5.55),(1.34,-5.45),(1.34,-4.95),(1.22,-4.85),(1.22,-1.40),(.98,-1.40)],ot,56,True)); s.giu.append(cil(nome,[(.70,1.30),(.93,1.30),(.93,5.2),(.70,5.2)],ot,48,True)); s.E=gruppo_t(s.su,None); s.G=gruppo_t(s.giu,None); s.G.parent=s.E; s.oggetti=s.su+s.giu; s.apri(6.8)
    def apri(s,C): s.G.location=(0,0,-C*K)
    def vede(s,k,si): [setattr(w.material_slots[0],'link','OBJECT') or setattr(w.material_slots[0],'material',s.fin[1 if si else 0]) for w in s.W[k]]
    def pressato(s,k,si): s.B[k][0].hide_render=bool(si); s.B[k][1].hide_render=not si
    def posa(s,x,y,z,M=None): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@(M or Matrix.Identity(4))
class Pressa:
    def __init__(s):
        s.A,s.c=attrezzo('pressatrice'); O=s.A.oggetti('a.pressatrice'); s.oggetti=O; J=[O[0],O[1]]; V=[O[2],O[3]]; s.J=[]
        for j,v,sg in zip(J,V,(1,-1)):
            e=bpy.data.objects.new('gan',None); bpy.context.scene.collection.objects.link(e); e.parent=s.c; e.matrix_parent_inverse=Matrix.Identity(4)
            b=j.matrix_basis.copy(); j.parent=e; j.matrix_parent_inverse=Matrix.Identity(4); j.matrix_basis=b; s.J.append((e,Vector((-4.7,0,sg*1.2)),sg))
        s.apri(0)
    def apri(s,g): [setattr(e,'matrix_basis',Matrix.Translation(p)@Matrix.Rotation(math.radians(-sg*g),4,'Y')@Matrix.Translation(-p)) for e,p,sg in s.J]
    def posa(s,x,y,z,giro=90.,rx=0.): s.c.matrix_basis=W0@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(giro),4,'Y')@Matrix.Rotation(math.radians(rx),4,'Z')
# ---------- rame: tubo, manicotto lungo a pressare senza battuta, tagliatubi piccolo, collare con la gomma ----------
def m_rame(vecchio=True):
    m,n=mat('rame_v' if vecchio else 'rame_n',c=(.62,.27,.13) if vecchio else (.80,.38,.21),m=1.,r=.34 if vecchio else .20); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':4.0,'Detail':6.0}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements
    if vecchio: e[0].position=.32; e[0].color=(.20,.085,.045,1); e[1].position=.62; e[1].color=(.66,.29,.14,1)
    else: e[0].position=.3; e[0].color=(.74,.34,.19,1); e[1].position=.7; e[1].color=(.84,.42,.25,1)
    n.su('Base Color',q.outputs[0]); r=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.46 if vecchio else .26,'To Max':.28 if vecchio else .16}); n.su('Roughness',r.outputs[0]); return m
def rame(y0,y1,nome='tubo_rame',r=.9,vecchio=True):
    m=m_rame(vecchio); t,_=mat('rame_t',c=(.86,.46,.27),m=1.,r=.16); d,_=mat('rame_d',c=(.16,.065,.035),m=.6,r=.6); L=[cil(nome,[(r-.10,y0),(r,y0),(r,y1),(r-.10,y1)],m,56,True)]
    for y,sg in ((y0,-1),(y1,1)): V,F=tornio([((r-.10)*K,(y+.003*sg)*K),(r*K,(y+.003*sg)*K)],56); L.append(nm(oggetto('bordo_r',V,F if sg<0 else [tuple(reversed(f)) for f in F],t,False),nome)); L.append(cil(nome,[(r-.10,y),(r-.10,y-sg*1.6),(.001,y-sg*1.6)][::1 if sg<0 else -1],d,40))
    return L
class Manicotto5:
    def __init__(s,L=8.8,r=.9,nome='manicotto5'):
        m=m_rame(False); s.P={}; h=L/2; s.L=L; O=[cil(nome,[(r+.02,-h+1.5),(r+.13,-h+1.5),(r+.13,h-1.5),(r+.02,h-1.5)],m,56,True)]
        for k,sg in ((0,1),(1,-1)):
            for pr in (0,1):
                a=h-1.5; P=[(r+.02,a),(r+.13,a)]
                if pr: P+=[(r+.13,a+.10),(r+.035,a+.20),(r+.035,a+.55),(r+.13,a+.64),(r+.16,a+.72),(r+.20,a+.86),(r+.20,a+1.0),(r+.16,a+1.14),(r+.12,a+1.2),(r+.035,a+1.26),(r+.035,a+1.40),(r+.10,a+1.5)]
                else: P+=[(r+.13,a+.62),(r+.22,a+.72),(r+.30,a+.86),(r+.30,a+1.02),(r+.22,a+1.16),(r+.13,a+1.24),(r+.13,a+1.42),(r+.16,a+1.5)]
                P+=[(r+.02,a+1.5)]; o=cil(nome,[(x,sg*y) for x,y in P][::sg],m,56 if not pr else 56,True); o.hide_render=bool(pr); s.P[k,pr]=o; O.append(o)
        s.E=gruppo_t(O,nome); s.oggetti=O
    def pressato(s,k,si): s.P[k,0].hide_render=bool(si); s.P[k,1].hide_render=not si
    def posa(s,x,y,z): s.E.matrix_world=Matrix.Translation(v3(x,y,z))
class MiniTaglia:
    def __init__(s,r=.9):
        bl,_=mat('tagl_b',c=(.55,.12,.02),r=.38,coat=.3); ac,_=mat('tagl_a',c=(.62,.63,.64),m=1.,r=.22); ne,_=mat('tagl_n',c=(.03,.03,.033),r=.5); s.r=r; G=arco(2.35,62,298,30)+[(1.75,-2.05),(1.75,-1.15),(.55,-1.25)]+arco(1.42,292,68,22)+[(.55,1.25),(1.75,1.15),(1.75,2.05)]; O=[estrudi('tagliatubi',G,-.70,.70,bl,.10)]; O.append(estrudi('tagliatubi',[(1.55,-2.0),(2.75,-1.5),(2.75,1.5),(1.55,2.0)],-.70,.70,bl,.10))
        for a in (140,220): q=cil('tagliatubi',[(.001,-.66),(.34,-.66),(.34,.66),(.001,.66)],ac,28); q.location=((r+.35)*math.cos(math.radians(a))*K,-(r+.35)*math.sin(math.radians(a))*K,0); O.append(q)
        s.w=cil('tagliatubi',[(.001,-.16),(.30,-.16),(.30,-.05),(.66,0),(.30,.05),(.30,.16),(.001,.16)],ac,40); s.v=bpy.data.objects.new('slitta',None); bpy.context.scene.collection.objects.link(s.v); s.w.parent=s.v; q=cil('tagliatubi',[(.001,0),(.62,0),(.72,.10),(.72,1.05),(.62,1.15),(.001,1.15)],ne,14,False,False); q.parent=s.v; q.matrix_basis=Matrix.Translation((2.15*K,0,0))@Matrix.Rotation(math.pi/2,4,'Y'); u=cil('tagliatubi',[(.001,0),(.24,0),(.24,2.0),(.001,2.0)],ac,20); u.parent=s.v; u.matrix_basis=Matrix.Translation((.35*K,0,0))@Matrix.Rotation(math.pi/2,4,'Y'); s.E=gruppo_t(O+[s.v],None); s.oggetti=O+[s.w,q,u]; [o.__setitem__('nome','tagliatubi') for o in s.oggetti]; s.stringi(0)
    def stringi(s,p): s.v.location=((s.r+.66+.02-.10*p)*K,0,0)
    def posa(s,x,y,z,giro): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(giro),4,'Z')
class Collare5:
    def __init__(s,r=.9,L=6.0,nome='collare5'):
        ac,_=mat('coll_a',c=(.58,.59,.60),m=1.,r=.30); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); vi,_=mat('coll_v',c=(.70,.71,.72),m=1.,r=.2); ne,_=mat('buio_p',c=(.006,.006,.006),r=1.); s.r=r; R=r+.42; h=L/2; s.F=bpy.data.objects.new('guscio_d',None); s.D=bpy.data.objects.new('guscio_t',None); [bpy.context.scene.collection.objects.link(e) for e in (s.F,s.D)]; s.oggetti=[]
        def meta(sg,e):
            for ra,rb,mm,hh in ((r+.02,r+.34,go,h+.05),(r+.34,R,ac,h)):
                n_=28; V=[]; A0=math.radians(4); 
                for y in (-hh,hh):
                    for q in (ra,rb): V+=[(q*math.cos(A0+(math.pi-2*A0)*i/n_),-sg*q*math.sin(A0+(math.pi-2*A0)*i/n_),y) for i in range(n_+1)]
                k=n_+1; F=[]
                for i in range(n_): F+=[(i,i+1,k+i+1,k+i),(2*k+i,3*k+i,3*k+i+1,2*k+i+1),(k+i,k+i+1,3*k+i+1,3*k+i),(i,2*k+i,2*k+i+1,i+1)]
                F+=[(0,k,3*k,2*k),(n_,2*k+n_,3*k+n_,k+n_)]; bm=bmesh.new(); W=[bm.verts.new([c*K for c in v]) for v in V]; [bm.faces.new([W[i] for i in f]) for f in F]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.append(mm); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o.modifiers.new('s','EDGE_SPLIT').split_angle=.7; o.parent=e; s.oggetti.append(o)
            q=scatola(nome,(-(R+.62)*K,-sg*.17*K,0),(1.35*K,.16*K,L*K),ac,.004); q.parent=e; s.oggetti.append(q)
        meta(1,s.F); meta(-1,s.D); p=cil(nome,[(.001,-h-.1),(.17,-h-.1),(.17,h+.1),(.001,h+.1)],vi,20); p.parent=s.D; p.location=((R+.12)*K,0,0); s.oggetti.append(p); s.V=[]
        for y in (h*.58,-h*.58):
            e=bpy.data.objects.new('vite',None); bpy.context.scene.collection.objects.link(e); L_=[]; V,F=tornio([(.001,.34*K),(.24*K,.34*K),(.36*K,.22*K),(.38*K,0),(.17*K,0),(.17*K,-1.5*K),(.001,-1.5*K)],28); a=oggetto(nome,V,[tuple(reversed(f)) for f in F],vi); L_.append(a)
            for g in (0,math.pi/2): c=scatola(nome,(0,0,.335*K),(.40*K,.075*K,.03*K),ne); c.rotation_euler=(0,0,g+.4); L_.append(c)
            for o in L_: o.parent=e; o['nome']='vite5'; s.oggetti.append(o)
            s.V.append((e,y))
        [o.__setitem__('nome',nome) for o in s.oggetti if o.get('nome')!='vite5']; s.E=gruppo_t([s.D,s.F]+[e for e,_ in s.V],None); s.R=R; s.apri(0); s.viti(0,0)
    def apri(s,g): c=(s.R+.12)*K; s.F.matrix_basis=Matrix.Translation((c,0,0))@Matrix.Rotation(math.radians(g),4,'Z')@Matrix.Translation((-c,0,0)); s.g=g
    def viti(s,a,b):
        for (e,y),t in zip(s.V,(a,b)): e.matrix_basis=Matrix.Translation((-(s.R+.72)*K,-(.30+1.15*(1-t))*K,y*K))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(-t*2*math.pi*4,4,'Z')
    def mostra_viti(s,si): [setattr(o,'hide_render',not si) for o in s.oggetti if o.get('nome')=='vite5']
    def testa(s,k):
        e=s.V[k][0]; bpy.context.view_layer.update(); p=e.matrix_world@Vector((0,0,.34*K)); return (p.x/K,p.z/K,-p.y/K)
    def posa(s,x,y,z,giro=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(giro),4,'Z')
