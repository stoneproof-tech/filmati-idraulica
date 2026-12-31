
exec(compile(open('/home/claude/corso/lezioni/D04/riprese.py').read(),'/home/claude/corso/lezioni/D04/riprese.py','exec'),globals())
MIX=('mix','mix.corpo','mix.sede','mix.bocca','mix.aeratore','mix.retina','mix.cartuccia','mix.ghiera','mix.calotta','mix.leva','mix.grano','mix.placchetta'); FLEX=('flex_f','flex_f.dado','flex_f.codolo','flex_c','flex_c.dado','flex_c.codolo'); SOTTO=('mix.staffa','mix.dado_fissaggio')
C5_SU=((20,120,64),(0,92,8),44,7,(0,90,7)); C5_GIU=((9.0,56,20),(0,79.6,4.6),50,8,(0,81.5,4.5)); C5_LARGO=((30,136,96),(0,96,8),40,8,(0,92,7))
def muovi5(Z,I,M): [Z.metti(i,M@Z.MW[i]) for i in I if i in Z.P and Z.P[i].parent is None]
@ripresa
def d05_balla():
    Z=bagno_e01(C5_SU); I=MIX+('mix.tirante',)
    def anim(f): a=math.radians(7)*math.sin(f*.42)*sm(fra(f,2,8))*(1-sm(fra(f,40,48))); muovi5(Z,I,Matrix.Translation((0,85,5))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(a*.8,4,'Y')@Matrix.Translation((0,-85,-5)))
    return dict(n=50,anim=anim,camp=8,lastra=44,mobili=Z.oggetti(*MIX),mar=.03)
@ripresa
def d05_dado():
    Z=chiusi4(sotto4(C5_GIU,('flex_f.dado','flex_c.dado','flex_f','flex_c','flex_f.codolo','flex_c.codolo'))); vano_lavabo(Z); A_,c=attrezzo('chiave_lavabo'); br=next(o for o in A_.oggetti('a.chiave_lavabo') if o.name.startswith('a_chiave_lavabo.002')); br.location.x+=5.4; D=via_q((0,81.35,3.6),(.12,-1),4)
    def anim(f):
        e=sm(fra(f,2,14)); k=max(0.,(f-16)/14.); j=min(3,int(k)); u_=min(1.,k-j); a=sm(min(1.,u_/.64)); t=sm(max(0.,min(1.,(u_-.64)/.36))) if j<3 else 0.; g=(j+a)/4; u=sm(fra(f,74,88)); q=1-e+u
        c.matrix_basis=W0@Matrix.Translation((D[0]*q,81.35-1.4*g-1.3*math.sin(math.pi*t)+D[1]*q,3.6+D[2]*q))@Matrix.Rotation(-math.radians(10+160*(a-t)),4,'Y')@Matrix.Rotation(math.pi,4,'X'); Z.muovi('mix.dado_fissaggio',giri=4*160/360*g,su=(0,-1.4*g,0))
    return dict(n=92,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.chiave_lavabo')+Z.oggetti('mix.dado_fissaggio'),mar=.03)
def palline(C,R,m,nome,u=10,w=7):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=w,radius=1.); bm.verts.ensure_lookup_table(); U=np.array([v.co[:] for v in bm.verts]); F=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); C=np.array(C); R=np.array(R); V=(C[:,None]+R[:,None,None]*U[None]).reshape(-1,3); k=len(U); me=bpy.data.meshes.new(nome); me.from_pydata(V.tolist(),[],[tuple(j+i*k for j in f) for i in range(len(C)) for f in F]); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
@ripresa
def d05_spray():
    Z=chiusi4(sotto4(C5_GIU,('flex_f.dado','flex_c.dado','flex_f','flex_c','flex_f.codolo','flex_c.codolo'))); vano_lavabo(Z); A_,c=attrezzo('spray'); ro,_=mat('cannuccia',c=(.62,.03,.02),r=.35,coat=.3)
    for o in A_.oggetti('a.spray'):
        if o.name.startswith('a_spray.003'): o.hide_render=True; o['spento']=1; can=o
    N,T_=Vector((0,11.2,8.2)),Vector((0,11.2,.2)); cn=tubo([v3(*N),v3(*(N.lerp(T_,.5))),v3(*T_)],.016,14,ro,'cannuccia5'); cn['nome']='spray'
    nut=Vector((0,81.2,3.6)); P=nut+Vector((.66,-.72,.24))*4.2; u=(nut-P).normalized(); zc=-u; xc=Vector((0,1,0)).cross(zc).normalized(); yc=zc.cross(xc); R=Matrix((xc,yc,zc)).transposed().to_4x4(); X=Matrix.Translation(P)@R@Matrix.Translation(-T_); D=Vector((14,-11,6))
    ol,_=mat('olio5',c=(.90,.80,.55),r=.05,tr=.92,ior=1.46); rg=np.random.default_rng(5); PA=[(rg.normal(0,1,3),rg.uniform(0,1),rg.uniform(.020,.052)) for _ in range(150)]; ne=palline([(0,0,0)]*150,[.03*K]*150,mat('neb5',c=(.95,.93,.86),r=.25)[0],'spruzzo5'); ne.active_material.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.55; nv=len(ne.data.vertices)//150; B=np.empty(len(ne.data.vertices)*3,np.float32); ne.data.vertices.foreach_get('co',B); B=B.reshape(150,nv,3)/(.03*K)
    RV=[Rivolo([(x_,81.0,3.6+z_),(x_*1.02,79.4,3.6+z_),(x_,77.8,3.6+z_),(x_,76.4,3.6+z_)],None,.17,.035,m=ol,norm=(x_,0,z_),onde=.5,nome='olio',seme=i) for i,(x_,z_) in enumerate(((.10,.33),(-.22,.27),(.30,.16)))]
    def anim(f):
        q=1-sm(fra(f,2,14))+sm(fra(f,46,58)); M=W0@Matrix.Translation(D*q)@X; c.matrix_basis=M; cn.matrix_world=M@W0.inverted(); on=17<f<41; ne.hide_render=not on
        if on:
            C=np.zeros((150,3)); r=np.zeros(150)
            for i,(e,s0,ra) in enumerate(PA): s_=(s0+f*.21)%1; p=P+u*(3.75*s_)+Vector(e)*(.03+.20*s_); C[i]=np.array(v3(*p)); r[i]=ra*(.6+.8*s_)*K
            ne.data.vertices.foreach_set('co',(B*r[:,None,None]+C[:,None]).astype(np.float32).ravel()); ne.data.update()
        [ (r_.posa(f,.001+.98*sm(fra(f,24+5*i,66+3*i))),setattr(r_.o,'hide_render',bool(f<24+5*i))) for i,r_ in enumerate(RV)]
    return dict(n=74,anim=anim,camp=8,lastra=44,mobili=[o for o in A_.oggetti('a.spray') if not o.get('spento')]+[cn,ne]+[r.o for r in RV],mar=.03)
