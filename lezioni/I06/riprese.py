
for _p in ('/home/claude/corso/lezioni/I05/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CI6=((78,88,62),(42,65.5,9),50,8,(43,67,10)); TESTA6=('valv.testa','valv.ghiera')
class ValS:
    def __init__(s,P,x=0.,y=0.,testa=True):
        T=tinta_taglio; s.P=P; q=s.q=lambda Q: [(x+a,y+b) for a,b in Q]; ot,go,ac,aq,pl,ce=T('ni1',(.66,.68,.70)),T('gomv',(.12,.12,.13)),T('acs2',(.62,.64,.67)),T('avq',colore_t(.9)),T('tes6b',(.86,.86,.85)),T('cera6',(.88,.62,.20))
        polig(P,q([(-7.6,1.9),(-1.2,1.9),(-1.2,1.35),(-7.6,1.35)]),ot,0.,'valv_t'); polig(P,q([(-7.6,-1.35),(-2.9,-1.35),(-2.9,-5.8),(-3.4,-5.8),(-3.4,-1.9),(-7.6,-1.9)][:0] or [(-7.6,-1.35),(-1.75,-1.35),(-1.75,-1.9),(-7.6,-1.9)]),ot,0.,'valv_t'); polig(P,q([(-1.75,-1.9),(-1.2,-1.9),(-1.2,-5.8),(-1.75,-5.8)]),ot,0.,'valv_t'); polig(P,q([(1.2,-5.8),(1.75,-5.8),(1.75,-1.9),(2.4,-1.9),(2.4,-.45),(1.9,-.45),(1.9,-1.35),(1.2,-1.35)]),ot,0.,'valv_t'); polig(P,q([(-1.2,1.9),(2.4,1.9),(2.4,.45),(1.9,.45),(1.9,1.35),(-1.2,1.35)]),ot,0.,'valv_t')
        polig(P,q([(-1.2,1.35),(-.75,1.35),(-.75,.82),(-1.2,.82)]),ot,-.002,'sede6'); polig(P,q([(-1.75,-1.35),(-.75,-1.35),(-.75,-.82),(-1.75,-.82)]),ot,-.002,'sede6'); polig(P,q([(-1.2,-1.36),(1.9,-1.36),(1.9,1.35),(-.75,1.35),(-.75,-.82),(-1.2,-.82)]),aq,.012,'acqua'); polig(P,q([(-1.2,-5.8),(1.2,-5.8),(1.2,-1.35),(-1.2,-1.35)]),aq,.012,'acqua'); s.pieno=[polig(P,q([(-7.6,-1.35),(-1.2,-1.35),(-1.2,1.35),(-7.6,1.35)]),aq,.013,'acqua'),polig(P,q([(-1.21,-.82),(-.74,-.82),(-.74,.82),(-1.21,.82)]),aq,.012,'acqua')]; s.freddo=polig(P,q([(-7.6,-1.35),(-1.2,-1.35),(-1.2,1.35),(-7.6,1.35)]),T('avf',colore_t(0.)),.014,'acqua')
        s.pi=[polig(P,q([(-.74,-1.05),(-.34,-1.05),(-.34,1.05),(-.74,1.05)]),go,-.004,'gomma6'),polig(P,q([(-.34,-1.0),(-.08,-1.0),(-.08,-.14),(3.15,-.14),(3.15,.14),(-.08,.14),(-.08,1.0),(-.34,1.0)]),ac,-.005,'spillo_t')]; s.mp=[o.matrix_world.copy() for o in s.pi]; polig(P,q([(1.9,.16),(2.4,.16),(2.4,.45),(1.9,.45)]),go,-.003,'gomma6'); polig(P,q([(1.9,-.45),(2.4,-.45),(2.4,-.16),(1.9,-.16)]),go,-.003,'gomma6'); s.mo=[molla_s(P,x-.08+.75*j/6.,x+1.88,y,1.5,ac,7,-.003,'molla6') for j in range(7)]
        s.te=[]; s.mt=[]
        if testa: s.te=[polig(P,q([(2.5,2.4),(3.3,2.9),(8.0,2.9),(8.5,2.4),(8.5,-2.4),(8.0,-2.9),(3.3,-2.9),(2.5,-2.4),(2.5,-1.95),(3.6,-1.95),(3.6,-1.1),(3.95,-1.1),(3.95,1.1),(3.6,1.1),(3.6,1.95),(2.5,1.95)]),pl,.006,'testa_t'),polig(P,q([(4.5,-1.6),(7.4,-1.6),(7.4,1.6),(4.5,1.6)]),ce,-.001,'cera_t'),polig(P,q([(3.2,-.5),(4.5,-.5),(4.5,.5),(3.2,.5)]),ac,-.002,'testa_t')]; s.mt=[o.matrix_world.copy() for o in s.te]
        s.apri(1.); s.testa(0.)
    def apri(s,k):
        d=.75*k; [setattr(o,'matrix_world',Matrix.Translation(v3(d,0,0))@m) for o,m in zip(s.pi,s.mp)]; cambia(s.mo,int(round(k*6))); [setattr(o,'hide_render',k<.12) for o in s.pieno]; s.freddo.hide_render=k>=.12
    def testa(s,k): [setattr(o,'matrix_world',Matrix.Translation(v3(.75*(1-k)-.02 if i else 0,0,0))@m) for i,(o,m) in enumerate(zip(s.te,s.mt))]
    def oggetti(s): return s.pi+[o for L in s.mo for o in L]+s.pieno+[s.freddo]+s.te
@ripresa
def i06_come():
    P=foglio_s(((.4,-1.0,34),(.4,-1.0,0),56,11,(0,0,0))); V=ValS(P); W=Sciame(P,[(0,-5.6),(0,-1.0),(-.1,0),(-1.0,0),(-7.4,0)],20,.13,tinta_taglio('bolle_t',(.86,.93,.97)),-.001,'acqua',4,.35)
    def anim(f): k=1-sm(fra(f,8,34))+sm(fra(f,52,78)); V.apri(k); V.testa(1-k); W.posa(f/34.,k>.35)
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=V.oggetti()+W.o,mar=.03)
@ripresa
def i06_incollato():
    P=foglio_s(((-.6,-1.0,34),(-.6,-1.0,0),56,11,(0,0,0))); V=ValS(P,testa=False); W=Sciame(P,[(0,-5.6),(0,-1.0),(-.1,0),(-1.0,0),(-7.4,0)],20,.13,tinta_taglio('bolle_t',(.86,.93,.97)),-.001,'acqua',4,.35); T=tinta_taglio; ma=[polig(P,[(3.2,-.75),(3.7,-.95),(8.6,-.95),(8.6,.95),(3.7,.95),(3.2,.75)],T('man6',(.75,.10,.05)),-.010,'manico6')]; Mm=ma[0].matrix_world.copy(); V.apri(0)
    def anim(f):
        e=1-sm(fra(f,4,16))+sm(fra(f,60,74)); g=0.; k=0.
        for j in range(4): t0=18+j*10; p=sm(fra(f,t0,t0+4))-sm(fra(f,t0+4,t0+9)); g+=.10*p; k=max(k,min(1,(j+1)/4.*sm(fra(f,t0+4,t0+9)))) if f>=t0 else k
        if f<18: k=0.
        pr=[sm(fra(f,18+j*10,22+j*10))-sm(fra(f,22+j*10,27+j*10)) for j in range(4)]; z=max(pr); kk=k*(1-z); V.apri(kk); ma[0].matrix_world=Matrix.Translation(v3(.75*kk+5.5*e,0,0))@Mm; W.posa(f/30.,kk>.35)
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=V.oggetti()+W.o+ma,mar=.03)
@ripresa
def i06_testa():
    Z=stanzaR(CI6); [Z.libera(i) for i in TESTA6 if Z.P[i].parent is not None]; c=Vector((42,67,9))
    def anim(f):
        g=sm(fra(f,3,18))*math.radians(110); t=min(1,max(0,fra1(f,22,48))); s=sm(fra(f,50,70)); D=Matrix.Translation((13*s,1.5*s,2*s)); Z.metti('valv.testa',D@Matrix.Translation(c)@Matrix.Rotation(-g,4,'X')@Matrix.Translation(-c)@Z.MW['valv.testa']); Z.metti('valv.ghiera',D@Matrix.Translation(c)@Matrix.Rotation(t*2*math.pi*2,4,'X')@Matrix.Translation(-c)@Z.MW['valv.ghiera'])
    return dict(n=78,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*TESTA6),mar=.03)
