
for _p in ('/home/claude/corso/lezioni/B10/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B11_V=((3.6,9.5,23.5),(.4,-.1,0),50,8,(-.2,.6,1)); B11_L=((8,15,40),(3.0,-.4,0),47,9,(0,.6,1)); XI=.04
def base11(cam=B11_V,x1=0.,mor=-10.,segno=True):
    banco_b(cam,True,mor); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); [nm(scatola('gomma',v3(mor,-.1,s*1.26),(.72,.03,.26),go,.004),'morsa') for s in (1,-1)]; T=inox_x(-26,x1); s=segno11(x1-EI-.05) if segno else None; return T,s
def segno11(x,nome='segno11'): n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); o=cil(nome,[(RI+.003,x-.035),(RI+.007,x),(RI+.003,x+.035)],n_,64); lungo_x(o); o['nome']=nome; return o
@ripresa
def b11_banco():
    base11(((9,30,56),(6.5,-4.6,2),44,10,(4,-4,3)),segno=False); T=inox_x(0,16,'tubo_inox2'); [setattr(o,'matrix_world',Matrix.Translation(v3(2.0,-7.9,10.0))@Matrix.Rotation(.08,4,'Z')@o.matrix_world) for o in T]; M=Manica11(); M.E.matrix_world=Matrix.Translation(v3(2.0,-7.6,4.6))@Matrix.Rotation(-.35,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); P=Pressa(); P.c.matrix_basis=W0@Matrix.Translation((9.5,-6.0,-2))@Matrix.Rotation(math.radians(188),4,'Y')@Matrix.Rotation(math.radians(90),4,'X'); return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
