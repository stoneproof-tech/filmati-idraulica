
for _p in ('/home/claude/corso/lezioni/B12/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B13_V=((5.4,13,33),(1.2,.2,0),46,8,(0,.8,2)); XC=-(BV-.05)
def base13(cam=B13_V,x1=0.,mor=-14.,opaco=0.,segni=True,tubo_=True):
    banco_b(cam,True,mor); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); [nm(scatola('gomma',v3(mor,-.1,s*2.16),(.72,.03,.26),go,.004),'morsa') for s in (1,-1)]; T,v=tubo13(-30,x1,opaco=True) if tubo_ else ([],None)
    if v: v.outputs[0].default_value=opaco*K
    return T,v,(segni13() if segni else [])
def segni13(k=1.): s=riga12(XC-.05,'segno13'); return [s,linea13(XC-1.5,XC-.05)]
def linea13(x0,x1,r=RS+.008,g=52.): n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); o=scatola('segno13',(0,0,0),((x1-x0)*K,.012,.0016),n_,.0004); o['nome']='segno13'; o.matrix_world=Matrix.Rotation(math.radians(g),4,'X')@Matrix.Translation(((x0+x1)/2*K,0,r*K)); return o
def linea_c(C):
    o=linea13(.0,1.3,RS+.247); w=o.matrix_world.copy(); o.parent=C.E; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=w; return o
@ripresa
def b13_banco():
    base13(((8,28,54),(4.6,-3.6,0),43,10,(4,-4,3)),opaco=99,segni=False); C=Curva13(); C.E.matrix_world=Matrix.Translation(v3(1.0,-6.7,6.5))@Matrix.Rotation(-.35,4,'Z')@Matrix.Rotation(math.radians(82),4,'X'); barattolo13(13.0,-2.0); barattolo13(20.5,-4.5,nome='detergente13',testo='PULITORE',c=(.55,.05,.03),k=.86); return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
@ripresa
def b13_secco():
    base13(((-.2,14,32),(-.6,.3,0),46,8,(-2.7,1,2)),opaco=99,segni=False); C=Curva13(); S=segni13(); L=linea_c(C); A_,c=attrezzo('pennarello')
    def anim(f):
        e=1-sm(fra(f,3,22)); t=sm(fra(f,20,42)); x=(.5)*(1-t)+XC*t+9*e; C.posa(x,1.3*e,3*e,0); v=1-sm(fra(f,40,54))+sm(fra(f,96,110)); q=fra(min(72,max(54,f)),54,72); a=-.5+2.3*q; z=fra(min(94,max(76,f)),76,94)
        if f<74: p=(XC-.07,2.03*math.cos(a-.8),2.03*math.sin(a-.8)*.9+.45)
        else: g=math.radians(52); r=RS+.05+.24*(z>.52); p=(XC-1.5+2.8*z,r*math.sin(g)*1.0,r*math.cos(g)*1.0)
        c.matrix_basis=W0@asse_y((p[0]-4*v,p[1]+5*v,p[2]+7*v),(-.42,.70,.58)); S[0].hide_render=f<66; S[1].hide_render=f<84; L.hide_render=f<92
    return dict(n=116,anim=anim,camp=8,lastra=52,mobili=C.oggetti+[L]+S+A_.oggetti('a.pennarello'),mar=.03)
@ripresa
def b13_carteggia():
    O,v,_s=base13(((3.8,12,29),(-1.0,-.4,0),47,8,(-1.4,.9,1.8)),opaco=99,segni=True); m2,n2=mat('tela6b',c=(.30,.17,.09),r=.95); t2=n2('ShaderNodeTexNoise',{'Scale':420.0,'Detail':2.0}); b2=n2('ShaderNodeBump',{'Height':t2.outputs[0],'Strength':.7,'Distance':.004}); n2.su('Normal',b2.outputs[0]); q2=n2('ShaderNodeValToRGB',{0:t2.outputs[0]}); e2=q2.color_ramp.elements; e2[0].position=.35; e2[0].color=(.16,.075,.04,1); e2[1].position=.7; e2[1].color=(.42,.25,.14,1); n2.su('Base Color',q2.outputs[0]); r=RS+.05; P=[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(math.radians(-62),math.radians(242),40)]; a0,a1=P[0],P[-1]; P=[(a0[0]+.6,a0[1]-4.0),(a0[0]+.2,a0[1]-.7)]+P+[(a1[0]-.2,a1[1]-.7),(a1[0]-.6,a1[1]-4.0)]; V=[]; k=len(P)
    for w in (-1.35,1.35): V+=[v3(w,y,x) for x,y in P]
    T=oggetto('tela_abrasiva',V,[(i,i+1,i+1+k,i+k) for i in range(k-1)],m2); s=T.modifiers.new('s','SOLIDIFY'); s.thickness=.006; s.offset=0; T['nome']='tela_abrasiva'; [setattr(p,'use_smooth',True) for p in T.data.polygons]
    def anim(f): q=1-sm(fra(f,3,18))+sm(fra(f,78,94)); t=fra(min(74,max(20,f)),20,74); x=-1.35-.45*math.sin(t*math.pi*5); a=.34*math.sin(max(0,min(74,f)-20)*.62)*(f>=20); T.matrix_world=Matrix.Translation(v3(x+1.5*q,8*q,3*q))@Matrix.Rotation(a,4,'X'); v.outputs[0].default_value=(.6-3.3*sm(fra(f,22,68)))*K
    return dict(n=100,anim=anim,camp=8,lastra=52,mobili=[T]+O,mar=.03)
