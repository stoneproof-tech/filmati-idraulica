
def taglia_dietro(o,y=0.0):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_co=(-o.location.x*0,y-o.location.y,0),plane_no=(0,-1,0),clear_outer=True); bm.to_mesh(o.data); bm.free(); o.data.update(); return o
def acqua_sez():
    m=bpy.data.materials.new('acqua_sez'); n=N(m); n.su('Base Color',(.20,.40,.43,1)); n.su('Roughness',.12); n.su('Alpha',.80); n.su('Specular IOR Level',.35); return m
def luce_studio(cx=-1.9,cz=-2.2):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND'); e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=hdr('apartment'); t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.65
    for n,p,dim,en,c in (('a',(cx-7,-9,5),(7,7),900,(1,.97,.93)),('b',(cx+7,-10,2),(5,7),420,(.93,.96,1)),('c',(cx,-2.5,4.5),(8,1.5),220,(1,.95,.88))):
        l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=dim; l.energy=en; l.color=c; o=bpy.data.objects.new(n,l); o.location=p; o.rotation_euler=(Vector((cx,0,cz))-Vector(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o)
PC_E=[(.62,.0),(.655,.015),(.665,.06),(.655,.12),(.635,.22),(.60,.33),(.545,.44),(.465,.54),(.36,.615),(.25,.655),(.205,.70),(.195,.80),(.19,.98),(.165,1.02),(.125,1.03)]; PC_I=[(.125,.98),(.13,.75),(.12,.62),(.30,.56),(.42,.47),(.50,.36),(.555,.24),(.585,.12),(.59,.05),(.60,.01)]
def coppa_def(g):
    O=[]
    for r,z in PC_E+PC_I:
        t=min(1,z/.66); gonf=1+.16*math.sin(min(1,z/.6)*math.pi); z1=z*(1-.52*t**.7) if z<.66 else z-.66*.52; z2=z*(1+.10*t) if z<.66 else z+.066; s=1-.05*math.sin(min(1,z/.6)*math.pi)
        O.append((r*(1+(gonf-1)*max(0,g))*(1+(s-1)*max(0,-g)),z+(z1-z)*max(0,g)+(z2-z)*max(0,-g)))
    return O
def freccia(nome,P,w,m,punta=.30,y=-.10):
    P=curva([Vector((p[0],0,p[1])) for p in P],.05,.25) if len(P)>2 else [Vector((p[0],0,p[1])) for p in P]
    L=[0]; [L.append(L[-1]+(P[i]-P[i-1]).length) for i in range(1,len(P))]; T=L[-1]; A=[];B=[]; fine=T-punta
    def al(s):
        for i in range(1,len(P)):
            if L[i]>=s or i==len(P)-1: k=(s-L[i-1])/max(1e-6,L[i]-L[i-1]); return P[i-1].lerp(P[i],k),(P[i]-P[i-1]).normalized()
    k=max(2,int(fine/.05))
    for i in range(k+1): p,t=al(fine*i/k); n=Vector((-t.z,0,t.x)); A.append(p+n*w/2); B.append(p-n*w/2)
    p,t=al(fine); n=Vector((-t.z,0,t.x)); q,_=al(T); V=[(v.x,yy,v.z) for yy in(y,y-.03) for v in A+B+[p+n*w*1.25,q,p-n*w*1.25]]; m_=len(A)*2+3; F=[]
    for i in range(len(A)-1): a,b,c,d=i,i+1,len(A)+i+1,len(A)+i; F+=[(m_+a,m_+b,m_+c,m_+d)]
    c=len(A)*2; F.append((m_+c,m_+c+1,m_+c+2)); o=oggetto(nome,V,F,m,False); return o
class Sez: pass
def sezione(liv=LIV,sinistra='aperto',coppa=True,grasso=True,luci=True,cam_=None,rosso=True):
    S=Sez(); ino=acciaio(); ta=taglio_mat('taglio_acciaio',(.16,.17,.18)); p=pp(); tp_=taglio_mat('taglio_pp',(.50,.60,.70)); scuro,_=mat('nero',c=(.012,.012,.013),r=.55); S.acq=acqua_sez(); S.scuro=scuro; S.ino=ino
    for cx in CX:
        o,_,zf=vasca(cx,ino); nm(taglia_dietro(o),'vasca'); P=profilo_vasca()+[(HW-.60,-1.855),(HW-.555,ZF+.0)]
        for s in (1,-1): nm(lastra('taglio_vasca',[(cx+s*(HW-d),z) for d,z in P],.034,ta),'vasca')
        nm(mezzo_tornio('piletta',[(.555,ZF),(.53,ZF+.012),(.47,ZF+.008),(.435,ZF-.03),(.42,ZF-.10),(.41,ZF-.42),(.36,ZF-.52),(.20,ZF-.56),(.19,ZF-.72),(.23,ZF-.72),(.24,ZF-.60),(.40,ZF-.56),(.46,ZF-.44),(.47,ZF-.12),(.555,ZF-.03)],ino,ta,40,cx),'piletta'); nm(mezzo_tornio('ghiera',[(.205,ZF-.86),(.335,ZF-.86),(.335,ZF-.62),(.205,ZF-.62)],p,tp_,40,cx),'ghiera')
    for a,b in ((-6.24,-5.6),(-2.2,-1.7),(1.7,2.34)): nm(lastra('taglio_piastra',[(a,PIANO),(b,PIANO)],.034,ta),'lavello'); nm(scatola('piastra_d',((a+b)/2,1.2,PIANO-.012),(b-a,2.4,.02),ino),'lavello')
    nm(scatola('piastra_f',(-1.95,2.4,PIANO-.012),(8.6,.75,.02),ino),'lavello')
    leg,n=mat('legno_t',c=lin('#b98d5e'),r=.5); [nm(scatola('piano',((a+b)/2,1.5,-.2),(b-a,3,.4),leg),'piano') for a,b in ((-11,-6.2),(2.3,7))]
    mu,n=mat('muro_s',c=(.62,.60,.56),r=.9); tc=n('ShaderNodeTexCoord'); no=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':9.0,'Detail':6.0}); bu=n('ShaderNodeBump',{'Height':no.outputs[0],'Strength':.35,'Distance':.05}); n.su('Normal',bu.outputs[0]); fo,_=mat('fondo_s',c=(.155,.185,.215),r=.95); scatola('fondo',(-2,3.3,-3),(40,.1,24),fo); T=Q['tee']; E=Q['esce']; t0,t1=Q['testa0'],Q['testa1']
    nm(scatola('muro1',(4.6,1.5,(E+.13-.4)/2),(4.0,3,-.4-(E+.13)),mu),'muro'); nm(scatola('muro2',(4.6,1.5,(E-.30-8)/2),(4.0,3,8+(E-.30)),mu),'muro')
    nm(mezzo_tubo('tubo',[(0,ZF-.66),(0,T+.22)],.20,.17,p,tp_),'tubo'); nm(mezzo_tubo('unione',[(-3.9,ZF-.66),(-3.9,T+.01),(-.22,T-.03)],.20,.17,p,tp_,16,.05,.34),'unione')
    for a0,a1,z0,z1 in ((0,math.pi/2,T-.36,T+.30),(math.pi/2,math.pi,T+.15,T+.30),(math.pi/2,math.pi,T-.36,T-.21)): nm(mezzo_tornio('tee',[(.205,z0),(.255,z0),(.255,z1),(.205,z1)],p,tp_,20,0,a0,a1),'unione')
    nm(mezzo_tornio('ghiera',[(.205,t0-.03),(.33,t0-.03),(.33,t0+.20),(.205,t0+.20)],p,tp_),'ghiera')
    nm(mezzo_tornio('testa',[(.21,t0+.02),(.30,t0),(.40,t0-.08),(.415,t0-.16),(.415,t1+.12),(.375,t1+.10),(.375,t1-.06),(.34,t1-.06),(.34,t0-.14),(.19,t0-.08)],p,tp_,20,0,math.pi/2,math.pi),'sifone')
    nm(mezzo_tornio('testa',[(.21,t0+.02),(.30,t0),(.40,t0-.08),(.415,t0-.155),(.415,E+.17),(.34,E+.17),(.34,t0-.14),(.19,t0-.08)],p,tp_,20,0,0,math.pi/2),'sifone'); nm(mezzo_tornio('testa',[(.415,E-.17),(.415,t1+.12),(.375,t1+.10),(.375,t1-.06),(.34,t1-.06),(.34,E-.17)],p,tp_,20,0,0,math.pi/2),'sifone')
    nm(mezzo_tubo('pescante',[(0,T-.30),(0,Q['pesca'])],.19,.165,p,tp_),'sifone'); H=t1-Q['fondo']; c0=t1+.10; nm(mezzo_tornio('bicchiere',[(r,z+c0) for r,z in [(.445,0),(.455,-.03),(.455,-.26),(.43,-.30),(.405,-.34),(.385,-H+.12),(.33,-H-.02),(.20,-H-.09),(.001,-H-.10),(.001,-H-.07),(.19,-H-.06),(.30,-H+.0),(.352,-H+.14),(.372,-.12),(.385,0)]],p,tp_),'bicchiere')
    nm(mezzo_tubo('scarico',[(.36,E),(2.70,E-.04)],.20,.17,p,tp_),'scarico'); gr,_=mat('pp_grigio',c=(.42,.43,.44),r=.4); nm(mezzo_tubo('scarico',[(2.62,E-.04),(6.6,E-.12)],.235,.20,gr,taglio_mat('tg',(.25,.27,.3))),'scarico')

    A=lambda o:(nm(o,'acqua'),setattr(o.location,'y',.012),o)[2]; S.tubi=[A(mezzo_tubo('acqua',[(0,ZF-.552),(0,Q['pesca']+.02)],.166,0,S.acq)),A(mezzo_tubo('acqua',[(-3.9,ZF-.552),(-3.9,T+.01),(-.168,T-.03)],.166,0,S.acq,None,16,.05,.34)),A(mezzo_tornio('acqua',[(.20,E-.17),(.335,E-.17),(.335,t1-.05),(.365,t1-.06),(.345,-4.93),(.29,-5.04),(.001,-5.07),(.001,Q['pesca']),(.20,Q['pesca'])],S.acq))]
    for cx in CX: S.tubi.append(A(mezzo_tornio('acqua',[(.001,ZF+.01),(.43,ZF+.01),(.405,ZF-.42),(.35,ZF-.51),(.16,ZF-.55),(.001,ZF-.55)],S.acq,None,40,cx)))
    S.vas={}; S.liv={}
    S.gra=grasso_mat(); [setattr(e,'color',c) for e,c in zip(next(x for x in S.gra.node_tree.nodes if x.type=='VALTORGB').color_ramp.elements,((.10,.045,.012,1),(.36,.20,.05,1),(.62,.42,.12,1)))]; S.tappo=[]
    if grasso:
        rg=np.random.default_rng(4); pr=[(.001,-5.06),(.20,-5.05),(.30,-5.0),(.348,-4.88),(.358,-4.62),(.355,-4.42),(.31,-4.34),(.25,-4.36),(.205,-4.42),(.195,-4.70),(.158,-4.62),(.12,-4.44),(.06,-4.38),(.001,-4.36)]; o=mezzo_tornio('tappo',pr,S.gra,S.gra,48); o.location.y=-.006
        d=o.modifiers.new('d','DISPLACE'); tx=bpy.data.textures.new('gr','CLOUDS'); tx.noise_scale=.10; d.texture=tx; d.strength=.05; d.mid_level=.5; nm(o,'grasso'); S.tappo.append(o); o['nome']='grasso'
    fo_=bpy.data.materials.new('fr'); n=N(fo_); n.n.remove(n.b); e=n('ShaderNodeEmission',{'Color':(*lin('#ff7a1a'),1),'Strength':1.0}); n.t.links.new(e.outputs[0],n.o.inputs[0]); S.mfr=fo_; S.coppa=None; S.gom=gomma()
    if coppa: S.man=nm(oggetto('manico',*tornio([(.001,.70),(.11,.70),(.112,.9),(.112,4.62),(.085,4.79),(.001,4.825)],40),legno()),'ventosa')
    S.leg=None
    if sinistra=='straccio':
        t,P,z0=panno_ogg(); q=P[59]-np.array([0,0,z0]); n_=int(math.sqrt(len(q))); t.data.vertices.foreach_set('co',(q+np.array([-3.9,0,ZF])).ravel().astype(np.float32)); t.data.update(); bm=bmesh.new(); bm.from_mesh(t.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y<-.02],context='VERTS'); bm.to_mesh(t.data); bm.free(); b=mezzo_tornio('panno_dentro',[(.001,ZF+.20),(.18,ZF+.22),(.34,ZF+.12),(.47,ZF+.05),(.42,ZF-.06),(.40,ZF-.34),(.25,ZF-.42),(.001,ZF-.40)],t.data.materials[0],None,40,-3.9); b.location.y=-.02; d=b.modifiers.new('d','DISPLACE'); tx=bpy.data.textures.new('pn','CLOUDS'); tx.noise_scale=.16; d.texture=tx; d.strength=.10; nm(b,'straccio')
    if luci: luce_studio()
    return S
