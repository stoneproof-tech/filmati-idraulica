
for _p in ('/home/claude/corso/lezioni/L01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
def fila2(P,L,y=0.,passo=5.6,x0=None,k=1.5,h=.78):
    T=tinta_taglio; n=len(L); x0=-(n-1)*passo/2 if x0 is None else x0; R_=[]
    for i,(che,t) in enumerate(L): x=x0+i*passo; O=simbolo(P,che,x,y+.6,k,-.01); prima=set(bpy.data.objects); polig(P,cerchio_p(x-1.75,y+3.0,.72,26),T('num5',(.10,.42,.22)),-.02,'numero5'); testo_p(P,x-1.75,y+3.0,.92,str(i+1),T('sc3',(.97,.97,.95)),-.03,'numero5'); [testo_p(P,x,y-2.7-1.05*j,h,r,T('sc3',(.97,.97,.95)),-.03,'gradi5') for j,r in enumerate(t.split('|'))]; R_.append(O+[o for o in bpy.data.objects if o not in prima])
    return R_
@ripresa
def l02_ordine():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); R_=fila2(P,(('corrente','CORRENTE|dal quadro'),('valvola','VALVOLA|generale'),('rubinetto','RUBINETTO|più basso'),('vicino','VICINO|di sotto')),passo=6.3)
    def anim(f): [setattr(o,'hide_render',f<4+k*18) for k,L in enumerate(R_) for o in L]
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
@ripresa
def l02_svuota():
    P=foglio_s(((0,.1,40),(0,.1,0),56,11,(0,0,0))); T=tinta_taglio; cu=T('ram8',(.72,.36,.18)); aq=T('acq1',(.16,.42,.52)); polig(P,[(-9.4,-6.0),(9.4,-6.0),(9.4,5.0),(-9.4,5.0)],T('casa5',(.80,.74,.62)),.03,'casa5'); polig(P,[(-10.4,5.0),(10.4,5.0),(0,7.2)],T('tet5',(.60,.22,.13)),.028,'casa5'); [polig(P,[(-9.4,y),(9.4,y),(9.4,y+.3),(-9.4,y+.3)],T('sol5',(.42,.36,.30)),.026,'casa5') for y in (-6.0,-2.4,1.2)]
    x=-3.6; nastro_l(P,[(-9.2,-5.0),(x,-5.0),(x,4.2)],.72,cu,.014,'tubo_t'); nastro_l(P,[(x,-1.0),(4.2,-1.0)],.72,cu,.0145,'tubo_t'); nastro_l(P,[(x,2.6),(4.2,2.6)],.72,cu,.0145,'tubo_t'); nastro_l(P,[(x,-4.6),(4.2,-4.6)],.72,cu,.0145,'tubo_t'); pi=lambda h: [nastro_l(P,[(-9.2,-5.0),(x,-5.0),(x,min(4.2,h))],.44,aq,.010,'acqua')]+[nastro_l(P,[(x,y),(4.2,y)],.44,aq,.0105,'acqua') for y in (-4.6,-1.0,2.6) if h>=y]; S=[pi(h) for h in (4.2,3.4,2.4,1.6,.9)+tuple(np.linspace(.2,-4.4,6))]
    for y in (-4.6,-1.0,2.6): simbolo(P,'rubinetto',5.4,y-.1,.72,-.004)
    K1=Chiave_s(P,-7.4,-5.0,.62,verticale=False); by=.9; J=Sciame(P,[(x+.3,by),(x+1.6,by+.1),(x+2.8,by-.8),(x+3.4,by-2.6)],16,.15,aq,-.012,'acqua',3,.10); Jl=Sciame(P,[(x+.3,by),(x+.55,by-.6),(x+.6,by-1.6),(x+.65,by-2.9)],7,.12,aq,-.012,'acqua',5,.03); B=Sciame(P,[(5.95,-5.35),(5.98,-6.0),(6.0,-6.9)],9,.16,aq,-.012,'acqua',4,.07); polig(P,[(x+.24,by-.16),(x+.40,by-.16),(x+.40,by+.16),(x+.24,by+.16)],T('sc4',(.05,.05,.06)),-.006,'foro_tubo'); A_=Sciame(P,[(4.9,2.6),(x,2.6),(x,.9)],10,.10,T('bolle_t',(.86,.93,.97)),-.013,'aria3',6,.06)
    def anim(f):
        c=1-sm(fra(f,18,30)); K1.apri(c); t=fra1(f,52,92); j=0 if t<=0 else min(10,1+int(t*9.99)); cambia(S,j); J.posa(f/14.,f<24); Jl.posa(f/22.,24<=f and j<5); B.posa(f/10.,f>50 and t<1); A_.posa(f/30.,f>52 and t<1)
    return dict(n=104,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L]+[K1.o]+J.o+Jl.o+B.o+A_.o,mar=.03)
