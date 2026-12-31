
for _p in ('/home/claude/corso/lezioni/M04/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
class SerbS:
    def __init__(s,P,x=0.,y=0.,k=1.,palla_piena=False):
        T=tinta_taglio; s.P,s.k,s.x,s.y=P,k,x,y; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; se,aq,cu,ot=T('ser9',(.20,.36,.30)),T('acq1',(.16,.42,.52)),T('zin9',(.58,.60,.62)),T('ott1',(.80,.58,.20)); polig(P,q([(-6.6,-6.0),(6.6,-6.0),(6.6,5.4),(6.1,5.4),(6.1,-5.5),(-6.1,-5.5),(-6.1,5.4),(-6.6,5.4)]),se,.006,'serbatoio9'); s.co=polig(P,q([(-6.9,5.4),(6.9,5.4),(6.9,5.9),(-6.9,5.9)]),se,.005,'coperchio9'); s.hh=np.linspace(1.5,9.4,27); s.W=[polig(P,q([(-6.1,-5.5),(6.1,-5.5),(6.1,-5.5+h),(-6.1,-5.5+h)]),aq,.008,'acqua') for h in s.hh]
        nastro_l(P,q([(6.0,3.2),(9.0,3.2),(9.0,-2.6)]),.90*k,cu,.004,'troppopieno9'); s.tr=Sciame(P,q([(9.0,-2.7),(9.0,-7.6)]),18,.17*k,aq,-.006,'acqua',3,.22*k); nastro_l(P,q([(-10.4,3.9),(-6.0,3.9)]),.72*k,cu,.004,'tubo_t'); polig(P,q([(-6.1,3.3),(-4.6,3.3),(-4.6,4.5),(-6.1,4.5)]),ot,.002,'valvola_gall9'); s.ge=Sciame(P,q([(-5.0,3.2),(-5.0,1.0),(-5.05,-2.0)]),10,.17*k,aq,-.004,'acqua',4,.12*k); s.pf=(-4.7,3.75); s.br=polig(P,[(0,-.12*k),(6.4*k,-.12*k),(6.4*k,.12*k),(0,.12*k)],T('acs2',(.62,.64,.67)),-.004,'braccio9'); s.pa=polig(P,[(6.4*k+a,b) for a,b in cerchio_p(0,0,1.15*k,36)],T('pag9',(.78,.36,.10)),-.006,'palla_gall9'); s.pi=polig(P,[(6.4*k+a,b) for a,b in cerchio_p(0,0,.95*k,36) if b<.18*k],aq,-.008,'acqua') if palla_piena else None; s.M=[(o,o.matrix_world.copy()) for o in (s.br,s.pa,s.pi) if o]
    def braccio(s,a): c=v3(s.x+s.pf[0]*s.k,s.y+s.pf[1]*s.k,0); [setattr(o,'matrix_world',Matrix.Translation(c)@Matrix.Rotation(-a,4,'Y')@m) for o,m in s.M]
    def livello(s,h,affonda=0.): j=int(np.argmin(np.abs(s.hh-h))); [setattr(o,'hide_render',i!=j) for i,o in enumerate(s.W)]; y=-5.5+s.hh[j]+.15-affonda; s.braccio(math.asin(max(-.85,min(.35,(y-s.pf[1])/6.4)))); return y
    def flusso(s,f,entra,esce): s.ge.posa(f/12.,entra); s.tr.posa(f/18.,esce)
    def oggetti(s): return s.W+[o for o,_ in s.M]+s.ge.o+s.tr.o
@ripresa
def m05_giusto():
    P=foglio_s(((.4,0,38),(.4,0,0),56,11,(0,0,0))); S=SerbS(P,-.6,0,.98)
    def anim(f): h=4.0+4.0*fra1(f,4,64); S.livello(h); S.flusso(f,f<64,False)
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=S.oggetti(),mar=.03)
@ripresa
def m05_trabocca():
    P=foglio_s(((.4,0,38),(.4,0,0),56,11,(0,0,0))); S=SerbS(P,-.6,0,.98)
    def anim(f): h=7.4+1.35*fra1(f,2,26); S.livello(h); S.flusso(f,True,f>24)
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=S.oggetti(),mar=.03)
@ripresa
def m05_guarn():
    P=foglio_s(((0,0,36),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ot,aq,go,gu,ac=T('ott1',(.80,.58,.20)),T('acq1',(.16,.42,.52)),T('gomv2',(.24,.17,.14)),T('gua6',(.72,.07,.05)),T('acs2',(.62,.64,.67)); D=[]
    for y0,ok in ((3.4,False),(-3.4,True)):
        q=lambda Q: [(a,y0+b) for a,b in Q]; polig(P,q([(-10.5,-1.5),(-1.2,-1.5),(-1.2,-.45),(-.7,-.45),(-.7,.45),(-1.2,.45),(-1.2,1.5),(-10.5,1.5)]),aq,.01,'acqua'); [polig(P,q([(-10.5,s_*1.5),(-.7,s_*1.5),(-.7,s_*.45),(-1.2,s_*.45),(-1.2,s_*1.0),(-1.6,s_*1.5)][:0] or [(-10.5,s_*1.5),(-1.3,s_*1.5),(-1.3,s_*.5),(-.55,s_*.5),(-.55,s_*2.0),(-10.5,s_*2.0)]),ot,.004,'valvola_gall9') for s_ in (1,-1)]; polig(P,q([(-.55,1.5),(4.4,1.5),(4.4,2.0),(-.55,2.0)]),ot,.004,'valvola_gall9'); polig(P,q([(1.6,-2.0),(4.4,-2.0),(4.4,-1.5),(1.6,-1.5)]),ot,.004,'valvola_gall9')
        g=[polig(P,q([(-.50,-1.2),(.35,-1.2),(.35,1.2),(-.50,1.2)] if ok else [(-.50,-1.2),(.35,-1.2),(.35,1.2),(-.50,1.2),(-.36,.8),(-.10,.55),(-.02,.2),(-.14,-.2),(-.05,-.5),(-.38,-.85)]),gu if ok else go,-.002,'guarn9'),polig(P,q([(.35,-1.35),(1.0,-1.35),(1.0,-.3),(5.6,-.3),(5.6,.3),(1.0,.3),(1.0,1.35),(.35,1.35)]),ac,-.003,'pistone9')]; D.append((ok,Sciame(P,q([(-3.2,0),(-.6,.1),(-.1,.0),(-.2,-1.4),(.7,-1.9),(.9,-3.0)]),9,.13,aq if False else T('sil2',(.24,.60,.82)),-.008,'perdita',4,.10) if not ok else None))
    def anim(f): [w.posa(f/26.) for ok,w in D if w]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=[o for ok,w in D if w for o in w.o],mar=.03)
@ripresa
def m05_palla():
    P=foglio_s(((.4,0,38),(.4,0,0),56,11,(0,0,0))); S=SerbS(P,-.6,0,.98,palla_piena=True)
    def anim(f): h=7.0+1.75*fra1(f,2,40); S.livello(h,1.6+.6*fra1(f,2,30)); S.flusso(f,True,f>40)
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=S.oggetti(),mar=.03)
@ripresa
def m05_alza():
    P=foglio_s(((.4,0,38),(.4,0,0),56,11,(0,0,0))); S=SerbS(P,-.6,0,.98); S.co.hide_render=True
    co=polig(P,S.q([(-6.9,5.4),(6.9,5.4),(6.9,5.9),(-6.9,5.9)]),tinta_taglio('ser9c',(.21,.37,.31)),.003,'coperchio9'); C0=co.matrix_world.copy()
    def anim(f):
        c=sm(fra(f,3,24)); co.matrix_world=Matrix.Translation(v3(-2.2*c*c,4.6*c,.6*min(1,4*c)))@Matrix.Rotation(math.radians(7*c),4,'Y')@C0; co.hide_render=c>.985
        S.livello(6.2); u=sm(fra(f,30,55)); a0=math.asin(max(-.85,min(.35,(-5.5+S.hh[int(np.argmin(np.abs(S.hh-6.2)))]+.15-S.pf[1])/6.4))); S.braccio(a0+(.02-a0)*u); S.flusso(f,u<.92,False)
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=S.oggetti()+[co],mar=.03)
@ripresa
def m05_alza2():
    P=foglio_s(((.4,0,38),(.4,0,0),56,11,(0,0,0))); S=SerbS(P,-.6,0,.98); S.co.hide_render=True
    def anim(f):
        S.livello(6.2); u=sm(fra(f,3,24)); a0=math.asin(max(-.85,min(.35,(-5.5+S.hh[int(np.argmin(np.abs(S.hh-6.2)))]+.15-S.pf[1])/6.4))); S.braccio(a0+(.02-a0)*u); S.flusso(f,True,False)
    return dict(n=38,anim=anim,camp=8,lastra=48,mobili=S.oggetti(),mar=.03)