def sez_livello(S,cx,liv,onda=None):
    P=profilo_vasca()+[(HW-.60,-1.855),(HW-.44,ZF+.02)]; o=S.vas.get(cx)
    if o: m=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(m); S.vas[cx]=None
    if liv<ZF+.05: return
    zs=[p[1] for p in P][::-1]; ds=[p[0] for p in P][::-1]; w=HW-float(np.interp(liv,zs,ds))-.012; L=[(cx-w,liv)]+[(cx-(HW-d)+.014,z) for d,z in P if z<liv]; Rr=[(cx+(HW-d)-.014,z) for d,z in P if z<liv][::-1]+[(cx+w,liv)]; k=40; su=[]
    for i in range(1,k): x=cx+w-2*w*i/k; su.append((x,liv+(onda(x-cx) if onda else 0)))
    G=L+Rr+su; n=len(G); V=[(x,.014,z) for x,z in G]+[(x,1.75,z) for x,z in G]; F=[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]; o=nm(oggetto('acqua',V,F,S.acq,False),'acqua'); S.vas[cx]=o
def sez_coppa(S,g,dz=0,x=0):
    o=S.coppa
    if o: m=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(m)
    o=mezzo_tornio('coppa',[(r,z+APP_Z+dz) for r,z in coppa_def(g)],S.gom,S.gom_t,44); o.location.y=-.008; S.coppa=nm(o,'ventosa'); S.man.location=(x,0,APP_Z+dz-.343*max(0,g)+.066*max(0,-g))
