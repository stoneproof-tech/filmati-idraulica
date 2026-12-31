
for _p in ('/home/claude/corso/lezioni/B03/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B4_V=((4.5,11,23),(1.6,-.2,0),50,8,(1,.4,1)); B4_L=((8,19,40),(3.5,-.5,0),48,9,(3,0,1)); LR=3.38
def base4(cam=B4_V,x1=0.,mor=-9.,tubo_=True):
    M=banco_b(cam,True,mor); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); [nm(scatola('gomma',v3(mor,-.1,s*1.16),(.72,.03,.26),go,.004),'morsa') for s in (1,-1)]; T=lungo_x(multistrato(-24,x1,'tubo_m')) if tubo_ else None; return T
@ripresa
def b04_banco():
    base4(((9,30,56),(6.5,-4.6,2),44,10,(4,-4,3)),mor=-10.); T=lungo_x(multistrato(0,17,'tubo_m2'))
    for o in T: o.matrix_world=Matrix.Translation(v3(3.2,-8,10.0))@Matrix.Rotation(.08,4,'Z')@o.matrix_world
    R=Raccordo4(); R.E.matrix_world=Matrix.Translation(v3(3.0,-7.7,4.5))@Matrix.Rotation(-.30,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); P=Pressa(); P.c.matrix_basis=W0@Matrix.Translation((9.5,-6.0,-2))@Matrix.Rotation(math.radians(188),4,'Y')@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Diagonal((.55,1,1,1)).inverted()@Matrix.Diagonal((.55,1,1,1)); C=Calibratore(.80); C.E.matrix_world=Matrix.Translation(v3(-5.4,-7.3,8.5))@Matrix.Rotation(.5,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
@ripresa
def b04_segna():
    base4(((3,14,28),(.5,-.5,0),50,8,(0,.4,1)),6.); A_,c=attrezzo('pennarello'); s=segno_x(0.); MO,ME=metro_v(40); ME.matrix_world=Matrix.Translation(v3(-13.0,-1.9,1.5))@Matrix.Rotation(math.radians(-38),4,'X')
    def anim(f): v=1-sm(fra(f,2,16))+sm(fra(f,48,62)); t=fra(min(46,max(18,f)),18,46); a=-.5+2.3*t; c.matrix_basis=W0@asse_y((0+4*v,1.02*math.cos(a-.8)+5*v,1.02*math.sin(a-.8+0)*.9+.35+6*v),(.30,.72,.62)); s.hide_render=bool(f<40)
    return dict(n=66,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.pennarello')+[s],mar=.03)
@ripresa
def b04_taglia():
    base4(((19.5,12.8,21.5),(.1,.0,0),50,8,(0,.4,1))); T=lungo_x(multistrato(.02,6.,'scarto4')); s=segno_x(0.); S=Cesoia(); B=[o.matrix_world.copy() for o in T]
    def anim(f):
        v=1-sm(fra(f,2,16))+sm(fra(f,50,66)); S.E.matrix_world=su_x((0+3*v,28*v,1+4*v),12); S.apri(40*(1-sm(fra(f,20,40))+sm(fra(f,44,52)))); u=max(0,f-41)/24.; y=-min(7.9,490*u*u*.6); s.hide_render=bool(f>40)
        for o,b in zip(T,B): o.matrix_world=Matrix.Translation(v3(.8*min(1,u*2),y,.3*min(1,u*2)))@Matrix.Translation(v3(0,0,0))@Matrix.Rotation(min(.0,-u*.0),4,'Y')@b
    return dict(n=72,anim=anim,camp=8,lastra=52,mobili=S.oggetti+T+[s],mar=.03)
@ripresa
def b04_ovale():
    T=base4(((15.5,4.6,9.5),(.6,0,0),60,10,(0,.3,.5))); ovale(T,.24,-4.,0.); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b04_tondo():
    base4(((15.5,4.6,9.5),(.6,0,0),60,10,(0,.3,.5)),tubo_=False); D=mats_tubo(); r=1.; L=[cil('tubo_m',[(.80,-24),(r-.02,-24),(r,-23.98),(r,-.07),(r-.05,0),(r-.075,0),(.80,-.24)],D['bianco'],56,True),cil('tubo_m',[(.80,-1.5),(.001,-1.5)],D['buio'],32)]; V,F=tornio([(.885*K,-.105*K),(.925*K,-.052*K)],56); L.append(nm(oggetto('alu',V,[tuple(reversed(f)) for f in F],D['alu']),'tubo_m')); lungo_x(L); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b04_calibra():
    T=base4(((7,15,30),(2.6,-.4,0),48,8,(1.5,.3,1))); C=Calibratore(.80); wh,_=mat('truc3',c=(.86,.87,.87),r=.5); S=Schegge(30,lambda t:(.1,0,1.),26,64,(.02,.07),3,-8.8,((.86,.87,.87),(.80,.81,.82)),'truciolo',(0,50))
    def anim(f): t=fra(min(66,max(22,f)),22,66); v=1-sm(fra(f,4,20)); u=sm(fra(f,70,88)); x=-2.62+.10*(1-t)+9*(v+u); C.E.matrix_world=Matrix.Translation(v3(x,1.5*(v+u),2.5*(v+u)))@Matrix.Rotation(math.radians(360*2.6*t),4,'X')@Matrix.Rotation(math.pi/2,4,'Y'); S.metti(f)
    return dict(n=94,anim=anim,camp=8,lastra=52,mobili=C.oggetti+S.oggetti,mar=.03)
@ripresa
def b04_raccordo():
    banco_b(((2.4,2.6,15.5),(1.25,-7.2,1.5),52,10,(0,-7,2)),False); R=Raccordo4(); R.B[1][0].hide_render=True; [setattr(o,'hide_render',False) for o in R.oggetti if o is not R.B[1][0] and o not in (R.B[0][1],R.B[1][1])]; R.E.matrix_world=Matrix.Translation(v3(-.8,-7.55,1.5))@Matrix.Rotation(-.22,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); D=mats_tubo(); b=cil('boccola4',[(1.03,1.18),(1.17,1.18),(1.17,3.24),(1.24,3.32),(1.24,3.42),(1.19,3.48),(1.03,3.48)],D['inox'],56,True); b.matrix_world=Matrix.Translation(v3(1.35,-7.55,1.95))@Matrix.Rotation(-.22,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
def entra4(R,x,k): R.posa(x)
@ripresa
def b04_infila():
    base4(((4.2,8.5,19),(2.4,-.1,0),52,8,(2,.3,1))); R=Raccordo4(); X0=.72
    def anim(f): e=1-sm(fra(f,3,26)); t=sm(fra(f,28,54)); R.posa(X0+2.70*(1-t)+8*e,1*e,2*e); R.vede(0,t>.95)
    return dict(n=64,anim=anim,camp=8,lastra=56,mobili=R.oggetti,mar=.03)
@ripresa
def b04_secondo():
    base4(B4_L); R=Raccordo4(); R.posa(.72); R.vede(0,True); T=lungo_x(multistrato(0,20,'tubo_m2')); B=[o.matrix_world.copy() for o in T]
    def anim(f): e=1-sm(fra(f,3,24)); t=sm(fra(f,26,52)); [setattr(o,'matrix_world',Matrix.Translation(v3(1.44+2.7*(1-t)+9*e,1.5*e,3*e))@b) for o,b in zip(T,B)]; R.vede(1,t>.95)
    return dict(n=62,anim=anim,camp=8,lastra=56,mobili=T+[w for w in R.W[1]],mar=.03)
def giunto4b(pr=(False,False)): R=Raccordo4(); R.posa(.72); [R.vede(k,True) for k in (0,1)]; [R.pressato(k,pr[k]) for k in (0,1)]; lungo_x(multistrato(0,20,'tubo_m2'),1.44); return R
@ripresa
def b04_ganasce():
    banco_b(((0,9.0,23),(0,-7.0,1),46,11,(0,-6,2)),False); ac,_=mat('gan_v',c=(.62,.63,.64),m=.85,r=.42); ne,_=mat('gan_t',c=(.015,.015,.015),r=.5)
    def prof(R,TIPO):
        z=np.linspace(0,2.0,41); c=(.42,.62,1.38,1.58) if TIPO=='TH' else ()
        g=[(-.16*math.exp(-((t-.50)/.10)**2)-.16*math.exp(-((t-1.50)/.10)**2)) if TIPO=='TH' else -.09*(1-math.cos(2*math.pi*t*1.5)) for t in z]; return [(float(t),R+float(h)) for t,h in zip(z,g)]
    for i,(t,r,k) in enumerate((('TH 20',1.42,'TH'),('TH 16',1.12,'TH'),('U 20',1.42,'U'))):
        n_=f'ganascia4_{i}'; o=semiganascia(n_,prof(r,k),ac); e=testo12(t,.105,ne,Matrix.Translation(v3(0,-2.12,2.02))@Matrix.Rotation(math.pi/2,4,'X'),n_); E=gruppo_t([o]+([e] if e else []),None); E.matrix_world=Matrix.Translation(v3((i-1)*6.6,-6.42,1.0))@Matrix.Rotation(math.radians(-20 if False else -18),4,'X')
    return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b04_pressa():
    base4(((19,13,37),(2.4,2.2,0),46,10,(1.5,.3,1))); R=giunto4b(); T=Pressa(); X=[.72-2.33,.72+2.33]
    def anim(f):
        k=0 if f<66 else 1; g=f-66*k; x=X[0]+(X[1]-X[0])*sm(fra(f,60,74)); a=16*(1-sm(fra(g,18,34))+sm(fra(g,38,46))) if k==0 else 16*(1-sm(fra(g,14,30))+sm(fra(g,34,42))); q=(1-sm(fra(f,2,16)))+.22*(sm(fra(f,48,56))-sm(fra(f,74,80)))+sm(fra(f,110,124)); T.c.matrix_basis=W0@su_x_cm((x+.03*math.sin(f*2.3)*(18<g<34),18*q,3*q),76); T.apri(a); R.pressato(0,f>=33); R.pressato(1,f>=95)
    return dict(n=126,anim=anim,camp=8,lastra=52,mobili=T.oggetti+R.oggetti,mar=.03)
@ripresa
def b04_impronta():
    base4(((3.4,7.0,17.5),(1.2,-.1,0),50,9,(.8,.6,.9))); R=giunto4b((True,True)); n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); A_=lambda x,g:(x,1.012*math.sin(math.radians(g)),1.012*math.cos(math.radians(g)))
    for x in (-3.75,4.75):
        for P in ([(x-.28,38),(x-.02,18)],[(x-.02,18),(x+.42,62)]): L=[A_(P[0][0]+(P[1][0]-P[0][0])*t,P[0][1]+(P[1][1]-P[0][1])*t) for t in np.linspace(0,1,9)]; o=tubo([v3(*p) for p in L],.0085,6,n_,'segni'); o['nome']='segni'
    return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b04_piega():
    banco_b(((2,27,36),(1.4,-7.4,.5),50,10,(1,-8,2)),False); D=mats_tubo(); al,_=mat('molla4',c=(.55,.56,.57),m=1.,r=.28); n=60; me=None; t_=np.linspace(-13,13,n); T=tubo([v3(x,-8,0) for x in t_],.10,40,D['bianco'],'tubo_m'); T['nome']='tubo_m'; V0=np.array([v.co[:] for v in T.data.vertices]); M=Molla([v3(x,-8,0) for x in np.linspace(12.6,18,60)],.066,.017,.045,'molla4',al); W0_=np.array([v.co[:] for v in M.o.data.vertices]); M.o['nome']='molla4'
    def piega(P,a):
        if a<1e-4: return P
        s=P[:,0]/K; R=max(8.,26/ max(a,1e-3)*.0+8.); L=R*a; Q=P.copy(); t=np.clip(s,-L/2,L/2); th=t/R; x=R*np.sin(th); y=R*(1-np.cos(th)); d=s-t; nx=x+d*np.cos(th); ny=y+d*np.sin(th); off=P[:,1]/K; Q[:,0]=(nx-off*np.sin(th))*K; Q[:,1]=(ny+off*np.cos(th))*K; return Q
    def anim(f): a=math.radians(90)*sm(fra(f,8,52)); T.data.vertices.foreach_set('co',(piega(V0,a)+np.array([0,-.35*a,0])).astype(np.float32).ravel()); T.data.update(); M.o.data.vertices.foreach_set('co',(piega(W0_,a)+np.array([0,-.35*a,0])).astype(np.float32).ravel()); M.o.data.update()
    return dict(n=62,anim=anim,camp=8,lastra=52,mobili=[T,M.o],mar=.03)
