
for _p in ('/home/claude/corso/lezioni/I02/riprese.py','/home/claude/corso/lezioni/comuni/boiler.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
BUIO=(.055,.075,.095)
def foglio_s(cam=((0,-.4,34.5),(0,-.4,0),56,11,(0,0,0))): sala_sez(cam,BUIO); return Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1))
@ripresa
def i03_frigge():
    P=foglio_s(); a=BoilerS(P,-4.4,.4,anodo=0.,calcare=.42,fango=1.0,ruggine=True); a.acqua(1.,.30); a.tubo_pieno(-1.75,colore_t(.4)); a.tubo_pieno(1.75,colore_t(0.)); b=BoilerS(P,4.4,.4); b.acqua(1.,lambda u: min(1.,.45+.6*u)); b.tubo_pieno(-1.75,colore_t(.9)); b.tubo_pieno(1.75,colore_t(0.)); a.resistenza(.4); rg=np.random.default_rng(3); m=tinta_taglio('bolle_t',(.86,.93,.97)); B=[]
    for i in range(26): r=rg.uniform(.05,.12); o=polig(P,cerchio_p(0,0,r,10),m,.004,'bolle3'); B.append((o,o.matrix_world.copy(),rg.uniform(-.75,1.0),rg.uniform(-3.4,-.9),rg.uniform(0,1),rg.uniform(.5,1.3)))
    def anim(f):
        for o,m0,x,y,t0,v in B: u=(f/22.*v+t0)%1; o.matrix_world=Matrix.Translation(v3(-4.4+x+.06*math.sin(f*1.1+t0*9),.4+y+1.6*u,0))@m0; o.hide_render=u>.86
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=[b_[0] for b_ in B],mar=.03)
@ripresa
def i03_aria():
    P=foglio_s(((.9,-.5,36),(.9,-.5,0),56,11,(0,0,0))); T=tinta_taglio; a=BoilerS(P,-2.4,.8); ch=(.13,.40,.58); a.tubo_pieno(1.75,ch,-5.6); W=[a.acqua(h,0.,bande=3) for h in np.linspace(1.,.03,18)]; H_=a.tubo_pieno(-1.75,ch); K1=Chiave_s(P,-4.15,-5.0); gt=nastro_l(P,curva2([(-.65,-5.75),(1.2,-5.75),(2.6,-5.9),(5.4,-6.0),(6.4,-6.0)],.5),.42,T('gom9',(.10,.36,.20)),-.004,'tubo_gomma3'); nastro_l(P,curva2([(-.65,-5.75),(1.2,-5.75),(2.6,-5.9),(5.4,-6.0),(6.4,-6.0)],.5),.24,T('at_c',ch),-.006,'acqua'); polig(P,[(6.0,-6.5),(6.0,-3.6),(6.3,-3.4),(7.2,-3.4),(7.2,-6.9),(5.4,-6.9),(5.4,-6.6)],T('pti2',(.86,.86,.84)),.002,'scarico3') if False else None
    m=T('bolle_t',(.86,.93,.97)); rg=np.random.default_rng(4); B=[]
    for i in range(22): o=polig(P,cerchio_p(0,0,rg.uniform(.05,.10),10),m,-.002,'aria3'); B.append((o,o.matrix_world.copy(),i/22.,rg.uniform(-.06,.06)))
    G=[]
    for i in range(7): o=polig(P,cerchio_p(0,0,.13,12),T('at_c',ch),-.007,'acqua'); G.append((o,o.matrix_world.copy(),i/7.))
    fr=freccia_p(P,[(-6.3,-6.2),(-4.5,-6.2)],.22,m,-.02,'aria3')
    def anim(f):
        k=sm(fra(f,30,40)); K1.apri(k); u=fra1(f,44,100); j=min(17,int(u*17.99)); [setattr(o,'hide_render',i!=j) for i,L in enumerate(W) for o in L]; H_.hide_render=f>=42; [setattr(o,'hide_render',f<42) for o in fr]; liv=BoilerS.Y0+(BoilerS.Y1-BoilerS.Y0)*np.linspace(1.,.03,18)[j]
        for o,m0,t0,dx in B: v=(f/24.+t0)%1; y=-6.4+10.0*v; o.hide_render=f<42 or u>=1; o.matrix_world=Matrix.Translation(v3(-4.15+dx,.8+y-.8 if y<3.5 else 4.3,0))@m0
        for o,m0,t0 in G: v=(f/9.+t0)%1; o.hide_render=not(4<f<14 or 44<f<100); o.matrix_world=Matrix.Translation(v3(6.4+.9*v,-6.0-1.2*v*v,0))@m0
    return dict(n=108,anim=anim,camp=8,lastra=48,mobili=[o for L in W for o in L]+[H_,K1.o]+[b[0] for b in B]+[g[0] for g in G]+fr,mar=.03)