def particelle(S,n=90,seme=6):
    m,_=mat('part',c=(.95,.97,.97),r=.3); me=bpy.data.meshes.new('pt'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=10,v_segments=6,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); rg=np.random.default_rng(seme); S.pt=[]; T=Q['tee']
    S.vie={'d':curva([Vector(p) for p in ((0,0,ZF+.3),(0,0,-4.86),(.27,0,-4.86),(.27,0,Q['esce']-.05),(.8,0,Q['esce']-.06),(6.5,0,Q['esce']-.12))],.05,.16),'s':curva([Vector(p) for p in ((-3.9,0,ZF+.3),(-3.9,0,T+.01),(0,0,T-.03),(0,0,-4.86),(.27,0,-4.86),(.27,0,Q['esce']-.05),(.8,0,Q['esce']-.06),(6.5,0,Q['esce']-.12))],.05,.16)}; S.vl={}
    for k,P in S.vie.items(): L=np.concatenate([[0],np.cumsum([(P[i]-P[i-1]).length for i in range(1,len(P))])]); S.vl[k]=(np.array([[p.x,p.z] for p in P]),L)
    for i in range(n): k='d' if rg.uniform()<.62 else 's'; o=bpy.data.objects.new('particella',me); r=rg.uniform(.010,.020); o.scale=(r,r,r); bpy.context.scene.collection.objects.link(o); S.pt.append([o,k,rg.uniform(.2,2.6 if k=='d' else 6.6),rg.uniform(-.11,.11)])
def part_posa(S,sposta,fine=None):
    for o,k,s,l in S.pt:
        P,L=S.vl[k]; q=s+(sposta[k] if isinstance(sposta,dict) else sposta); q=q%(L[-1]*.98) if fine else min(max(q,.05),(2.75 if k=='d' else 6.7)); x=np.interp(q,L,P[:,0]); z=np.interp(q,L,P[:,1]); x2=np.interp(q+.03,L,P[:,0]); z2=np.interp(q+.03,L,P[:,1]); d=math.hypot(x2-x,z2-z) or 1; o.location=(x-(z2-z)/d*l,-.012,z+(x2-x)/d*l)
def cam_larga(): return camera((-1.72,-14.3,.35),(-1.72,0,-2.36),50,22,(0,0,-3))
def cam_stretta(x=.62): return camera((x,-10.3,-1.75),(x,0,-3.20),50,22,(0,0,-3))
def gom_taglio(S): S.gom_t,_=mat('gomma_t',c=lin('#c2452f'),r=.6)
@ripresa
def sez_unione():
    S=sezione(coppa=False); cam_larga()
    def anim(f):
        liv=mix(-1.35,LIV,sm(fra(f,0,60))); [sez_livello(S,cx,liv) for cx in CX]
    return dict(n=62,anim=anim,bordo=(.10,.90,.25,.90),camp=8)
def spruzzo(S,n=70):
    m,_=mat('goccia',c=(.55,.75,.78),r=.08,spec=.8); me=bpy.data.meshes.new('gc'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); rg=np.random.default_rng(8); S.gc=[]
    for i in range(n): o=bpy.data.objects.new('goccia',me); bpy.context.scene.collection.objects.link(o); S.gc.append((o,rg.integers(0,3),rg.uniform(0,7),rg.normal()*.055,rg.uniform(.13,.27),rg.uniform(.02,.06),rg.uniform(0,.5)))
@ripresa
def sez_aperta():
    S=sezione(coppa=True); gom_taglio(S); particelle(S); spruzzo(S); cam_larga(); T=22.5; f1=freccia('freccia',[(0,-1.75),(0,-3.0),(-3.9,-3.0),(-3.9,-1.35)],.13,S.mfr)
    def anim(f):
        g=ciclo(f,T,.30)*1.15-.15; t=(f%T)/T; sp=sm(t/.30)*(1-sm((t-.42)/.4)); sez_coppa(S,g); sez_livello(S,0,LIV-.02*sp); sez_livello(S,-3.9,LIV+.02*sp,lambda x:.42*sp*math.exp(-(x/.17)**2)+.05*sp*math.cos(x*9)*math.exp(-abs(x))); part_posa(S,{'d':-.05*g,'s':-.75*g}); f1.hide_render=not(.04<t<.46)
        for o,k,t0,vx,vz,r,y in S.gc:
            a=(f%T)-T*.16-t0; z=LIV+.25+vz*a-.0125*a*a; vis=0<=a and z>LIV-.05; o.hide_render=bool(not vis)
            if vis: o.location=(-3.9+vx*a,y*.4,z); o.scale=(r,r,r*1.15)
    return dict(n=T,anim=anim,bordo=(.10,.84,.22,1.0),camp=8)
@ripresa
def sez_chiusa():
    S=sezione(coppa=True,sinistra='straccio'); gom_taglio(S); particelle(S); cam_larga(); T=22.5; f1=freccia('freccia',[(0,-1.75),(0,-4.45)],.13,S.mfr)
    def anim(f):
        g=ciclo(f,T,.30)*1.15-.15; t=(f%T)/T; sez_coppa(S,g); [sez_livello(S,cx,LIV) for cx in CX]; part_posa(S,{'d':.10*g,'s':.03*g}); f1.hide_render=not(.04<t<.46); [setattr(q[0],'hide_render',True) for q in S.pt if q[1]=='s' and q[2]<.95]; S.tappo[0].location.z=-.035*max(0,g)
    return dict(n=T,anim=anim,bordo=(.10,.84,.02,1.0),camp=8)
@ripresa
def sez_copre():
    S=sezione(coppa=True,sinistra='straccio'); gom_taglio(S); camera((.1,-7.6,-.55),(.1,0,-1.42),50,22,(0,0,-1.5))
    def anim(f): sez_coppa(S,0,(1-sm(fra(f,0,26)))*1.6); sez_livello(S,0,LIV,lambda x:.01*math.sin(9*abs(x)-f*.6)*math.exp(-abs(x))*(1-sm(fra(f,26,40))))
    return dict(n=42,anim=anim,bordo=(.22,.78,.16,1.0),camp=8)