def panno13(c=(.72,.72,.70),R=RS+.16):
    m,n=mat('panno8',c=c,r=.9); V=[];F=[]; k=22; h=20
    for i in range(k):
        x=-1.4+2.8*i/(k-1)
        for j in range(h): g=math.radians(-150+300*j/(h-1)); r=R+.05*math.sin(i*1.3+j*.9)+.04*math.sin(j*2.1); q=abs(math.degrees(g))>128; V.append(v3(x+(.10 if q else .05)*math.sin(j*1.1),r*math.cos(g)-(1.8 if q else 0),r*math.sin(g)*(1.25 if q else 1)))
    F=[(i*h+j,(i+1)*h+j,(i+1)*h+j+1,i*h+j+1) for i in range(k-1) for j in range(h-1)]; T=oggetto('panno',V,F,m); s=T.modifiers.new('s','SOLIDIFY'); s.thickness=.02; T['nome']='panno'; [setattr(p,'use_smooth',True) for p in T.data.polygons]; return T
@ripresa
def b13_pulisci():
    base13(((3.8,12,29),(-1.0,-.4,0),47,8,(-1.4,.9,1.8)),opaco=XC); T=panno13()
    def anim(f): q=1-sm(fra(f,3,18))+sm(fra(f,62,78)); t=fra(min(60,max(20,f)),20,60); T.matrix_world=Matrix.Translation(v3(-1.5+.9*math.sin(t*math.pi*3)+3*q,9*q,3*q))@Matrix.Rotation(.35*math.sin(t*13),4,'X')
    return dict(n=84,anim=anim,camp=8,lastra=52,mobili=[T],mar=.03)
def m_colla13():
    m,n=mat('colla13m',c=(.62,.80,.90),r=.04,coat=1.); n.b.inputs['Alpha'].default_value=.50; return m
def velo13(x0,x1,sp=.03,seme=1,g0=0.,g1=360.):
    rg=np.random.default_rng(seme); y=np.linspace(x0,x1,20); A=np.linspace(math.radians(g0),math.radians(g1),90); p=rg.uniform(0,6.28,4); V=[];F=[]
    for v in y:
        for a in A: b=min(1,(v-x0)/.12,(x1-v)/.12); r=RS+.006+max(0,b)*sp*(1+.35*math.sin(a*9+p[0])+.25*math.sin(a*23+p[1]+v*2)); r-=.07*max(0,(v+.14)/.14); V.append(v3(v,r*math.sin(a),r*math.cos(a)))
    k=len(A); F=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(len(y)-1) for j in range(k-1)]; o=oggetto('colla13',V,F,m_colla13()); o['nome']='colla13'; [setattr(q,'use_smooth',True) for q in o.data.polygons]; return o
@ripresa
def b13_colla():
    base13(((5.2,13,34),(1.4,-.2,0),44,8,(-.6,1,1.8)),opaco=XC); C=Curva13(); C.posa(7.2,-6.45,3.5,-62); linea_c(C); A_,c=attrezzo('pennello'); W=[velo13(XC+.12,XC+.12+.50*k) for k in range(1,6)]; [setattr(o,'hide_render',True) for o in W]
    def anim(f):
        q=1-sm(fra(f,3,18)); a_=sm(fra(f,44,60)); e=sm(fra(f,106,122)); t1=fra(min(42,max(20,f)),20,42); t2=fra(min(102,max(62,f)),62,102); w=t1*4*math.pi; p1=(7.9+.8*math.sin(t1*9),-6.45+1.5*math.cos(w),3.5+1.5*math.sin(w)); b=math.sin(t2*20)*.95; p2=(-2.3+2.1*t2,2.12*math.cos(b),2.12*math.sin(b)*.6+.5); p=[p1[i]*(1-a_)+p2[i]*a_ for i in range(3)]; up=2.5*math.sin(a_*math.pi); M1=Matrix.Rotation(math.radians(90-12*math.sin(w)),4,'Z'); d=Vector((-.86,.45,.22)) if f<52 else Vector((.18,.92,.35)); d=(Vector((-.86,.45,.22))*(1-a_)+Vector((.18,.92,.35))*a_).normalized()
        c.matrix_basis=W0@asse_y((p[0]+4*q+3*e,p[1]+up+7*q+7*e,p[2]+3*q+3*e),d)@Matrix.Diagonal((.55,.7,.7,1)); j=int(min(4,t2*5)) if f>=62 else -1; [setattr(o,'hide_render',i!=j) for i,o in enumerate(W)]
    return dict(n=126,anim=anim,camp=10,lastra=56,mobili=A_.oggetti('a.pennello')+W,mar=.03)
