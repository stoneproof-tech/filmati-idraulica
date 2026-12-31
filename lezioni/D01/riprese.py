
exec(compile(open('/home/claude/corso/lezioni/D05/riprese.py').read(),'/home/claude/corso/lezioni/D05/riprese.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/D02/riprese.py').read(),'/home/claude/corso/lezioni/D02/riprese.py','exec'),globals())
AER=('mix.aeratore','mix.retina','mix.incrostazione'); C1_GETTO=((27,117,66),(.5,84.5,15),46,6,(0,86,19)); C1_AER=((17,99,44),(.4,89.2,18.9),54,7,(0,90,19))
def lav1(cam,calc=True,via=()):
    Z=importa('D01',togli=('asciugamano','lavabo.acqua','lavabo.mulinello','bicchiere')); luce_bagno(); [Z.mostra(i,False) for i in via]; Z.mostra('mix.incrostazione',calc and 'mix.incrostazione' not in via); Z.libera('mix.aeratore'); cam_cm(*cam); return Z
def getti1(n,m): return [getto_dritto(m,f'getto{i}',30,14) for i in range(n)]
@ripresa
def d01_poca():
    Z=lav1(C1_GETTO); m=acqua(sporca=.50,nome='getto_g',tinta=(.62,.76,.86)); J=getti1(6,m); s=[goccia_mesh() for _ in range(30)]; b=v3(*BOCCA)+Vector((0,0,.0)); fo=fondo_vasca(); D=[(.0,.0,.020),(.32,.10,.012),(-.40,.06,.011),(.14,-.42,.010),(-.18,-.30,.009),(.62,-.16,.008)]
    def anim(f):
        for i,(G,(dx,dy,r)) in enumerate(zip(J,D)): a=i*1.05; p=(b.x+.055*math.cos(a)*(i>0),b.y+.055*math.sin(a)*(i>0),b.z); getto_dritto_posa(G,p,fo.z+.02,r*(1+.25*math.sin(f*.9+i*2)),f*1.4+i*9,testa=1,coda=0,dx=dx*(1+.06*math.sin(f*.5+i)),dy=dy,strozza=.30,trem=.16)
        rg=np.random.default_rng(int(f*3)+5)
        for i,o in enumerate(s): k=D[i%6]; d=abs(rg.normal())*.16; a=rg.uniform(0,6.28); o.location=(b.x+k[0]+d*math.cos(a),b.y+k[1]+d*math.sin(a),fo.z+.03+rg.uniform(0,.20)*math.exp(-d*3)); r=rg.uniform(.006,.015); o.scale=(r,r,r)
    return dict(n=48,anim=anim,camp=8,lastra=44,mobili=[G[0] for G in J]+s,mar=.02)
@ripresa
def d01_piena():
    Z=lav1(C1_GETTO,False,AER); m=acqua(sporca=.38,nome='getto_p',tinta=(.62,.76,.86)); G=getto_dritto(m,'getto',30,22); s=[goccia_mesh() for _ in range(40)]; b=v3(*BOCCA)+Vector((0,0,.06)); fo=fondo_vasca()
    def anim(f):
        t=sm(fra(f,3,12)); leva_alza(Z,t); q=sm(fra(f,8,12)); getto_dritto_posa(G,tuple(b),fo.z,.108*q,f*1.3,testa=min(1,max(.03,fra(f,8,11))),coda=0,strozza=.16,trem=.05); rg=np.random.default_rng(int(f*4)+5)
        for i,o in enumerate(s): a=rg.uniform(0,6.28); d=abs(rg.normal())*.45+.08; o.hide_render=bool(f<11.5); o.location=(fo.x+d*math.cos(a),fo.y+d*math.sin(a),fo.z+.02+rg.uniform(0,.30)*math.exp(-d)); r=rg.uniform(.008,.024); o.scale=(r,r,r)
    return dict(n=56,anim=anim,camp=8,lastra=44,mobili=lambda f:[G[0]]+s+(Z.oggetti('mix.leva') if f<16 else []),mar=.025)
