
exec(compile(open('/home/claude/corso/lezioni/D10/riprese.py').read(),'/home/claude/corso/lezioni/D10/riprese.py','exec'),globals())
C11=((25,80,54),(2.2,61.5,6.0),60,7,(0,62,8)); C11_V=((19,81,38),(.6,64.2,6.6),46,8,(0,65,6.4)); C11_L=((21,69,31),(1.2,61.0,8.0),60,8,(.8,61.5,9)); USC=(0,57.0,11.25)
TOGLI11=('telo','muro_n','fondo_nicchia','pianerottolo','sportello','stucco_n','tubo_arrivo','rubinetto_gestore','contatore','rotellina','tubo_medio','valvola_generale','comando_generale','tubo_casa','nm.','e.tubo','e.rotto','e.nuovo','e.giunto','e.ghiera','e.sabbia','e.copre','e.nastro','e.fango','e.pozzetto','cas')
def giardino(cam=None,via=(),gelo=False):
    Z=importa('D11',togli=TOGLI11,nomi={'muro':'muro_casa'}); luce_stanza('apartment',330,1.0,[('sole',(-13,-19,24),(0,-6,3),(3,3),5600,(1,.95,.86)),('cielo',(10,-16,20),(0,-6,3),(14,14),2100,(.86,.93,1))]); [Z.mostra(i,False) for i in ('e.muffa',)+via if i in Z.P]; Z.mostra('e.crepa',gelo)
    if 'e.rub' in Z.P and 'e.rub' not in via: ob=[o for o in Z.O['e.rub'] if o.type=='MESH'][0]; V,F=tornio([(max(.0005,1.16*K*math.sin(t)),1.16*K*math.cos(t)) for t in np.linspace(0,math.pi,20)],32); q=oggetto('raccordo11',V,[tuple(reversed(f)) for f in F],ob.material_slots[0].material); q.parent=Z.P['e.rub']; q.matrix_parent_inverse=Matrix.Identity(4); q.matrix_basis=Z.MW['e.rub'].inverted_safe()@Matrix.Translation((0,59.35,11.12))@W0.inverted(); q['nome']='e.rub'; Z.O['e.rub'].append(q); V,F=tornio([(1.27*K,0),(1.20*K,.03*K),(.001,.03*K)],40); q=oggetto('raccordo11b',V,F,ob.material_slots[0].material); q.parent=Z.P['e.rub']; q.matrix_parent_inverse=Matrix.Identity(4); q.matrix_basis=Z.MW['e.rub'].inverted_safe()@Matrix.Translation((0,59.42,11.3))@W0.inverted(); q['nome']='e.rub'; Z.O['e.rub'].append(q)
    if gelo: brina11(Z)
    if cam: cam_cm(*cam)
    return Z
def brina11(Z):
    m,n=mat('ghiaccio11',c=(.86,.92,.96),r=.35,sss=.3,coat=.4); rg=np.random.default_rng(4); T=bvh_di(Z.oggetti('e.rub'))
    for i in range(150):
        p=Vector((rg.uniform(-.28,.28),rg.uniform(-1.2,-.1),rg.uniform(5.75,6.45))); d=Vector((rg.normal(),rg.normal(),rg.normal()+.6)).normalized(); h=T.ray_cast(p+d*3,-d,4)
        if h[0] is None: continue
        g=grumo(rg.uniform(.006,.020),i*1.3,'ghiaccio'); g.data.materials[0]=m; g.location=h[0]; g.hide_render=False; g['nome']='ghiaccio'
    for i,x in enumerate((-.05,.0,.05)): V,F=tornio([(.001,0),(.010,.0),(.016,.10+.05*(i==1)),(.024,.22+.07*(i==1)),(.001,.24+.07*(i==1))],14); o=oggetto('ghiacciolo',V,F,m); o.location=Vector(v3(USC[0],USC[1],USC[2]))+Vector((x,.01*i,-.20-.07*(i==1))); o['nome']='ghiaccio'
def attacco11():
    ot,_=mat('ottone_a11',c=(.70,.50,.20),m=1.,r=.30); bu,_=mat('buio11',c=(.010,.010,.012),r=.9); q=[(1.08 if i%2==0 else .98,.05*i) for i in range(10)]; V,F=tornio([(r*K,z*K) for r,z in q+[(1.10,.52),(1.40,.52),(1.46,.45),(1.46,0)]],56,True); o=oggetto('attacco11',V,F,ot,False); d=tornio([(.001,0),(1.10*K,0)],56); d=oggetto('attacco11b',d[0],d[1],bu,False); M=W0@Matrix.Translation((0,62,.02))@Matrix.Rotation(math.radians(90),4,'X')@W0.inverted()
    for x in (o,d): x.matrix_world=M; x['nome']='attacco'