@ripresa
def i06_spillo():
    Z=stanzaR(((68,80,48),(41,66.6,9),60,8,(41.5,67,9.5)),via=TESTA6); Z.libera('valv.spillo') if Z.P['valv.spillo'].parent is not None else None; c=Vector(in_cm(Z.centro('valv.spillo'))); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('valv.spillo')])/K; x1=V[:,0].max(); A_,u=attrezzo('cacciavite_taglio'); M6=json.load(open('/home/claude/corso/fabbrica/misure_attrezzi.json'))['cacciavite_taglio']; H6=M6[1][1]; ol,_=mat('olio6',c=(.72,.55,.12),r=.05,coat=1.); g=goccia_mesh(); g.material_slots[0].link='OBJECT'; g.material_slots[0].material=ol; g['nome']='olio6'
    def anim(f):
        t=(f-2)/24.; y=c.y+5.5-490*t*t if f>2 else 99; g.hide_render=not(f>2 and y>c.y+.2); g.location=v3(x1-.35,y,c.z); g.scale=(.026,.026,.034); e=1-sm(fra(f,10,24))+sm(fra(f,72,86)); k=0.
        pr=[sm(fra(f,28+j*10,32+j*10))-sm(fra(f,32+j*10,37+j*10)) for j in range(4)]; z=max(pr)
        for j in range(4):
            if f>=28+j*10: k=max(k,(j+1)/4.*sm(fra(f,32+j*10,37+j*10)))
        out=-.42+.42*k; q=out*(1-z)-.42*z if k>0 or z>0 else -.42; Z.metti('valv.spillo',Matrix.Translation((q,0,0))@Z.MW['valv.spillo']); u.matrix_basis=W0@Matrix.Translation((x1+q+H6+9*e,c.y+4*e,c.z+3*e))@Matrix.Rotation(math.pi/2,4,'Z')
    return dict(n=92,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('valv.spillo')+[g],mar=.03)
