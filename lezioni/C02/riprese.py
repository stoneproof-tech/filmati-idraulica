
for _p in ('/home/claude/corso/lezioni/C01/riprese.py','/home/claude/corso/lezioni/comuni/dpi.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
C2_Q=((12,68,112),(0,60,0),40,8,(0,60,0)); C2_V=((13,72,74),(-3,62,-2),40,7,(-4,62,-3))
def cartone2(x0=-46,x1=52,z0=5,z1=70):
    m,n=mat('cartone2',c=(.40,.27,.15),r=.92); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':9.0,'Distortion':.4},wave_type='BANDS',bands_direction='X'); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.12,'Distance':.02}); n.su('Normal',b.outputs[0]); o=scatola('cartone',v3((x0+x1)/2,.35,(z0+z1)/2),((x1-x0)*K,(z1-z0)*K,.05),m,.004); o['nome']='cartone'; return o
@ripresa
def c02_scorta():
    P=Parete(((56,46,88),(28,12,14),40,8,(30,11,14)),umido=UM1); cartone2(4,60,3,52); L=[]
    for k,(a,x,z) in enumerate(((-13,27,8.5),(-15,28.2,10.2),(-17,29.0,12.0),(-19,30.5,13.8))): o=scatola(f'sc{k}',(0,0,0),(1.97,.08,1.97),P.sm,.005); o.data.uv_layers.new(name='UVMap').data.foreach_set('uv',np.full(2*len(o.data.loops),.99,np.float32)); o.matrix_world=Matrix.Translation(v3(x,.7,z))@Matrix.Rotation(math.radians(a),4,'X')@Matrix.Translation((0,0,.99)); o['nome']='scorta2'
    return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
# ---------- lo specchio ----------
def specchio2(x=58,y=140,w=38,h=54):
    le,n=mat('legno2',c=(.30,.17,.08),r=.45,coat=.2); vt,_=mat('vetro2',c=(.90,.92,.92),m=1.,r=.015); e=bpy.data.objects.new('specchio2',None); bpy.context.scene.collection.objects.link(e); O=[]
    for (a,b,c,d) in ((0,-2,w-8.02,4),(0,-h+2,w-8.02,4),(-w/2+2,-h/2,4,h),(w/2-2,-h/2,4,h)): O.append(scatola('cornice',(a*K,-.14,b*K),(c*K,.22,d*K),le,.03))
    g=scatola('vetro',(0,-.20,-h/2*K),((w-7)*K,.03,(h-7)*K),vt,.0); O.append(g); re=O
    for o in O: o['nome']='specchio2'; o.parent=e
    e.location=v3(x,y,0); return e,O,g
@ripresa
def c02_cade():
    P=Parete(((36,118,300),(28,64,14),37,10,(44,60,10)),umido=UM1); e,O,g=specchio2(); ch,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); q=cil('chiodo2',[(.001,0),(.16,0),(.16,3)],ch,16); q.matrix_world=Matrix.Translation(v3(58,140.4,-.5))@Matrix.Rotation(math.radians(80),4,'X'); q['nome']='chiodo2'; A_,c=attrezzo('tassellatore'); vt=g.material_slots[0].material; C=cocci(-15.5,15.5,-50.5,-3.5,-.2,.1,vt,(0,-44),34,6,'specchio2'); rg=np.random.default_rng(8); y0=54.; L=[]
    for o,ce in C: L.append((o,(58+ce[0],y0+ce[1]+1,3.),46.,(rg.normal(0,34)+ce[0]*1.8,rg.uniform(-20,60),rg.uniform(30,150)),rg.uniform(-7,7,3)*np.array([1,.4,.4])))
    K_=Cade(L,.3,24.)
    def anim(f):
        u=(f-28)/24.; tr=min(1,f/8)*(1 if f<28 else 0); a=.9*math.sin(f*2.4)*tr; c.matrix_basis=W0@asse_y((-6,70+.0*f,-.6+.25*math.sin(f*2.9)),(.12,.42,.90),160); y=140.; x=58.; r=0
        if f>=28: y=max(y0,140-490*(u*.80)**2); r=5*sm(fra(f,28,46))
        k=sm(fra(f,45,60)); e.matrix_world=Matrix.Translation(v3(x,y-7*k,0+8*k))@Matrix.Rotation(math.radians(a+r*(1-k)-2*k),4,'Y')@Matrix.Rotation(math.radians(9*k),4,'X'); g.hide_render=bool(f>=46); K_.metti(f); [setattr(o,'hide_render',bool(f<46)) for o,_ in C]
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=O+[o for o,_ in C]+A_.oggetti('a.tassellatore'),mar=.03)
@ripresa
def c02_specchio():
    P=Parete(((36,118,300),(28,64,14),37,10,(44,60,10)),umido=UM1); e,O,g=specchio2()
    def anim(f): a=sm(fra(f,3,16)); b=sm(fra(f,14,40)); e.matrix_world=Matrix.Translation(v3(58+34*b,140+4*a-82*b,9*a+6*b))@Matrix.Rotation(math.radians(-9*b),4,'X')
    return dict(n=46,anim=anim,camp=8,lastra=48,mobili=O,mar=.03)