@ripresa
def d05_staffa():
    Z=chiusi4(sotto4(C5_GIU,('flex_f.dado','flex_c.dado','flex_f','flex_c','flex_f.codolo','flex_c.codolo'))); vano_lavabo(Z); D1=via_q((0,80,4),(.4,-1),4); D2=via_q((0,82,5),(-.5,-1),6)
    def anim(f): a=sm(fra(f,3,24)); b=sm(fra(f,18,44)); Z.metti('mix.dado_fissaggio',Matrix.Translation((D1[0]*a,-1.6+D1[1]*a,D1[2]*a))@Z.MW['mix.dado_fissaggio']); Z.metti('mix.staffa',Matrix.Translation((D2[0]*b,D2[1]*b,D2[2]*b))@Matrix.Translation((0,82,5))@Matrix.Rotation(math.radians(38*b),4,'X')@Matrix.Translation((0,-82,-5))@Z.MW['mix.staffa'])
    return dict(n=50,anim=anim,camp=8,lastra=44,mobili=Z.oggetti('mix.staffa','mix.dado_fissaggio'),mar=.03)
@ripresa
def d05_sfila():
    Z=bagno_e01(C5_LARGO); [Z.mostra(i,False) for i in SOTTO]; Z.libera(*[i for i in FLEX if i in Z.P])
    b,_=mat('buio_l',c=(.015,.015,.016),r=1.); y5=quota(4.5,5,95.0) or 85.2; V,F=tornio([(.001,-.02),(.175,-.02)],48); q=oggetto('buio_f',V,F,b); q.location=v3(0,y5+.26,5); q['nome']='foro'
    def anim(f): s=sm(fra(f,3,46)); M=Matrix.Translation((0,27*s,7*s)); muovi5(Z,MIX+FLEX+('mix.tirante',),M)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=Z.oggetti(*MIX,*FLEX,'mix.tirante'),mar=.03)
