
for _p in ('/home/claude/corso/lezioni/N04/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CN5=((100,126,92),(58,102,18),42,9,(58,104,20))
@ripresa
def n05_passa():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); F=FarfS(P,0,0,1.25,lungo=9.6); T=tinta_taglio; polig(P,[(-1.0,2.32),(.2,2.30),(.55,2.78),(-.2,2.70),(-.7,2.86)],T('int9',(.10,.12,.14)),-.0005,'taglio9'); H=Sciame(P,[(-3.4,1.9),(-.9,2.45),(.2,2.55),(1.4,1.9),(4.0,-.6),(7.5,-2.0),(11.6,-2.1)],22,.17,T('sil2',(.24,.60,.82)),-.012,'perdita',4,.22)
    def anim(f): H.posa(f/40.)
    return dict(n=54,anim=anim,camp=8,lastra=48,mobili=H.o,mar=.03)
@ripresa
def n05_tacca(): return ferma_n(((74,142,54),(57.8,112,19),62,8,(58,114,21)))
@ripresa
def n05_tiranti():
    Z=lineaN(CN5); O=(1,8,2,7,3,6)
    def anim(f):
        for k,i in enumerate(O): u=sm(fra(f,4+k*8,20+k*8)); Z.metti(f'l.fb_{i}',Matrix.Translation((16*min(1,u*1.8),0,0))@Matrix.Translation((0,-3*u*u,24*max(0,u-.5)*2))@Z.MW[f'l.fb_{i}']); [setattr(o,'hide_render',u>=1) for o in Z.oggetti(f'l.fb_{i}')]
    return dict(n=66,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*[f'l.fb_{i}' for i in O]),mar=.03)
@ripresa
def n05_sfila():
    Z=lineaN(CN5,via=tuple(f'l.fb_{i}' for i in (1,8,2,7,3,6))); a=-math.radians(90); L=('l.farf','l.farf.leva','l.farf.disco')
    def anim(f):
        s=sm(fra(f,8,56)); T_=(0,34*s,5*s*s); Z.metti('l.farf',Matrix.Translation(T_)@Z.MW['l.farf'])
        for i,c in (('l.farf.leva',(57.5,115,20)),('l.farf.disco',(57.5,100,20))): c=Vector(c); Z.metti(i,Matrix.Translation(Vector(T_))@Matrix.Translation(c)@Matrix.Rotation(a,4,'Y')@Matrix.Translation(-c)@Z.MW[i])
    return dict(n=64,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*L),mar=.03)
@ripresa
def n05_disco():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ve=T('tubv',(.05,.24,.12)); D=[]
    for x,ok in ((-7.2,False),(7.2,True)):
        for e in (-1,1): polig(P,[(x+e*1.35,-2.9),(x+e*5.6,-2.9),(x+e*5.6,2.9),(x+e*1.35,2.9)],T('int9',(.10,.12,.14)),.012,'tubo_n'); [polig(P,[(x+e*1.35,s*2.5),(x+e*5.6,s*2.5),(x+e*5.6,s*2.95),(x+e*1.35,s*2.95)],ve,.01,'tubo_n') for s in (1,-1)]; [polig(P,[(x+e*1.35,s*2.5),(x+e*2.0,s*2.5),(x+e*2.0,s*4.0),(x+e*1.35,s*4.0)],ve,.004,'flangia9') for s in (1,-1)]
        prima=set(bpy.data.objects); [polig(P,[(x-1.05,s*2.95),(x+1.05,s*2.95),(x+1.05,s*4.3),(x-1.05,s*4.3)],T('ghb',BLU9),.002,'farfalla9') for s in (1,-1)]; [polig(P,[(x-1.2,s*2.46),(x+1.2,s*2.46),(x+1.2,s*2.98),(x-1.2,s*2.98)],T('gomf0.10',(.10,.10,.11)),.001,'sede9') for s in (1,-1)]; g=math.radians(0 if ok else 78); g=g if not ok else math.radians(9); q=lambda a,b: (x+a*math.cos(g)+b*math.sin(g),-a*math.sin(g)+b*math.cos(g)); polig(P,[q(-.22,-2.4),q(.22,-2.4),q(.34,0),q(.22,2.4),q(-.22,2.4),q(-.34,0)],T('acs2',(.62,.64,.67)),-.002,'disco9'); polig(P,cerchio_p(x,0,.38,20),T('ott1',(.80,.58,.20)),-.004,'stelo9'); D.append((ok,[(o,o.matrix_world.copy()) for o in bpy.data.objects if o not in prima])); testo_p(P,x,-6.6,.85,'QUASI CHIUSA' if ok else 'APERTA',T('si9' if ok else 'no9',(.45,.85,.50) if ok else (.95,.35,.25)),-.03,'gradi5')
    X_=quadri_p(P,[[(-7.2+e*1.55-.5+.0,2.0),(-7.2+e*1.55-.2,1.7),(-7.2+e*1.55+.5,2.6),(-7.2+e*1.55+.2,2.9)] for e in (1,-1)]+[[(-7.2+e*1.55-.5,2.6),(-7.2+e*1.55-.2,2.9),(-7.2+e*1.55+.5,2.0),(-7.2+e*1.55+.2,1.7)] for e in (1,-1)],T('ro1',(.98,.45,.30)),-.02,'urto9')
    def anim(f):
        for ok,L in D: y=8.8*(1-sm(fra(f,6,52))); y=y if ok else max(y,2.9); [setattr(o,'matrix_world',Matrix.Translation(v3(0,y,0))@m) for o,m in L]
        X_.hide_render=f<40
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[o for _,L in D for o,_ in L]+[X_],mar=.03)
@ripresa
def n05_gonfia():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; D=[]; FF=[]
    for x,ok in ((-7.2,False),(7.2,True)): F=FarfS(P,x,0,1.,lungo=5.6); [setattr(o,'hide_render',True) for o in (F.v,)]; F.gira(1. if ok else 0.); FF.append((ok,F)); D.append([[polig(P,[(x-.95,s*1.95),(x-.55,s*(1.95-(0 if ok else .52)*u)),(x+.55,s*(1.95-(0 if ok else .52)*u)),(x+.95,s*1.95)],T('gomf0.10',(.10,.10,.11)),-.001,'sede9') for s in (1,-1)] for u in np.linspace(0,1,7)]); testo_p(P,x,-6.4,.85,'DISCO APERTO' if ok else 'DISCO CHIUSO',T('si9' if ok else 'no9',(.45,.85,.50) if ok else (.95,.35,.25)),-.03,'gradi5')
    fr=[freccia_p(P,[(x+e*4.6,s*2.95),(x+e*1.9,s*2.95)],.26,T('ge1',(.95,.85,.35)),-.02,'stringe9') for x in (-7.2,7.2) for e in (1,-1) for s in (1,-1)]
    def anim(f): j=min(6,int(fra1(f,6,40)*6.99)); [cambia(S,j) for S in D]; [setattr(o,'hide_render',f>44) for L in fr for o in L]
    return dict(n=54,anim=anim,camp=8,lastra=48,mobili=[o for S in D for L in S for o in L]+[o for L in fr for o in L],mar=.03)
