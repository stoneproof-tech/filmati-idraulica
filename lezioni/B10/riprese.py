
for _p in ('/home/claude/corso/lezioni/B09/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B10_V=((4.6,12,25),(1.6,-.2,0),50,8,(1.4,.4,1)); B10_L=((9,17,42),(3.4,2.2,0),41,9,(1.5,.4,1))
def filiera10():
    A_,c=attrezzo('filiera'); B_,l=attrezzo('leva_cricchetto'); T=[o for o in A_.oggetti('a.filiera')]
    for o in T:
        if any(k in nomi_m(o) for k in ('ghisa_blu','cromo','plastica')): o.hide_render=True
    Q=[o for o in T if not o.hide_render]; return (Q,c),(B_.oggetti('a.leva_cricchetto'),l)
def posa10(c,x,g,q=(0,0,0)): c.matrix_basis=W0@Matrix.Translation((x+q[0],q[1],q[2]))@Matrix.Rotation(math.radians(-90),4,'Z')@Matrix.Rotation(math.radians(g),4,'Y')
XF0,XF1=1.55,.05
@ripresa
def b10_banco():
    banco_b(((8,29,56),(6.4,-4.8,0),42,10,(3,-4,3)),True,-9.); tubo_liscio_b(); (Q,c),(H,l)=filiera10(); M=Matrix.Translation((9.0,-9.0+.1,-6.0)); c.matrix_basis=W0@M; l.matrix_basis=W0@M@Matrix.Rotation(math.radians(168),4,'Y'); O=Oliatore(); O.E.matrix_world=Matrix.Translation(v3(1.5,8.0,-12)); A_,f=attrezzo('lima'); f.matrix_basis=W0@Matrix.Translation((14.5,-8.9,6.0))@Matrix.Rotation(math.radians(6),4,'Y'); return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
@ripresa
def b10_lima():
    banco_b(((4.4,12.5,25),(2.8,.3,0),48,8,(1.7,.7,.7)),True,-9.); G=tubo_liscio_b(smusso=False); S=tubo_liscio_b(smusso=True); A_,c=attrezzo('lima'); P=Schegge(34,lambda t:(1.75,.9,.5),14,74,(.006,.018),3,-8.8,((.62,.63,.65),(.75,.76,.78)),'truciolo',(0,16))
    def anim(f):
        v=1-sm(fra(f,2,14))+sm(fra(f,74,88)); t=fra(min(72,max(14,f)),14,72); a=math.radians(-35+85*t); s=2.6*math.sin((f-14)*.50)*(14<=f<=72); n=Vector((.62,.78*math.cos(a),.78*math.sin(a))); p=Vector((1.70,1.02*math.cos(a),1.02*math.sin(a)))+n*.02; w=Vector((0,-math.sin(a),math.cos(a))); X=Vector((-.80,-.10,-.45)); Y=n.normalized(); X=(X-Y*X.dot(Y)).normalized(); Z=X.cross(Y); M=Matrix((X,Y,Z)).transposed().to_4x4(); M.translation=p+X*(s*.8-1.0)+Vector((4*v,6*v,3*v)); c.matrix_basis=W0@M; [setattr(o,'hide_render',f>40) for o in G]; [setattr(o,'hide_render',f<=40) for o in S]; P.metti(f)
    return dict(n=92,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.lima')+G+S+P.oggetti,mar=.03)
@ripresa
def b10_appoggia():
    banco_b(B10_L,True,-9.); tubo_liscio_b(smusso=True); (Q,c),(H,l)=filiera10()
    def anim(f): e=1-sm(fra(f,3,28)); t=sm(fra(f,30,60)); x=XF0+.25*(1-t)+11*e; g=40-80*t; posa10(c,x,g,(0,2.5*e,3*e)); posa10(l,x,g,(0,2.5*e,3*e))
    return dict(n=70,anim=anim,camp=8,lastra=52,mobili=Q+H,mar=.03)
@ripresa
def b10_gira():
    banco_b(B10_L,True,-9.); tubo_liscio_b(smusso=True); (Q,c),(H,l)=filiera10(); O=Oliatore(); G=Gocce((26,52,78,104,130),.11,h=1.5); P=Schegge(70,lambda t:(1.3,-1.1,1.1),24,150,(.015,.06),3,-8.8,((.55,.56,.58),(.70,.71,.73),(.42,.40,.36)),'truciolo',(0,14)); B=(20,46,72,98,124)
    def anim(f):
        v=sum(sm(fra(f,a,a+16)) for a in B); r=sum(sm(fra(f,a,a+16))-(sm(fra(f,a+16,a+26)) if a!=B[-1] else 0) for a in B); x=XF0+(XF1-XF0)*v/5; posa10(c,x,-40-80*v); posa10(l,x,40-80*r); q=1-sm(fra(f,2,16))+sm(fra(f,142,156)); p=(x+2.6,5.7+3*q,.9+3*q); O.posa(p,(-.78,-.52,-.34)); G.h=p[1]-5.1 if False else .45; G.metti(f,(p[0],p[1],p[2])); P.metti(f)
    return dict(n=160,anim=anim,camp=8,lastra=52,mobili=Q+H+O.oggetti+G.oggetti+P.oggetti,mar=.03)
@ripresa
def b10_togli():
    banco_b(B10_L,True,-9.); tubo_filettato_b(); (Q,c),(H,l)=filiera10()
    def anim(f): t=sm(fra(f,8,52)); e=sm(fra(f,52,74)); x=XF1+(XF0+.3-XF1)*t+13*e; g=-40+420*t; posa10(c,x,g,(0,3*e,4*e)); posa10(l,x,g,(0,3*e,4*e))
    return dict(n=80,anim=anim,camp=8,lastra=52,mobili=Q+H,mar=.03)
@ripresa
def b10_spazzola():
    banco_b(B_V,True,-9.); tubo_filettato_b(); A_,c=attrezzo('spazzola_ferro'); rg=np.random.default_rng(5); m,_=mat('tru10',c=(.50,.51,.53),m=1.,r=.25); T=[]
    for i in range(40): a=rg.uniform(-1.2,1.3); x=rg.uniform(.05,1.7); L=[(x+.05*math.sin(q*2+i),(1.03+.03*q)*math.cos(a+.10*q),(1.03+.03*q)*math.sin(a+.10*q)) for q in np.linspace(0,1.6,7)]; o=tubo([v3(*p) for p in L],.0022,5,m,'truciolo'); o['nome']='truciolo'; T.append((o,a))
    T.sort(key=lambda q: q[1])
    def anim(f):
        v=1-sm(fra(f,2,14))+sm(fra(f,62,76)); w=math.sin((f-14)*.7)*.55*(1 if 14<f<62 else 0); t=fra(min(60,max(14,f)),14,60); b=-.80+.95*t; c.matrix_basis=W0@Matrix.Translation((.9+w+4*v,1.12*math.cos(b)+6*v,1.12*math.sin(b)+4*v))@Matrix.Rotation(b,4,'X')@Matrix.Rotation(math.radians(90),4,'Y'); [setattr(o,'hide_render',i<t*1.15*len(T)) for i,(o,a) in enumerate(T)]
    return dict(n=80,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.spazzola_ferro')+[o for o,_ in T],mar=.03)
@ripresa
def b10_misura():
    banco_b(((1.6,8.5,17.5),(1.3,-.75,0),56,9,(1,.2,1)),True,-9.); tubo_filettato_b(); O,E=metro_v(20); E.matrix_world=Matrix.Translation(v3(.12,-1.95,1.05))@Matrix.Rotation(math.radians(-34),4,'X'); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b10_prova():
    banco_b(B_M,True,-9.); tubo_filettato_b(); V=Valvola_b()
    def anim(f):
        if f<28: e=1-sm(fra(f,2,26)); V.posa(1.76+11*e,0,2.5*e,3*e)
        else: filo_mano(V,f,30,88,1.76,1.08,3.5)
    return dict(n=96,anim=anim,camp=8,lastra=52,mobili=V.oggetti,mar=.03)
@ripresa
def b10_strappato(): banco_b(((2.4,6.5,14.5),(.9,-.05,0),74,9,(.9,.3,1)),True,-9.); tubo_filettato_b(True); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b10_buono(): banco_b(((2.4,6.5,14.5),(.9,-.05,0),74,9,(.9,.3,1)),True,-9.); tubo_filettato_b(); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b10_storto():
    banco_b(((3.4,10,30),(3.2,-.4,0),48,9,(1.6,0,1)),True,-9.); T=tubo_filettato_b(); V=Valvola_b(); V.posa(1.05,0); a=V.E.matrix_world.copy(); V.E.matrix_world=Matrix.Translation(v3(1.2,0,0))@Matrix.Rotation(math.radians(7.5),4,'Y')@Matrix.Translation(v3(-1.2,0,0))@a; return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b10_lungo():
    banco_b(((3.4,10,30),(3.0,-.2,0),48,9,(1.6,0,1)),True,-9.); tubo_filettato_b(); fl,_=mat('filetto_m',c=(.52,.53,.55),m=1.,r=.24); q=filetto_b('filetto_b',-.02,-1.6,1.045,fl,cono=0.); lungo_x(q); q['nome']='filetto_b'; V=Valvola_b(); V.posa(.05,40); return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