@ripresa
def c02_dpi():
    luce_stanza('apartment',330,.75,[('f',(-9,-9,12),(0,0,.3),(6,6),1300,(1,.985,.96)),('r',(10,-7,8),(0,0,.3),(6,6),420,(.97,.98,1))]); cartone2(-60,60,-50,40); a=maschera_dpi(); posa_dpi(a,-11,.7,3,-14,k=1.02); b=occhiali_dpi(); posa_dpi(b,11,.7,6,12); c=cuffie_dpi(); posa_dpi(c,11,.6,-12,-18,k=.92); d=guanto_dpi(); posa_dpi(d,-15,.7,-15,24,k=.72); d2=guanto_dpi(specchio=-1); posa_dpi(d2,-4,.75,-19,-8,k=.72); cam_cm((3,50,46),(0,1,-5),44,10,(0,3,0)); return dict(n=1,anim=lambda f:None,camp=18,lastra=80)
@ripresa
def c02_amianto():
    P=Parete(((15,74,80),(1,60,-3),40,7,(2,60,-3)),aperta=2,umido=None); m,n=mat('fibro2',c=(.40,.41,.40),r=.95); tc=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping',{'Vector':tc.outputs['Object']}); mp.inputs['Scale'].default_value=(1,1,.16); t=n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':9.0,'Detail':7.0,'Roughness':.7}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.36; e[0].color=(.26,.27,.265,1); e[1].position=.66; e[1].color=(.53,.54,.52,1); n.su('Base Color',q.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.05}); n.su('Normal',b.outputs[0]); fi,_=mat('fibra2',c=(.66,.67,.64),r=1.); rg=np.random.default_rng(3); N_=72; V=[]
    for r0,s in ((3.6,1),(2.7,1)):
        for y in (20,None): V+=[(r0*math.cos(2*math.pi*i/N_)*K,r0*math.sin(2*math.pi*i/N_)*K,(20 if y else 66+1.6*math.sin(i*.35)+rg.uniform(-.7,.7))*K) for i in range(N_)]
    F=[(i,(i+1)%N_,N_+(i+1)%N_,N_+i) for i in range(N_)]+[(2*N_+(i+1)%N_,2*N_+i,3*N_+i,3*N_+(i+1)%N_) for i in range(N_)]+[(N_+i,N_+(i+1)%N_,3*N_+(i+1)%N_,3*N_+i) for i in range(N_)]; o=oggetto('fibro',V,F,m); o.location=v3(2,0,-5.2); o['nome']='amianto2'
    for i in range(170): a=rg.uniform(0,6.28); r=rg.uniform(2.75,3.6); y=66+1.6*math.sin(a/6.283*N_*.35); d=Vector((math.cos(a)*rg.uniform(-.2,.6),math.sin(a)*rg.uniform(-.2,.6),rg.uniform(.5,1.5))); p=Vector((r*math.cos(a),r*math.sin(a),y-.3)); w=tubo([p*K,(p+d*.6)*K,(p+d*1.2+Vector((rg.normal(0,.2),rg.normal(0,.2),0)))*K],.0022,4,fi,'f'); w.location=v3(2,0,-5.2); w['nome']='amianto2'
    torcia_luce((16,84,80),(2,62,-4),22); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
