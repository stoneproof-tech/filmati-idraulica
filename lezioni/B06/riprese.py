
for _p in ('/home/claude/corso/lezioni/B05/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B6_V=((3.6,8.5,22),(.4,-.1,0),50,8,(0,.6,.8)); XM=0.; EN=1.48
def base6(cam=B6_V,x1=-.02,mor=-10.,pulito=True,tela=False):
    banco_b(cam,True,mor); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); [nm(scatola('gomma',v3(mor,-.1,s*1.05),(.72,.03,.22),go,.004),'morsa') for s in (1,-1)]
    m,v=m_ossido(); t,_=mat('rame_t',c=(.86,.46,.27),m=1.,r=.16); d,_=mat('rame_d',c=(.16,.065,.035),m=.6,r=.6); O=[cil('tubo_rame',[(.80,-26),(.9,-26),(.9,x1-.03),(.885,x1),(.80,x1)],m,64,True),cil('tubo_rame',[(.80,x1-.02),(.80,x1-2.2),(.001,x1-2.2)][::-1],d,40)]; lungo_x(O); [nm(o,'tubo_rame') for o in O]; v.outputs[0].default_value=(-3.0 if pulito else 99)*K; return O,v
def secondo6(x0=.02,L=20.,nome='tubo_rame2'):
    m,v=m_ossido('rame_o2'); d,_=mat('rame_d',c=(.16,.065,.035),m=.6,r=.6); O=[cil(nome,[(.80,x0),(.885,x0),(.9,x0+.03),(.9,x0+L),(.80,x0+L)],m,64,True),cil(nome,[(.80,x0),(.80,x0+2.2),(.001,x0+2.2)],d,40)]; lungo_x(O); [nm(o,nome) for o in O]; v.outputs[0].default_value=-9*K; return O,v
