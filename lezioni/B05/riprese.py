
for _p in ('/home/claude/corso/lezioni/B04/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B5_V=((3.2,9,22),(.6,-.1,0),50,8,(.3,.4,1))
def fila5(xd=-4.2,xa=-2.6,corpo=0.,giro=0.):
    D=Dado5(); A_=Anello5(); C=Stringi5(); D.posa(xd,giro); A_.posa(xa); C.posa(corpo); return D,A_,C
FIN5=(.13,-.74)
@ripresa
def b05_ordine():
    base4(((2.6,7.5,26),(1.2,-6.4,2),50,10,(1,-6.5,3))); D,A_,C=fila5(); R=lambda x,z,g,h: Matrix.Translation(v3(x,h,z))@Matrix.Rotation(math.radians(g),4,'Z')
    D.E.matrix_world=R(-3.0,4.4,-14,-7.50)@Matrix.Rotation(math.pi/2,4,'Y'); A_.o.matrix_world=R(1.0,4.8,-14,-8.96)@Matrix.Rotation(0,4,'Y')@Matrix.Translation((0,0,.78*K)); C.E.matrix_world=R(5.2,4.0,-14,-7.62)@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.radians(30),4,'Z'); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b05_dado():
    base4(((8.5,8.5,19),(-1.2,-.1,0),44,8,(-1,.4,1))); D=Dado5()
    def anim(f): e=1-sm(fra(f,3,26)); t=sm(fra(f,28,58)); D.posa(3.6+7*e-7.6*t,0,1.2*e,2.5*e)
    return dict(n=66,anim=anim,camp=8,lastra=52,mobili=D.oggetti,mar=.03)
@ripresa
def b05_rovescio():
    base4(B5_V); D=Dado5(); D.E.matrix_world=Matrix.Translation(v3(-3.6,0,0))@Matrix.Rotation(math.pi,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); A_=Anello5(); A_.posa(-1.0); C=Stringi5(); C.posa(0); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b05_anello():
    base4(((8.5,8.5,19),(-1.2,-.1,0),44,8,(-1,.4,1))); D=Dado5(); D.posa(-4.0); A_=Anello5()
    def anim(f): e=1-sm(fra(f,3,26)); t=sm(fra(f,28,56)); A_.posa(2.6+6*e-4.4*t,60,1.2*e,2.5*e,1.012 if t<1 else 1.)
    return dict(n=64,anim=anim,camp=8,lastra=52,mobili=A_.oggetti,mar=.03)
@ripresa
def b05_corpo():
    base4(((6.0,7.5,19),(.4,-.1,0),48,8,(-.5,.4,1))); D=Dado5(); D.posa(-4.0); A_=Anello5(); A_.posa(-1.8); C=Stringi5()
    def anim(f): e=1-sm(fra(f,3,26)); t=sm(fra(f,28,58)); C.posa(2.25*(1-t)+7*e,1.2*e,2.5*e,12*math.sin(t*math.pi*3)*(1-t))
    return dict(n=68,anim=anim,camp=8,lastra=52,mobili=C.oggetti,mar=.03)
@ripresa
def b05_amano():
    base4(B5_V); D,A_,C=fila5()
    def anim(f): a=sm(fra(f,3,18)); t=sm(fra(f,16,34)); v=sum(sm(fra(f,b,b+13)) for b in (36,52,68))/3; A_.posa(-1.8+(FIN5[1]+1.8)*a); D.posa(-4.0+(-.75+4.0)*t+(.13+.75)*v,900*v)
    return dict(n=90,anim=anim,camp=8,lastra=52,mobili=D.oggetti+A_.oggetti,mar=.03)
def stretto5(g=0.,due=False,mano=False):
    D,A_,C=fila5(.13+.15*g/360,FIN5[1]+.05*g/360,0,900+g); X=[]
    if due: d=Dado5(1); a=Anello5(1); d.posa(1.70-.13-.15,900+360); a.posa(1.70+.74-.05); X=[d,a]
    return D,A_,C,X