@ripresa
def d05_pulisci():
    Z=bagno_e01(((13,116,48),(0,84,6),50,7,(0,85,5))); [Z.mostra(i,False) for i in MIX+FLEX+SOTTO+('mix.tirante',) if i in Z.P]; b,_=mat('buio_l',c=(.015,.015,.016),r=1.); y=quota(4.5,5,95.0) or 85.2; V,F=tornio([(.001,-.02),(.175,-.02)],48); q=oggetto('buio_f',V,F,b); q.location=v3(0,y+.06+.2,5); q['nome']='foro'; K_=Croste([(x,y+.02,z) for x,_y,z in giro_punti((0,y,5),2.3,3.9,190,4)],(.09,.28),5,nome='calcare'); A_,c=attrezzo('spugna'); D=via_q((0,y,5.5),(.6,1),8)
    def anim(f): a=max(0,f-10)*.19-.6; e=sm(fra(f,2,10)); u=sm(fra(f,56,66)); w=1-e+u; x,z=2.7*math.cos(a),5.5+1.9*math.sin(a); c.matrix_basis=W0@Matrix.Translation((x+D[0]*w,y+.25+D[1]*w,z+D[2]*w))@Matrix.Rotation(math.pi/2+.16*math.sin(a),4,'Y')@Matrix.Diagonal((.8,.8,.8,1)); K_.metti(1-fra(min(56,max(12,f)),12,56))
    return dict(n=70,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.spugna')+K_.oggetti,mar=.03)
@ripresa
def d05_banco():
    banco2(((11,27,33),(0,2.6,1.5),50,9,(0,3,3))); Z=importa('E01',solo=('mix','flex_f','flex_c')); [Z.mostra(i,False) for i in ('mix.incrostazione','mix.calcare','mix.staffa','mix.dado_fissaggio') if i in Z.P]; [Z.libera(i) for i in FLEX if i in Z.P]; T=Matrix.Translation((0,3.0,0))@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Translation((0,-85,-5)); muovi5(Z,MIX+('mix.tirante',),T)
    def anim(f):
        for k,(l,x) in enumerate((('f',1.1),('c',-1.1))): t=fra(min(40+k*26,max(6+k*26,f)),6+k*26,40+k*26); q=1-sm(fra(f,2+k*22,12+k*22)); M=T@Matrix.Translation((0,-(1.35*(1-t)+6*q),0)); muovi5(Z,(f'flex_{l}',f'flex_{l}.dado'),M); Z.metti(f'flex_{l}.codolo',M@Matrix.Translation((x,0,5))@Matrix.Rotation(t*2*math.pi*2.4,4,'Y')@Matrix.Translation((-x,0,-5))@Z.MW[f'flex_{l}.codolo'])
    return dict(n=76,anim=anim,camp=8,lastra=44,mobili=Z.oggetti(*FLEX),mar=.03)
def sez5(cam=((0,2.0,31),(0,-.6,0),64,10,(0,0,0))):
    from types import SimpleNamespace; S=SimpleNamespace(); sala_sez(cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); ce,_=mat('ceramica_int',c=(.86,.86,.85),r=.10,coat=.5); cr,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); cf,_=mat('cromo_f',c=(.80,.81,.82),m=1.,r=.08); ac,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.30); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); T=tinta_taglio; giro(P,[(1.75,0),(12,0),(12,-2.0),(1.75,-2.0)],0,0,0,ce,T('tg_cer',(.36,.50,.66)),'lavabo',72)
    S.mix=[giro(P,[(.001,.18),(2.9,.18),(2.9,.65),(2.65,.9),(2.65,8),(.001,8)],0,0,0,cf,T('tg_mix',(.62,.64,.66)),'mix.corpo',72),giro(P,[(.001,.2),(.38,.2),(.38,-7.2),(.001,-7.2)],0,0,0,ac,T('tg_tir',(.48,.49,.50)),'mix.tirante',32)]; S.or_=giro(P,[(2.2,.0),(2.7,.0),(2.7,.22),(2.2,.22)],0,0,0,go,T('tg_gom',TG['gom']),'guarn_base',72); S.gs=giro(P,[(.6,0),(2.7,0),(2.7,-.32),(.6,-.32)],0,-2.0,0,go,T('tg_gom',TG['gom']),'guarn_staffa',72); S.st=giro(P,[(.55,0),(2.8,0),(2.8,-.22),(.55,-.22)],0,-2.32,0,ac,T('tg_sta',(.42,.43,.45)),'mix.staffa',72); S.da=giro(P,[(.40,0),(.95,0),(.95,-1.0),(.40,-1.0)],0,-2.56,0,ot,T('tg_ott',(.80,.58,.20)),'mix.dado_fissaggio',6); return S
@ripresa
def d05_sezione():
    S=sez5(); up=S.P.asse(S.P.v); D=[(S.gs,3,24,.62),(S.st,20,42,.62),(S.da,38,64,.60)]; M=[o.matrix_world.copy() for o,*_ in D]; m0=[o.matrix_world.copy() for o in S.mix+[S.or_]]
    def anim(f):
        for (o,a,b,d),m in zip(D,M): s=1-sm(fra(f,a,b)); o.matrix_world=Matrix.Translation(-up*d*s)@m
        t=1-sm(fra(f,62,76)); [setattr(o,'matrix_world',Matrix.Translation(up*.010*t)@m) for o,m in zip(S.mix+[S.or_],m0)]
    return dict(n=84,anim=anim,camp=8,lastra=40,mobili=[o for o,*_ in D]+S.mix+[S.or_],mar=.03)