def sprizzi11(n,m): return [TuboVivo([(0,60,9),(3,61,9),(6,58,9)],.0075*(1+.5*(i%2)),m,'spruzzo',10,40,.9) for i in range(n)]
@ripresa
def d11_goccia():
    Z=giardino(C11); G=[goccia_mesh()]
    def anim(f): gocc4(G,f,(USC[0],USC[1]+.1,USC[2]),26,8)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=G,mar=.02)
@ripresa
def d11_crepa():
    Z=giardino(C11_L,gelo=False); Z.mostra('e.crepa'); m=acqua(sporca=.30,nome='spr11',tinta=(.86,.92,.95)); S=sprizzi11(5,m); g=[goccia_mesh() for _ in range(16)]; K_=[(1.05,60.9+.24*i,9.0+.12*(i%3)) for i in range(5)]
    def anim(f):
        rg=np.random.default_rng(int(f)+7)
        for i,s in enumerate(S): p=K_[i]; v=(46+7*i+3*math.sin(f*.9+i*2),30-9*i+4*math.sin(f*1.3+i),16-7*i); L=[(p[0]+v[0]*t,p[1]+v[1]*t-490*t*t,p[2]+v[2]*t) for t in np.linspace(0,.17,9)]; s.posa(L)
        for i,o in enumerate(g): k=i%5; p=K_[k]; v=(46+7*k,30-9*k,16-7*k); t=.10+((i*.37+f*.09)%1)*.16; o.location=v3(p[0]+v[0]*t,p[1]+v[1]*t-490*t*t+rg.normal()*.12,p[2]+v[2]*t+rg.normal()*.12); r=rg.uniform(.006,.012); o.scale=(r,r,r)
    return dict(n=30,anim=anim,camp=8,lastra=44,mobili=[s.o for s in S]+g,mar=.02)
