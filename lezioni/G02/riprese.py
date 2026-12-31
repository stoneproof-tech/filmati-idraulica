
for _p in ('/home/claude/corso/lezioni/G01/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CG2=((9,17,30),(0,1.2,1.2),50,9,(0,.6,.8)); CG2L=((16,26,54),(0,1.5,2),44,10,(0,.8,1))
def punta2(c,x,y,z,ry,rx,rz=0.,k=1.): c.matrix_basis=W0@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(k,4)
@ripresa
def g02_vecchio(): spigolo(CG2L,bagnato=True); Sil2(vecchio=True); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def g02_unghia():
    spigolo(CG2,bagnato=True); S=Sil2(vecchio=True); A_,c=attrezzo('spatola')
    def anim(f): e=1-sm(fra(f,3,18)); t=sm(fra(f,20,44)); S.posa(strappo=(2.5-3.0*t,40-34*t) if t>.02 else None); punta2(c,3.0-1.5*t+7*e,.7+.9*t+4*e,1.2+7*e,-34,52)
    return dict(n=54,anim=anim,camp=8,lastra=64,mobili=[S.o]+A_.oggetti('a.spatola'),mar=.03)
@ripresa
def g02_taglia():
    spigolo(CG2L); S=Sil2(vecchio=True); A_,c=attrezzo('cutter')
    def anim(f):
        a=fra(min(42,max(6,f)),6,42); b=fra(min(88,max(52,f)),52,88)
        if f<47: q=1-sm(fra(f,0,6))+sm(fra(f,42,47)); punta2(c,-17+34*a,.95+6*q,.12+7*q,-60,34,0)
        else: q=1-sm(fra(f,47,52))+sm(fra(f,88,94)); punta2(c,-17+34*b,.12+6*q,.95+7*q,-60,62,0)
    return dict(n=96,anim=anim,camp=8,lastra=60,mobili=A_.oggetti('a.cutter'),mar=.03)
@ripresa
def g02_tira():
    spigolo(CG2L); S=Sil2(vecchio=True)
    def anim(f): t=fra(min(62,max(4,f)),4,62); S.posa(strappo=(17-34*t,7.0))
    return dict(n=68,anim=anim,camp=8,lastra=60,mobili=[S.o],mar=.04)
@ripresa
def g02_pulisci():
    spigolo(CG2L); ve,_=mat('resto2',c=(.45,.40,.28),r=.7); rg=np.random.default_rng(5); R_=[]
    for i in range(46): x=rg.uniform(-17,17); m=i%2; o=palline([tuple(v3(x+rg.normal(0,.3),(.02 if m else rg.uniform(.2,.9)),(rg.uniform(.2,.9) if m else .02))) for _ in range(5)],[rg.uniform(.05,.14)*K for _ in range(5)],ve,'resti2',8,6); R_.append((x,o))
    A_,c=attrezzo('spatola'); B_,p=attrezzo('panno')
    def anim(f):
        a=fra(min(44,max(6,f)),6,44); q=1-sm(fra(f,0,6))+sm(fra(f,44,50)); x=-18+36*a; punta2(c,x,.25+7*q,.6+8*q,-70,50,0,.8); [setattr(o,'hide_render',x0<x and f>5) for x0,o in R_]
        b=fra(min(90,max(56,f)),56,90); e=1-sm(fra(f,50,56))+sm(fra(f,90,96)); p.matrix_basis=W0@Matrix.Translation((-15+30*b+.8*math.sin(f*.9),1.4+8*e,1.6+14*e))@Matrix.Rotation(math.radians(45),4,'X')@Matrix.Scale(.42,4)
    return dict(n=98,anim=anim,camp=8,lastra=60,mobili=A_.oggetti('a.spatola')+B_.oggetti('a.panno')+[o for _,o in R_],mar=.03)
@ripresa
def g02_nastro():
    spigolo(CG2L); a,ma=nastro2('muro'); b,mb=nastro2('piatto')
    def anim(f): ma(sm(fra(f,4,26))); mb(sm(fra(f,32,54)))
    return dict(n=62,anim=anim,camp=8,lastra=60,mobili=[a,b],mar=.03)
@ripresa
def g02_stendi():
    spigolo(CG2L); nastro2('muro'); nastro2('piatto'); S=Sil2(-34,34); A_,c=attrezzo('pistola_silicone')
    def anim(f): t=fra(min(84,max(8,f)),8,84); q=1-sm(fra(f,0,8))+sm(fra(f,84,94)); x=-34+68*t; S.posa(0,t if f>8 else 0,liscio=0.); punta2(c,x+.4+4*q,.75+6*q,.75+9*q,42,48)
    return dict(n=96,anim=anim,camp=8,lastra=64,mobili=[S.o]+A_.oggetti('a.pistola_silicone'),mar=.03)
@ripresa
def g02_liscia():
    spigolo(CG2L); nastro2('muro'); nastro2('piatto'); S=Sil2(-34,34); o=spatolina2()
    def anim(f): t=fra(min(66,max(8,f)),8,66); q=1-sm(fra(f,0,8))+sm(fra(f,66,76)); x=-34+68*t; S.posa(liscio=(lambda u: 1. if u<x-.2 and f>8 else 0.)); o.matrix_world=Matrix.Translation(v3(x+.2+4*q,2.05+6*q,.16+11*q))@Matrix(((0,-.34,-.94,0),(0,.94,-.34,0),(1,0,0,0),(0,0,0,1)))
    return dict(n=78,anim=anim,camp=8,lastra=64,mobili=[S.o,o],mar=.03)
@ripresa
def g02_via():
    spigolo(CG2L); a,ma=nastro2('muro'); b,mb=nastro2('piatto'); S=Sil2(-40,40)
    def anim(f):
        for o,t0,lato in ((a,4,'m'),(b,28,'p')): t=sm(fra(f,t0,t0+22)); o.hide_render=t>.98; o.rotation_euler=(0,-.5*t,(.35 if lato=='m' else -.35)*t); o.location=v3(16*t,(2.25+9*t) if lato=='m' else .08+9*t,(.08+13*t) if lato=='m' else 2.25+13*t)
    return dict(n=58,anim=anim,camp=8,lastra=64,mobili=[a,b],mar=.04)
@ripresa
def g02_aspetta():
    spigolo(((14,24,50),(1,4.0,2),44,10,(0,1,1))); Sil2(-40,40); O=Orologio(9.5,9.4,3.2,5.4,2.)
    def anim(f): O.ore(10+48*sm(fra(f,6,74)))
    return dict(n=82,anim=anim,camp=8,lastra=64,mobili=O.h,mar=.03)
@ripresa
def g02_piatto():
    sala_sez(((3,1.0,19),(3,1.0,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; mu,pi_,bi,si,ma,aq=T('mur2',(.60,.33,.22)),T('pia5',(.42,.62,.66)),T('pti2',(.78,.79,.78)),T('sil7',(.98,.90,.62)),T('mas2',(.40,.39,.37)),T('acq1',(.16,.42,.52)); polig(P,[(-5,-6),(-1.0,-6),(-1.0,7),(-5,7)],mu,0.,'muro_t2'); polig(P,[(-1.0,.0),(-.1,.0),(-.1,7),(-1.0,7)],pi_,-.002,'piastrella_t2'); polig(P,[(-1.0,-6),(12,-6),(12,-4.2),(-1.0,-4.2)],ma,.002,'massetto_t2'); G=polig(P,[(.12,0),(.12,-2.4),(.9,-2.4),(.9,-1.0),(12,-1.6),(12,-.8),(1.8,-.35),(1.2,0)],bi,-.004,'piatto'); S=[polig(P,[(-.12,-.02),(-.12,.95),(.10,.60),(.62,.12),(1.05,-.02),(1.05,-.02-d),(.95,-.05-d),(.12,-.02-d*.6)],si,-.008,'silicone') for d in np.linspace(0,.12,4)]; R_=[polig(P,[(-.12,.16),(-.12,.95),(.10,.60),(.36,.30),(.10,.24)],si,-.008,'silicone'),polig(P,[(.12,.0),(.30,.14),(.62,.12),(1.05,-.02),(.9,-.10)],si,-.010,'silicone')]; M=[(o,o.matrix_world.copy()) for o in (G,R_[1])]
    w=[polig(P,[(-.10,.14),(.10,.20),(.10,-.02),(.10,-h),(-.98,-h),(-.98,-.05),(-.10,-.05)] if h>.3 else [(-.10,.14),(.10,.20),(.10,-.02),(-.05,-.02)],aq,.004,'acqua') for h in np.linspace(.1,4.2,14)]
    def anim(f):
        d=.55*sm(fra(f,8,24)); [setattr(o,'matrix_world',Matrix.Translation(v3(0,-d,0))@m0) for o,m0 in M]; r=d>.14; [setattr(o,'hide_render',r or i!=min(3,int(d/.14*3.9))) for i,o in enumerate(S)]; [setattr(o,'hide_render',not r) for o in R_]; j=int(sm(fra(f,28,56))*13); [setattr(o,'hide_render',f<28 or i!=j) for i,o in enumerate(w)]
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=S+R_+w+[G],mar=.03)
_d2=dict(globals())
for _q in ('cartuccia2.py','mani2.py'): exec(compile(open('/home/claude/corso/lezioni/G02/'+_q).read(),_q,'exec'),_d2)