def pezzi_grasso(S,n=22,seme=3):
    rg=np.random.default_rng(seme); S.pz=[]
    for i in range(n):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
        for v in bm.verts: v.co*=1+.35*math.sin(v.co.x*3+i)*math.cos(v.co.y*4+i*2)*math.sin(v.co.z*3.3+i*.7)
        me=bpy.data.meshes.new('pz'); bm.to_mesh(me); bm.free(); me.materials.append(S.gra); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('pezzo',me); bpy.context.scene.collection.objects.link(o); o['nome']='grasso'; r=rg.uniform(.055,.12); o.scale=(r,r*.8,r*rg.uniform(.7,1.1)); o.hide_render=True; S.pz.append((o,rg.uniform(2.55,3.25),rg.uniform(-.06,.06),rg.uniform(.8,1.15),rg.uniform(0,6)))
@ripresa
def sez_rompe():
    S=sezione(coppa=True,sinistra='straccio'); gom_taglio(S); particelle(S,110); pezzi_grasso(S); cam_stretta(); T=16; K=T*5; w=mezzo_tubo('acqua',[(.36,Q['esce']-.05),(6.5,Q['esce']-.13)],.115,0,S.acq); nm(w,'acqua'); w.location.y=.012; w.hide_render=True; fr=[freccia('giu',[(0,-2.62),(0,-4.40)],.11,S.mfr),freccia('su',[(0,-4.40),(0,-2.62)],.11,S.mfr)]
    def anim(f):
        t=(f%T)/T; c=f//T; amp=min(1,.45+.14*c) if f<K else 0
        if f<K:
            g=ciclo(f,T)*1.3-.3; sez_coppa(S,g); o=S.tappo[0]; o.location.z=-.03+(-.06*max(0,g)+.10*max(0,-g))*amp*1.3; part_posa(S,{'d':(.45*g)*amp,'s':.04*g}); fr[0].hide_render=not(.03<t<.40); fr[1].hide_render=not(.50<t<.86); liv=LIV
            for i,(o,s,l,v,a) in enumerate(S.pz): o.hide_render=bool(not(i<c*2-1)); P,L=S.vl['d']; q=s-.10+.45*g*amp*.5; o.location=(np.interp(q,L,P[:,0])+l,-.02,np.interp(q,L,P[:,1])+.18); o.rotation_euler=(a,a+f*.05,0)
        else:
            u=f-K; [setattr(x,'hide_render',True) for x in fr+S.tappo]; sez_coppa(S,0,0 if u<10 else 0); part_posa(S,{'d':u*.26,'s':0},True); liv=LIV-.0085*u; w.hide_render=u<7; fz=min(1,max(.03,(u-7)/9)); w.scale.x=fz; w.location.x=.36*(1-fz)
            for i,(o,s,l,v,a) in enumerate(S.pz): P,L=S.vl['d']; q=s-.45+u*.20*v; o.hide_render=bool(q>L[-1]*.97); o.location=(np.interp(q,L,P[:,0]),-.03,np.interp(q,L,P[:,1])+l*.6); o.rotation_euler=(a+u*.2,a+u*.13,0)
        sez_livello(S,0,liv); sez_livello(S,-3.9,LIV)
    return dict(n=K+46,anim=anim,bordo=(.26,1.0,.01,.99),camp=8)