@ripresa
def d11_gelo(): giardino(C11,gelo=True); return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
@ripresa
def d11_ghiaccio():
    sala_sez(((-.6,2.4,27),(-.6,1.05,0),54,10,(0,1.0,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); P.mosso=True; T=tinta_taglio; to=T('tg_ott',(.80,.58,.20)); tv=T('tg_vit11',(.90,.70,.34)); ma=T('tg_mur',(.55,.42,.34)); m,_=mat('ottone_o',c=(.40,.27,.10),m=.7,r=.55); go,_=mat('gomma_2',c=(.03,.03,.032),r=.55); b=lambda Q,n='e.rub',t=None: polig(P,Q,t or to,0,n)
    [polig(P,Q,ma,0,'muro_casa') for Q in ([(-11,1.05),(-6.1,1.05),(-6.1,8),(-11,8)],[(-11,-8),(-6.1,-8),(-6.1,-1.25),(-11,-1.25)])]; [b(Q,'rosone11',tv) for Q in ([(-6.1,1.05),(-5.65,1.05),(-5.65,1.95),(-6.1,2.25)],[(-6.1,-2.45),(-5.65,-2.15),(-5.65,-1.25),(-6.1,-1.25)])]
    b([(-11,.6),(-.35,.6),(-.35,1.05),(-11,1.05)]); b([(-.75,.6),(.05,.6),(.05,1.05),(-.15,1.25),(-.35,1.05),(-.75,1.05)]); b([(1.25,.6),(2.1,.6),(2.1,1.05),(1.45,1.25),(1.25,1.05)]); b([(1.65,-1.25),(2.1,-1.25),(2.1,.65),(1.65,.65)]); b([(-1.15,1.0),(-.70,1.0),(-.70,2.95),(-1.15,2.95)]); b([(2.0,2.15),(2.45,2.15),(2.45,2.95),(2.0,2.95)])
    A_=np.linspace(math.pi/2,0,18); L=lambda k: [(1.98,1.6+k),(3.1,1.6+k)]+[(3.1+(1.5+k)*math.cos(a),.1+(1.5+k)*math.sin(a)) for a in A_]+[(4.6+k,-2.7)]; striscia(P,L(.55),L(.95),to,0,'e.rub'); striscia(P,L(-.95),L(-.55),to,0,'e.rub'); [b([(4.6+s*.94,y),(4.6+s*1.16,y-.10),(4.6+s*.94,y-.20)]) for s in (1,-1) for y in np.arange(-1.45,-2.55,-.21)]
    b([(-11,-1.25),(-5.9,-1.25),(-5.9,-.8),(-11,-.8)]); W=[(b([(-6.0,-1.25),(-2.24,-1.25),(-2.16,-1.05),(-2.24,-.8),(-6.0,-.8)]),(-5.95,-1.02),1,-1),(b([(-2.18,-1.25),(1.7,-1.25),(1.7,-.8),(-2.18,-.8),(-2.10,-1.05)]),(1.7,-1.02),-1,1)]; W=[(o,o.matrix_world.copy(),p,s,k) for o,p,s,k in W]
    sana=polig(P,[(-2.5,-1.25),(-1.9,-1.25),(-1.9,-.8),(-2.5,-.8)],to,-.012,'e.rub')
    polig(P,[(-11,-1.2),(2.05,-1.2),(2.05,1.0),(-11,1.0)],m,.9,'e.rub'); polig(P,[(-1.1,1.0),(2.4,1.0),(2.4,2.9),(-1.1,2.9)],m,.9,'e.rub'); striscia(P,L(-.9),L(.9),m,.9,'e.rub')
    for s in (1,-1): b([(.65+s*x,y) for x,y in ((2.0,2.90),(.34,2.90),(.34,4.35),(.95,4.35),(1.25,4.0),(1.25,3.5),(2.0,3.4))],'e.vitone',tv)
    b([(.33,1.75),(.97,1.75),(.97,5.1),(.33,5.1)],'stelo11',T('tg_ste',(.62,.44,.14))); b([(-.30,1.52),(1.60,1.52),(1.60,1.78),(-.30,1.78)],'stelo11',T('tg_ste',(.62,.44,.14))); b([(-.26,1.25),(1.56,1.25),(1.56,1.52),(-.26,1.52)],'e.guarn',T('tg_gom',TG['gom'])); b([(-1.35,5.1),(2.65,5.1),(2.85,5.32),(2.65,5.55),(-1.35,5.55),(-1.55,5.32)],'e.manopola',T('tg_man',(.12,.36,.20)))
    Q0=np.array([(-11,-.79),(1.64,-.79),(1.64,.59),(1.24,.59),(1.24,1.24),(.06,1.24),(.06,.59),(-11,.59)]); F=Faccia(P,-11,4.0,-1.9,1.5,.03); F.mostra(F.livello(F.zona([Q0]),9)); gh=acqua_tagliata_l('ghiaccio_t',2.2,(.70,.80,.88),(.97,.99,1.0)); I=Faccia(P,-11,4.0,-1.9,1.5,.03,gh,d=-.05,nome='ghiaccio'); z=I.zona([Q0])/255.; ne,_=mat('crepa',c=(.012,.010,.009),r=.9); cr=tubo([P(-2.21,-.78,-.04),P(-2.10,-.92,-.04),P(-2.25,-1.04,-.04),P(-2.12,-1.16,-.04),P(-2.20,-1.28,-.04)],.0105,8,ne,'crepa'); cr['nome']='e.crepa'; rg=np.random.default_rng(3); bz=np.cumsum(rg.normal(size=I.w)*.10); up=P.asse(P.v); dx=P.asse(P.u); u=I.u0+(np.arange(I.w)+.5)*I.r; v=I.v0+(np.arange(I.h)+.5)*I.r
    def anim(f):
        t=fra(min(50,max(6,f)),6,50); c=sm(fra(f,50,60)); fr=2.3-8.3*t; M=(1/(1+np.exp(-(u-fr+.30*np.sin(u*2.1)+bz*.12)/.13)))[None,:]*np.ones((I.h,1)); fondo=-.79-.40*c*np.exp(-((u+2.2)/.85)**2); gonfio=((v[:,None]<-.7)&(v[:,None]>fondo[None,:])&(u[None,:]<1.6)).astype(np.float32); I.mostra((M*np.maximum(z,gonfio)).astype(np.float32)*.97)
        for o,m0,p,s,k in W: q=P(*p,0); o.matrix_world=Matrix.Translation(dx*.010*k*c)@Matrix.Translation(q)@Matrix.Rotation(math.radians(3.3 if s>0 else 3.4)*c*s,4,'Y')@Matrix.Translation(-q)@m0
        cr.hide_render=bool(c<.05); sana.hide_render=bool(c>.03); cr.location=-up*.024*c
    return dict(n=70,anim=anim,camp=8,lastra=40,mobili=[I.o,cr,sana]+[w[0] for w in W],mar=.03)
def getto11(J,f,q,coda=0): 
    getto_dritto_posa(J[0],tuple(v3(USC[0],USC[1],USC[2])),v3(0,3.6,0).z,.052*max(q,.02)**.55,f*1.3,testa=1,coda=coda,strozza=.22,trem=.08); J[0][0].hide_render=bool(q<=0); rg=np.random.default_rng(int(f*4)+5)
    for i,o in enumerate(J[1]): a=rg.uniform(0,6.28); d=abs(rg.normal())*.5+.06; o.hide_render=bool(q<.1 or i>26*q); o.location=(USC[0]*K+d*math.cos(a),-USC[2]*K+d*math.sin(a),.38+rg.uniform(0,.3)*math.exp(-d)); r=rg.uniform(.008,.022); o.scale=(r,r,r)
@ripresa
def d11_svuota():
    Z=giardino(((29,74,84),(1.5,51.0,7),41,8,(0,56,10))); m=acqua(sporca=.62,nome='getto_g',tinta=(.62,.76,.86)); J=(getto_dritto(m,'getto',30,20),[goccia_mesh() for _ in range(26)])
    def anim(f): Z.muovi('e.manopola',giri=.9*sm(fra(f,3,20))); q=sm(fra(f,10,16))*(1-.96*sm(fra(f,26,50))) if f<54 else 0; getto11(J,f,q,0 if f<50 else sm(fra(f,50,54)))
    return dict(n=64,anim=anim,camp=8,lastra=44,mobili=lambda f:(Z.oggetti('e.manopola') if f<24 else [])+[J[0][0]]+J[1],mar=.025)
@ripresa
def d11_vitone():
    Z=giardino(C11_V); A_,c=attrezzo('chiave_rullino'); A2,c2=attrezzo('chiave_fissa'); H=65.6; E1=Esce((0,65.6,6.4),(-1,-.22),6); E2=Esce((0,62,1.7),(1,-.9),6); Z.libera('e.vitone'); M0=Z.MW['e.vitone']; M1=Matrix.Translation((8.4,67.5,14.5))@Euler((math.radians(-55),math.radians(10),math.radians(-24)),'XYZ').to_matrix().to_4x4()
    def anim(f):
        g=sum(sm(fra(f,a,b)) for a,b in ((12,24),(34,46))); r=sm(fra(f,24,34)); q=1-sm(fra(f,1,12))+sm(fra(f,47,59)); q2=1-sm(fra(f,0,10))+sm(fra(f,50,62)); m=min(1,max(0,fra(f,58,84))); gi=g*52/360+2.2*m; y=.42*gi; c.matrix_basis=W0@Matrix.Translation(Vector((0,H+.1*g+(1.4*math.sin(math.pi*r) if 0<r<1 else 0),6.4))+E1(q))@Matrix.Rotation(math.radians(27+52*g-52*r),4,'Y'); c2.matrix_basis=W0@Matrix.Translation(Vector((0,62,1.7))+E2(q2))@Matrix.Rotation(math.pi+math.radians(-19),4,'Z')@Matrix.Rotation(math.radians(90),4,'X'); T=Matrix.Translation((0,y,0))@M0@Matrix.Rotation(gi*2*math.pi,4,'Y')
        if f<=84: Z.metti('e.vitone',T)
        else:
            a=sm(fra(f,84,100)); b=sm(fra(f,98,120)); U=Matrix.Translation((0,6.5*a,0))@T
            if b<=0: Z.metti('e.vitone',U)
            else: p,Q,_=U.decompose(); P_,R,_=M1.decompose(); Z.metti('e.vitone',Matrix.Translation(p.lerp(P_,b))@Q.slerp(R,b).to_matrix().to_4x4())
    return dict(n=126,anim=anim,camp=8,lastra=44,mobili=lambda f:(A_.oggetti('a.chiave_rullino')+A2.oggetti('a.chiave_fissa') if f<64 else [])+Z.oggetti('e.vitone'),mar=.03,fuori_no=('chiave_rullino','chiave_fissa'))
@ripresa
def d11_rub():
    Z=giardino(((29,82,62),(2.2,61,7),48,8,(0,62,6))); attacco11(); A_,c=attrezzo('chiave_rullino'); T=[(12,26),(36,50)]; E_=Esce((0,62,1.7),(1,-.5),6)
    def anim(f):
        g=sum(sm(fra(f,a,b)) for a,b in T); r=sm(fra(f,26,36)); q=1-sm(fra(f,1,11))+sm(fra(f,52,62)); m=min(1,max(0,fra(f,62,92))); gi=g*50/360+2.0*m; z=.45*gi; e=sm(fra(f,92,112)); w=E_(q); chiave8(c,(w[0],62+w[1],1.7+z+w[2]),math.pi+math.radians(-64+50*g-50*r)); Z.metti('e.rub',Matrix.Translation((8*e,-2*e,z+15*e))@giraz((0,62,0),gi*2*math.pi)@Z.MW['e.rub'])
    return dict(n=118,anim=anim,camp=8,lastra=44,mobili=lambda f:(A_.oggetti('a.chiave_rullino') if f<64 else [])+Z.oggetti('e.rub'),mar=.03,fuori_no=('chiave_rullino',))
@ripresa
def d11_carta():
    Z=giardino(C11_L); A_,c=attrezzo('carta')
    def anim(f): s=1-sm(fra(f,3,28)); c.matrix_basis=W0@Matrix.Translation((1.0+9*s,56.6-4*s,2.2+13*s))@Matrix.Rotation(math.radians(82),4,'X')@Matrix.Diagonal((.8,.8,.7,1))
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.carta'),mar=.03)
@ripresa
def d11_antigelo():
    sala_sez(((1.5,1.2,38),(1.5,-.2,0),62,12,(0,0,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; to=T('tg_ott',(.80,.58,.20)); m,_=mat('ottone_o',c=(.40,.27,.10),m=.7,r=.55); ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.30); ma=T('tg_mur',(.55,.42,.34)); [polig(P,Q,ma,0,'muro_casa') for Q in ([(-3.4,1.5),(4.4,1.5),(4.4,6.8),(-3.4,6.8)],[(-3.4,-6.8),(4.4,-6.8),(4.4,-1.5),(-3.4,-1.5)])]
    b=lambda Q: polig(P,Q,to,0,'antigelo'); b([(-9.6,.95),(9.4,.95),(9.4,1.4),(-9.6,1.4)]); b([(-9.6,-1.4),(7.0,-1.4),(7.0,-.95),(-9.6,-.95)]); b([(8.4,-1.4),(9.4,-1.4),(9.4,-.95),(8.4,-.95)]); b([(7.0,-3.6),(7.45,-3.6),(7.45,-1.4),(7.0,-1.4)]); b([(7.95,-3.6),(8.4,-3.6),(8.4,-1.4),(7.95,-1.4)]); b([(-6.3,-.95),(-5.9,-.95),(-5.9,-.42),(-6.3,-.42)]); b([(-6.3,.42),(-5.9,.42),(-5.9,.95),(-6.3,.95)]); polig(P,[(-9.6,-1.4),(9.4,-1.4),(9.4,1.4),(-9.6,1.4)],m,.8,'antigelo'); polig(P,[(7.0,-3.6),(8.4,-3.6),(8.4,-1.4),(7.0,-1.4)],m,.6,'antigelo')
    ste=[giro(P,[(.001,-5.2),(.20,-5.2),(.20,10.6),(.001,10.6)],0,0,-90,ot,T('tg_ste',(.62,.44,.14)),'stelo11',32),giro(P,[(.001,-5.86),(.72,-5.86),(.72,-5.3),(.001,-5.3)],0,0,-90,mat('gomma_2',c=(.03,.03,.032),r=.55)[0],T('tg_gom',TG['gom']),'guarn11',48)]; ve,_=mat('ghisa_v11',c=(.05,.25,.12),r=.5); mn=giro(P,[(.001,10.6),(1.9,10.6),(1.9,11.1),(.001,11.1)],0,0,-90,ve,T('tg_man',(.12,.36,.20)),'e.manopola',48); O=ste+[mn]; M=[o.matrix_world.copy() for o in O]; F=Faccia(P,-9.6,8.4,-3.6,1.0,.03); z0=F.zona([np.array([(-9.6,-.93),(-6.32,-.93),(-6.32,-.40),(-5.92,-.40),(-5.92,.40),(-6.32,.40),(-6.32,.93),(-9.6,.93)])]); z1=F.zona([np.array([(-5.88,-.93),(7.47,-.93),(7.47,-3.6),(7.93,-3.6),(7.93,-.93),(8.38,-.93),(8.38,.93),(-5.88,.93)])]); d=P.asse(P.u)
    def anim(f): t=1-sm(fra(f,8,28)); [setattr(o,'matrix_world',Matrix.Translation(d*(.075*t))@m0) for o,m0 in zip(O,M)]; F.mostra(F.livello(z0,9),F.livello(z1,1.2-5.0*sm(fra(f,28,52))))
    return dict(n=62,anim=anim,camp=8,lastra=40,mobili=O+[F.o],mar=.03)