@ripresa
def i03_chiudi():
    Z=boiler2(((44,96,68),(12.5,101.5,25),52,8,(13,102,26)),aperto=False); Z.libera('gruppo.rubinetto') if Z.P['gruppo.rubinetto'].parent is not None else None; c=Vector(in_cm(Z.centro('gruppo.rubinetto')))
    def anim(f): Z.metti('gruppo.rubinetto',Matrix.Translation(c)@Matrix.Rotation(-math.pi/2*sm(fra(f,5,32)),4,'X')@Matrix.Translation(-c)@Z.MW['gruppo.rubinetto'])
    return dict(n=42,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('gruppo.rubinetto'),mar=.03)
FLA3=('boil.flangia','boil.serpentina','boil.calcare','boil.anodo','boil.anodo_nuovo','boil.guarnizione','boil.termostato','boil.riarmo','boil.morsetti'); DADI3=tuple(f'boil.dado_{i}' for i in range(1,7))
def flangia3(cam,nuovo):
    Z=boiler2(cam); [Z.libera(i) for i in FLA3+DADI3 if i in Z.P and Z.P[i].parent is not None]; [Z.mostra(i,False) for i in (('boil.calcare','boil.anodo') if nuovo else ('boil.anodo_nuovo',)) if i in Z.P]; return Z
@ripresa
def i03_dadi():
    Z=flangia3(((22,78,72),(0,108.5,24.5),50,9,(0,110,25)),False); A_,u=attrezzo('chiave_fissa'); C=[Vector(in_cm(Z.centro(i))) for i in DADI3]; O_=(0,3,1,4,2,5)
    def anim(f):
        for k,j in enumerate(O_): t=min(1,max(0,fra1(f,8+k*11,17+k*11))); c=C[j]; Z.metti(DADI3[j],Matrix.Translation(c+Vector((0,-1.1*t,0)))@Matrix.Rotation(-t*2*math.pi*.9,4,'Y')@Matrix.Translation(-c)@Z.MW[DADI3[j]])
        k=min(5,max(0,int((f-6)/11.))); w=fra1(f,8+k*11,14+k*11); n_=sm(fra(f,15+k*11,19+k*11)) if k<5 else 0; p=C[O_[k]].lerp(C[O_[min(5,k+1)]],n_); e=1-sm(fra(f,0,7))+sm(fra(f,74,84)); posa_chiave(u,p,(0,-1,0),(.25,0,.97),60*w*(1-n_)-20,alto=.15+.12*w+5*e+1.3*math.sin(math.pi*n_),entra=(4*e,0,8*e))
    return dict(n=88,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*DADI3)+A_.oggetti('a.chiave_fissa'),mar=.03)
def scende3(nuovo):
    Z=flangia3(((44,92,112),(1,100,23),42,9,(0,104,25)),nuovo); [Z.mostra(i,False) for i in DADI3]; M=[i for i in FLA3 if i in Z.P]
    def anim(f): s=sm(fra(f,4,56)); [Z.metti(i,Matrix.Translation((0,-30*s,0))@Z.MW[i]) for i in M]
    return dict(anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*M),mar=.03)