def sotto(con_bicchiere=True,bac=None):
    S=Sez(); ino=acciaio(); p=pp(); scuro,_=mat('nero',c=(.012,.012,.013),r=.55); mel,n=mat('melamina',c=(.36,.34,.31),r=.5); mur,n=mat('muro_v',c=(.225,.215,.20),r=.9); tc=n('ShaderNodeTexCoord'); no=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':7.0,'Detail':6.0}); bu=n('ShaderNodeBump',{'Height':no.outputs[0],'Strength':.12,'Distance':.05}); n.su('Normal',bu.outputs[0]); S.pp=p; S.ino=ino; S.scuro=scuro
    for cx in CX: o,_,zf=vasca(cx,ino); nm(o,'vasca')
    nm(scatola('fianco_s',(-6.55,.2,-3.6),(.18,5.4,7.4),mel),'mobile'); nm(scatola('fianco_d',(2.75,.2,-3.6),(.18,5.4,7.4),mel),'mobile'); nm(scatola('fondo_m',(-1.9,.2,-7.35),(9.4,5.6,.18),mel),'mobile'); nm(scatola('dietro',(-1.9,2.75,-3.6),(9.4,.1,7.6),mur),'muro'); leg,_=mat('sottopiano',c=(.55,.42,.28),r=.7); scatola('sopra',(-1.9,2.55,-.25),(9.4,.7,.36),leg); scatola('sopra',(-1.9,-2.3,-.25),(9.4,.2,.36),leg)
    S.O=sifone(p,scuro,scuro); 

    ot,_=mat('ottone_c',c=(.80,.80,.80),m=1.0,r=.12); tr,n=mat('treccia',c=(.62,.63,.64),m=1.0,r=.32); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':16.0,'Distortion':2.0},bands_direction='DIAGONAL'); b=n('ShaderNodeBump',{'Height':w.outputs[1],'Strength':.6,'Distance':.03}); n.su('Normal',b.outputs[0])
    for x,c in ((-4.55,'#b3261e'),(-5.35,'#1f56b0')):
        V,F=tornio([(.001,0),(.20,0),(.20,-.03),(.11,-.05),(.11,-.42),(.001,-.42)],32); o=oggetto('arresto',V,F,ot); o.rotation_euler=(math.pi/2,0,0); o.location=(x,2.66,-4.6); o.rotation_euler=(-math.pi/2,0,0); o.location=(x,2.68,-4.6); nm(o,'arresto'); k,_=mat('manop'+c,c=lin(c),r=.4); m_=scatola('manopola',(x,2.05,-4.6),(.34,.12,.12),k,.03); nm(m_,'arresto'); nm(tubo([(x,2.28,-4.6),(x,2.28,-4.25)],.09,20,ot),'arresto'); nm(tubo(curva([(x,2.28,-4.3),(x+.05,2.25,-3.0),(x+1.2,2.2,-1.6),(-1.95,2.2,-.6)],.08,.8),.065,16,tr),'flessibile')
    lv,_=mat('tubo_lv',c=(.42,.43,.44),r=.5); P=curva([(-1.35,-.02,Q['tee']+.62),(-1.35,-.05,Q['tee']+1.15),(-1.9,.8,Q['tee']+1.2),(-2.6,2.2,Q['tee']-.6),(-6.4,2.3,Q['tee']-1.2)],.05,.6); nm(tubo(P,[.105+.012*math.sin(i*1.9) for i in range(len(P))],20,lv),'tubo_lavastoviglie')
    if con_bicchiere: S.bic=bicchiere(p); S.bic.location=(0,0,Q['testa1']+.10)
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND'); e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=hdr('apartment'); mp=t.nodes.new('ShaderNodeMapping'); tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Generated'],mp.inputs[0]); mp.inputs['Rotation'].default_value=(0,0,math.radians(100)); t.links.new(mp.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.8
    for n_,q,v,dim,en,c in (('a',(-6,-10,1.5),(0,0,-4),(5,5),620,(1,.96,.90)),('b',(4.5,-8,-2),(0,0,-4),(3,4),170,(.95,.97,1))):
        l=bpy.data.lights.new(n_,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=dim; l.energy=en; l.color=c; o=bpy.data.objects.new(n_,l); o.location=q; o.rotation_euler=(Vector(v)-Vector(q)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o)
    if bac: S.bac=bacinella(); S.bac.location=bac
    return S
def cam_sotto(): return camera((-.35,-9.6,-2.9),(-.80,0,-4.02),50,5,(0,0,-4.2))
def cam_sif(): return camera((.75,-7.3,-3.45),(.10,0,-4.98),50,5,(0,0,-4.5))
def cam_bassa(): return camera((.95,-9.8,-3.0),(.10,0,-5.62),50,6,(0,0,-5.2))
BAC=(0,-.15,-7.26)
@ripresa
def sotto_sifone():
    S=sotto(); cam_sotto(); return dict(n=1,anim=lambda f:None,bordo=(.3,.8,.1,.9),camp=8,lastra=40)
@ripresa
def sotto_bacinella():
    S=sotto(bac=(3.0,-6,-7.26)); cam_bassa()
    def anim(f): t=sm(fra(f,4,48)); S.bac.location=(mix(.9,BAC[0],t),mix(-5.2,BAC[1],t),BAC[2])
    return dict(n=60,anim=anim,bordo=(.0,1.0,.0,1.0),camp=6)
def acqua_giu(S,n=6):
    m=acqua(sporca=.20,nome='getto',tinta=(.40,.36,.24)); S.fili=[]; S.fm=m
    for i in range(n): a=-math.pi/2+(i-(n-1)/2)*.50+.13*math.sin(i*5); o=tubo([(0,0,-j*.1) for j in range(36)],.03,12,m,'getto'); nm(o,'acqua'); S.fili.append((o,a,np.array([v.co[:] for v in o.data.vertices])))
    me=bpy.data.meshes.new('gcc'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=10,v_segments=8,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); S.gcc=[]
    for i in range(26): o=bpy.data.objects.new('goccia',me); bpy.context.scene.collection.objects.link(o); S.gcc.append(o)
    am=acqua(sporca=.70,nome='acqua_b',tinta=(.40,.36,.24)); P=rr(1.70,1.20,.40,10,10); R_=[np.c_[P*k,np.zeros(len(P))] for k in (1,.75,.5,.25)]; V,F=anelli(R_,True); S.ab=nm(oggetto('acqua_b',V,F,am,False),'acqua'); S.ab.location=(BAC[0],BAC[1],BAC[2]-1)
def fili_posa(S,su,zc,zf,f):
    H=Q['testa1']-Q['fondo']; zz=[-.26,-.30,-.34,-H+.22,-H+.08,-H+.01,-H]; rr_=[.468,.445,.418,.398,.345,.22,.16]
    for i,(o,a,V0) in enumerate(S.fili):
        s=max(0,su-.10*(i%3)); o.hide_render=bool(s<=.02)
        if s<=.02: continue
        V=V0.copy(); k=12; n=len(V)//k; z0=zc-.02; zb=zc-H
        for j in range(n):
            t=j/(n-1); z=mix(z0,zf,t**1.15); u=z-zc; d=float(np.interp(-u,[-q for q in zz],rr_)) if u>-.9999*H else .16*(1-.35*min(1,(zb-z)/1.2)); d=d+.004 if u>-H else d; d=.472 if u>-.26 else d; aa=a+.05*math.sin(z*5+i*2+f*.35); sotto_=u<-H; w=(.040 if not sotto_ else .034)*s*(1+.30*math.sin(f*1.1+z*7+i*1.7)); g_=.45 if not sotto_ else 1; th=np.linspace(0,2*math.pi,k,endpoint=False); cx=d*math.cos(aa); cy=d*math.sin(aa); tx,ty=-math.sin(aa),math.cos(aa); V[j*k:(j+1)*k]=np.c_[cx+tx*w*1.5*np.cos(th)+math.cos(aa)*w*g_*np.sin(th),cy+ty*w*1.5*np.cos(th)+math.sin(aa)*w*g_*np.sin(th),np.full(k,z)]
        o.data.vertices.foreach_set('co',V.ravel().astype(np.float32)); o.data.update()
    rg=np.random.default_rng(int(f*4)+3)
    for i,o in enumerate(S.gcc): o.hide_render=bool(su<.15 or i>26*su); a=rg.uniform(0,6.28); d=rg.uniform(.02,.20); r=rg.uniform(.010,.026); o.location=(d*math.cos(a),d*math.sin(a),rg.uniform(zf,zc-H)); o.scale=(r,r,r*1.6)
GIRO=2.2
@ripresa
def sotto_svita():
    S=sotto(bac=BAC); acqua_giu(S); cam_sif(); b=S.bic; z0=Q['testa1']+.10
    def anim(f):
        t=sm(fra(f,6,62)); g=sm(fra(f,66,96)); b.rotation_euler=(0,0,-GIRO*2*math.pi*t); b.location=(0,0,z0-.30*t-.78*g); su=sm(fra(f,40,52))*(1-sm(fra(f,74,88))); fili_posa(S,su,z0-.30*t-.78*g,BAC[2]+.03+.24*sm(fra(f,46,92)),f); S.ab.location=(BAC[0],BAC[1],BAC[2]+.03+.24*sm(fra(f,46,92))); S.ab.hide_render=f<46
    return dict(n=104,anim=anim,bordo=(.04,.91,.0,.94),camp=6)
@ripresa
def sotto_avvita():
    S=sotto(bac=BAC); acqua_giu(S,1); [setattr(q,'hide_render',True) for q in [S.fili[0][0]]+S.gcc]; S.ab.location=(BAC[0],BAC[1],BAC[2]+.27); cam_sif(); b=S.bic; z0=Q['testa1']+.10; gu=guarnizione(mat('gomma_n',c=(.02,.02,.02),r=.5)[0]); gu.parent=b; gu.location=(0,0,.02)
    def anim(f): g=sm(fra(f,8,36)); t=sm(fra(f,42,92)); b.rotation_euler=(0,0,-GIRO*2*math.pi*(1-t)); b.location=(0,0,z0-.30*(1-t)-.78*(1-g))
    return dict(n=100,anim=anim,bordo=(.04,.91,.0,.94),camp=6)
@ripresa
def sotto_carta():
    S=sotto(); cam_bassa(); c,n=mat('carta',c=(.92,.92,.90),r=.9); tc=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':7.0}); bu=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.35,'Distance':.04}); n.su('Normal',bu.outputs[0]); X=np.linspace(-1.35,1.35,40); Y=np.linspace(-1.1,1.1,30); V=[(x,y,.075+.035*math.sin(x*2.2+.5)*math.cos(y*1.7)+.02*math.sin(y*5+x)) for y in Y for x in X]; F=[(j*40+i,j*40+i+1,(j+1)*40+i+1,(j+1)*40+i) for j in range(29) for i in range(39)]; o=nm(oggetto('carta',V,F,c),'carta'); o.rotation_euler=(0,0,.12)
    def anim(f): t=sm(fra(f,2,34)); o.location=(mix(.7,0,t),mix(-4.6,.15,t),-7.255+.25*math.sin(math.pi*t)*(1-t))
    return dict(n=42,anim=anim,bordo=(.03,.97,.0,.40),camp=6,fine=1)

def banco(vista='rovere'):
    m,n=mat('piano',r=.42,coat=.12); tc=n('ShaderNodeTexCoord'); g=n('ShaderNodeMapping',{'Vector':tc.outputs['Object'],'Scale':(1/9,1/9,1)}); t=n('ShaderNodeTexImage',{'Vector':g.outputs[0]},image=trama('rovere','c')); q=n('ShaderNodeTexImage',{'Vector':g.outputs[0]},image=trama('rovere','n')); nmn=n('ShaderNodeNormalMap',{'Strength':.5,'Color':q.outputs[0]}); n.su('Normal',nmn.outputs[0]); h=n('ShaderNodeHueSaturation',{'Color':t.outputs[0],'Saturation':.80,'Value':.80}); n.su('Base Color',h.outputs[0]); oggetto('piano',[(-14,-8,0),(14,-8,0),(14,9,0),(-14,9,0)],[(0,1,2,3)],m,False)
    f,_=mat('parete',c=(.33,.37,.40),r=.9); oggetto('parete',[(-20,9,-1),(20,9,-1),(20,9,16),(-20,9,16)],[(0,1,2,3)],f,False); luce()
def panno_piegato(m,p,rot,d=(1.7,1.25,.34)):
    L=[]
    for k in range(4):
        X=np.linspace(-.5,.5,34); Y=np.linspace(-.5,.5,26); rg=np.random.default_rng(k); a=rg.uniform(0,6,4); z0=d[2]*(k+.5)/4; V=[]; 
        for s in (1,-1):
            for y in Y:
                for x in X: e=max(abs(x),abs(y))*2; V.append((x*d[0]*(1+.015*math.sin(y*6+a[0])),y*d[1]*(1+.015*math.sin(x*7+a[1])),z0+s*d[2]/8*(1-max(0,(e-.86)/.14)**2*.98)+.022*math.sin(x*5+a[2])*math.cos(y*4+a[3])))
        n1,n2=34,26; F=[(j*n1+i,j*n1+i+1,(j+1)*n1+i+1,(j+1)*n1+i) for j in range(n2-1) for i in range(n1-1)]; F+=[tuple(q+n1*n2 for q in reversed(f)) for f in F]; o=oggetto('panno_p',V,F,m); uv=o.data.uv_layers.new(name='UV')
        for l in o.data.loops: v=V[l.vertex_index]; uv.data[l.index].uv=(v[0]/2.8+.5,v[1]/2.8+.5)
        o.location=p; o.rotation_euler=(0,0,rot+rg.normal()*.02); L.append(o)
    return L
@ripresa
def borsa():
    banco(); c,h=ventosa(); e=bpy.data.objects.new('v',None); bpy.context.scene.collection.objects.link(e); c.parent=e; h.parent=e; nm(c,'ventosa'); nm(h,'ventosa'); e.rotation_euler=(math.radians(96.7),0,math.radians(112)); e.location=(-3.75,-1.25,.668)
    D=np.load(QUI+'panno.npz'); P=D['P'][30]; z0=float(D['zf'])
    for col,nome,p,s,r in (('#2f79b8','straccio',(-1.25,2.5,-z0-.02),1.0,.5),('#c8452f','straccio2',(1.75,-.75,-z0*.85-.02),.85,2.2)):
        t,_,_=panno_ogg(col); q=P.copy(); q[:,2]=np.maximum(q[:,2],z0+.03+.0*q[:,2]); forma(t,[q],0); t.location=p; t.scale=(s,s,s); t.rotation_euler=(0,0,r); t['nome']=nome
    s=secchio(); s.location=(3.55,1.9,0); s.rotation_euler=(0,0,.5); camera((0,-11.2,5.6),(.05,.35,.72),46,7,(0,0,.4)); return dict(n=1,anim=lambda f:None,bordo=(.3,.6,.3,.6),camp=8,lastra=48)
@ripresa
def due():
    banco(); c,h=ventosa(); e=bpy.data.objects.new('v',None); bpy.context.scene.collection.objects.link(e); c.parent=e; h.parent=e; nm(c,'ventosa'); nm(h,'ventosa'); e.rotation_euler=(math.radians(-99),0,math.radians(36)); e.location=(-1.35,-1.0,.68); w=ventosa_wc(); w.rotation_euler=(math.radians(-98),0,math.radians(-36)); w.location=(1.55,-.95,.72); camera((0,-7.6,2.9),(0,.2,.55),50,6,(0,-1.0,.6)); return dict(n=1,anim=lambda f:None,bordo=(.3,.6,.3,.6),camp=8,lastra=48)
def etichetta():
    q=TMP+'etichetta.png'
    from PIL import Image,ImageDraw,ImageFont
    F=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s); im=Image.new('RGB',(900,1100),(246,244,238)); d=ImageDraw.Draw(im); d.rectangle((0,0,900,330),fill=(196,38,30)); d.text((450,120),'DISGORGANTE',font=F(104),fill='white',anchor='mm'); d.text((450,245),'alla soda caustica',font=F(62),fill='white',anchor='mm'); d.polygon([(450,400),(690,640),(450,880),(210,640)],fill='white',outline=(200,20,20)); d.line([(450,400),(690,640),(450,880),(210,640),(450,400)],fill=(200,20,20),width=26)
    d.rectangle((330,700,560,722),fill=0); d.rectangle((345,560,365,600),fill=0); d.polygon([(330,540),(420,505),(428,522),(340,560)],fill=0); d.ellipse((372,580,384,604),fill=0); d.ellipse((372,620,384,644),fill=0); d.ellipse((372,660,384,684),fill=0); d.polygon([(480,540),(570,575),(562,592),(476,560)],fill=0); d.ellipse((520,600,532,624),fill=0); d.ellipse((520,640,532,664),fill=0); d.polygon([(480,690),(575,690),(590,670),(500,665)],fill=0); d.text((450,965),'PERICOLO',font=F(80),fill=(20,20,20),anchor='mm'); d.text((450,1045),'corrosivo',font=F(70,True),fill=(20,20,20),anchor='mm'); im.save(q); return q
@ripresa
def soda():
    B=cucina_piena(extra=(con_ventosa,),cesti=(False,True)); B.p.location=(0,0,APP_Z); w,_=mat('hdpe',c=(.90,.90,.88),r=.32,sss=.15); A=[]
    for z,x,y,r in ((0,.40,.27,.18),(.05,.43,.30,.2),(1.75,.43,.30,.2),(2.05,.34,.24,.2),(2.25,.17,.16,.15),(2.36,.15,.15,.14)): q=rr(x,y,r,10,8); A.append(np.c_[q,np.full(len(q),z)])
    V,F=anelli(A); b=nm(oggetto('soda',V,F,w),'disgorgante'); V,F=tornio([(.175,2.34),(.19,2.36),(.19,2.66),(.17,2.70),(.001,2.70)],40); t=nm(oggetto('tappo_s',V,F,mat('tappo_r',c=lin('#c4261e'),r=.35)[0]),'disgorgante'); im=bpy.data.images.load(etichetta()); m,n=mat('etich',r=.35); tx=n('ShaderNodeTexImage',image=im); n.su('Base Color',tx.outputs[0]); l=oggetto('etic',[(-.40,-.306,.18),(.40,-.306,.18),(.40,-.306,1.62),(-.40,-.306,1.62)],[(0,1,2,3)],m,False); uv=l.data.uv_layers.new(name='UV'); [setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; nm(l,'disgorgante')
    for o in (b,t,l): o.location=(3.05,-1.35,0); o.rotation_euler=(0,0,-.22)
    camera((4.3,-8.6,4.9),(1.72,-.35,.62),50,6,(2.9,-1.3,1.0)); return dict(n=1,anim=lambda f:None,bordo=(.3,.6,.3,.6),camp=8,lastra=40)
def brocca_ogg():
    m,_=mat('brocca',c=(.92,.94,.95),r=.18,tr=.25,sss=.2); V,F=tornio([(.001,0),(.50,0),(.53,.03),(.60,1.45),(.63,1.50),(.60,1.50),(.575,1.45),(.51,.05),(.001,.04)],64); V=np.array(V)
    k=(V[:,2]>1.2)&(V[:,0]>.3); V[k,0]+=.22*((V[k,2]-1.2)/.3)*np.clip((V[k,0]-.3)/.3,0,1)*np.exp(-(V[k,1]/.22)**2); o=nm(oggetto('brocca',V,F,m),'brocca'); h=nm(tubo(curva([(-.56,0,1.30),(-1.0,0,1.25),(-.98,0,.45),(-.53,0,.35)],.04,.2),.065,16,m,'manico_b'),'brocca'); h.parent=o; am=acqua(sporca=.6,nome='acqua_c',tinta=(.40,.36,.24)); V,F=tornio([(.001,1.12),(.56,1.12)],48); a=nm(oggetto('acqua_c',V,F,am),'acqua'); a.parent=o; return o,a
@ripresa
def brocca():
    S={}
    def ex(B): S['b'],S['a']=brocca_ogg(); S['s']=secchio(); S['s'].location=(4.15,-.35,0); S['s'].rotation_euler=(0,0,.9)
    B=cucina_piena(cesti=(False,False),extra=(ex,)); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split('.')[0] in('spugna',)]; v=B.V[0]; b,a=S['b'],S['a']; camera((2.2,-10.9,7.5),(1.62,.1,1.50),40.5,6,(1.5,-.4,.8)); m=acqua(sporca=.5,nome='getto',tinta=(.40,.36,.24)); g=tubo([(0,0,-j*.1) for j in range(24)],.05,14,m,'getto'); nm(g,'acqua'); gV=np.array([q.co[:] for q in g.data.vertices])
    def anim(f):
        t1=sm(fra(f,2,18)); t2=sm(fra(f,22,38)); t3=sm(fra(f,36,54)); t4=sm(fra(f,48,65)); x=mix(.0,.1,t1); z=mix(1.95,-1.35,t1); z=mix(z,1.9,t2); x=mix(x,2.95,t3); z=z+mix(0,1.12,sm(fra(f,32,50))); b.location=(x,-.35,z); b.rotation_euler=(0,mix(math.radians(-4),0,t2)+math.radians(66)*t4,0); a.hide_render=f<20; liv=LIV-.10*sm(fra(f,18,32)); F=[]
        if 10<f<34: F=[(0,-.35,.5,16*math.sin(f*.9))]
        v.passo(1/FPS,F); [w.posa(liv) for w in B.V.values()]; galleggia(B.S,B.V,liv); pz=t4*(1-sm(fra(f,78,84))); g.hide_render=pz<.5; a.location.z=-.75*sm(fra(f,60,84))*t4; a.scale=(1-.25*t4,1-.25*t4,1); a.hide_render=a.hide_render or f>64
        if pz>=.5:
            p0=b.matrix_basis@Vector((.80,0,1.50)); V=gV.copy(); k=14; n=len(V)//k; 
            for j in range(n): u=j/(n-1); th=np.linspace(0,2*math.pi,k,endpoint=False); w=(.085*(1-.4*u))*(1+.12*math.sin(f*1.4+u*9)); V[j*k:(j+1)*k]=np.c_[p0.x+.50*u**.6+w*np.cos(th)*.7,p0.y+w*1.3*np.sin(th),np.full(k,p0.z-(p0.z-.35)*u)]
            g.data.vertices.foreach_set('co',V.ravel().astype(np.float32)); g.data.update()
    return dict(n=86,anim=anim,bordo=(.14,.97,.10,1.0),camp=6)
@ripresa
def grasso():
    banco(); p=pp(); b=bicchiere(p); H=Q['testa1']-Q['fondo']; b.location=(-1.0,.1,H+.02); G=grasso_mat(); [setattr(e,'color',c) for e,c in zip(next(x for x in G.node_tree.nodes if x.type=='VALTORGB').color_ramp.elements,((.14,.07,.02,1),(.44,.27,.08,1),(.70,.52,.20,1)))]
    c,n=mat('carta',c=(.92,.92,.90),r=.9); tc=n('ShaderNodeTexCoord'); vv=n('ShaderNodeTexVoronoi',{'Vector':tc.outputs['Object'],'Scale':7.0}); bu=n('ShaderNodeBump',{'Height':vv.outputs[0],'Strength':.35,'Distance':.04}); n.su('Normal',bu.outputs[0]); X=np.linspace(-1.5,1.5,40); Y=np.linspace(-1.2,1.2,30); V=[(x,y,.03+.02*math.sin(x*2.2+.5)*math.cos(y*1.7)) for y in Y for x in X]; F=[(j*40+i,j*40+i+1,(j+1)*40+i+1,(j+1)*40+i) for j in range(29) for i in range(39)]; o=nm(oggetto('carta',V,F,c),'carta'); o.location=(1.45,.1,0); o.rotation_euler=(0,0,.1)
    def massa(nome,r,h,seme):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); rg=np.random.default_rng(seme); a=rg.uniform(0,6,6)
        for v in bm.verts: q=v.co.copy(); v.co*=1+.16*math.sin(q.x*3+a[0])*math.cos(q.y*3+a[1])+.10*math.sin(q.z*6+a[2])*math.sin(q.x*7+a[3])+.05*math.sin(q.y*13+a[4])*math.cos(q.x*11+a[5])
        me=bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.append(G); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); q=bpy.data.objects.new(nome,me); q.scale=(r,r,h); bpy.context.scene.collection.objects.link(q); return nm(q,'grasso')
    den=massa('dentro',.245,.36,1); den.location=(-1.0,.1,.60); fuo=massa('sopra_s',.29,.17,2); fuo.hide_render=True; muc=[massa('mucchio',.34,.19,3),massa('mucchio',.28,.17,4)]; [setattr(q,'hide_render',True) for q in muc]
    ac,_=mat('lama',c=(.66,.69,.72),m=.45,r=.34); L=bpy.data.objects.new('sp',None); bpy.context.scene.collection.objects.link(L); la=nm(scatola('lama',(0,0,.55),(.42,.018,1.15),ac,.004),'spatola'); ma=nm(tubo([(0,0,1.05),(0,0,1.25),(0,0,1.6),(0,0,2.35),(0,0,2.42)],[.07,.13,.15,.17,.10],24,legno('manico3','#a9743f'),'manico_s'),'spatola'); la.parent=L; ma.parent=L; camera((.35,-6.2,4.8),(.22,.15,.98),43.5,6,(-.4,0,.7))
    T=50
    def anim(f):
        f=f/1.25; c_=min(1,int(f//T)); u=f-c_*T; a=sm(fra(u,1,13)); b1=sm(fra(u,14,24)); m1=sm(fra(u,22,36)); g=sm(fra(u,34,44)); x=mix(-.85,-1.0,a); z=mix(1.42,.72-.16*c_,a); z=mix(z,1.45,b1); x=mix(x,1.30+.35*c_,m1); z=mix(z,.38,g); L.location=(x,.02,z); L.rotation_euler=(0,0,.25); pieno=18<=u<43; fuo.hide_render=not pieno; fuo.location=(x+.0,-.06,z+.10); den.scale=(.245,.245,.36-.30*sm(fra(f,14,22))); den.location.z=.60-.42*sm(fra(f,14,22))
        for k,q in enumerate(muc): q.hide_render=not(f>=k*T+43); q.location=(1.30+.35*k,.02,.16+.02*k)
    return dict(n=T*1.25,anim=anim,bordo=(.14,.88,.08,1.0),camp=6)
@ripresa
def guarn():
    banco(); p=pp(); b=bicchiere(p); H=Q['testa1']-Q['fondo']; b.location=(0,.2,H+.02); g=guarnizione(mat('gomma_n',c=(.02,.02,.02),r=.45)[0]); g.scale=(.99,.99,1.3); camera((.25,-5.0,4.1),(0,.18,.78),58,7,(0,.1,1.0))
    def anim(f): t=sm(fra(f,4,40)); g.location=(mix(1.15,0,t),mix(-.3,.2,t),H+.02+mix(.75,.015,sm(fra(f,14,44)))); g.rotation_euler=(.5*(1-t),.25*(1-t),0)
    return dict(n=52,anim=anim,bordo=(.22,.98,.24,1.0),camp=6,fine=1)

@ripresa
def troppo_fermo():
    B=cucina_piena(cesti=(False,True)); cam('D'); return dict(n=1,anim=lambda f:None,bordo=(.3,.6,.3,.6),camp=8,lastra=30)
@ripresa
def altro_cesto():
    B=cucina_piena(); cam('A'); c=nomina(B.cesti[1],'cestello'); d=nomina(B.cesti[0],'cestello'); d.location=(2.86,-.35,.31); d.rotation_euler=(0,0,.4); v=B.V[-3.9]
    def anim(f):
        z=porta_cesto(B,c,-3.9,f,6,54); v.passo(1/FPS,[(0,0,.42,9*math.cos(f*.9))] if 6<f<30 and B.zf<z<LIV+.35 else []); v.posa(LIV); galleggia(B.S,B.V,LIV)
    return dict(n=60,anim=anim,bordo=(.10,.43,.04,.80),camp=7)
def porta_cesto(B,c,x,f,a,b):
    t=sm(fra(f,a,a+(b-a)*.50)); z=mix(B.zf,.85,t); s=sm(fra(f,a+(b-a)*.42,b)); z=z+.30*math.sin(math.pi*s) if s<=.5 else mix(1.15,.31,sm((s-.5)*2)); c.location=(x,mix(0,-2.68,s),z); c.rotation_euler=(.10*math.sin(math.pi*t)*(1-s),0,.4*s); return z
def scola(B,cx,v,f,a,b,sfas=0):
    t=min(1,max(0,fra(f,a,b))); liv=mix(LIV,-1.95,t**.9); v.posa(liv,v.mulinello(.6*sm(fra(f,a+2,a+26)),.25,f*.75+sfas,.060*sm(fra(f,a+2,a+22))))
    for o,c2,x,y in B.S:
        if c2!=cx: continue
        r=math.hypot(x,y); an=math.atan2(y,x)+.018*max(0,f-a-2)/(r+.25)**1.3; q=r*(1-.75*sm(fra(f,a+2,b+2))); o.location=(cx+q*math.cos(an),q*math.sin(an),max(liv,-1.80-.06*(1-min(1,q/1.5)))-(.3 if q<.3 and f>a+2 else 0)+o.scale[2]*.25); o.hide_render=(q<.28 and f>a+2) or f>b-6
@ripresa
def prova_acqua():
    B=cucina_piena(); cam('A'); [nomina(c,'cestello') for c in B.cesti]
    def anim(f):
        for k,(cx,v) in enumerate(B.V.items()):
            z=porta_cesto(B,B.cesti[k],cx,f,4,50); v.passo(1/FPS,[(0,0,.42,9*math.cos(f*.9+k))] if 4<f<28 and B.zf<z<LIV+.35 else []); scola(B,cx,v,f,12,104+k*3,k*2)
    return dict(n=115,anim=anim,bordo=(.09,.89,.03,.84),camp=6)
@ripresa
def libera():
    B=cucina_piena(cesti=(False,False),extra=(stracci_messi,)); cam('A'); D=np.load(QUI+'panno.npz'); P=D['P']; z0=B.zf-float(D['zf']); v0,v=B.V[0],B.V[-3.9]
    def anim(f):
        e=sm(fra(f,2,20)); posa_rosso(B,1-e,1-.55*e); B.rosso.location.z+=6.0*sm(fra(f,12,34)); B.rosso.hide_render=f>35
        g=72-62*sm(fra(f,18,56)); forma(B.blu,P,fra(g,14,72)*59); su=(1-sm(fra(g,0,20)))*2.6+6.2*sm(fra(f,46,70)); B.blu.location=(-3.9,0,su+z0); B.blu.hide_render=f>71
        v0.posa(-1.95); v.passo(1/FPS,[(math.sin(f)*.3,math.cos(f*.7)*.3,.45,7*math.sin(f*.8))] if 20<f<50 else []); scola(B,-3.9,v,f,42,110)
        for o,cx,x,y in B.S:
            if cx==0: o.hide_render=True
    return dict(n=120,anim=anim,bordo=(.03,.97,.20,1.0),camp=6)
@ripresa
def prova_giu():
    B=cucina_piena(liv=-1.95,bolle=False); cam('A'); [nomina(c,'cestello') for c in B.cesti]
    def anim(f):
        for k,(cx,v) in enumerate(B.V.items()):
            t=sm(fra(f,5+k*2,36+k*2)); B.cesti[k].location=(cx,0,mix(-.35,B.zf,t)); B.cesti[k].rotation_euler=(.05*math.sin(math.pi*t),0,.5*(1-t)); v.posa(-1.95)
    return dict(n=50,anim=anim,bordo=(.10,.88,.24,.86),camp=6)