@ripresa
def l02_dentro():
    P=foglio_s(((0,0,34),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; cu,aq,go,ac=T('ram8',(.72,.36,.18)),T('acq1',(.16,.42,.52)),T('gomv',(.12,.12,.13)),T('acs2',(.62,.64,.67)); W=[]
    for x0,s_ in ((-5.6,0.),(5.6,1.75)):
        q=lambda Q: [(x0+a,b) for a,b in Q]; polig(P,q([(-1.6,-5.8),(1.6,-5.8),(1.6,5.8),(-1.6,5.8)]),aq,.02,'acqua'); polig(P,q([(-1.95,-5.8),(-1.6,-5.8),(-1.6,5.8),(-1.95,5.8)]),cu,.01,'tubo_t'); [polig(P,q([(1.6,a),(1.95,a),(1.95,b),(1.6,b)]),cu,.01,'tubo_t') for a,b in ((-5.8,-.28),(.28,5.8))]; polig(P,q([(1.6,-.28),(1.95,-.28),(1.95,.28),(1.6,.28)]),aq,.009,'acqua')
        [polig(P,q([(e*1.95,-1.9+s_),(e*2.55,-1.9+s_),(e*2.55,1.9+s_),(e*1.95,1.9+s_)]),go,-.004,'gomma2') for e in (1,-1)]; [polig(P,q([(e*2.55,-1.7+s_),(e*2.95,-1.7+s_),(e*2.95,1.7+s_),(e*2.55,1.7+s_)]),ac,-.005,'collare2') for e in (1,-1)]
        if s_: W=[polig(P,q([(1.90,.26),(2.02,.2),(2.06,-.15),(2.10,-.25-h),(1.96,-.25-h),(1.95,-.28),(1.90,-.28)]),aq,-.008,'perdita') for h in np.linspace(.2,5.3,12)]
    def anim(f): j=int(fra1(f,8,40)*11.99); [setattr(o,'hide_render',f<8 or i!=j) for i,o in enumerate(W)]
    return dict(n=50,anim=anim,camp=8,lastra=48,mobili=W,mar=.03)

@ripresa
def l02_carta():
    P,T=muro5(C5_P); foro5(); C=Collare5(); C.posa(PX_F,60,PZ); C.viti(1.,1.); C.apri(0.); A_,c=attrezzo('carta_avvolta')
    def anim(f): s=1-sm(fra(f,3,34)); c.matrix_basis=W0@Matrix.Translation((PX_F+4*s,55.4-3*s,PZ+16*s))@Matrix.Rotation(math.radians(200),4,'Y')@Matrix.Diagonal((.72,.95,.72,1))
    return dict(n=48,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.carta_avvolta'),mar=.03)
@ripresa
def l02_ricevuta():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ne,bl=T('sc4',(.05,.05,.06)),T('pe14',(.06,.14,.42)); k_='ricevuta2'; polig(P,[(-8.6,-6.4),(8.6,-6.4),(8.6,6.4),(-8.6,6.4)],T('car1',(.93,.92,.88)),.004,k_); testo_p(P,0,5.0,1.0,'RICEVUTA',ne,-.01,k_); R_=[]
    R_.append([testo_p(P,0,2.9,.74,'Collare sul tubo di rame',ne,-.01,k_)]); R_.append([polig(P,[(-8.2,.05),(8.2,.05),(8.2,1.75),(-8.2,1.75)],T('evi9',(.95,.72,.20)),-.002,k_),testo_p(P,0,.9,.84,'RIPARAZIONE PROVVISORIA',ne,-.01,k_)]); R_.append([testo_p(P,0,-1.2,.74,'Da rifare: si cambia il pezzo di tubo',ne,-.01,k_)]); R_.append([testo_p(P,-4.2,-3.4,.60,'firma mia',ne,-.01,k_),testo_p(P,4.2,-3.4,.60,'firma del cliente',ne,-.01,k_)]+[nastro_l(P,[(x-1.9+.38*j,-4.9+(.48*math.sin(j*1.9+i*1.3)+.18*math.cos(j*3.1+i*2))*(1-.05*j)) for j in np.arange(0,10.01,.2)],.13,bl,-.012,k_) for i,x in enumerate((-4.2,4.2))])
    def anim(f): [setattr(o,'hide_render',f<4+k*12) for k,L in enumerate(R_) for o in L]
    return dict(n=56,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
