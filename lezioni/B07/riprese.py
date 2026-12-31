
for _p in ('/home/claude/corso/lezioni/B06/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B7_V=((3.2,9,22),(.1,-.1,0),50,8,(-.3,.4,1)); MAN7=(-.62,-1.22)
def fila7(xd=-5.0,xo=-3.2,corpo=0.): D=dado7(); O=Ogiva7(); C=Corpo7(); D.posa(xd); O.posa(xo); C.posa(corpo); return D,O,C
@ripresa
def b07_ordine():
    base6(((2.6,7.5,26),(1.2,-6.4,2),50,10,(1,-6.5,3)),mor=-10.); D,O,C=fila7(); R=lambda x,z,g,h: Matrix.Translation(v3(x,h,z))@Matrix.Rotation(math.radians(g),4,'Z'); D.E.matrix_world=R(-2.6,4.4,-14,-7.60)@Matrix.Rotation(math.pi/2,4,'Y'); O.o.matrix_world=R(1.2,4.8,-14,-8.96)@Matrix.Translation((0,0,.70*K)); C.E.matrix_world=R(4.8,4.0,-14,-7.66)@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.radians(30),4,'Z'); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b07_dado():
    base6(((8.5,8.5,19),(-1.2,-.1,0),44,8,(-1,.4,1))); D=dado7()
    def anim(f): e=1-sm(fra(f,3,26)); t=sm(fra(f,28,58)); D.posa(3.6+7*e-8.6*t,0,1.2*e,2.5*e)
    return dict(n=66,anim=anim,camp=8,lastra=52,mobili=D.oggetti,mar=.03)
@ripresa
def b07_ogiva():
    base6(((8.5,8.5,19),(-1.2,-.1,0),44,8,(-1,.4,1))); D=dado7(); D.posa(-5.0); O=Ogiva7()
    def anim(f): e=1-sm(fra(f,3,26)); t=sm(fra(f,28,56)); O.posa(2.6+6*e-3.65*t,1.2*e,2.5*e)
    return dict(n=64,anim=anim,camp=8,lastra=52,mobili=O.oggetti,mar=.03)
@ripresa
def b07_corpo():
    base6(((6.0,7.5,19),(.2,-.1,0),48,8,(-.5,.4,1))); D=dado7(); D.posa(-5.0); O=Ogiva7(); O.posa(-1.55); C=Corpo7()
    def anim(f): e=1-sm(fra(f,3,26)); t=sm(fra(f,28,54)); C.posa(1.7*(1-t)+7*e,1.2*e,2.5*e,10*math.sin(t*math.pi*3)*(1-t))
    return dict(n=64,anim=anim,camp=8,lastra=52,mobili=C.oggetti,mar=.03)
@ripresa
def b07_amano():
    base6(B7_V); D,O,C=fila7(-5.0,-1.55)
    def anim(f): a=sm(fra(f,3,16)); t=sm(fra(f,12,32)); v=sum(sm(fra(f,b,b+13)) for b in (34,50,66))/3; O.posa(-1.55+(MAN7[1]+1.55)*a); D.posa(-5.0+(-1.55+5.0)*t+(MAN7[0]+1.55)*v,930*v)
    return dict(n=88,anim=anim,camp=8,lastra=52,mobili=D.oggetti+O.oggetti,mar=.03)
def righe7(D,g0):
    n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); a=scatola('segno7d',(0,0,0),(.022,.004,.150),n_,.001); a.parent=D.E; a.matrix_basis=Matrix.Rotation(math.radians(g0),4,'Z')@Matrix.Translation((0,-1.392*K,-.72*K)); b=scatola('segno7c',(0,0,0),(.090,.022,.004),n_,.001); return a,b
