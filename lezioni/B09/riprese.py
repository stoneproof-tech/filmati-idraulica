
for _p in ('/home/claude/corso/lezioni/B08/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B9_V=((4.5,14,38),(-3.2,-.2,0),46,8,(-3,.6,1.6)); B9_D=((9.5,11,27),(-3.6,-.2,0),44,8,(-3,.6,1.6))
G0=-4.75; A0=-(BOC+.30); S0=-4.50
def base9(cam=B9_V,x1=0.,mor=-20.,smusso=True,segno=True,tubo_=True):
    banco_b(cam,True,mor); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); [nm(scatola('gomma',v3(mor,-.1,s*1.75),(.72,.03,.26),go,.004),'morsa') for s in (1,-1)]; T=tubo_pe(-34,x1,smusso=(False,smusso)) if tubo_ else []; s=segno9(x1-BOC) if segno else None; return T,s
def segno9(x,nome='segno9'): b_,_=mat('inch_b',c=(.92,.92,.90),r=.5); o=cil(nome,[(RE+.006,x-.06),(RE+.012,x),(RE+.006,x+.06)],b_,64); lungo_x(o); o['nome']=nome; return o
@ripresa
def b09_ordine():
    base9(((4,17,42),(-.6,-4.8,1),44,10,(-3,-6,4)),segno=False); G=Ghiera9(); A_=Anello9(); S=Spingi9(); C=Corpo9(); R=lambda x,z,g,h: Matrix.Translation(v3(x,h,z))@Matrix.Rotation(math.radians(g),4,'Z'); G.E.matrix_world=R(-7.6,7.5,-10,-5.8)@Matrix.Rotation(math.pi/2,4,'Y'); A_.o.matrix_world=R(-1.0,8.4,-60,-8.95)@Matrix.Translation((0,0,2.15*K)); C.E.matrix_world=R(9.0,7.0,-10,-6.2)@Matrix.Rotation(math.pi/2,4,'Y'); S.o.matrix_world=R(-1.6,3.2,0,-8.95)@Matrix.Translation((0,0,1.75*K)); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b09_righe(): base9(((1.0,6,24),(-5,-.2,0),50,9,(-4,.6,1.6)),segno=False); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b09_taglia():
    base9(((6,24,38),(.6,-.8,0),46,8,(0,.4,1.6)),mor=-11.,smusso=False,segno=False); T=tubo_pe(.02,7.,'scarto9'); s=segno9(0.); S=Cesoia(); B=[o.matrix_world.copy() for o in T]
    def anim(f):
        v=1-sm(fra(f,2,16))+sm(fra(f,50,66)); S.E.matrix_world=su_x((0+3*v,32*v,1+4*v),34)@Matrix.Scale(1.55,4); S.apri(40*(1-sm(fra(f,20,40))+sm(fra(f,44,52)))); u=max(0,f-41)/24.; y=-min(7.35,490*u*u*.6); s.hide_render=bool(f>40); [setattr(o,'matrix_world',Matrix.Translation(v3(.8*min(1,u*2),y,.3*min(1,u*2)))@b) for o,b in zip(T,B)]
    return dict(n=72,anim=anim,camp=8,lastra=52,mobili=S.oggetti+T+[s],mar=.03)