@ripresa
def m05_scuola():
    P=foglio_s(((.4,-.35,38),(.4,-.35,0),56,11,(0,0,0))); S=SerbS(P,-.6,0,.98); T=tinta_taglio; cu,ot,ro=T('zin9',(.58,.60,.62)),T('ott1',(.80,.58,.20)),T('leva9r',(.62,.06,.04)); q=S.q
    nastro_l(P,q([(-6.0,-4.0),(-10.4,-4.0)]),.72*S.k,T('zin9b',(.60,.615,.63)),.004,'uscita9'); polig(P,q([(-8.6,-4.62),(-7.4,-4.62),(-7.4,-3.38),(-8.6,-3.38)]),ot,.001,'uscita9'); polig(P,q([(-8.2,-3.38),(-7.8,-3.38),(-7.8,-2.9),(-8.2,-2.9)]),ot,.001,'uscita9'); polig(P,q([(-8.3,-2.95),(-6.3,-2.95),(-6.3,-2.62),(-8.3,-2.62)]),ro,-.002,'uscita9')
    nastro_l(P,q([(3.4,-5.6),(3.4,-7.7)]),.72*S.k,cu,.004,'fondo9'); polig(P,q([(2.78,-7.1),(4.02,-7.1),(4.02,-6.2),(2.78,-6.2)]),ot,.001,'fondo9'); polig(P,q([(4.02,-6.85),(4.5,-6.85),(4.5,-6.45),(4.02,-6.45)]),ot,.001,'fondo9'); polig(P,q([(4.4,-6.82),(6.4,-6.82),(6.4,-6.49),(4.4,-6.49)]),ro,-.002,'fondo9')
    S.livello(8.0); S.flusso(0,False,False); return dict(n=1,anim=lambda f: None,camp=14,lastra=60)
exec(compile(open('/home/claude/corso/lezioni/M05/vere.py').read(),'vere.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/M05/nuove5m.py').read(),'/home/claude/corso/lezioni/M05/nuove5m.py','exec'),globals())

exec(compile(open('/home/claude/corso/lezioni/M05/pulizia5.py').read(),'pulizia5.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/M05/serbatoio_film.py').read(),'/home/claude/corso/lezioni/M05/serbatoio_film.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/M05/valvola_film.py').read(),'valvola_film.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/M05/nuove18.py').read(),'/home/claude/corso/lezioni/M05/nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/M05/mani_tavolo.py').read(),'mani_tavolo.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/M05/vero5.py').read(),'vero5.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/M05/nuove31.py').read(),'nuove31.py','exec'),globals())