def stretto7(g=0.): D,O,C=fila7(MAN7[0]+.15*g/360,MAN7[1]+.10*g/450); D.posa(MAN7[0]+.15*g/360,930+g); C.posa(0,0,0,30); return D,O,C
def segna7(D,g):
    n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); r=1.60*math.cos(math.pi/6)+.012; O=[]
    a=scatola('segni',(0,0,0),(.020,.004,1.30*K),n_,.0008); a.parent=D.E; a.matrix_basis=Matrix.Rotation(math.radians(-90-40+ (930%360)*(-1 if False else 0)),4,'Z')@Matrix.Identity(4); O.append(a); return O
@ripresa
def b07_segno():
    base6(((2.2,7.0,16),(-.3,.0,0),54,8,(-.5,.7,1))); D,O,C=stretto7(0.); marca7(D,C); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
def marca7(D,C):
    n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); X=[]
    for x0,x1,ap in ((-2.02,-.70,1.60),(-.36,.62,1.52)):
        r=ap*math.cos(math.pi/6)+.010; g=60.; o=scatola('segni',(0,0,0),((x1-x0)*K,.022,.003),n_,.0008); o['nome']='segni'; o.matrix_world=Matrix.Rotation(math.radians(g),4,'X')@Matrix.Translation(((x0+x1)/2*K,0,r*K)); X.append(o)
    bpy.context.view_layer.update(); d=X[0]; w=d.matrix_world.copy(); d.parent=D.E; d.matrix_parent_inverse=D.E.matrix_world.inverted(); d.matrix_world=w; return X
@ripresa
def b07_chiavi():
    base6(((9,16,34),(.4,.2,1),48,9,(-.2,.5,1))); D,O,C=stretto7(0.); X=marca7(D,C); c1=attrezzo('chiave_rullino'); c2=attrezzo('chiave_fissa'); A_=(30,56,82,108,134); K1=c1[0].oggetti('a.chiave_rullino')+c2[0].oggetti('a.chiave_fissa')
    def anim(f):
        q1=1-sm(fra(f,2,16))+sm(fra(f,160,172)); q2=1-sm(fra(f,10,24))+sm(fra(f,154,166)); r=sum(sm(fra(f,a,a+14))-(sm(fra(f,a+14,a+24)) if a!=A_[-1] else 0) for a in A_); v=sum(sm(fra(f,a,a+14)) for a in A_); g=90*v; D.posa(MAN7[0]+.15*g/360,930+g); O.posa(MAN7[1]+.10*g/450); chiave_x(c1[1],.15,97,(3*q1,4*q1,-12*q1)); chiave_x(c2[1],-1.32+.15*g/360,20-90*r,(-3*q2,9*q2,4*q2))
    return dict(n=174,anim=anim,camp=8,lastra=50,mobili=K1+D.oggetti+X,mar=.03)