@ripresa
def b09_smussa():
    base9(((6.5,10,26),(.4,-.2,0),48,8,(0,.6,1.6)),mor=-11.,smusso=False,segno=False); T=tubo_pe(-9,0.,smusso=(False,True)); A_,c=attrezzo('smussatore'); S=Schegge(26,lambda t:(.3,-.8,1.7),28,70,(.03,.09),3,-8.8,((.03,.03,.034),(.05,.05,.055)),'truciolo',(0,30))
    def anim(f): q=1-sm(fra(f,3,22))+sm(fra(f,74,90)); t=fra(min(72,max(24,f)),24,72); c.matrix_basis=W0@punta_x((.20-.25*t+7*q,1.6*q,3*q),-1,360*3*t); S.metti(f)
    return dict(n=96,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.smussatore')+S.oggetti,mar=.03)
@ripresa
def b09_segna():
    base9(((-.4,17,33),(-3.4,.6,0),46,8,(-3,.6,1.6)),segno=False); s=segno9(-BOC); C=Corpo9(); C.posa(0,4.35,-1.2); A_,c=attrezzo('pennarello')
    def anim(f): v=1-sm(fra(f,2,16))+sm(fra(f,48,62)); t=fra(min(46,max(18,f)),18,46); a=-.75+1.5*t; c.matrix_basis=W0@asse_y((-BOC+4*v,1.62*math.sin(a*.6)+4*v,1.62*math.cos(a*.6)+7*v),(-.20,.42,.80)); s.hide_render=bool(f<40)
    return dict(n=66,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.pennarello')+[s],mar=.03)
@ripresa
def b09_ghiera():
    base9(B9_D); G=Ghiera9()
    def anim(f): e=1-sm(fra(f,3,26)); t=sm(fra(f,28,60)); G.posa(6.5+9*e-17.0*t,0,1.2*e,3*e)
    return dict(n=68,anim=anim,camp=8,lastra=52,mobili=G.oggetti,mar=.03)
@ripresa
def b09_anello():
    base9(B9_D); G=Ghiera9(); G.posa(-10.5); A_=Anello9()
    def anim(f): e=1-sm(fra(f,3,26)); t=sm(fra(f,28,58)); A_.posa(4.0+8*e-11.6*t,65,1.2*e,3*e)
    return dict(n=66,anim=anim,camp=8,lastra=52,mobili=A_.oggetti,mar=.03)
@ripresa
def b09_rovescio():
    base9(B9_V); G=Ghiera9(); G.posa(-10.5); A_=Anello9(); A_.posa(-7.6-2.15,65,0,0,True); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
def pronti9(xg=-10.5,xa=-7.6): G=Ghiera9(); G.posa(xg); A_=Anello9(); A_.posa(xa); return G,A_
@ripresa
def b09_spingi():
    base9(((3.0,13,36),(-2.6,-.2,0),46,8,(-5,.6,1.6))); pronti9(); C=Corpo9(); S=Spingi9()
    def anim(f): e=1-sm(fra(f,3,26)); a=sm(fra(f,28,48)); b=sm(fra(f,60,84)); x=BOC+.5-3.0*a-(3.1+.4+.6-0.)*b*1.0+8*e; x=max(0.,x) if b<1 else 0.; C.posa(x,1.2*e,3*e,8*math.sin(b*math.pi*4)*(1-b)); S.posa(x+S0-.35,1.2*e,3*e)
    return dict(n=94,anim=anim,camp=8,lastra=52,mobili=C.oggetti+S.oggetti,mar=.03)
@ripresa
def b09_amano():
    base9(B9_V); G,A_=pronti9(); C=Corpo9(); C.posa(0); S=Spingi9(); S.posa(S0-.35)
    def anim(f): a=sm(fra(f,3,18)); t=sm(fra(f,14,34)); v=sum(sm(fra(f,b,b+13)) for b in (36,52,68,84))/4; A_.posa(-7.6+(A0+7.6)*a); G.posa(-10.5+(-6.35+10.5)*t+(G0-.35+6.35)*v,1200*v)
    return dict(n=106,anim=anim,camp=8,lastra=52,mobili=G.oggetti+A_.oggetti,mar=.03)
def chiuso9(g=0.,due=False):
    G=Ghiera9(); A_=Anello9(); C=Corpo9(); S=Spingi9(); G.posa(G0-.35+.35*g/300,1200+g); A_.posa(A0+.10*g/300); C.posa(0); S.posa(S0-.35+.25*g/300)
    if due: d=Ghiera9(1); d.posa(-G0,1500); a=Anello9(1); a.posa(-A0-.1)
    return G,A_,C,S
@ripresa
def b09_chiavi():
    base9(((10,20,52),(-2.0,1.0,1),46,9,(-3,.6,1.6))); G,A_,C,S=chiuso9(0.); k1=ChiaveG9(2.58,'chiave_g9b',(.05,.05,.055)); k2=ChiaveG9(3.02,'chiave_g9',(.45,.03,.02))
    def anim(f): q1=1-sm(fra(f,2,16))+sm(fra(f,130,142)); q2=1-sm(fra(f,10,26))+sm(fra(f,124,138)); B=(32,62,92); r=sum(sm(fra(f,a,a+16))-(sm(fra(f,a+16,a+28)) if a!=92 else 0) for a in B); v=sum(sm(fra(f,a,a+16)) for a in B); g=100*v; G.posa(G0-.35+.35*g/300,1200+g); A_.posa(A0+.10*g/300); S.posa(S0-.35+.25*g/300); k1.posa(1.9,64,(4*q1,8*q1,-10*q1)); k2.posa(G0-1.7+.35*g/300,10-72*r,(-4*q2,10*q2,8*q2))
    return dict(n=146,anim=anim,camp=8,lastra=50,mobili=k1.oggetti+k2.oggetti+G.oggetti,mar=.03)
def sez9(cam):
    sala_sez(cam); P=Piano((0,0,0),(0,-1,0),(1,0,0),(0,0,-1)); T=tinta_taglio; pp,_=mat('pp_n',c=(.022,.023,.025),r=.45,coat=.12); po,_=mat('pom_b',c=(.86,.86,.83),r=.38,sss=.08); gh,_=mat('gh_bl',c=(.02,.17,.50),r=.36,coat=.15,sss=.03); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); r=RE; S={}
    S['tubo']=giro(P,[(r-.30,-13),(r,-13),(r,-.30),(r-.16,-.02),(r-.30,-.02)],0,0,0,m_pe(),T('pe9',(.20,.21,.23)),'tubo_pe',64)
    S['corpo']=giro(P,[(1.30,0),(r+.04,0),(r+.04,-3.5),(2.05,-3.62),(2.05,-6.25),(2.20,-6.55),(2.44,-6.55),(2.44,-3.4),(2.30,-3.1),(2.30,3),(1.30,3)],0,0,0,pp,T('cor9',(.42,.44,.47)),'corpo9',64)
    S['gomma']=[giro(P,[(r+a+w*math.cos(t),-3.98+h*math.sin(t)) for t in np.linspace(0,2*math.pi,24)[:-1]],0,0,0,go,T('gom3',(.62,.10,.06)),'gomma9',56) for a,w,h in ((.225,.19,.33),(.225,.222,.29))]
    S['spingi']=giro(P,[(r+.03,-4.70),(2.02,-4.70),(2.02,-6.2),(2.16,-6.28),(2.16,-6.45),(r+.03,-6.45)],0,0,0,pp,T('spi9',(.30,.32,.35)),'spingi9',56)
    de=[]; 
    for k in range(5): de+=[(r+.10,-7.20-.36*k),(r+.0,-7.20-.36*k-.30)]
    S['anello']=giro(P,[(r+.10,-6.95),(2.12,-6.95),(2.18,-7.02),(2.16,-7.30),(r+.16,-9.10),(r+.0,-9.10)]+de[::-1],0,0,0,po,T('ane9',(.93,.92,.86)),'anello9',56)
    S['ghiera']=giro(P,[(2.48,-5.15),(2.90,-5.15),(2.90,-8.4),(2.78,-8.6),(2.30,-9.85),(2.18,-10.0),(r+.08,-10.0),(r+.08,-9.6),(2.20,-7.45),(2.44,-7.25),(2.48,-7.2)],0,0,0,gh,T('ghi9',(.10,.36,.80)),'ghiera9',64); return P,S
@ripresa
def b09_dentro():
    P,S=sez9(((-6.6,2.0,15.5),(-6.6,1.75,0),64,11,(-6.5,1.8,0))); M={k:S[k].matrix_world.copy() for k in ('spingi','anello','ghiera')}
    def anim(f): t=sm(fra(f,10,50)); S['ghiera'].matrix_world=Matrix.Translation(v3(.42*t,0,0))@M['ghiera']; c=1-.040*t; S['anello'].matrix_world=Matrix.Translation(v3(.22*t,0,0))@Matrix.Diagonal((1,c,c,1))@M['anello']; S['spingi'].matrix_world=Matrix.Translation(v3(.22*t,0,0))@M['spingi']; S['gomma'][0].hide_render=t>.6; S['gomma'][1].hide_render=t<=.6
    return dict(n=62,anim=anim,camp=8,lastra=44,mobili=[S['ghiera'],S['anello'],S['spingi']]+S['gomma'],mar=.03)
@ripresa
def b09_tira():
    P,S=sez9(((-6.6,2.0,15.5),(-6.6,1.75,0),64,11,(-6.5,1.8,0))); M={k:S[k].matrix_world.copy() for k in ('spingi','anello','ghiera','tubo')}; S['gomma'][0].hide_render=True; ro=tinta_taglio('fre9',(.80,.10,.05)); fr=polig(P,[(-.62,-6.6),(-.62,-8.4),(-.42,-8.4),(-.80,-9.3),(-1.18,-8.4),(-.98,-8.4),(-.98,-6.6)],ro,-.05,'freccia9'); F0=fr.matrix_world.copy()
    def anim(f): t=sm(fra(f,10,40)); S['ghiera'].matrix_world=Matrix.Translation(v3(.42,0,0))@M['ghiera']; c=1-.040-.028*t; S['anello'].matrix_world=Matrix.Translation(v3(.22-.22*t,0,0))@Matrix.Diagonal((1,c,c,1))@M['anello']; S['spingi'].matrix_world=Matrix.Translation(v3(.22,0,0))@M['spingi']; S['tubo'].matrix_world=Matrix.Translation(v3(-.22*t,0,0))@M['tubo']; fr.matrix_world=Matrix.Translation(v3(-.3*math.sin(t*math.pi/2),0,0))@F0
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=[S['anello'],S['tubo'],fr],mar=.03)
@ripresa
def b09_riga():
    base9(((1.5,12,30),(-3.6,.2,0),50,9,(-4,1.6,2))); G,A_,C,S=chiuso9(300.); b_,_=mat('inch_b',c=(.92,.92,.90),r=.5)
    for x0,x1,r in ((-7.9,-4.95,2.945),(-3.88,-3.22,2.545),(-2.95,-1.3,2.315)): o=scatola('riga9',(0,0,0),((x1-x0)*K,.030,.003),b_,.0008); o['nome']='riga9'; o.matrix_world=Matrix.Rotation(math.radians(50),4,'X')@Matrix.Translation(((x0+x1)/2*K,0,r*K))
    return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b09_carta():
    base9(((6,16,46),(1.0,-.2,0),44,9,(-3,.6,1.6))); chiuso9(300.,True); tubo_pe(0,24,'tubo_pe2',smusso=(True,False)); segno9(BOC); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); m=sm(fra(f,34,54)); o.location=v3(-6.8+13.6*m+9*s,-.2+3*s,3.7+9*s); o.rotation_euler=(-.06,.03+.10*math.sin(f*.4)*(1-s),.05); o.scale=(.50,.50,.50)
    return dict(n=60,anim=anim,camp=8,lastra=52,mobili=[o],mar=.04)