@ripresa
def b05_chiavi():
    base4(((10,17,37),(1.6,.2,1),46,9,(.5,.3,1))); D,A_,C,_=stretto5(0.); c1=attrezzo('chiave_rullino'); c2=attrezzo('chiave_fissa')
    def anim(f):
        q1=1-sm(fra(f,2,16))+sm(fra(f,118,130)); q2=1-sm(fra(f,10,24))+sm(fra(f,112,124)); r=sum(sm(fra(f,a,a+16))-sm(fra(f,a+16,a+26)) for a in (30,58))+sm(fra(f,86,104)); v=sum(sm(fra(f,a,a+16)) for a in (30,58,86)); D.posa(.13+.15*v/3,900+v*62); A_.posa(FIN5[1]+.05*v/3); chiave_x(c1[1],.85,97,(3*q1,4*q1,-12*q1)); chiave_x(c2[1],-.62+.15*v/3,-12-62*r,(-3*q2,9*q2,4*q2))
    return dict(n=132,anim=anim,camp=8,lastra=50,mobili=c1[0].oggetti('a.chiave_rullino')+c2[0].oggetti('a.chiave_fissa')+D.oggetti,mar=.03)
def sez5(cam,troppo=False):
    sala_sez(cam); P=Piano((0,0,0),(0,-1,0),(1,0,0),(0,0,-1)); T=tinta_taglio; D=mats_tubo(); m=ott_n(); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); ot,_=mat('ottone_r',c=(.70,.50,.20),m=1.,r=.26); S={}
    tb=[[(.80,-7),(1.0,-7),(1.0,0),(.80,0)],[(.80,-7),(1.0,-7),(1.0,-1.62),(.955,-1.52),(.905,-1.36),(.905,-.86),(.955,-.70),(1.0,-.60),(1.0,0),(.80,0),(.80,-.55),(.735,-.75),(.735,-1.42),(.80,-1.62)]]
    S['tubo']=[giro(P,g,0,0,0,D['bianco'],T('mul5',(.86,.87,.87)),'tubo_m',56) for g in tb[:2 if troppo else 1]]
    al=[[(.885,-7),(.925,-7),(.925,0),(.885,0)],[(.885,-7),(.925,-7),(.925,-1.60),(.85,-1.40),(.85,-.82),(.925,-.62),(.925,0),(.885,0),(.885,-.60),(.81,-.80),(.81,-1.42),(.885,-1.62)]]
    S['alu']=[[polig(P,[(s_*a,b) for a,b in g],T('alu5',(.38,.41,.45)),-.02,'alluminio5') for s_ in (1,-1)] for g in al[:2 if troppo else 1]]
    S['corpo']=giro(P,[(.60,-2.05),(.72,-2.05),(.78,-1.98),(.78,-1.55),(.715,-1.53),(.715,-1.31),(.78,-1.29),(.78,-.92),(.715,-.90),(.715,-.68),(.78,-.66),(.78,0),(1.05,0),(1.05,-.42),(1.21,-.70),(1.30,-.70),(1.30,.22),(1.50,.22),(1.50,1.48),(1.30,1.48),(1.30,2.4),(1.21,2.4),(1.05,2.1),(1.05,1.7),(.78,1.7),(.78,5),(.60,5)],0,0,0,m,T('ott5',(.50,.57,.60)),'corpo5',64)
    S['gomme']=[giro(P,[(.755+.085*math.cos(t),y+.105*math.sin(t)) for t in np.linspace(0,2*math.pi,18)[:-1]],0,0,0,go,T('gom3',(.62,.10,.06)),'gomma5b',48) for y in (-1.42,-.79)]
    S['dischi']=[polig(P,[(s_*(.755+.085*math.cos(t)),y+.105*math.sin(t)) for t in np.linspace(0,2*math.pi,24)[:-1]],T('gom3',(.62,.10,.06)),-.012,'gomma5b') for y in (-1.42,-.79) for s_ in (1,-1)]
    S['anello']=giro(P,[(1.02,-.62),(1.13,-.62),(1.265,-.86),(1.265,-1.12),(1.13,-1.38),(1.02,-1.38)],0,0,0,ot,T('ane5',(.95,.55,.06)),'anello5',56); z=[(1.33 if k%2 else 1.30,-.05-.075*k) for k in range(15)]
    S['dado']=giro(P,[(1.33,.06),(1.66,.06),(1.66,-1.75),(1.55,-1.90),(1.05,-1.90),(1.05,-1.66),(1.16,-1.62)]+[(1.33,-1.22)]+z[::-1][:0],0,0,0,m,T('dad5',(.30,.33,.38)),'dado5',56); return P,S