# ---------- segnare e tagliare ----------
QUAD=[(-20,80),(20,80),(20,40),(-20,40),(-20,80)]
def riga2(m,z=.03,r=.014,nome='segno2'): return Linea([(x,y,z) for x,y in QUAD],r,m,nome,2.0)
def rosso2(): return mat('rosso2',c=(.62,.03,.02),r=.6)[0]
@ripresa
def c02_segna():
    P=Parete(C2_Q,umido=UM1); S=riga2(rosso2()); A_,c=attrezzo('matita')
    def anim(f):
        t=fra(min(72,max(10,f)),10,72); q=min(3.9999,t*4); i=int(q); a,b=QUAD[i],QUAD[i+1]; x,y=a[0]+(b[0]-a[0])*(q-i),a[1]+(b[1]-a[1])*(q-i); v=1-sm(fra(f,1,10))+sm(fra(f,73,84)); c.matrix_basis=W0@asse_y((x+10*v,y-6*v,.06+16*v),(.45,-.35,.82)); S.metti(t)
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.matita')+[S.o],mar=.03)
def solco2(k0,k1,m=None):
    m=m or mat('solco2',c=(.05,.045,.04),r=1.)[0]; L=[]
    for i in range(4):
        a,b=QUAD[i],QUAD[i+1]; u0,u1=min(1,max(0,k0*4-i)),min(1,max(0,k1*4-i))
        if u1<=u0: continue
        A=(a[0]+(b[0]-a[0])*u0,a[1]+(b[1]-a[1])*u0); B=(a[0]+(b[0]-a[0])*u1,a[1]+(b[1]-a[1])*u1); o=scatola('solco',v3((A[0]+B[0])/2,(A[1]+B[1])/2,-.18),((abs(B[0]-A[0])+.24)*K,.03,(abs(B[1]-A[1])+.24)*K),m); o['nome']='taglio2'; L.append(o)
    return L
@ripresa
def c02_taglia():
    P=Parete(((22,74,96),(-13,61,0),42,8,(-18,61,0)),umido=UM1); riga2(rosso2()); A_,c=attrezzo('smerigliatrice'); m,_=mat('solco2',c=(.05,.045,.04),r=1.); o=scatola('solco',(0,0,0),(.024,.03,1),m); o['nome']='taglio2'; pol=Schegge(150,lambda t:(-20,80-40*fra(min(78,max(14,t)),14,78)-1.5,.5),14,78,(.03,.10),4,1.,((.70,.68,.63),(.60,.42,.32)),'polvere2',(25,95),False); di=[q for q in A_.oggetti('a.smerigliatrice') if q.material_slots[0].material.name.startswith('acciaio_scuro')][0]; B=di.matrix_basis.copy()
    def anim(f):
        t=fra(min(78,max(14,f)),14,78); y=80-40*t; e=sm(fra(f,2,12)); u=sm(fra(f,80,92)); v=1-e+u; c.matrix_basis=W0@Matrix.Translation((-20-.1,y+4*v,5.35+15*v+.05*math.sin(f*2.7)))@Matrix.Rotation(math.radians(-90),4,'Z'); di.matrix_basis=B@Matrix.Rotation(f*1.9,4,'Y'); h=max(.02,40*t); o.matrix_world=Matrix.Translation(v3(-20,80-h/2,-.18))@Matrix.Diagonal((1,1,h*K,1)); pol.metti(f)
    return dict(n=96,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.smerigliatrice')+[o]+pol.oggetti,mar=.03)
# ---------- le piastrelle ----------
def senza1(P,*k):
    [setattr(P.T[ij],'hide_render',True) for ij,n in CENTRO.items() if n in k]
def parete2(cam,via=(),aperta=0,um=UM1):
    P=Parete(cam,umido=um); P.C.o.hide_render=False; senza1(P,*via); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='fughe']
    for a,b,c_,d in ((-100,-20.05,0,140),(20.05,100,0,140),(-20.05,20.05,0,40),(-20.05,20.05,80,140)): q=scatola('stucco',v3((a+b)/2,(c_+d)/2,-.62),((b-a)*K,.08,(d-c_)*K),P.st); q['nome']='fughe'
    return P