@ripresa
def b11_gomma():
    banco_b(((8.5,-2.2,11.5),(.1,-7.35,1.5),60,10,(1.0,-7.3,2.4)),False); M=Manica11(); M.E.matrix_world=Matrix.Translation(v3(0,-7.58,1.5))@Matrix.Rotation(-.55,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b11_taglia():
    base11(((5,15,29),(.8,-.4,0),48,8,(0,.6,.8)),segno=False); O=inox_x(0.,7.,'scarto11'); B=[o.matrix_world.copy() for o in O]; A_,c=attrezzo('tagliatubi')
    def anim(f):
        q=1-sm(fra(f,3,18))+sm(fra(f,86,100)); g=360*3*sm(fra(f,20,78)); c.matrix_basis=W0@Matrix.Translation((0,9*q,6*q))@Matrix.Rotation(math.radians(40)-math.radians(g),4,'X')@Matrix.Rotation(math.radians(90),4,'Z')@Matrix.Diagonal((1.12,1,1.12,1)); u=max(0,f-80)/24.; y=-min(7.85,490*u*u*.6); [setattr(o,'matrix_world',Matrix.Translation(v3(.5*min(1,u*3),y,.2*min(1,u*3)))@b) for o,b in zip(O,B)]
    return dict(n=106,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.tagliatubi')+O,mar=.03)
@ripresa
def b11_sbava():
    base11(((3.4,9,23),(2.0,-.1,0),46,8,(.5,.6,.8)),segno=False); A_,c=attrezzo('sbavatore'); S=Schegge(16,lambda t:(.05,0,.9),26,60,(.015,.04),3,-8.8,((.66,.67,.68),(.80,.81,.82)),'truciolo',(0,40))
    def anim(f): q=1-sm(fra(f,3,20))+sm(fra(f,68,82)); t=fra(min(64,max(22,f)),22,64); c.matrix_basis=W0@Matrix.Translation((6.25+6*q-.08*t,1.2*q,2.5*q))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.radians(360*2.5*t),4,'Y'); S.metti(f)
    return dict(n=88,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.sbavatore')+S.oggetti,mar=.03)
@ripresa
def b11_segna():
    base11(((2.4,11,22),(-.4,-.1,0),52,8,(-1.0,.6,1)),segno=False); s=segno11(-EI-.05); D=dima11(); D0=D.matrix_world.copy(); A_,c=attrezzo('pennarello')
    def anim(f): e=1-sm(fra(f,3,24)); e+=sm(fra(f,72,90)); D.matrix_world=Matrix.Translation(v3(7*e,1.5*e,3*e))@D0; v=1-sm(fra(f,20,34))+sm(fra(f,62,74)); t=fra(min(62,max(36,f)),36,62); a=-.5+2.3*t; c.matrix_basis=W0@asse_y((-EI-.05-4*v,1.12*math.cos(a-.8)+5*v,1.12*math.sin(a-.8)*.9+.35+6*v),(-.42,.70,.58)); s.hide_render=bool(f<56)
    return dict(n=98,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.pennarello')+[s,D],mar=.03)
@ripresa
def b11_infila():
    base11(B11_V); M=Manica11()
    def anim(f): e=1-sm(fra(f,3,22)); t=sm(fra(f,24,54)); M.posa(XI+(M.H+.15)*(1-t)+7*e,55*math.sin(t*math.pi*2.2)*(1-t*.6),1.2*e,2.5*e)
    return dict(n=64,anim=anim,camp=8,lastra=52,mobili=M.oggetti,mar=.03)
@ripresa
def b11_secondo():
    base11(B11_L); M=Manica11(); M.posa(XI); T=inox_x(.08,20,'tubo_inox2'); s=segno11(.08+EI+.05); B=[(o,o.matrix_world.copy()) for o in T+[s]]
    def anim(f): e=1-sm(fra(f,3,22)); t=sm(fra(f,24,52)); d=Matrix.Translation(v3((M.H+.15)*(1-t)+8*e,1.2*e,2.5*e)); [setattr(o,'matrix_world',d@b) for o,b in B]
    return dict(n=62,anim=anim,camp=8,lastra=52,mobili=T+[s],mar=.03)
def giunto11(pr=(False,False)): M=Manica11(); M.posa(XI); [M.pressato(k,pr[k]) for k in (0,1)]; inox_x(.08,20,'tubo_inox2'); segno11(.08+EI+.05); return M
@ripresa
def b11_pressa():
    base11(((19,13,37),(2.4,2.2,0),46,10,(.8,.6,1))); M=giunto11(); T=Pressa(); X=[XI-(M.H-.57),XI+(M.H-.57)]
    def anim(f):
        k=0 if f<66 else 1; g=f-66*k; x=X[0]+(X[1]-X[0])*sm(fra(f,60,74)); a=16*(1-sm(fra(g,18,34))+sm(fra(g,38,46))) if k==0 else 16*(1-sm(fra(g,14,30))+sm(fra(g,34,42))); q=(1-sm(fra(f,2,16)))+.22*(sm(fra(f,48,56))-sm(fra(f,74,80)))+sm(fra(f,110,124)); T.c.matrix_basis=W0@su_x_cm((x+.03*math.sin(f*2.3)*(18<g<34),18*q,3*q),76); T.apri(a); M.pressato(0,f>=33); M.pressato(1,f>=95)
    return dict(n=126,anim=anim,camp=8,lastra=52,mobili=T.oggetti+M.oggetti,mar=.03)
@ripresa
def b11_impronta():
    base11(((2.6,7.0,17.0),(.2,-.1,0),52,9,(0,.6,1))); giunto11((True,True)); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b11_arretrato():
    base11(((2.6,7.0,17.0),(-.6,-.1,0),52,9,(-1.6,.6,1)),x1=-.85); giunto11((True,True)); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b11_dentro():
    sala_sez(((-1.35,1.55,11.0),(-1.35,1.42,0),92,11,(-1.4,1.3,0))); P=Piano((0,0,0),(0,-1,0),(1,0,0),(0,0,-1)); T=tinta_taglio; m=m_inox11(); r=RI; go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); giro(P,[(r-.12,-9),(r,-9),(r,0),(r-.12,0)],0,0,0,m,T('ino11',(.42,.45,.48)),'tubo_inox',56); giro(P,[(r-.12,.08),(r,.08),(r,9),(r-.12,9)],0,0,0,m,T('ino11',(.42,.45,.48)),'tubo_inox2',56); V=[]; h=2.15; e=.10; a=h-1.25
    for pr in (0,1):
        E=[(r+.02+e,-.10),(r+.02+e,-a)]
        if pr: E+=[(r+.12,-a-.06),(r+.03,-a-.12),(r+.03,-a-.36),(r+.12,-a-.43),(r+.20,-a-.55),(r+.20,-a-.80),(r+.12,-a-.92),(r+.03,-a-.98),(r+.03,-a-1.10),(r+.13,-a-1.2),(r+.15,-a-1.25)]
        else: E+=[(r+.12,-a-.34),(r+.22,-a-.46),(r+.31,-a-.58),(r+.31,-a-.78),(r+.22,-a-.92),(r+.14,-a-1.02),(r+.14,-a-1.18),(r+.17,-a-1.25)]
        I=[(max(r+.005,x-e+.01),y) for x,y in E][::-1]; L=[giro(P,E+I,0,0,0,m,T('man11',(.66,.70,.74)),'manicotto11',56)]; w,q_=((.10,.105) if not pr else (.050,.20)); c=(r+(.115 if not pr else .055),-a-.68); L.append(giro(P,[(c[0]+w*math.cos(t),c[1]+q_*math.sin(t)) for t in np.linspace(0,2*math.pi,20)[:-1]],0,0,0,go,T('gom3',(.62,.10,.06)),'gomma11',48)); V.append(L)
    ga,_=mat('gan3',c=(.42,.43,.45),m=1.,r=.35); G=[(r+.16,-a-.02),(r+.05,-a-.10),(r+.05,-a-.38),(r+.14,-a-.46),(r+.225,-a-.55),(r+.225,-a-.80),(r+.14,-a-.92),(r+.05,-a-.98),(r+.05,-a-1.12),(r+.16,-a-1.22),(r+1.5,-a-1.30),(r+1.5,-a+.06)]; J=[]
    for s_ in (1,-1): o=polig(P,[(s_*x,y) for x,y in G],T('gan3',(.28,.30,.33)),-.10,'ganascia3'); J.append((o,o.matrix_world.copy(),s_))
    def anim(f): t=sm(fra(f,8,30)); u=sm(fra(f,44,58)); q=(1-t)*.62+u*.7; [setattr(o,'matrix_world',Matrix.Translation(v3(0,-s_*q,0))@b) for o,b,s_ in J]; [setattr(o,'hide_render',bool((f<30)!=(k==0))) for k in (0,1) for o in V[k]]
    return dict(n=66,anim=anim,camp=8,lastra=44,mobili=[o for o,*_ in J]+V[0]+V[1],mar=.03)
@ripresa
def b11_dimenticato():
    base11(((2.4,7.0,25),(-.6,-3.6,0),45,9,(-1,.2,1))); giunto11((False,True)); aq=acqua_m() if 'acqua_m' in globals() else mat('acq_b',c=(.75,.88,.95),r=.02)[0]; aq2,n=mat('acq_b2',c=(.62,.84,.95),r=.02); n.b.inputs['Transmission Weight'].default_value=.9; n.b.inputs['IOR'].default_value=1.333; G=Gocce((14,34,54,74),.23,aq2,'perdita',7.4); po=pozza_b(-1.7,.6,3.0); q=bmesh.new(); bmesh.ops.create_uvsphere(q,u_segments=20,v_segments=14,radius=.25*K); me=bpy.data.meshes.new('perdita'); q.to_mesh(me); q.free(); me.materials.append(aq2); [setattr(p,'use_smooth',True) for p in me.polygons]; d=bpy.data.objects.new('perdita',me); bpy.context.scene.collection.objects.link(d); d['nome']='perdita'
    def anim(f): G.metti(f,(-2.10,-1.30,.25)); g=((f+6)%20)/20.; d.location=v3(-2.10,-1.22-.12*g,.25); k=.45+.55*g; d.scale=(k,k,k*1.2); k=.75+.35*f/90.; po.scale=(k,k,1)
    return dict(n=90,anim=anim,camp=10,lastra=60,mobili=G.oggetti+[d,po],mar=.04)
@ripresa
def b11_carta():
    base11(B11_V); giunto11((True,True)); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); m=sm(fra(f,30,48)); o.location=v3(-2.3+4.6*m+7*s,.0+3*s,2.3+8*s); o.rotation_euler=(-.10,.04+.10*math.sin(f*.4)*(1-s),.06); o.scale=(.28,.28,.28)
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=[o],mar=.04)