def nomi_m(o): return ' '.join(q.material.name for q in o.material_slots if q.material)
def telo6():
    m,n=mat('telo6',c=(.70,.68,.62),r=.92); g=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexChecker',{'Vector':g.outputs['Object'],'Scale':46.0}); b=n('ShaderNodeBump',{'Height':w.outputs[1],'Strength':.35,'Distance':.02}); n.su('Normal',b.outputs[0]); X=np.linspace(-14,24,60); P=[]
    prof=[(-8.85,9.0),(-8.85,3.0),(-8.8,-3.0),(-8.6,-7.0),(-7.6,-9.2),(-5.5,-10.2),(-2.0,-10.6),(3.0,-10.9),(9.0,-11.2)]; V=[];F=[]
    for i,x in enumerate(X):
        for j,(y,z) in enumerate(prof): V.append(v3(x,y+.06*math.sin(x*.9+j)*(j<4)+.10*(j<4),z+.35*math.sin(x*.55+j*.3)*(j>3)))
    k=len(prof)
    for i in range(len(X)-1):
        for j in range(k-1): a=i*k+j; F.append((a,a+k,a+k+1,a+1))
    o=oggetto('telo6',V,F,m); o['nome']='telo6'; [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
def vaso6(x,z):
    g,_=mat('vaso6',c=(.80,.80,.78),r=.35,coat=.3); r_,_=mat('vaso6r',c=(.70,.25,.02),r=.35,coat=.3); V=[cil('disossidante6',[(.001,0),(2.2,0),(2.3,.1),(2.3,3.0),(2.2,3.1),(.001,3.1)],g,48),cil('disossidante6',[(2.32,.6),(2.32,2.3)],r_,48),cil('disossidante6',[(.001,4.2),(2.4,4.2),(2.45,4.1),(2.45,3.1),(.001,3.1)][::-1],r_,48)]; [setattr(o,'matrix_world',Matrix.Translation(v3(x,-9,z))) for o in V]; return V
@ripresa
def b06_banco():
    base6(((8,30,56),(6.6,-5.0,0),44,10,(3,-4,3)),pulito=False,mor=-10.); O,_=secondo6(0,15); [setattr(o,'matrix_world',Matrix.Translation(v3(0,-8.05,10.5))@Matrix.Rotation(.10,4,'Z')@o.matrix_world) for o in O]; M=Manica6(); M.E.matrix_world=Matrix.Translation(v3(.5,-7.9,4.4))@Matrix.Rotation(-.5,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); A_,c=attrezzo('cannello'); cannello_banco(A_,c,30.,-9.,6.)
    B_,f=attrezzo('filo_stagno'); f.matrix_basis=W0@Matrix.Translation((21.0,-8.7,8.0))@Matrix.Rotation(math.radians(20),4,'Y')@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Translation((-4,-18,0)); vaso6(7.0,3.0); return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
@ripresa
def b06_taglia():
    base6(((5,15,29),(.8,-.4,0),48,8,(0,.6,.8)),pulito=False); O,v=secondo6(0.,7.,'scarto6'); v.outputs[0].default_value=99.; B=[o.matrix_world.copy() for o in O]; A_,c=attrezzo('tagliatubi'); T=MiniTaglia() if False else None
    def anim(f):
        q=1-sm(fra(f,3,18))+sm(fra(f,86,100)); g=360*3*sm(fra(f,20,78)); c.matrix_basis=W0@Matrix.Translation((0,9*q,6*q))@Matrix.Rotation(math.radians(40)-math.radians(g),4,'X')@Matrix.Rotation(math.radians(90),4,'Z'); u=max(0,f-80)/24.; y=-min(8.05,490*u*u*.6); [setattr(o,'matrix_world',Matrix.Translation(v3(.5*min(1,u*3),y,.2*min(1,u*3)))@b) for o,b in zip(O,B)]
    return dict(n=106,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.tagliatubi')+O,mar=.03)
@ripresa
def b06_sbava():
    base6(((3.4,9,23),(2.0,-.1,0),46,8,(.5,.6,.8)),pulito=False); A_,c=attrezzo('sbavatore'); S=Schegge(16,lambda t:(.05,0,.8),26,60,(.02,.05),3,-8.8,((.80,.40,.22),(.70,.32,.17)),'truciolo',(0,40))
    def anim(f): q=1-sm(fra(f,3,20))+sm(fra(f,68,82)); t=fra(min(64,max(22,f)),22,64); c.matrix_basis=W0@Matrix.Translation((6.62+6*q-.10*t,1.2*q,2.5*q))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.radians(360*2.5*t),4,'Y'); S.metti(f)
    return dict(n=88,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.sbavatore')+S.oggetti,mar=.03)
@ripresa
def b06_lucida():
    O,v=base6(((3.2,8.5,20),(-.4,-.1,0),50,8,(-1,.6,.8)),pulito=False); m,n=mat('tela6',c=(.30,.10,.05),r=.95); m2,n2=mat('tela6b',c=(.30,.17,.09),r=.95); t=n('ShaderNodeTexNoise',{'Scale':300.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.6,'Distance':.004}); n.su('Normal',b.outputs[0]); t2=n2('ShaderNodeTexNoise',{'Scale':420.0,'Detail':2.0}); b2=n2('ShaderNodeBump',{'Height':t2.outputs[0],'Strength':.7,'Distance':.004}); n2.su('Normal',b2.outputs[0]); q2=n2('ShaderNodeValToRGB',{0:t2.outputs[0]}); e2=q2.color_ramp.elements; e2[0].position=.35; e2[0].color=(.16,.075,.04,1); e2[1].position=.7; e2[1].color=(.42,.25,.14,1); n2.su('Base Color',q2.outputs[0]); P=[(.94*math.cos(a),.94*math.sin(a)) for a in np.linspace(math.radians(-62),math.radians(242),40)]; a0,a1=P[0],P[-1]; P=[(a0[0]*1.0+.45,a0[1]-3.4)]+[(a0[0]*1.0+.15,a0[1]-.5)]+P+[(a1[0]*1.0-.15,a1[1]-.5),(a1[0]*1.0-.45,a1[1]-3.4)]
    V=[];F=[]; k=len(P)
    for w in (-1.25,1.25): V+=[v3(w,y,x) for x,y in P]
    F=[(i,i+1,i+1+k,i+k) for i in range(k-1)]; T=oggetto('tela_abrasiva',V,F,m2); s=T.modifiers.new('s','SOLIDIFY'); s.thickness=.006; s.offset=0; T['nome']='tela_abrasiva'; [setattr(p,'use_smooth',True) for p in T.data.polygons]
    def anim(f):
        q=1-sm(fra(f,3,18))+sm(fra(f,78,94)); t=fra(min(74,max(20,f)),20,74); x=-1.35-.55*t*0-.9*math.sin(t*math.pi*1.5)*.6; a=.34*math.sin(max(0,min(74,f)-20)*.62)*(f>=20); T.matrix_world=Matrix.Translation(v3(x+1.5*q,7*q,3*q))@Matrix.Rotation(a,4,'X'); v.outputs[0].default_value=(.6-3.7*sm(fra(f,22,70)))*K
    return dict(n=100,anim=anim,camp=8,lastra=52,mobili=[T]+O,mar=.03)
@ripresa
def b06_scovolino():
    banco_b(((5.5,1.2,20),(3.2,-6.2,1),48,8,(1,-6,2)),False); M=Manica6(); mo,_=mat('leg6',c=(.55,.38,.20),r=.6); A_,c=attrezzo('scovolino'); M.posa(.6,0,-6.4,1.5); L=scatola('zocc6',v3(.6,-8.2,1.5),(.26,.16,.24),mo,.01); L['nome']='banco'
    def anim(f): e=1-sm(fra(f,3,22)); t=max(0,f-24); q=.8*math.sin(t*.32)*(f>=24)*(1-sm(fra(f,58,66))); x=-1.6+q+9*e+7*sm(fra(f,62,78)); c.matrix_basis=W0@Matrix.Translation((x,-6.4,1.5))@Matrix.Rotation(math.radians(-90),4,'Z')@Matrix.Rotation(t*.5,4,'Y')@Matrix.Diagonal((.44,1,.44,1)); 
    return dict(n=82,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.scovolino'),mar=.03)
def unto6(x0=-1.5,x1=-.05): return Flusso6(x0,x1)
@ripresa
def b06_flussa():
    base6(((3.4,8.5,20),(-.1,-.1,0),50,8,(-.6,.6,.8))); A_,c=attrezzo('pennello'); F_=[Flusso6(-1.5+.0,-1.5+.30*k) for k in range(1,6)]; [setattr(o,'hide_render',True) for q in F_ for o in q.oggetti]
    def anim(f):
        q=1-sm(fra(f,3,20))+sm(fra(f,66,82)); t=fra(min(62,max(22,f)),22,62); x=-1.3+1.2*t; a=math.sin(t*18)*.9; c.matrix_basis=W0@Matrix.Translation((x+3*q,1.0*math.cos(a)+7*q,1.0*math.sin(a)*.6+.35+3*q))@Matrix.Rotation(math.radians(24)+a*.25,4,'X')@Matrix.Rotation(math.radians(-14),4,'Z')@Matrix.Diagonal((.38,.6,.6,1)); j=int(min(4,t*5)) if f>=22 else -1; [setattr(F_[i].v,'hide_render',i!=j) for i in range(5)]
    return dict(n=86,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.pennello')+[q.v for q in F_],mar=.03)
@ripresa
def b06_infila():
    base6(B6_V); U=unto6(); M=Manica6()
    def anim(f): e=1-sm(fra(f,3,22)); t=sm(fra(f,24,52)); M.posa(XM+1.62*(1-t)+7*e,50*math.sin(t*math.pi*2.2)*(1-t*.6),1.2*e,2.5*e)
    return dict(n=62,anim=anim,camp=8,lastra=52,mobili=M.oggetti,mar=.03)
B6_L=((6.5,12,30),(2.2,-.2,0),48,8,(.5,.6,.8))
@ripresa
def b06_secondo():
    base6(B6_L); M=Manica6(); M.posa(XM); O,_=secondo6(); B=[o.matrix_world.copy() for o in O]; U=Flusso6(.05,1.5); Bu=[o.matrix_world.copy() for o in U.oggetti]; U.metti(0,0.)
    def anim(f): e=1-sm(fra(f,3,22)); t=sm(fra(f,24,50)); d=Matrix.Translation(v3(1.62*(1-t)+8*e,1.2*e,2.5*e)); [setattr(o,'matrix_world',d@b) for o,b in zip(O,B)]; U.v.matrix_world=d@Bu[0]
    return dict(n=60,anim=anim,camp=8,lastra=52,mobili=O+[U.v],mar=.03)
def giunto6(cam=B6_V,telo=True,flusso=True):
    O,v=base6(cam); M=Manica6(); M.posa(XM); Q,_=secondo6(); T=telo6() if telo else None; U=[Flusso6(-1.92,-1.55),Flusso6(1.55,1.92)] if flusso else []; return M,U
@ripresa
def b06_scalda():
    M,U=giunto6(((4.6,7.0,26),(.6,-1.7,0),45,8,(0,.6,.8))); A_,c=attrezzo('cannello'); FI=Fiamma6(6.0); [setattr(o,'hide_render',True) for o in A_.oggetti('a.cannello') if 'fiamma' in nomi_m(o)]
    def anim(f):
        q=1-sm(fra(f,3,22)); a=.55*math.sin(f*.13); b=.35*math.sin(f*.29+1); p=(1.6+1.5*a+6*q,-4.6+.3*b-3*q,4.6+4*q); d=(-1.2+.1*a-.0*q,4.3,-4.2-.4*b); cannello_x(c,p,d); FI.posa(p,d,f); [u.metti(f,sm(fra(f,34,60))) for u in U]
    return dict(n=92,anim=anim,camp=12,lastra=60,mobili=A_.oggetti('a.cannello')+FI.oggetti+M.oggetti+[o for u in U for o in u.oggetti],mar=.05)
@ripresa
def b06_stagno():
    M,U=giunto6(((-1.2,8.0,16.5),(-1.0,.35,0),58,8,(-1.5,.6,.8))); W=Filo6(); A6=Anello6(-1.55,sg=-1,g0=-118); [u.metti(0,0.) for u in U]
    def anim(f): q=1-sm(fra(f,3,20))+sm(fra(f,64,80)); via=1.9*sm(fra(f,26,58)); W.posa((-1.60-2*q,1.02+5*q,.42+3*q),(-.45,.72,.52)); A6.metti(sm(fra(f,28,60))); U[0].v.hide_render=bool(f>44)
    return dict(n=86,anim=anim,camp=12,lastra=60,mobili=W.oggetti+A6.oggetti+[U[0].v],mar=.03)
def finito6(cam,telo=False):
    M,_=giunto6(cam,telo,False); a=Anello6(-1.55,sg=-1); a.metti(1.); b=Anello6(1.55,sg=1); b.metti(1.); return M,a,b
@ripresa
def b06_finito():
    finito6(((2.2,6.4,15.5),(.2,0,0),54,9,(0,.6,.9))); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b06_goccia():
    giunto6(((2.2,6.4,15.5),(.2,0,0),54,9,(0,.6,.9)),False,False); m,_=mat('stagno_g',c=(.60,.61,.62),m=1.,r=.30); rg=np.random.default_rng(4)
    for x,a,r in ((-1.78,.55,.29),(-1.98,.12,.17),(1.76,.75,.24),(-1.70,1.05,.15)): q=bmesh.new(); bmesh.ops.create_uvsphere(q,u_segments=24,v_segments=16,radius=r*K); me=bpy.data.meshes.new('goccia6'); q.to_mesh(me); q.free(); me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new('goccia6',me); bpy.context.scene.collection.objects.link(o); o.location=v3(x,(.9+r*.45)*math.sin(a),(.9+r*.45)*math.cos(a)); o.scale=(1,1,1.1); o['nome']='goccia6'
    return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
def sez6(cam):
    sala_sez(cam,(.16,.18,.21)); P=Piano((0,0,0),(0,-1,0),(1,0,0),(0,0,-1)); T=tinta_taglio; rm=T('ram6',(.72,.34,.18)); rc=T('ram6b',(.90,.50,.30)); ra=m_rame(False); giro(P,[(.80,-7),(.90,-7),(.90,-.05),(.80,-.05)],0,0,0,ra,rm,'tubo_rame',56); giro(P,[(.80,.05),(.90,.05),(.90,7),(.80,7)],0,0,0,ra,rm,'tubo_rame2',56); giro(P,[(.975,-1.55),(1.10,-1.55),(1.10,-.14),(1.04,0),(1.10,.14),(1.10,1.55),(.975,1.55),(.975,.10),(.86,0),(.975,-.10)],0,0,0,ra,rc,'manicotto6',56); return P,T
@ripresa
def b06_dentro():
    P,T=sez6(((-.85,1.12,8.6),(-.85,1.06,0),88,11,(-.7,1,0))); st=T('sta6',(.86,.92,1.)); N_=16; S=[]
    for i in range(1,N_+1): x=-1.60+1.50*i/N_; S.append([polig(P,[(s_*.902,-1.74),(s_*.96,-1.70),(s_*1.06,-1.59),(s_*1.075,-1.55),(s_*.973,-1.55),(s_*.973,x),(s_*.902,x+.03)],st,-.015,'stagno6') for s_ in (1,-1)])
    W=[polig(P,[(-1.02-1.6*t0,-1.72-1.1*t0) for t0 in (0,1)]+[(-1.02-1.6*t0+.09,-1.72-1.1*t0-.13) for t0 in (1,0)],st,-.02,'stagno6')]; M0=W[0].matrix_world.copy()
    def anim(f): k=int(round(N_*sm(fra(f,18,56)))); [setattr(o,'hide_render',i+1!=k) for i,q in enumerate(S) for o in q]; e=1-sm(fra(f,3,16)); W[0].matrix_world=Matrix.Translation(v3(-1.0*e,1.45*e,0))@M0
    return dict(n=64,anim=anim,camp=8,lastra=44,mobili=[o for q in S for o in q]+W,mar=.03)
@ripresa
def b06_vuoto():
    P,T=sez6(((-.85,1.12,8.6),(-.85,1.06,0),88,11,(-.7,1,0))); st=T('sta6',(.86,.92,1.)); [polig(P,[(s_*(.90+.17*math.sin(t)),-1.70+.17*math.cos(t)) for t in np.linspace(0,math.pi,18)],st,-.015,'goccia6') for s_ in (-1,)]; return dict(n=1,anim=lambda f:None,camp=14,lastra=72)
@ripresa
def b06_pulisci():
    M,a,b=finito6(B6_V); m,n=mat('panno6',c=(.10,.30,.42),r=.9); V=[];F=[]; k=26; h=20
    U=[]; ve,_=mat('ossv6',c=(.10,.42,.30),r=.7); R=[cil('disossidante6',[(.905,-1.95),(.915,-1.8),(.905,-1.68)],ve,48),cil('disossidante6',[(.905,1.68),(.914,1.85),(.905,2.0)],ve,48)]; lungo_x(R); [nm(o,'disossidante6') for o in R]; t=n('ShaderNodeTexNoise',{'Scale':40.0,'Detail':3.0}); bb=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.02}); n.su('Normal',bb.outputs[0])
    for i in range(k):
        x=-1.5+3.0*i/(k-1)
        for j in range(h): g=math.radians(-150+300*j/(h-1)); r=1.16+.05*math.sin(i*1.3+j*.9)+.04*math.sin(j*2.1); V.append(v3(x+.05*math.sin(j*1.1),r*math.cos(g),r*math.sin(g)) if abs(math.degrees(g))<=128 else v3(x+.10*math.sin(j),r*math.cos(g)-1.4,r*math.sin(g)*1.25))
    F=[(i*h+j,(i+1)*h+j,(i+1)*h+j+1,i*h+j+1) for i in range(k-1) for j in range(h-1)]; T=oggetto('panno',V,F,m); s=T.modifiers.new('s','SOLIDIFY'); s.thickness=.02; T['nome']='panno'; [setattr(p,'use_smooth',True) for p in T.data.polygons]
    def anim(f): q=1-sm(fra(f,3,18))+sm(fra(f,66,82)); t=fra(min(64,max(20,f)),20,64); T.matrix_world=Matrix.Translation(v3(-1.9*math.cos(t*math.pi*3)+2*q,8*q,3*q))@Matrix.Rotation(.3*math.sin(t*12),4,'X'); [setattr(o,'hide_render',bool(f>(34 if i==0 else 46))) for i,o in enumerate(R)]
    return dict(n=88,anim=anim,camp=8,lastra=52,mobili=[T]+R,mar=.03)
@ripresa
def b06_mezzora():
    finito6(((3,11,34),(3.2,-1.6,1),44,9,(1,0,2)),True); C=Orologio(9.4,-1.6,2.5,6.,8.)
    def anim(f): C.ore(16+.5*sm(fra(f,8,44)))
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=C.h,mar=.03)