@ripresa
def c02_prima():
    P=parete2(((6,76,96),(-15,68,0),40,8,(-15,70,0)),(1,)); C=cocci(-19.85,-.15,60.15,79.85,-.8,0,P.sm,(-16.5,70),17,3); rg=np.random.default_rng(5); L=[]
    for o,ce in C: d=math.hypot(ce[0]+16.5,ce[1]-70); t=(50 if d<5 else 73 if d<10.5 else 76)+rg.uniform(0,3); L.append((o,(ce[0],ce[1],0.),t,(rg.normal(0,14)+ce[0]*.4,rg.uniform(-10,20),rg.uniform(35,90)),rg.uniform(-5,5,3)))
    K_=Cade(L,1.); A_,c,alza,O=mazza_sc(); T=[28,50,73]; S=Schegge(34,lambda t:(-18,70,.2),50,75,(.05,.22),4,1.,((.62,.40,.27),(.70,.68,.62)),'polvere2',(30,120))
    def anim(f):
        v=1-sm(fra(f,2,14))+sm(fra(f,84,98)); g=colpi(f,T); k=sum(1 for t in T if f>=t); c.matrix_basis=W0@asse_y((-19.6+.9*k-10*v,70-6*v,-.15-.18*k+16*v),(-.62,.10,.72),20); alza(max(g,30*v)); K_.metti(f); S.metti(f)
        for (o,ce),(_,p,t,*_r) in zip(C,L):
            if f<t: d=.05*k; o.location=v3(ce[0]+d*(ce[0]+16.5)*.10,ce[1]+d*(ce[1]-70)*.10,.10*max(0,k-0)*(1 if math.hypot(ce[0]+16.5,ce[1]-70)<9 else .4))
    return dict(n=104,anim=anim,camp=8,lastra=48,mobili=O+[o for o,_ in C]+S.oggetti,mar=.03)
@ripresa
def c02_altre():
    P=parete2(((16,74,84),(3,64,0),40,7,(4,66,0)),(1,)); o=P.T[0,3]; B=o.matrix_world.copy(); A_,c,alza,O=mazza_sc(); T=[26,40]; ce=v3(10,70,-.4)
    def anim(f):
        v=1-sm(fra(f,2,14))+sm(fra(f,58,72)); k=sm(fra(f,26,28))*.4+sm(fra(f,40,42))*.6; e=sm(fra(f,48,74)); c.matrix_basis=W0@asse_y((-.2+2.4*k-12*v,70-5*v,-.95+15*v),(-.86,.06,.50),20); alza(max(colpi(f,T,20),30*v)); o.matrix_world=Matrix.Translation(v3(1.5*e,-24*e*e,1.2*k+18*e)-v3(0,0,0))@Matrix.Translation(ce)@Matrix.Rotation(math.radians(-5*k*(1-e)+10*e),4,'Z')@Matrix.Rotation(math.radians(-14*e),4,'X')@Matrix.Translation(-ce)@B
    return dict(n=80,anim=anim,camp=8,lastra=48,mobili=O+[o],mar=.03)
# ---------- la traccia ----------
def fasi2(P):
    X,Y=P.C.X,P.C.Y; n1,n2,n3=P.n; f=np.where((np.abs(X-PX_F-.3)<1.7+1.5*n1)&(np.abs(Y-62-5*n1)<6),-4.2+.4*n2,-3.05+.8*n1+.5*n2); return np.maximum(P.Hf,f)