def panno1():
    m,n=mat('panno1',c=(.16,.34,.58),r=.95); no=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':26.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':no.outputs[0],'Strength':.5,'Distance':.02}); n.su('Normal',b.outputs[0]); rg=np.random.default_rng(6); fa=rg.uniform(0,6.28,6); N_=120; V=[]; R0=[(1.36,-1.0),(1.62,-1.12),(1.74,-.9),(1.70,-.4),(1.76,.1),(1.72,.62),(1.60,.86),(1.36,.80)]
    for r,y in R0:
        for k in range(N_): a=2*math.pi*k/N_; q=.055*math.sin(5*a+fa[0]+y)+.045*math.sin(9*a+fa[1]-y*2)+.03*math.sin(17*a+fa[2]); V.append(((r+q*(r>1.4))*math.cos(a)*K,(r+q*(r>1.4))*math.sin(a)*K,(y+.10*math.sin(3*a+fa[3])*(abs(y)>.7))*K))
    M=len(R0); F=[(i*N_+k,i*N_+(k+1)%N_,(i+1)*N_+(k+1)%N_,(i+1)*N_+k) for i in range(M-1) for k in range(N_)]; o=oggetto('panno1',V,F,m); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.012; o['nome']='panno'; return o
@ripresa
def d01_svita():
    Z=lav1(C1_AER); A_,c=attrezzo('pinza'); K_=A_.oggetti('a.pinza'); pa=panno1()
    def anim(f):
        u=1-sm(fra(f,1,11))+sm(fra(f,57,68)); pa.location=v3(3*u,90.55-15*u,19.15+5*u); pa.rotation_euler=(0,0,.4); pa.hide_render=bool(u>.995)
        g=sum(sm(fra(f,a,b)) for a,b in ((22,31),(39,48))); r=sm(fra(f,31,39)); q=1-sm(fra(f,12,21))+sm(fra(f,49,58)); c.matrix_basis=W0@Matrix.Translation((10*q,90.6-4*q,19.15+16*q))@Matrix.Rotation(math.radians(100-46*g+46*r),4,'Y'); [setattr(o,'hide_render',bool(q>.995)) for o in K_]; t=.10*g/2+.90*min(1,max(0,fra(f,70,94))); s=sm(fra(f,96,112)); d=1.0*max(0,(t-.1)/.9); M=Matrix.Translation((5*s,-(d+7*s),6*s))@Matrix.Translation((0,90.8,19.15))@Matrix.Rotation(-t*2*math.pi*2.6,4,'Y')@Matrix.Translation((0,-90.8,-19.15)); [Z.metti(i,M@Z.MW[i]) for i in AER]
    return dict(n=116,anim=anim,camp=8,lastra=44,mobili=K_+Z.oggetti(*AER)+[pa],mar=.03)
def pezzi1(T,sporca):
    Z=importa('D01',solo=('mix.aeratore',)); Z.libera('mix.aeratore'); [Z.metti(i,T[i]@Matrix.Translation((0,-90.75,-19.15))@Z.MW[i]) for i in AER if i in Z.P and i in T]; Z.mostra('mix.incrostazione',False); return Z
