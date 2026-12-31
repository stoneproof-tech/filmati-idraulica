
for _p in ('/home/claude/corso/lezioni/H02/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CH3=((-16,92,140),(-39.2,78,97),52,8,(-39,78,98))
def tubo_grigio(P,nome='tubo_carico',dado=False):
    gr,_=mat('tub2',c=(.42,.43,.44),r=.5); V=curva([v3(*p) for p in P],.05,.4); o=tubo(V,.080,24,gr,nome); o['nome']=nome; O=[o]
    if dado:
        d=(V[-1]-V[-4]).normalized(); g,Q=dado2(); g.matrix_world=Matrix.Translation(V[-1]+d*.02)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Translation((0,0,-.02)); O+=Q
    return O
def dietro3(cam=CH3,via=()): Z=lavanderia(cam,via=via); [Z.libera(i) for i in ('lav.dado','lav.filtrino')]; torcia_luce((cam[0][0]+8,cam[0][1]+10,cam[0][2]+10),cam[1],30); return Z
@ripresa
def h03_dietro(): lavanderia(((30,112,206),(-10,52,60),38,9,(-20,60,80))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h03_dado():
    Z=dietro3(via=('tubo_carico',)); L=[(-38.9,78,98.0),(-38.9,77.8,103),(-36,70,110),(-29,50,109),(-22,32,104)]; T=tubo_grigio(L); C0=Vector((-38.9,78,97.9)); B=[(o,o.matrix_world.copy()) for o in T]
    def anim(f): t=min(1,max(0,fra1(f,3,36))); s=sm(fra(f,38,58)); M=Matrix.Translation((4*s,-3.6*s,1.5*t+8*s)); Z.metti('lav.dado',M@Matrix.Translation(C0)@Matrix.Rotation(t*2*math.pi*2.4,4,'Z')@Matrix.Translation(-C0)@Z.MW['lav.dado']); d=v3(4*s,-3.6*s,1.5*t+8*s); [setattr(o,'matrix_world',Matrix.Translation(d)@b) for o,b in B]
    return dict(n=64,anim=anim,camp=8,lastra=60,mobili=Z.oggetti('lav.dado')+T,mar=.03)
def secchio3(forte):
    Z=lavanderia(((44,58,176),(4,22,100),42,8,(6,24,104)),via=('tubo_carico',)); s=secchio9(6.4,.2,104,12.5,24); m=m_acqua_ch('acq_s3',.18,(.50,.72,.82)); w=cil('acqua',[(.001,0),(10.9,0)],m,64); w['nome']='acqua'; L=[(-22,60,96),(-14,64,100),(-6,58,103),(.5,46,104),(3.0,38,104)]; tubo_grigio(L,dado=True); d=np.array(L[-1])-np.array(L[-2]); d=d/np.linalg.norm(d); p=np.array(L[-1])+d*.4; J=GettiD([p],[d*(240 if forte else 45)],[.72 if forte else .26],fondo=6.,n=40,k=14,rompi=2. if forte else .8,seme=3); sp=Spruzzi(40 if forte else 10,4,(.08,.2))
    def anim(f): y=2.5+(9.5 if forte else 1.6)*fra1(min(60,max(6,f)),6,60); J.fo=y; J.posa(f,sm(fra(f,2,8)),da=2); k=(9.75+2.75*y/24.)/12.5; w.matrix_world=Matrix.Translation(v3(6.4,y,104))@Matrix.Diagonal((k,k,1,1)); sp.posa(f,(p[0]+d[0]*6,y,104),1. if f>7 else 0)
    return dict(n=66,anim=anim,camp=8,lastra=60,mobili=[J.o,w]+sp.o,mar=.03)
@ripresa
def h03_forte(): d=secchio3(True); return dict(n=66,anim=d['anim'],camp=8,lastra=60,mobili=d['mobili'],mar=.03)
@ripresa
def h03_debole(): d=secchio3(False); return dict(n=66,anim=d['anim'],camp=8,lastra=60,mobili=d['mobili'],mar=.03)
@ripresa
def h03_filtrino():
    Z=dietro3(((-20,88,128),(-39.2,78,97),56,8,(-39,78,98)),via=('tubo_carico','lav.dado')); A_,c=attrezzo('pinza_becchi'); p=Vector((-39.2,78,97.6)); E_=Esce(tuple(p),(-1,-.45),5,(1,1,7))
    def anim(f): e=1-sm(fra(f,2,18)); s=sm(fra(f,24,46)); w=sm(fra(f,48,68)); v=Vector((2*s,1*s,8*s))+Vector(E_.D)*w; c.matrix_basis=W0@Matrix.Translation(p+v+E_(e))@Matrix.Rotation(math.radians(82),4,'X'); Z.metti('lav.filtrino',Matrix.Translation(v)@Z.MW['lav.filtrino'])
    return dict(n=72,anim=anim,camp=8,lastra=60,mobili=A_.oggetti('a.pinza_becchi')+Z.oggetti('lav.filtrino'),mar=.03)
def filtrino3(x,z,sporco,ry=0.):
    bi,_=mat('fil3',c=(.82,.82,.78),r=.45,sss=.1); re_,_=mat('ret3',c=(.62,.64,.66),r=.4,m=.5); ro,_=mat('sab3',c=(.42,.14,.045),r=.95); N='filtrino_sporco' if sporco else 'filtrino_pulito'; O=[cil(N,[(1.75,0),(2.15,0),(2.2,.1),(2.2,.55),(2.1,.65),(1.75,.65)],bi,64,True),cil(N,[(1.70,.05),(1.80,.05),(1.45,2.3),(1.35,2.3)],bi,64,True),scatola(N,(0,0,-.28*K),(.30,.07,.10),bi,.02)]
    for i in range(24): t=2*math.pi*i/24; O.append(tubo([Vector((1.78*math.cos(t),1.78*math.sin(t),.1))*K,Vector((1.42*math.cos(t),1.42*math.sin(t),2.3))*K],.0045,6,re_,N))
    for k in range(9): r=(1.76-.34*k/8)*K; O.append(tubo([Vector((r*math.cos(t),r*math.sin(t),(.12+2.15*k/8)*K)) for t in np.linspace(0,2*math.pi,48)],.0045,6,re_,N))
    for i in range(-3,4): O+= [tubo([Vector((i*.4,-1.38*math.sqrt(max(.01,1-(i*.4/1.4)**2)),2.3))*K,Vector((i*.4,1.38*math.sqrt(max(.01,1-(i*.4/1.4)**2)),2.3))*K],.0045,6,re_,N),tubo([Vector((-1.38*math.sqrt(max(.01,1-(i*.4/1.4)**2)),i*.4,2.3))*K,Vector((1.38*math.sqrt(max(.01,1-(i*.4/1.4)**2)),i*.4,2.3))*K],.0045,6,re_,N)]
    if sporco: rg=np.random.default_rng(4); C=[];R=[]; [C.append((((1.72-.30*h/2.2)*rg.uniform(.78,1.03))*math.cos(t)*K,((1.72-.30*h/2.2)*rg.uniform(.78,1.03))*math.sin(t)*K,(h+.1)*K)) or R.append(rg.uniform(.06,.17)*K) for t,h in zip(rg.uniform(0,6.28,700),rg.uniform(0,2.2,700))]; O.append(palline(C,R,ro,N,7,5))
    g=gruppo_t(O,None); [o.__setitem__('nome',N) for o in O]; g.matrix_world=Matrix.Translation(v3(x,-9+2.2,z))@Matrix.Rotation(math.radians(ry),4,'Z')@Matrix.Rotation(math.radians(62),4,'X'); return g,O
@ripresa
def h03_filtri(): banco_b(((0,7,18),(0,-6.9,.6),52,10,(0,-7,1)),False); filtrino3(-3.4,.6,True,-14); filtrino3(3.4,.6,False,12); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h03_granello():
    sala_sez(((0,0,21),(0,0,0),56,11,(0,0,0)),(.055,.075,.095)); T=tinta_taglio; pl,go,re_,aq,sa=T('pla3',(.80,.80,.76)),T('gomv',(.12,.12,.13)),T('ret3t',(.40,.42,.45)),T('acq1',(.16,.42,.52)),T('sab3t',(.62,.22,.07)); W=[]
    for y0,ok in ((2.4,True),(-2.4,False)):
        P=Piano((0,y0,0),(1,0,0),(0,1,0),(0,0,-1)); polig(P,[(-7,1.0),(1.2,1.0),(1.2,1.5),(-7,1.5)],pl,0.,'valvola3'); polig(P,[(-7,-1.0),(.2,-1.0),(.2,-.45),(.9,-.45),(.9,-1.0),(7,-1.0),(7,-1.5),(-7,-1.5)],pl,0.,'valvola3'); polig(P,[(2.6,1.0),(7,1.0),(7,1.5),(2.6,1.5)],pl,0.,'valvola3'); polig(P,[(-7,-1.0),(.2,-1.0),(.2,-.45),(.55,-.45),(.55,.2),(1.2,.2),(1.2,1.0),(-7,1.0)],aq,.02,'acqua'); d=0. if ok else .42; polig(P,[(.05,-.45+d),(1.05,-.45+d*.4),(1.15,-.10+d*.6),(2.4,.75+d*.3),(2.6,1.0),(2.6,1.35),(2.2,1.35),(1.9,.95),(1.1,.35+d),(.05,-.12+d)],go,-.004,'membrana3')
        if ok: [polig(P,[(-4.6+k*.0,-1.0+k*.29),(-4.45,-1.0+k*.29),(-4.45,-.86+k*.29),(-4.6,-.86+k*.29)],re_,-.006,'filtrino_pulito') for k in range(7)]; [polig(P,[(-4.95+.3*math.sin(i*2.1)+.13*math.cos(t),-.75+.26*i+.13*math.sin(t)) for t in np.linspace(0,2*math.pi,9)[:-1]],sa,-.008,'sabbia3') for i in range(6)]
        else: polig(P,[(.42+.20*math.cos(t),-.24+.21*math.sin(t)) for t in np.linspace(0,2*math.pi,11)[:-1]],sa,-.010,'sabbia3'); W=[polig(P,[(.55,-.45),(.66,-.40),(1.1,-.42),(1.25,-1.0),(1.25+x,-1.0),(1.25+x,-.70),(1.35,-.62),(1.15,-.12),(.55,-.05)],aq,-.002,'perdita') for x in np.linspace(.2,5.7,12)]
    def anim(f): j=int(sm(fra(f,6,44))*11); [setattr(o,'hide_render',f<6 or i!=j) for i,o in enumerate(W)]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=W,mar=.03)