@ripresa
def i06_estate():
    Z=stanzaR(CI6); Z.libera('valv.testa'); c=Vector((42,67,9))
    def anim(f): g=sm(fra(f,5,34))*math.radians(150); Z.metti('valv.testa',Matrix.Translation(c)@Matrix.Rotation(-g,4,'X')@Matrix.Translation(-c)@Z.MW['valv.testa'])
    return dict(n=44,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('valv.testa'),mar=.03)
@ripresa
def i06_tenda():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; polig(P,[(-11,-6.4),(-9.0,-6.4),(-9.0,6.4),(-11,6.4)],T('mur2',(.66,.34,.21)),.02,'muro_t2'); polig(P,[(-9.0,-6.4),(11,-6.4),(11,-5.8),(-9.0,-5.8)],T('pav6',(.45,.36,.26)),.02,'pavimento_t'); r=[(-8.2,-4.9),(-6.9,-4.9),(-6.9,.4),(-8.2,.4)]; polig(P,r,T('rad6',(.80,.24,.14)),0.,'rad_t'); polig(P,[(-6.9,-.5),(-6.2,-.5),(-6.2,.2),(-6.9,.2)],T('tes6b',(.86,.86,.85)),-.002,'testa_t'); X=np.linspace(5.9,-5.4,60); te=nastro_l(P,[(-5.4+.22*math.sin(y*3.1),y) for y in X],.30,T('ten6',(.55,.42,.62)),-.004,'tenda6'); polig(P,[(-8.9,5.8),(-4.6,5.8),(-4.6,6.1),(-8.9,6.1)],T('leg6',(.36,.24,.14)),-.005,'tenda6'); C=Sciame(P,[(-7.0,-4.4),(-6.3,-1.0),(-6.4,2.2),(-7.4,4.8),(-8.2,3.6),(-8.0,.9)],26,.14,T('cal6',(.98,.45,.16)),-.010,'calore6',4,.25); gradi5(P,[(-7.3,2.9,'28°',True),(3.6,.6,'17°',False)]); pe=T('per6',(.30,.42,.55)); polig(P,cerchio_p(3.6,-1.2,.62,24),pe,0.,'persona6'); polig(P,[(2.7,-2.0),(4.5,-2.0),(4.7,-4.0),(4.2,-4.0),(4.1,-5.8),(3.1,-5.8),(3.0,-4.0),(2.5,-4.0)],pe,0.,'persona6')
    def anim(f): C.posa(f/70.)
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=C.o,mar=.03)