@ripresa
def i03_giu(): return dict(n=66,**scende3(False))
@ripresa
def i03_su(): return dict(n=66,**scende3(True))
def anodo3(x,z,vecchio,ry=0.):
    mg,n=mat('mag'+str(vecchio),c=(.60,.61,.62) if not vecchio else (.52,.52,.50),m=.0 if vecchio else .75,r=.9 if vecchio else .42); fe,_=mat('fer3',c=(.30,.16,.09),r=.9); ot,_=mat('zin3',c=(.60,.60,.58),m=1.,r=.4); N='anodo_vecchio' if vecchio else 'anodo_nuovo'; L=[]; H=19.
    if vecchio:
        rg=np.random.default_rng(4); prof=[(.001,0)]
        for y in np.linspace(0,H,90): prof.append((max(.17,.78*max(0,math.sin(y*.55+1.2))**2.6*(.75+.25*math.sin(y*2.7))*(1-.5*y/H)+rg.uniform(0,.05)),y))
        o=cil(N,prof+[(.001,H)],mg,40); V=np.array([v.co[:] for v in o.data.vertices]); r_=np.hypot(V[:,0],V[:,1])+1e-9; k=1+.30*np.sin(3*np.arctan2(V[:,1],V[:,0])+V[:,2]*9)*(r_>.022); V[:,0]*=k; V[:,1]*=k; o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); o.data.update(); L+=[o,cil(N,[(.001,0),(.16,0),(.16,H+.8),(.001,H+.8)],fe,20)]
    else: L+=[cil(N,[(.001,0),(1.0,0),(1.1,.1),(1.1,H-.1),(1.0,H),(.001,H)],mg,56)]
    L+=[cil(N,[(.001,-1.0),(.75,-1.0),(.75,0),(.001,0)],ot,6,False,False),cil(N,[(.001,-3.0),(.38,-3.0),(.40,-2.95),(.40,-1.0),(.001,-1.0)],ot,28)]; e=gruppo_t(L,None); [o.__setitem__('nome',N) for o in L]; e.matrix_world=Matrix.Translation(v3(x,-9+(1.1 if not vecchio else .82),z))@Matrix.Rotation(ry,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Translation((0,0,-H/2*K)); return e,L
@ripresa
def i03_anodi(): banco_b(((0,17,25),(0,-8.8,.2),42,10,(0,-9,0)),False); anodo3(0,-3.4,True,.06); anodo3(0,3.0,False,.06); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i03_pulisci():
    banco_b(((2,17,23),(-1.0,-7.8,.4),46,10,(0,-8,1)),False); cu,_=mat('ram3',c=(.50,.24,.13),m=1.,r=.42); L=curva([Vector((x*K,0,z*K)) for x,z in ((-11,-1.6),(6.4,-1.6),(8.4,-.9),(9.0,.6),(8.4,2.1),(6.4,2.8),(-11,2.8))],.05,.16); Q=[Vector((p.x,-p.z,(-9+.62)*K)) for p in L]; t_=tubo(Q,.048,24,cu,'resistenza3'); t_['nome']='resistenza3'; fl,_=mat('fla3',c=(.55,.56,.57),m=1.,r=.35); b=scatola('flangia3',v3(-11.8,-7.4,.6),(.22,1.15,.42),fl,.03); b['nome']='flangia3'; rg=np.random.default_rng(6); C=[]
    for i in range(330): q=Q[rg.integers(4,len(Q)-4)]; a=rg.uniform(0,6.28); d=rg.uniform(.50,.78); C.append((q.x/K+rg.uniform(-.2,.2)+d*math.cos(a)*.35,max(-8.85,q.z/K+d*math.sin(a)),-q.y/K+d*math.cos(a)))
    C.sort(key=lambda c: c[0]+(0 if c[2]>.6 else 40)); K_=Croste(C,(.16,.42),5,nome='calcare3b'); A_,c=attrezzo('spatola')
    def anim(f):
        t=fra1(min(72,max(12,f)),12,72); K_.metti(1-t); e=1-sm(fra(f,2,12))+sm(fra(f,74,86)); w=t*2; z=2.8 if w<1 else -1.6; x=(-9+17*w) if w<1 else (-9+17*(w-1)); g_=math.sin(f*1.4)*.5; c.matrix_basis=W0@Matrix.Translation((x+g_+4*e,-7.85+6*e,z+.2+5*e))@Matrix.Rotation(math.radians(-38),4,'Z')@Matrix.Rotation(math.radians(38),4,'X')@Matrix.Diagonal((.7,.9,.8,1))
    return dict(n=90,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.spatola')+K_.oggetti,mar=.03)
@ripresa
def i03_croce():
    P=foglio_s(((0,0,30.5),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; polig(P,cerchio_p(0,0,5.2,72),T('boi4',(.62,.64,.67)),.01,'flangia_t'); polig(P,cerchio_p(0,0,3.0,56),T('boi5',(.46,.48,.51)),.006,'flangia_t'); [polig(P,cerchio_p(x,y,.42,24),T('ram8',(.72,.36,.18)),.002,'resistenza_t') for x,y in ((-1.0,.6),(1.0,.6))]; polig(P,cerchio_p(0,-1.2,.55,24),T('ano8',(.74,.76,.78)),.002,'anodo_t'); D=[]; bi=T('sc3',(.97,.97,.95)); ne=T('sc4',(.05,.05,.06))
    for k,j in enumerate((0,3,1,4,2,5)): a=math.radians(90-60*j); x,y=4.1*math.cos(a),4.1*math.sin(a); H_=[(x+.78*math.cos(t),y+.78*math.sin(t)) for t in np.linspace(0,2*math.pi,7)[:-1]]; polig(P,H_,T('dad3',(.34,.35,.38)),0.,'dadi3'); v=polig(P,H_,T('dad4',(.16,.60,.28)),-.004,'dadi3'); t=testo_p(P,x,y,.72,str(k+1),bi,-.01,'dadi3'); D.append((v,t))
    def anim(f): [(setattr(v,'hide_render',f<6+k*10),setattr(t,'hide_render',f<6+k*10)) for k,(v,t) in enumerate(D)]
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=[o for q in D for o in q],mar=.03)
@ripresa
def i03_riempi():
    P=foglio_s(((.2,-.5,36),(.2,-.5,0),56,11,(0,0,0))); T=tinta_taglio; a=BoilerS(P,0,.8); ch=(.13,.40,.58); a.tubo_pieno(1.75,ch); W=[a.acqua(h,0.,bande=3) for h in np.linspace(.03,1.,18)]; H_=a.tubo_pieno(-1.75,ch); m=T('bolle_t',(.86,.93,.97)); rg=np.random.default_rng(4); B=[]
    for i in range(20): o=polig(P,cerchio_p(0,0,rg.uniform(.05,.10),10),m,-.002,'aria3'); B.append((o,o.matrix_world.copy(),i/20.,rg.uniform(-.06,.06)))
    def anim(f):
        u=fra1(f,6,70); j=min(17,int(u*17.99)); [setattr(o,'hide_render',i!=j) for i,L in enumerate(W) for o in L]; H_.hide_render=u<1
        for o,m0,t0,dx in B: v=(f/24.+t0)%1; o.hide_render=u>=1 or f<6; o.matrix_world=Matrix.Translation(v3(-1.75+dx,.8+3.5-10.0*v,0))@m0
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=[o for L in W for o in L]+[H_]+[b[0] for b in B],mar=.03)