class Cordone13:
    def __init__(s): s.o=[]; m=m_colla13(); n=96; k=10; s.n,s.k=n,k; F=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]; s.o=oggetto('colla13',[(0,0,0)]*(n*k),F,m); s.o['nome']='colla13'; [setattr(q,'use_smooth',True) for q in s.o.data.polygons]
    def metti(s,x,k):
        a=np.repeat(np.linspace(0,2*math.pi,s.n,endpoint=False),s.k); t=np.tile(np.linspace(0,2*math.pi,s.k,endpoint=False),s.n); q=.085*max(.001,k)*(1+.18*np.sin(5*a+1)+.10*np.sin(11*a)); R=RS+.05+q*np.cos(t); X=x-.03+q*1.2*np.sin(t); P=np.stack([X,R*np.sin(a),R*np.cos(a)],-1); s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=k<.03
@ripresa
def b13_infila():
    base13(((2.2,14,37),(.8,-.3,0),44,8,(-2.7,1,2)),opaco=XC); W=velo13(XC+.12,-.02); C=Curva13(); linea_c(C); D=Cordone13(); T=Timer8(10.5,1.0,-12,.30,2)
    def anim(f): e=1-sm(fra(f,2,18)); t=sm(fra(f,18,34)); x=.6*(1-t)+XC*t+9*e; C.posa(x,1.3*e,3*e,0); D.metti(x,sm(fra(f,26,38))); T.metti(0 if f<38 else min(30,(f-38)*.75)); W.hide_render=t>.9
    return dict(n=88,anim=anim,camp=8,lastra=52,mobili=C.oggetti+[D.o,W]+T.oggetti,mar=.03)
def fatto13(cam,cordone=True):
    base13(cam,opaco=XC); C=Curva13(); C.posa(XC); linea_c(C)
    if cordone: D=Cordone13(); D.metti(XC,1.); return C,D
    return C,None
@ripresa
def b13_cordone(): fatto13(((-.6,7.5,18),(-2.4,.1,0),54,9,(-2.7,1,2))); return dict(n=1,anim=lambda f:None,camp=22,lastra=92)
@ripresa
def b13_panno():
    C,D=fatto13(((1.4,12,30),(-1.8,-.2,0),47,8,(-2.7,1,2))); T=panno13((.10,.30,.42))
    def anim(f): q=1-sm(fra(f,3,18))+sm(fra(f,58,74)); t=fra(min(56,max(20,f)),20,56); T.matrix_world=Matrix.Translation(v3(XC-1.45+3*q*0-3*q,9*q,3*q))@Matrix.Rotation(1.1*math.sin(t*9),4,'X'); D.metti(XC,1-sm(fra(f,24,50)))
    return dict(n=80,anim=anim,camp=8,lastra=52,mobili=[T,D.o],mar=.03)
@ripresa
def b13_aspetta():
    fatto13(((3.6,13,38),(3.2,.1,0),45,9,(0,.5,1)),False); C=Orologio(12.6,-1.4,3.5,6.,8.)
    def anim(f): C.ore(9+5*sm(fra(f,8,52)))
    return dict(n=62,anim=anim,camp=8,lastra=52,mobili=C.h,mar=.03)
def fetta13(vuoto):
    sala_sez(((0,0,14.5),(0,0,0),54,11,(0,0,0)),(.62,.60,.57)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; C=lambda r,a0=0.,a1=360.,n=96: [(r*math.cos(math.radians(a)),r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
    def anello(r0,r1,m,z,nome,a0=0.,a1=360.): return polig(P,C(r1,a0,a1)+C(r0,a0,a1)[::-1],m,z,nome)
    anello(1.72,2.06,T('pvt13',(.72,.70,.62)),0.,'tubo_pvc'); anello(2.22,2.62,T('pvc13t',(.86,.84,.76)),0.,'curva13'); co=T('col13',(.95,.52,.06)); anello(2.055,2.225,T('vuo13',(.045,.045,.05)),.02,'perdita'); 
    if not vuoto: anello(2.055,2.225,co,.004,'colla13'); return P,None
    anello(2.055,2.225,co,.004,'colla13',-35,215); aq=T('acq13',(.10,.50,.85)); return P,[anello(2.055,2.225,aq,.006,'perdita',215,215+110*(i+1)/8) for i in range(8)]
@ripresa
def b13_piena(): fetta13(False); return dict(n=1,anim=lambda f:None,camp=14,lastra=72)
@ripresa
def b13_canale():
    P,A=fetta13(True)
    def anim(f): j=int(min(7,fra(f,10,40)*8)) if f>=10 else -1; [setattr(o,'hide_render',i!=j) for i,o in enumerate(A)]
    return dict(n=50,anim=anim,camp=8,lastra=44,mobili=A,mar=.03)
@ripresa
def b13_carta():
    fatto13(((1.4,12,30),(-1.8,-.2,0),47,8,(-2.7,1,2)),False); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); a=.5*math.sin(max(0,f-28)*.14); o.location=v3(XC-.1+8*s,-.4-3*s+.5*a,2.7+9*s); o.rotation_euler=(.10+.4*a,.05,.06); o.scale=(.40,.40,.40)
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=[o],mar=.03)