def aeratore1(P0,sporco,nome,m0=None):
    bi,_=mat('pl_b1',c=(.86,.86,.84),r=.4); re,n=mat('retina1',c=(.42,.43,.44),m=.9,r=.35); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); O=[]; V,F=tornio([(.088,0),(.108,.0),(.108,.10),(.118,.10),(.118,.125),(.080,.125),(.080,.02),(.088,.0)],56); O.append(oggetto(nome,V,F,bi)); V,F=tornio([(.090,.125),(.120,.125),(.120,.150),(.090,.150),(.090,.125)],56); O.append(oggetto(nome,V,F,go))
    for a in (0,1):
        for i in range(-13,14):
            x=i*.0063; l=math.sqrt(max(0,.084**2-x*x)); 
            if l<.01: continue
            p=[(x,-l,.142),(x,l,.142)] if a else [(-l,x,.142),(l,x,.142)]; O.append(tubo([Vector(q) for q in p],.0014,5,re,nome))
    V,F=tornio([(.001,.128),(.084,.128),(.084,.132),(.001,.132)],40); sc,_=mat('scuro1',c=(.10,.10,.10),r=.6); O.append(oggetto(nome,V,F,sc))
    if sporco:
        ca,n=mat('calcare1',c=(.72,.66,.52),r=.9); rg=np.random.default_rng(4)
        for i in range(120): a=rg.uniform(0,6.28); d=.082*math.sqrt(rg.uniform(0,1)); g=grumo(rg.uniform(.004,.015),i*1.3,nome+'_c'); g.data.materials[0]=ca; g.location=(d*math.cos(a),d*math.sin(a),.144+rg.uniform(0,.006)); g.hide_render=False; O.append(g)
        for i in range(40): a=rg.uniform(0,6.28); g=grumo(rg.uniform(.008,.02),i*1.7,nome+'_c'); g.data.materials[0]=ca; g.location=(.112*math.cos(a),.112*math.sin(a),rg.uniform(.02,.14)); g.hide_render=False; O.append(g)
    [o.__setitem__('nome',nome) for o in O]; g=gruppo(O); g.location=v3(*P0); return g,O
@ripresa
def d01_due():
    banco2(((0,11.8,6.4),(0,.7,.1),60,9,(0,1.4,0))); aeratore1((-1.9,.05,0),True,'retina_sporca'); aeratore1((1.9,.05,0),False,'retina_pulita'); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
def guscio1(nome='mix.aeratore'):
    cr,_=mat('cromo_g1',c=(.80,.81,.82),m=1.,r=.09); V=[]; N_=180; R0=[(.1215,.0),(.1345,.0,1),(.1375,.012,1),(.1375,.085,1),(.1345,.098,1),(.1310,.104),(.1310,.158),(.1290,.166),(.1215,.166),(.1215,.0)]
    for q in R0:
        for k in range(N_): a=2*math.pi*k/N_; r=q[0]+(.0022*max(0,math.sin(a*30))**2 if len(q)>2 else 0); V.append((r*math.cos(a),r*math.sin(a),q[1]))
    F=[(i*N_+k,i*N_+(k+1)%N_,(i+1)*N_+(k+1)%N_,(i+1)*N_+k) for i in range(len(R0)-1) for k in range(N_)]; O=[oggetto('guscio1',V,F,cr)]
    for z in np.arange(.110,.156,.0095): W,G=tornio([(.1305,z),(.1335,z+.0024),(.1305,z+.0048)],72); O.append(oggetto('filetto1',W,G,cr))
    [o.__setitem__('nome',nome) for o in O]; return O
def spingi1(sporco):
    def r():
        banco2(((.6,12.6,8.2),(1.5,1.1,.2),58,9,(.6,1.4,0))); guscio1(); g,O=aeratore1((0,.42,0),sporco,'retina_sporca' if sporco else 'retina_pulita')
        def anim(f): a=sm(fra(f,3,20)); b=sm(fra(f,18,38)); d=sm(fra(f,36,50)); g.location=v3(3.5*b,.42+1.75*a-2.12*d,.15*b)
        return dict(n=58,anim=anim,camp=10,lastra=52,mobili=O,mar=.03)
    return r
