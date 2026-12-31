
for _p in ('/home/claude/corso/lezioni/M01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CM2=((14,86,94),(-13.6,61,52),52,8,(-14,62,54))
@ripresa
def m02_coperchio():
    Z=auto1(CM2)
    def anim(f): s=sm(fra(f,6,44)); Z.metti('a.pr_coperchio',Matrix.Translation((4*s*s,15*s,3*s))@Z.MW['a.pr_coperchio'])
    return dict(n=52,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('a.pr_coperchio'),mar=.03)
def dado2m(quale,g_):
    Z=auto1(((8,92,84),(-13.6,62,53),60,8,(-13.6,62,54)),via=('a.pr_coperchio',)); c=Vector(in_cm(Z.centro(quale))); A_,u=attrezzo('chiave_fissa')
    def anim(f): e=1-sm(fra(f,3,18)); t,h,al=corse(f,19,3,g_/3.); g=-math.radians(t); Z.metti(quale,Matrix.Translation(c)@Matrix.Rotation(g,4,'Y')@Matrix.Translation(-c)@Z.MW[quale]); posa_chiave(u,c,(0,1,0),(.30,0,.95),-h,alto=.1+1.4*al+12*e,entra=(2*e,0,6*e))
    return dict(anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_fissa')+Z.oggetti(quale),mar=.03)
@ripresa
def m02_grande(): return dict(n=64,**dado2m('a.pr_dado',180))
@ripresa
def m02_piccolo(): return dict(n=64,**dado2m('a.pr_diff',150))
@ripresa
def m02_dentro():
    P=foglio_s(((0,.3,36),(0,.3,0),56,11,(0,0,0))); T=tinta_taglio; aq,ot,go,ac,sc=T('acq1',(.16,.42,.52)),T('ott1',(.80,.58,.20)),T('gomv',(.12,.12,.13)),T('acs2',(.62,.64,.67)),T('sis',(.20,.22,.25)); polig(P,[(-4.6,-6.4),(-2.0,-6.4),(-2.0,-4.4),(.4,-4.4),(.4,-3.0),(-7.0,-3.0),(-7.0,-4.4),(-4.6,-4.4)],ot,.01,'pressostato9'); polig(P,[(-4.1,-6.4),(-2.5,-6.4),(-2.5,-4.0),(-.2,-4.0),(-.2,-3.0),(-6.4,-3.0),(-6.4,-4.0),(-4.1,-4.0)],aq,.008,'acqua'); polig(P,[(-7.4,-3.0),(-7.0,-3.0),(-7.0,5.6),(-7.4,5.6)],sc,.01,'pressostato9'); polig(P,[(9.0,-3.0),(9.4,-3.0),(9.4,5.6),(9.0,5.6)],sc,.01,'pressostato9'); polig(P,[(.4,-3.4),(9.4,-3.4),(9.4,-3.0),(.4,-3.0)],sc,.01,'pressostato9')
    S=[]
    for k in np.linspace(0,1,9): u=1.15*k; X=np.linspace(-6.4,-.2,25); me_=[(x,-3.0+u*math.sin(math.pi*(x+6.4)/6.2)**1.4) for x in X]; S.append([polig(P,[(-6.4,-3.02),(-.2,-3.02)]+me_[::-1],aq,.006,'acqua'),nastro_l(P,me_,.20,go,-.002,'membrana2'),polig(P,[(-4.6,-2.9+u),(-2.0,-2.9+u),(-2.0,-2.5+u),(-4.6,-2.5+u)],ac,-.003,'piattello9')]+[tratti_p(P,[(-3.3+(1.0 if i%2 else -1.0),-2.5+u+(5.6-u*1.)*i/9.) if 0<i<9 else (-3.3,-2.5+u+(5.6-u)*i/9.) for i in range(10)],w,m,d,'molla9') for w,m,d in ((.34,T('mol_s',(.10,.11,.13)),-.004),(.22,ac,-.005))])
    da=[polig(P,[(-4.7,3.1),(-1.9,3.1),(-1.9,3.6),(-4.7,3.6)],ot,-.006,'dado9'),polig(P,[(-4.1,3.6),(-2.5,3.6),(-2.5,4.4),(-4.1,4.4)],ot,-.006,'dado9'),polig(P,[(-3.5,-1.0),(-3.1,-1.0),(-3.1,5.4),(-3.5,5.4)],sc,-.0045,'dado9')]
    le=polig(P,[(-2.3,-1.81),(5.9,-1.81),(5.9,-1.49),(-2.3,-1.49)],ac,-.007,'leva9'); l0=le.matrix_world.copy(); c0=v3(2.0,-1.65,0); polig(P,[(1.55,-3.0),(2.45,-3.0),(2.0,-1.55)],ot,-.006,'leva9'); fi=T('ram8',(.72,.36,.18)); polig(P,[(5.2,-1.17),(6.4,-1.17),(6.4,-.77),(5.2,-.77)],fi,-.006,'contatti9'); nastro_l(P,curva2([(5.8,-.9),(5.8,1.4),(9.0,1.4)],.5),.22,fi,-.005,'contatti9'); co=polig(P,[(5.2,-1.49),(6.4,-1.49),(6.4,-1.17),(5.2,-1.17)],fi,-.008,'contatti9'); k0=co.matrix_world.copy(); M=Mano_s(P,3.2,3.4,1.6,6); L=[polig(P,cerchio_p(7.6,3.6,.75,26),T(n_,c),-.004,'spia9') for n_,c in (('lu0',(.40,.10,.08)),('lu1',(.25,.90,.35)))]
    def anim(f):
        t=sm(fra(f,8,46))-sm(fra(f,60,90)); k=t; j=int(round(k*8)); cambia(S,j); aperto=k>.72; M.posa(1.4+1.4*k); R=Matrix.Translation(c0)@Matrix.Rotation(math.radians(6.5) if aperto else 0.,4,'Y')@Matrix.Translation(-c0); le.matrix_world=R@l0; co.matrix_world=R@k0; L[0].hide_render=not aperto; L[1].hide_render=aperto
    return dict(n=100,anim=anim,camp=8,lastra=48,mobili=[o for q in S for o in q]+[le,co,M.o]+L,mar=.03)
@ripresa
def m02_massimo():
    P=foglio_s(((0,-.2,40),(0,-.2,0),56,11,(0,0,0))); A=AutoS(P,0,-.6,.98); K1=Chiave_s(P,8.4*.98,-.6+1.0*.98,.62,verticale=False)
    def anim(f): p=1.4+2.0*(1-math.exp(-max(0,f-16)/16.)); K1.apri(1-sm(fra(f,3,14))); A.posa(f,p,True,False,min(1,(p-1.2)/2.4),f*.55)
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=A.oggetti()+[K1.o],mar=.03)
@ripresa
def m02_altezza():
    P=foglio_s(((0,.2,42),(0,.2,0),56,11,(0,0,0))); T=tinta_taglio; polig(P,[(-6.0,-6.8),(6.0,-6.8),(6.0,5.6),(-6.0,5.6)],T('casa5',(.80,.74,.62)),.03,'casa5'); polig(P,[(-6.8,5.6),(6.8,5.6),(0,7.4)],T('tet5',(.60,.22,.13)),.028,'casa5'); [polig(P,[(-6.0,y),(6.0,y),(6.0,y+.26),(-6.0,y+.26)],T('sol5',(.42,.36,.30)),.026,'casa5') for y in (-6.8,-4.4,-1.95,.5,2.95)]; cu,aq=T('zin9',(.58,.60,.62)),T('acq1',(.16,.42,.52)); nastro_l(P,[(-3.6,-6.0),(-3.6,4.6)],.62,cu,.014,'tubo_t'); nastro_l(P,[(-3.6,-6.0),(-3.6,4.6)],.36,aq,.012,'acqua'); Ms=[]
    for y,b,t in ((-5.6,3.4,'3,4'),(-3.0,3.1,'3,1'),(-.6,2.8,'2,8'),(1.9,2.5,'2,5'),(4.4,2.2,'2,2')): nastro_l(P,[(-3.6,y-.4),(-.4,y-.4)],.44,cu,.013,'tubo_t'); m=Mano_s(P,1.0,y+.05,.95,6); Ms.append((m,b,testo_p(P,3.9,y+.05,1.0,t,T('sc4',(.05,.05,.06)),-.03,'gradi5')))
    nastro_l(P,[(8.6,-6.0),(8.6,4.6)],.12,T('sc3',(.97,.97,.95)),-.01,'altezza9'); [polig(P,[(8.6-.3,y),(8.6+.3,y),(8.6,y+s_*.6)],T('sc3',(.97,.97,.95)),-.01,'altezza9') for y,s_ in ((4.4,1),(-5.8,-1))]; [testo_p(P,10.6,-.4-1.1*j,.85,t,T('sc3',(.97,.97,.95)),-.03,'gradi5') for j,t in enumerate(('12 metri','1,2 bar','in meno'))]
    def anim(f):
        for k,(m,b,t) in enumerate(Ms): u=sm(fra(f,4+k*11,14+k*11)); m.posa(b*u); t.hide_render=u<.9
    return dict(n=68,anim=anim,camp=8,lastra=48,mobili=[m.o for m,_,_ in Ms]+[t for _,_,t in Ms],mar=.03)
