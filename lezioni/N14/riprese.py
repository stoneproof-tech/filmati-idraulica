
for _p in ('/home/claude/corso/lezioni/N13/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def n14_torre():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; gr,aq,sc,ac=T('ghi9',GHI9),T('acq1',(.16,.42,.52)),T('sis',(.20,.22,.25)),T('acs2',(.62,.64,.67)); rg=np.random.default_rng(3); D=[]; E=[]; V=[]
    for x,ok in ((-6.8,False),(6.8,True)):
        [polig(P,[(x+e*4.6,-6.4),(x+e*4.2,-6.4),(x+e*4.2,3.4),(x+e*4.6,3.4)],gr,.004,'torre9') for e in (1,-1)]; polig(P,[(x-4.6,-6.8),(x+4.6,-6.8),(x+4.6,-6.4),(x-4.6,-6.4)],gr,.004,'torre9'); polig(P,[(x-4.2,-6.4),(x+4.2,-6.4),(x+4.2,-4.8),(x-4.2,-4.8)],aq,.002,'acqua'); nastro_l(P,[(x-5.6,1.4),(x+3.6,1.4)],.36,T('cal11',(.86,.16,.08)),.0,'acqua_calda9'); [polig(P,[(x+a-.28,1.1),(x+a+.28,1.1),(x+a+.12,1.4),(x+a-.12,1.4)],ac,-.001,'acqua_calda9') for a in np.linspace(-3.2,3.2,6)]; [polig(P,[(x+e*4.2,3.4),(x+e*2.2,3.4),(x+e*2.2,4.4),(x+e*2.0,4.4),(x+e*2.0,3.2),(x+e*4.2,3.2)],gr,.003,'torre9') for e in (1,-1)]
        v=quadri_p(P,[[(x-2.0,3.7),(x-.2,3.85),(x-.2,4.0),(x-2.0,4.05)],[(x+.2,3.85),(x+2.0,3.7),(x+2.0,4.05),(x+.2,4.0)]],ac,-.002,'ventola9'); V.append((x,v,v.matrix_world.copy())); polig(P,cerchio_p(x,3.92,.24,16),sc,-.003,'ventola9')
        if ok: [tratti_p(P,[(x-4.1+i*.62,2.1),(x-3.8+i*.62,2.45),(x-4.1+i*.62,2.8)],.13,T('sep9',(.35,.62,.80)),-.004,'separatori9') for i in range(14)]
        for i in range(34): a=rg.uniform(-3.6,3.6); D.append((polig(P,cerchio_p(x+a,0,.10,8),T('sil2',(.24,.60,.82)),-.006,'goccioline9'),rg.uniform(0,1)))
        for i in range(30 if not ok else 26): a=rg.uniform(-3.0,3.0); r=rg.uniform(.07,.14); E.append((polig(P,cerchio_p(0,0,r,8),T('go14',(.72,.86,.10)),-.008,'goccioline9'),x,a,rg.uniform(0,1),rg.uniform(-1,1),ok))
        testo_p(P,x,-7.6 if False else 6.6,.72,'CON I SEPARATORI' if ok else 'SENZA SEPARATORI',T('si9' if ok else 'no9',(.45,.85,.50) if ok else (.95,.35,.25)),-.03,'gradi5')
    M0=[o.matrix_world.copy() for o,_ in D]
    def anim(f):
        for (o,u0),m in zip(D,M0): u=(f/26.+u0)%1; o.matrix_world=Matrix.Translation(v3(0,1.0-5.8*u,0))@m
        for o,x,a,u0,w,ok in E:
            u=(f/52.+u0)%1; 
            if ok: y=1.0+1.3*min(1,u*2) if u<.5 else 2.3-4*(u-.5); o.location=v3(x+a,y,0)
            else: y=.6+5.6*u; k=max(0,(u-.55)/.45); o.location=v3(x+a*(1-.5*min(1,u/.55))+w*3.4*k,y,0)
        for i,(x,v,m) in enumerate(V): c=v3(x,3.9,0); v.matrix_world=Matrix.Translation(c)@Matrix.Diagonal((abs(math.cos(f*.8+i))*.9+.1,1,1,1))@Matrix.Translation(-c)@m
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=[o for o,_ in D]+[e[0] for e in E]+[v for _,v,_ in V],mar=.03)
@ripresa
def n14_dove(): return dict(n=46,**senza_n(ordine_o((('torre','TORRE|31 gradi'),('doccia9','DOCCE|spogliatoi chiusi'),('idro','LAVAGGIO|automezzi')),passo=7.0,k=1.7,h=.85,num=False)))
@ripresa
def n14_giro(): return dict(n=74,**senza_n(ordine_o((('documento','SCHEMA|dell’acqua'),('manometro','GRADI|calda e fredda'),('tubo','VIA I TUBI|MORTI'),('scopa','PULIZIA|della torre'),('lente','ANALISI|e registro')),passo=5.0)))
@ripresa
def n14_ventole():
    P=foglio_s(((0,0,46),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; N_=[]; rg=np.random.default_rng(5)
    for x,ok in ((-9.6,False),(5.2,True)):
        polig(P,[(x-2.6,-5.6),(x+2.6,-5.6),(x+1.9,1.4),(x-1.9,1.4)],T('ghi9',GHI9),.004,'torre9'); polig(P,[(x-2.0,1.4),(x+2.0,1.4),(x+2.0,2.2),(x-2.0,2.2)],T('sis',(.20,.22,.25)),.002,'ventola9'); [simb_o(P,'casa',x+4.6+i*2.6,-4.4,1.0,-.0) for i in range(2)]; [ (o.__setitem__('nome','case9')) for o in bpy.data.objects if o.get('nome')=='casa']
        if ok: simb_n(P,'stop',x,-1.4,1.1,-.004)
        else:
            for i in range(60): N_.append((polig(P,cerchio_p(0,0,rg.uniform(.10,.24),8),T('go14',(.72,.86,.10)),-.008,'goccioline9'),x,rg.uniform(0,1),rg.uniform(-1,1)))
        testo_p(P,x+2.4,-7.2,.82,'VENTOLE FERME' if ok else 'VENTOLE ACCESE',T('si9' if ok else 'no9',(.45,.85,.50) if ok else (.95,.35,.25)),-.03,'gradi5')
    def anim(f):
        for o,x,u0,w in N_: u=(f/60.+u0)%1; o.location=v3(x+w*1.2+9.0*u**1.5,2.2+3.8*math.sin(math.pi*min(1,u*1.15))*(.8+.3*w)-4.4*max(0,u-.55)/.45*u,0)
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=[n[0] for n in N_],mar=.03)
@ripresa
def n14_registro():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ne,gr_,bl=T('sc4',(.05,.05,.06)),T('ri14',(.62,.61,.57)),T('pe14',(.06,.14,.42)); k_='registro12'; polig(P,[(-10.8,-6.4),(10.8,-6.4),(10.8,6.6),(-10.8,6.6)],T('car1',(.93,.92,.88)),.004,k_); testo_p(P,0,5.3,1.05,'REGISTRO',ne,-.01,k_); X=(-8.9,-2.9,3.0,8.0); R_=[]
    polig(P,[(-10.4,2.55),(10.4,2.55),(10.4,4.05),(-10.4,4.05)],T('car2',(.80,.82,.76)),.001,k_); [testo_p(P,x,3.3,.62,t,ne,-.012,k_) for x,t in zip(X,('DATA','CHE COSA','NUMERO','FIRMA'))]
    [tratti_p(P,[(x,-5.9),(x,4.05)],.05,gr_,-.004,k_) for x in (-7.2,1.0,5.3)]; [tratti_p(P,[(-10.4,y),(10.4,y)],.05,gr_,-.004,k_) for y in (-.2,-2.95,-5.7)]
    for i,(a,b,c) in enumerate((('12/3','acqua calda','52 °C'),('12/3','pressione','3,1 bar'),('12/3','valvole','aperte'))):
        y=1.2-2.75*i; g=[(8.0-1.9+.38*j,y+(.52*math.sin(j*1.9+i*1.3)+.20*math.cos(j*3.1+i*2))*(1-.05*j)) for j in np.arange(0,10.01,.2)]; R_.append(([testo_p(P,X[0],y,.74,a,ne,-.012,k_),testo_p(P,X[1],y,.74,b,ne,-.012,k_)],[testo_p(P,X[2],y,.86,c,bl,-.012,k_)],[nastro_l(P,g,.13,bl,-.012,k_)]))
    def anim(f): [setattr(o,'hide_render',f<4+k*16+j*5) for k,L in enumerate(R_) for j,G_ in enumerate(L) for o in G_]
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for G_ in L for o in G_],mar=.03)
exec(compile(open('/home/claude/corso/lezioni/N14/vere.py').read(),'vere.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/comuni/fogli_veri.py').read(),'fogli_veri.py','exec'),globals())
