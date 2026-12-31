
for _p in ('/home/claude/corso/lezioni/N01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def n02_colori():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); R_=[]
    for i,(n,c,t) in enumerate((('verde',(.05,.33,.14),'ACQUA'),('rosso',(.62,.03,.02),'ANTINCENDIO'),('giallo',(.88,.52,.03),'GAS'),('grigio',(.62,.63,.65),'VAPORE'),('azzurro',(.10,.42,.72),'ARIA COMPRESSA'),('viola',(.36,.14,.42),'ACIDI E SODA'),('marrone',(.22,.10,.05),'OLIO E GASOLIO'))):
        y=6.0-i*2.0; prima=set(bpy.data.objects); polig(P,[(-12.4,y-.58),(1.0,y-.58),(1.0,y+.58),(-12.4,y+.58)],T('col_'+n,c),.0,'tubo_'+n); polig(P,[(-12.4,y+.18),(1.0,y+.18),(1.0,y+.36),(-12.4,y+.36)],T('cor_'+n,tuple(min(1,q*1.35+.05) for q in c)),-.002,'tubo_'+n); freccia_p(P,[(-8.4,y),(-4.4,y)],.24,bi,-.006,'tubo_'+n); testo_p(P,7.2,y,.95,t,bi,-.03,'tubo_'+n); R_.append([o for o in bpy.data.objects if o not in prima])
    def anim(f): [setattr(o,'hide_render',f<3+k*11) for k,L in enumerate(R_) for o in L]
    return dict(n=84,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
def ferma_n(cam,**k): lineaN(cam,**k); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def n02_sar(): return ferma_n(((-34,158,128),(-88,118,14),38,9,(-90,118,20)))
@ripresa
def n02_fil(): return ferma_n(((14,98,112),(-28,94,16),40,9,(-28,94,20)))
@ripresa
def n02_man(): return ferma_n(((-40,124,66),(-61,108,19),52,8,(-63,110,20)))
@ripresa
def n02_far(): return ferma_n(((100,136,92),(58,102,18),42,9,(58,104,20)))
def sch_n(P,y=0.):
    T=tinta_taglio; bi,ve=T('sc3',(.97,.97,.95)),T('siv',(.18,.55,.26)); R_=[]; w=.16
    def gr(f): prima=set(bpy.data.objects); f(); R_.append([o for o in bpy.data.objects if o not in prima])
    tri=lambda x,n: [quadri_p(P,[[(x-1.0,y+.75),(x-1.0,y-.75),(x,y),(x,y)][:3],[(x+1.0,y+.75),(x+1.0,y-.75),(x,y)]],bi,-.004,n)]
    lin=lambda a,b,n='linea9': nastro_l(P,[a,b],w,bi,0.,n)
    gr(lambda: (lin((-12.4,y),(-9.4,y)),freccia_p(P,[(-12.2,y),(-10.6,y)],.16,ve,-.003,'linea9')))
    gr(lambda: (tri(-8.4,'hv101'),lin((-8.4,y),(-8.4,y+1.5),'hv101'),lin((-9.1,y+1.5),(-7.7,y+1.5),'hv101'),testo_p(P,-8.4,y-1.6,.70,'HV-101',bi,-.03,'hv101')))
    gr(lambda: (lin((-7.4,y),(-4.4,y)),lin((-5.9,y),(-5.9,y+1.9),'pi101'),polig(P,cerchio_p(-5.9,y+3.1,1.2,40),bi,-.002,'pi101',[cerchio_p(-5.9,y+3.1,1.05,40)]),testo_p(P,-5.9,y+3.4,.66,'PI',bi,-.03,'pi101'),testo_p(P,-5.9,y+2.65,.50,'101',bi,-.03,'pi101')))
    gr(lambda: (lin((-4.4,y),(-.4,y)),lin((-3.0,y),(-1.4,y-1.6),'filtro_y'),lin((-1.75,y-1.95),(-1.05,y-1.25),'filtro_y'),nastro_l(P,[(-2.75,y+.35),(-2.75+.0,y+.02)],w,bi,0.,'filtro_y'),testo_p(P,-3.2,y-2.7,.70,'F-101',bi,-.03,'filtro_y')))
    gr(lambda: (lin((-.4,y),(1.8,y)),lin((.7,y),(.7,y+1.9),'pi102'),polig(P,cerchio_p(.7,y+3.1,1.2,40),bi,-.002,'pi102',[cerchio_p(.7,y+3.1,1.05,40)]),testo_p(P,.7,y+3.4,.66,'PI',bi,-.03,'pi102'),testo_p(P,.7,y+2.65,.50,'102',bi,-.03,'pi102')))
    gr(lambda: (lin((1.8,y),(4.0,y)),lin((2.2,y+.7),(2.2,y-.7),'flangia_s'),lin((2.6,y+.7),(2.6,y-.7),'flangia_s')))
    gr(lambda: (lin((4.0,y),(6.6,y)),lin((6.6,y+.9),(6.6,y-.9),'hv102'),lin((8.0,y+.9),(8.0,y-.9),'hv102'),lin((6.6,y-.8),(8.0,y+.8),'hv102'),polig(P,cerchio_p(7.3,y,.24,16),bi,-.004,'hv102'),testo_p(P,7.3,y-1.6,.70,'HV-102',bi,-.03,'hv102')))
    gr(lambda: (lin((8.0,y),(12.4,y)),freccia_p(P,[(9.4,y),(11.8,y)],.16,ve,-.003,'linea9')))
    return R_
@ripresa
def n02_schema():
    P=foglio_s(((0,.3,42),(0,.3,0),56,11,(0,0,0))); R_=sch_n(P)
    def anim(f): [setattr(o,'hide_render',f<2+k*10) for k,L in enumerate(R_) for o in L]
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
@ripresa
def n02_dentro():
    P=foglio_s(((0,0,46),(0,0,0),56,11,(0,0,0))); S=SarS(P,-7.0,-4.0,.86,lungo=7.0); F=FarfS(P,7.4,-3.6,.92,lungo=6.2); T=tinta_taglio; [testo_p(P,x,-7.2,.80,t,T('sc3',(.97,.97,.95)),-.03,'gradi5') for x,t in ((-7.0,'SARACINESCA'),(7.4,'FARFALLA'))]
    def anim(f): u=sm(fra(f,6,44))-sm(fra(f,58,92)); S.apri(u); F.gira(u)
    return dict(n=100,anim=anim,camp=8,lastra=48,mobili=S.oggetti()+[F.d,F.v,F.vu],mar=.03)
@ripresa
def n02_targa():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi=T('sc3',(.97,.97,.95)); polig(P,[(-6.4,1.9),(6.4,1.9),(6.4,5.3),(-6.4,5.3)],T('ghb',BLU9),.004,'targa9'); testo_p(P,-3.1,3.6,1.30,'DN 80',bi,-.01,'dn9'); testo_p(P,3.1,3.6,1.30,'PN 16',bi,-.01,'pn9')
    a=[polig(P,cerchio_p(-6.0,-2.8,2.5,48),T('tubv',(.05,.24,.12)),.002,'dn9'),polig(P,cerchio_p(-6.0,-2.8,2.05,44),T('int9',(.10,.12,.14)),.0,'dn9')]+freccia_p(P,[(-6.0,-2.8),(-8.0,-2.8)],.18,T('ge1',(.95,.85,.35)),-.01,'dn9')+freccia_p(P,[(-6.0,-2.8),(-4.0,-2.8)],.18,T('ge1',(.95,.85,.35)),-.01,'dn9')+[testo_p(P,-6.0,-1.8,.85,'80 mm',T('ge1',(.95,.85,.35)),-.03,'dn9')]; prima=set(bpy.data.objects); M=Mano_s(P,6.0,-2.8,2.3,25,16); b=[o for o in bpy.data.objects if o not in prima]+[testo_p(P,6.0,-6.0,.85,'al massimo 16 bar',T('ge1',(.95,.85,.35)),-.03,'pn9')]
    def anim(f): [setattr(o,'hide_render',f<6) for o in a]; [setattr(o,'hide_render',f<26) for o in b]; M.posa(16*sm(fra(f,28,50)))
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=a+b+[M.o],mar=.03)