@ripresa
def c02_rompi():
    P=parete2(C2_V,(1,2,3,4)); tubi1(P); Hm=fasi2(P); X,Y=P.C.X,P.C.Y; n1,n2,n3=P.n; T_=np.clip((79.5-Y)/40,0,1)*.86+.10*np.abs(X)/20+.16*(rum2(X,Y,4,17,3)-.5); A_,c=attrezzo('tassellatore'); px=lambda t: 14.5*math.sin(t*2*math.pi*3.5); py=lambda t: 78.5-37*t; q=lambda f: fra(min(112,max(14,f)),14,112); S=Schegge(150,lambda f:(px(q(f)),py(q(f)),-1.),16,112,(.10,.85),4,1.,((.50,.19,.09),(.55,.52,.47),(.52,.49,.44)),'macerie',(25,110)); C1=P.colori(P.H1); Cm=P.colori(Hm)
    def anim(f):
        t=q(f); v=1-sm(fra(f,2,14))+sm(fra(f,114,128)); a=(T_<t*1.10-.02) if f>14 else np.zeros_like(X,bool); H=np.where(a,Hm,P.H1); P.C.metti(H,np.where(a[...,None],Cm,C1)); w=.16*math.sin(f*2.6)*(v<.02); d=Vector((.10+.10*math.cos(t*22),.40,.90)).normalized(); p=Vector((px(t),py(t),-1.7+w)); c.matrix_basis=W0@asse_y(p+Vector((6*v,3*v,18*v)),d,165); S.metti(f)
    return dict(n=132,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.tassellatore')+S.oggetti+[P.C.o],mar=.02)
@ripresa
def c02_mano():
    P=parete2(C2_V,(1,2,3,4)); tubi1(P); Hm=fasi2(P); X,Y=P.C.X,P.C.Y; T_=np.clip((79.5-Y)/40,0,1)*.80+.20*np.clip(np.abs(X-PX_F)/16,0,1)+.14*(rum2(X,Y,3.4,19,3)-.5); A_,c,alza,O=mazza_sc(); TT=list(range(24,108,14)); Cm=P.colori(Hm); Cf=P.colori(P.Hf); PT=[(-8.4,76),(-1.0,70),(-8.2,64),(-.6,58),(-8.4,51),(-1.,45)]; S=Schegge(70,lambda f:(*PT[min(5,max(0,int((f-24)/14)))],-3.),24,98,(.10,.75),7,1.,((.50,.19,.09),(.42,.40,.37)),'macerie',(25,90))
    def anim(f):
        k=sum(1 for t in TT if f>=t); a=T_<(k/6.)*1.06; P.C.metti(np.where(a,P.Hf,Hm),np.where(a[...,None],Cf,Cm)); j=min(5,k if k<6 else 5); i0=max(0,j-1); u=sm(fra(f,TT[i0]+2,TT[i0]+8)) if k and k<6 else 1.; x=PT[i0][0]+(PT[j][0]-PT[i0][0])*u; y=PT[i0][1]+(PT[j][1]-PT[i0][1])*u; v=1-sm(fra(f,2,14))+sm(fra(f,100,114)); sg=1 if x>PX_F else -1; r=math.sin(math.pi*min(1,max(0,u)))*(1 if k and k<6 else 0); c.matrix_basis=W0@asse_y((x+sg*8*v,y+4*v,-3.4+15*v+3*r),(.35*sg if k else -.35,.42,.84),160 if sg>0 else 20); alza(max(colpi(f,TT,22,6),30*v)); S.metti(f)
    return dict(n=118,anim=anim,camp=8,lastra=48,mobili=O+S.oggetti+[P.C.o],mar=.02)
def foro2(P,O,y=63.):
    bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); h=cil('foro',[(.17,.0),(.001,.0)],bu,20); h.matrix_world=Matrix.Translation(v3(PX_F+.3,y,PZ+1.74))@Matrix.Rotation(math.radians(90),4,'X'); return h