def sez7(cam,troppo=False):
    sala_sez(cam); P=Piano((0,0,0),(0,-1,0),(1,0,0),(0,0,-1)); T=tinta_taglio; ra=m_rame(False); ot,_=mat('ottone_g7',c=(.74,.53,.21),m=1.,r=.24); S={}; rm=T('ram7',(.78,.36,.18))
    tb=[[(.80,-7),(.90,-7),(.90,0),(.80,0)],[(.80,-7),(.90,-7),(.90,-1.72),(.885,-1.58),(.885,-1.02),(.90,-.88),(.90,0),(.80,0),(.80,-.90),(.788,-1.02),(.788,-1.58),(.80,-1.72)],[(.80,-7),(.90,-7),(.90,-1.95),(.78,-1.58),(.74,-1.35),(.78,-1.02),(.90,-.70),(.90,0),(.80,0),(.80,-.70),(.68,-1.02),(.635,-1.35),(.68,-1.58),(.80,-1.95)]]
    S['tubo']=[giro(P,g,0,0,0,ra,rm,'tubo_rame',56) for g in tb]
    S['corpo']=giro(P,[(.80,.0),(.93,0),(.93,-1.03),(1.16,-1.35),(1.27,-1.35),(1.31,-1.31),(1.31,-.20),(1.44,-.20),(1.44,.80),(1.31,.80),(1.31,1.60),(1.27,1.64),(1.16,1.64),(.93,1.32),(.93,.30),(.80,.30)],0,0,0,ot,T('ott7',(.58,.60,.56)),'corpo7',64)
    og=[[(.905,-1.22),(.955,-1.22),(1.095,-1.46),(1.115,-1.57),(1.095,-1.68),(.955,-1.92),(.905,-1.92)],[(.885,-1.20),(.955,-1.20),(1.095,-1.42),(1.115,-1.53),(1.095,-1.62),(.955,-1.80),(.885,-1.80),(.886,-1.5)],[(.79,-1.10),(.955,-1.14),(1.10,-1.36),(1.115,-1.45),(1.10,-1.52),(.93,-1.66),(.80,-1.66),(.745,-1.38)]]
    S['ogiva']=[giro(P,g,0,0,0,ot,T('ogi7',(.98,.74,.10)),'ogiva7',56) for g in og]
    S['dado']=giro(P,[(1.33,-.62),(1.50,-.62),(1.50,-2.35),(1.40,-2.52),(.935,-2.52),(.935,-2.08),(.965,-2.00),(1.14,-1.72),(1.33,-1.72)],0,0,0,ot,T('dad7',(.36,.40,.44)),'dado7',56); S['_d']=S['dado'].matrix_world.copy(); return P,S
def quale7(S,i):
    for k in ('tubo','ogiva'):
        for j,o in enumerate(S[k]): o.hide_render=j!=i
def og7(S,i,dx): S['ogiva'][i].matrix_world=Matrix.Translation(v3(dx,0,0))@S['_o'][i]
C7_S=((-1.35,1.10,8.6),(-1.35,.98,0),70,11,(-1.4,1,0))
@ripresa
def b07_dentro():
    P,S=sez7(C7_S); S['_o']=[o.matrix_world.copy() for o in S['ogiva']]
    def anim(f): t=sm(fra(f,10,46)); S['dado'].matrix_world=Matrix.Translation(v3(.19*t,0,0))@S['_d']; quale7(S,1 if t>.6 else 0); og7(S,0,.10*t/.6 if t<.6 else .1); og7(S,1,0.)
    return dict(n=58,anim=anim,camp=8,lastra=44,mobili=S['tubo']+S['ogiva']+[S['dado']],mar=.03)
@ripresa
def b07_troppo():
    P,S=sez7(C7_S); S['_o']=[o.matrix_world.copy() for o in S['ogiva']]
    def anim(f): t=sm(fra(f,8,42)); S['dado'].matrix_world=Matrix.Translation(v3(.19+.20*t,0,0))@S['_d']; quale7(S,2 if t>.5 else 1); og7(S,1,.08*t); og7(S,2,.06*(t-1) if t<1 else 0.)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=S['tubo']+S['ogiva']+[S['dado']],mar=.03)
@ripresa
def b07_vecchia():
    base6(((5.5,8,19),(-1.4,-.1,0),50,8,(-1.4,.5,1))); D=dado7(); D.posa(-6.2,40); m,_=mat('rame_n',c=(.80,.38,.21),m=1.,r=.2); O=Ogiva7(); O.posa(-1.25); so,_=mat('solco7',c=(.20,.085,.045),m=1.,r=.4); s=cil('solco7',[(.905,-1.27),(.907,-1.22),(.905,-1.17)],so,48); lungo_x(s); s['nome']='ogiva7'; return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b07_carta():
    base6(B7_V); D,O,C=stretto7(450.); marca7(D,C); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); a=.5*math.sin(max(0,f-28)*.14); o.location=v3(-1.5+8*s,-.3-3*s+.5*a,1.9+9*s); o.rotation_euler=(.12+.5*a,.05,.08); o.scale=(.32,.32,.32)
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=[o],mar=.03)