R['d01_spingi']=spingi1(True); R['d01_rimetti']=spingi1(False); R['d01_spingi'].__name__='d01_spingi'; R['d01_rimetti'].__name__='d01_rimetti'
@ripresa
def d01_flex():
    Z=lav1(((40,56,76),(3.6,69.5,4.6),86,11,(4,69,4)))
    for i in ('flex_c','flex_f'):
        for o in Z.oggetti(i):
            if o.name in (i,): o.hide_render=True
    a=flessibile_t([(-7.5,60.6,3.6),(-7.5,63.5,3.8),(-7.4,67.5,4.6),(-6.2,72.0,5.2),(-3.6,76.0,5.2),(-1.7,79.0,5.1),(-1.1,81.4,5.0)],.52,'flessibile_ok'); b=flessibile_t([(7.5,60.6,3.6),(7.7,63.0,3.9),(9.0,66.2,4.8),(11.6,69.4,5.8),(12.9,70.6,6.1),(12.7,71.4,6.1),(11.2,71.5,5.9),(7.4,72.2,5.6),(3.6,75.0,5.3),(1.6,78.6,5.1),(1.1,81.4,5.0)],.52,'flessibile_no',q=150); return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
def chiaro(nome,c,f=.08,r=.02):
    m,n=mat(nome,c=c); t=n('ShaderNodeBsdfTransparent',{0:(*c,1)}); g=n('ShaderNodeBsdfGlossy',{0:(1,1,1,1),1:r}); w=n('ShaderNodeLayerWeight',{0:.40}); r_=n('ShaderNodeMapRange',{'Value':w.outputs['Facing'],'From Min':.25,'From Max':1.0,'To Min':f*.5,'To Max':.62}); x=n('ShaderNodeMixShader',{0:r_.outputs[0]}); L=n.t.links; L.new(t.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0]); return m
@ripresa
def d01_aceto():
    banco2(((6.6,11.6,19.6),(0,3.7,0),58,8,(0,2.6,0))); ve=chiaro('vetro1',(.965,.975,.975),.05,.09); V,F=tornio([(.001,0),(.29,0),(.32,.02),(.345,.80),(.333,.80),(.305,.06),(.001,.06)],72); o=oggetto('bicchiere',V,F,ve); o['nome']='bicchiere'; ac=chiaro('aceto',(.93,.86,.64),.03,.16); V,F=tornio([(.001,.065),(.303,.065),(.325,.56),(.001,.56)],64); w=oggetto('aceto',V,F,ac); w['nome']='aceto'; g,O=aeratore1((0,4.6,0),True,'retina_sporca'); C_=[q for q in O if q.name.startswith('grumo')]; S=Svanisce(C_); bo,n=mat('bol1',c=(.95,.95,.90),r=.08,coat=.5); n.su('Emission Color',(.9,.9,.85,1)); n.b.inputs['Emission Strength'].default_value=.18; me=bpy.data.meshes.new('b1'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(bo); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); rg=np.random.default_rng(3); B=[]
    for i in range(70): q=bpy.data.objects.new('bolla1',me); q['nome']='aceto'; bpy.context.scene.collection.objects.link(q); a=rg.uniform(0,6.28); d=.11*math.sqrt(rg.uniform(0,1)); B.append((q,a,d,rg.uniform(0,1),rg.uniform(.004,.011),rg.uniform(18,34)))
    def anim(f):
        s=1-sm(fra(f,3,24)); y=.8+11*s; g.location=v3(.6*math.sin(f*.1)*0,y,0); k=1-fra(min(84,max(28,f)),28,84); S.metti(max(0,k)); 
        for q,a,d,t0,r,T in B: t=((f/T)+t0)%1; z=(y*K+.13)+t*(.555-(y*K+.13)); q.hide_render=bool(f<25 or k<=.02 and t0>.2 or z>.55); q.location=(d*math.cos(a)+.012*math.sin(f*.3+t0*20),d*math.sin(a),z); q.scale=(r*(.6+.6*t),)*3
    return dict(n=92,anim=anim,camp=10,lastra=52,mobili=O+[q for q,*_ in B]+[w],mar=.03)