def stringi5(S,k,troppo=0.):
    sc=1-.022*k-.075*troppo; S['anello'].matrix_world=Matrix.Translation(v3(.16*k+.12*troppo,0,0))@Matrix.Diagonal((1,sc,sc,1))@S['_a']; S['dado'].matrix_world=Matrix.Translation(v3(.24*k+.20*troppo,0,0))@S['_d']
@ripresa
def b05_dentro():
    P,S=sez5(((-.55,1.05,8.6),(-.55,.92,0),60,11,(-.5,1,0))); S['_a']=S['anello'].matrix_world.copy(); S['_d']=S['dado'].matrix_world.copy()
    def anim(f): stringi5(S,sm(fra(f,12,50)))
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=[S['anello'],S['dado']],mar=.03)
@ripresa
def b05_troppo():
    P,S=sez5(((-.55,1.05,8.6),(-.55,.92,0),60,11,(-.5,1,0)),True); S['_a']=S['anello'].matrix_world.copy(); S['_d']=S['dado'].matrix_world.copy()
    def anim(f): t=sm(fra(f,8,44)); stringi5(S,1.,t); k=t>.45; [setattr(o,'hide_render',bool(k)) for o in [S['tubo'][0]]+S['alu'][0]]; [setattr(o,'hide_render',not k) for o in [S['tubo'][1]]+S['alu'][1]]
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=[S['anello'],S['dado']]+S['tubo'],mar=.03)
@ripresa
def b05_secondo():
    base4(((13,17,39),(3.2,.2,1),46,9,(2,.3,1))); D,A_,C,_=stretto5(360.); T=lungo_x(multistrato(0,20,'tubo_m2')); B=[o.matrix_world.copy() for o in T]; d=Dado5(1); a=Anello5(1); c1=attrezzo('chiave_rullino'); c2=attrezzo('chiave_fissa'); K1=c1[0].oggetti('a.chiave_rullino')+c2[0].oggetti('a.chiave_fissa')
    def anim(f):
        e=1-sm(fra(f,3,22)); t=sm(fra(f,22,38)); x=1.70+2.5*(1-t)+8*e; [setattr(o,'matrix_world',Matrix.Translation(v3(x,1.5*e,3*e))@b) for o,b in zip(T,B)]; u=sm(fra(f,40,54)); v=sm(fra(f,48,72)); xa=x+1.9+(.74-1.9)*u; a.posa(xa,60,1.5*e,3*e); w=sum(sm(fra(f,b,b+14)) for b in (98,120)); d.posa(x+4.0+(-.13-4.0)*v-.10*w/2,900*v+62*w,1.5*e,3*e); q1=1-sm(fra(f,72,84))+sm(fra(f,142,152)); q2=1-sm(fra(f,80,92))+sm(fra(f,138,150)); r=sm(fra(f,98,112))-sm(fra(f,112,120))+sm(fra(f,120,134)); chiave_x(c1[1],.85,97,(-3*q1,4*q1,-12*q1)); [setattr(o,'hide_render',bool(f<71)) for o in K1]; chiave_x(c2[1],2.32-.10*w/2,-12-62*r,(4*q2,9*q2,4*q2))
    return dict(n=154,anim=anim,camp=8,lastra=50,mobili=lambda f: T+a.oggetti+d.oggetti+(c1[0].oggetti('a.chiave_rullino')+c2[0].oggetti('a.chiave_fissa') if f>71 else []),mar=.03)
@ripresa
def b05_carta():
    base4(B5_V); stretto5(360.,True); lungo_x(multistrato(0,20,'tubo_m2'),1.70); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); m=sm(fra(f,30,48)); o.location=v3(-.7+3.1*m+7*s,.2+3*s,2.6+8*s); o.rotation_euler=(-.10,.04+.10*math.sin(f*.4)*(1-s),.06); o.scale=(.30,.30,.30)
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=[o],mar=.04)