@ripresa
def c02_libero():
    P=parete2(C2_V,(1,2,3,4)); tubi1(P); foro2(P,None); P.C.metti(P.Hf,P.colori(P.Hf)); torcia_luce((16,86,80),(-3,62,-4),20); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def c02_foro():
    P=parete2(((22,72,86),(-1,61,-1),40,7,(-3,62,-2)),(1,2,3,4)); tubi1(P); foro2(P,None); P.C.metti(P.Hf,P.colori(P.Hf)); torcia_luce((16,86,80),(-3,62,-4),20); G=Zampillo((PX_F+.3,63,PZ+1.8),(-190,95,330),.23,.22,apre=2.6,gocce=70,m=acqua(sporca=.72,nome='getto_f2',tinta=(.88,.93,.97)))
    def anim(f): k=sm(fra(f,8,12))*(1-sm(fra(f,36,46))); G.posa(f,k,min(1,max(.02,fra(f,8,16))))
    return dict(n=54,anim=anim,camp=8,lastra=48,mobili=G.oggetti,mar=.02)
@ripresa
def c02_sacco():
    P=Parete(((54,68,120),(14,15,24),40,9,(16,18,26)),aperta=2,umido=UM1); tubi1(P); cartone2(-46,70,5,80); m,n=mat('sacco2',c=(.62,.63,.60),r=.75); tc=n('ShaderNodeTexCoord'); b1=n('ShaderNodeTexBrick',{'Vector':tc.outputs['UV'],'Scale':90.0}) if False else n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':22.0},wave_type='BANDS',bands_direction='Z'); b=n('ShaderNodeBump',{'Height':b1.outputs[0],'Strength':.22,'Distance':.02}); n.su('Normal',b.outputs[0]); nu,nv=110,46; V=[]; rg=np.random.default_rng(6)
    for j in range(nv):
        t=j/(nv-1); y=34*t; r=17.5*(1-.10*t)*(1+.10*math.sin(t*3.1))*(1 if j<nv-3 else 1.02)
        for i in range(nu): a=2*math.pi*i/nu; q=r*(1+.045*math.sin(a*7+t*5)+.03*math.sin(a*13-t*9)*t+.02*math.sin(a*23+t*17)+.03*math.sin(t*26+a*2)*t); V.append((q*math.cos(a)*K,q*.86*math.sin(a)*K,(y+1.2*math.sin(a*3+1)*t)*K))
    F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]; o=oggetto('sacco',V,F,m); o.location=v3(20,.7,30); o['nome']='sacco2'; ml,_=mat('sch_0_9',c=(.50,.19,.09),r=.95); mi,_=mat('sch_1_9',c=(.55,.52,.47),r=.95)
    for i in range(240):
        a=rg.uniform(0,6.28); r=15*math.sqrt(rg.uniform(0,1)); h=30+3.4*(1-(r/15)**2)+rg.uniform(-.8,.5); g=grumo(rg.uniform(.06,.26),i*1.3,'macerie'); g.data.materials[0]=ml if rg.random()<.55 else mi; g.location=v3(20+r*math.cos(a),h,30+r*.86*math.sin(a)); g.rotation_euler=tuple(rg.uniform(0,6,3)); g.hide_render=False
    for i in range(70): a=rg.uniform(0,6.28); r=rg.uniform(20,34); g=grumo(rg.uniform(.03,.14),i*1.7,'macerie'); g.data.materials[0]=ml if rg.random()<.5 else mi; g.location=v3(8+r*math.cos(a)*1.2,.9,26+r*.7*math.sin(a)); g.hide_render=False
    for q,ce in cocci(-10,10,-10,10,-.8,0,P.sm,(0,0),7,4,'macerie'): q.location=v3(20+ce[0]*.75,34.4+.12*ce[1]+rg.uniform(-.5,.8),30+ce[1]*.6); q.rotation_euler=(math.radians(-90)+rg.normal(0,.35),rg.normal(0,.35),rg.uniform(0,6))
    return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