def sez1(cam,sporco,x0=0.):
    P=Piano((x0,0,0),(1,0,0),(0,1,0),(0,0,-1)); cf,_=mat('cromo_2',c=(.66,.66,.65),m=.55,r=.42); bi,_=mat('pl_b1',c=(.86,.86,.84),r=.4); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); T=tinta_taglio
    giro(P,[(1.06,.4),(1.34,.4),(1.34,5),(1.06,5)],0,0,0,cf,T('tg_boc',(.62,.64,.66)),'mix.bocca',64); giro(P,[(1.12,-.75),(1.62,-.75),(1.62,1.9),(1.37,1.9),(1.37,-.45),(1.12,-.45)],0,0,0,cf,T('tg_gus',(.50,.52,.54)),'mix.aeratore',64); giro(P,[(.86,.16),(1.34,.16),(1.34,.38),(.86,.38)],0,0,0,go,T('tg_gom',TG['gom']),'guarn_aer',64); giro(P,[(.86,-.44),(1.08,-.44),(1.08,.14),(.86,.14)],0,0,0,bi,T('tg_ces',(.80,.80,.78)),'mix.retina',64); re,_=mat('retina1',c=(.42,.43,.44),m=.9,r=.35)
    for i in range(-9,10): o=tubo([P(i*.095,.02,.0),P(i*.095,.02,.85)],.0018,6,re,'ret'); o['nome']='mix.retina'
    for i in range(1,9): o=tubo([P(-.86,.02,i*.095),P(.86,.02,i*.095)],.0018,6,re,'ret'); o['nome']='mix.retina'
    if sporco:
        ca,_=mat('calcare1',c=(.72,.66,.52),r=.9); rg=np.random.default_rng(6)
        for i in range(90): g=grumo(rg.uniform(.006,.018),i*1.3,'calcare'); g.data.materials[0]=ca; u=rg.uniform(-.84,.84); g.location=P(u,.10+rg.uniform(-.03,.10),rg.uniform(.0,.7)); g.hide_render=bool(abs(u-.42)<.10 or abs(u+.60)<.07)
    return P
@ripresa
def d01_sezione():
    sala_sez(((0,.9,17.5),(0,.35,0),62,10,(0,.4,0))); L=sez1(None,True,-2.5); D=sez1(None,False,2.5); F=[Faccia(P,-1.1,1.1,-.8,5,.012) for P in (L,D)]; [f.mostra(f.livello(f.zona([np.array([(-1.05,.05),(1.05,.05),(1.05,5),(-1.05,5)])]),6)) for f in F]; m=filo_acqua(); A_=[Rivolo([(-2.5+u,v,.06) for v in (.0,-1,-2.2,-3.6)],None,.085,.07,m=m,norm=(0,0,1),onde=.8,nome='acqua',seme=3+i) for i,u in enumerate((.42,-.60))]; bi=acqua(sporca=.72,nome='bianca1',tinta=(.74,.84,.90)); G=getto_dritto(bi,'getto',26,24); G[0]['nome']='acqua'; ar=Odore(D,[(1.95,-1.6,.10),(1.60,-1.0,.06),(1.24,-.55,.05),(1.06,-.30,.05),(.75,-.20,.15),(.45,-.9,.30),(.40,-3.2,.35)],22,r=(.035,.075),seme=5,**AZZ1); ar2=Odore(D,[(-1.95,-1.6,.10),(-1.60,-1.0,.06),(-1.24,-.55,.05),(-1.06,-.30,.05),(-.75,-.20,.15),(-.45,-.9,.30),(-.40,-3.2,.35)],22,r=(.035,.075),seme=8,**AZZ1)
    def anim(f): [r.posa(f*1.2,1.) for r in A_]; getto_dritto_posa(G,(.25,0,.0),-.40,.078,f*1.3,testa=1,coda=0,strozza=.12,trem=.05); ar.posa(f,44); ar2.posa(f+9,44)
    return dict(n=48,anim=anim,camp=8,lastra=40,mobili=[r.o for r in A_]+[G[0]]+ar.oggetti+ar2.oggetti,mar=.03)
AZZ1=dict(colore=(.55,.80,.98),nome='aria',forte=.42)
