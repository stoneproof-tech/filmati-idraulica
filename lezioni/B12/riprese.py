
for _p in ('/home/claude/corso/lezioni/B11/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B12_V=((4.6,13,33),(.0,-.2,0),47,8,(0,.8,2)); B12_D=((8.0,10,25),(.4,-.2,0),46,8,(0,.8,2)); XB=-(PB-.02)
def base12(cam=B12_V,x1=0.,mor=-14.,smusso=True,tubo_=True):
    banco_b(cam,True,mor); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); [nm(scatola('gomma',v3(mor,-.1,s*2.16),(.72,.03,.26),go,.004),'morsa') for s in (1,-1)]; return tubo12(-30,x1,smusso=smusso) if tubo_ else []
@ripresa
def b12_banco():
    base12(((8,30,56),(5.0,-4.4,0),43,10,(4,-4,3)),smusso=False); B=Bicchiere12(17); B.E.matrix_world=Matrix.Translation(v3(1.0,-6.45,8.5))@Matrix.Rotation(.10,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); A_,c=attrezzo('seghetto'); c.matrix_basis=W0@Matrix.Translation((21,-7.9,-9.5))@Matrix.Rotation(math.radians(8),4,'Y')@Matrix.Rotation(math.radians(88),4,'X'); return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
@ripresa
def b12_taglia():
    base12(((15,17,29),(.4,-.4,0),46,8,(0,.8,2)),mor=-10.,smusso=False); T=tubo12(.02,7.5,'scarto12'); B=[o.matrix_world.copy() for o in T]; bi,_=mat('foglio12',c=(.88,.88,.86),r=.7); F=cil('foglio12',[(RS+.012,-4.2),(RS+.03,-4.2),(RS+.03,-.10),(RS+.012,-.10)],bi,72,True); lungo_x(F); F['nome']='foglio12'; ne,_=mat('solco12',c=(.02,.02,.022),r=.8); A_,c=attrezzo('seghetto'); G=[scatola('solco12',(0,0,0),(.012,.46*K*10*.1,.40),ne,.001)]; G[0]['nome']='solco12'; S=Schegge(50,lambda t:(.05,-1.0,1.6),16,74,(.012,.035),3,-8.8,((.40,.41,.43),(.52,.53,.55)),'truciolo',(0,16))
    def anim(f):
        v=1-sm(fra(f,2,14))+sm(fra(f,80,94)); t=fra(min(76,max(14,f)),14,76); s=3.0*math.sin((f-14)*.52)*(1 if 14<f<76 else 0); y=2.02-4.05*t; c.matrix_basis=W0@Matrix.Translation((.02,y+8*v,3.5+s+3*v))@Matrix.Rotation(math.radians(90),4,'Y'); G[0].location=v3(.02,(2.02+y)/2,0); G[0].scale=(1,1,max(.01,(2.02-y)/4.0)); G[0].hide_render=t<.02 or f>77; u=max(0,f-77)/24.; yy=-min(6.95,490*u*u*.6); [setattr(o,'matrix_world',Matrix.Translation(v3(.6*min(1,u*2.5),yy,.2*min(1,u*2.5)))@b) for o,b in zip(T,B)]; S.metti(f)
    return dict(n=100,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.seghetto')+T+G+S.oggetti,mar=.03)
@ripresa
def b12_smussa():
    banco_b(((5.4,14,29),(2.0,.4,0),46,8,(0,1.2,1.4)),True,-14.); G=tubo12(-30,0.); S=tubo12(-30,0.,smusso=True); A_,c=attrezzo('lima'); P=Schegge(44,lambda t:(-.1,1.7,1.0),14,74,(.012,.035),3,-8.8,((.40,.41,.43),(.55,.56,.58)),'truciolo',(0,16))
    def anim(f):
        v=1-sm(fra(f,2,14))+sm(fra(f,74,88)); t=fra(min(72,max(14,f)),14,72); a=math.radians(-35+90*t); s=2.6*math.sin((f-14)*.50)*(14<=f<=72); n=Vector((.40,.92*math.cos(a),.92*math.sin(a))); p=Vector((-.10,1.96*math.cos(a),1.96*math.sin(a)))+n*.02; X=Vector((-.80,-.10,-.45)); Y=n.normalized(); X=(X-Y*X.dot(Y)).normalized(); Z=X.cross(Y); M=Matrix((X,Y,Z)).transposed().to_4x4(); M.translation=p+X*(s*.8-1.0)+Vector((4*v,6*v,3*v)); c.matrix_basis=W0@M; [setattr(o,'hide_render',f>40) for o in G]; [setattr(o,'hide_render',f<=40) for o in S]; P.metti(f)
    return dict(n=92,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.lima')+G+S+P.oggetti,mar=.03)
@ripresa
def b12_gomma():
    banco_b(((-9.5,-2.6,13.5),(-.8,-6.4,1.9),58,10,(-1,-6.4,2.5)),False); B=Bicchiere12(12); B.E.matrix_world=Matrix.Translation(v3(-1.6,-6.40,2.0))@Matrix.Rotation(-.62,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y') if False else Matrix.Translation(v3(-1.8,-6.42,2.2))@Matrix.Rotation(.42,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); luce_p((-6.5,-4.2,7.5),9.); luce_p((-3.2,-6.6,3.0),2.2); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b12_grasso():
    base12(((4.4,12,27),(.2,-.1,0),48,8,(-.6,1,1.6))); A_,c=attrezzo('pennello'); m,n=mat('grasso12',c=(.86,.88,.88),r=.06,coat=.8); n.b.inputs['Alpha'].default_value=.42; F_=[]
    for k in range(1,6): y=np.linspace(-2.4,-2.4+.44*k,14); o=cil('grasso12',[(RS+.014+.008*math.sin(v*14),v) for v in y if v<-.32]+[(RS-.13*max(0,(v+.32)/.32)+.016,v) for v in y if v>=-.32],m,64); lungo_x(o); o['nome']='grasso12'; o.hide_render=True; F_.append(o)
    def anim(f):
        q=1-sm(fra(f,3,20))+sm(fra(f,66,82)); t=fra(min(62,max(22,f)),22,62); x=-2.2+2.0*t; a=math.sin(t*18)*.9; c.matrix_basis=W0@Matrix.Translation((x+3*q,2.1*math.cos(a)+8*q,2.1*math.sin(a)*.6+.45+3*q))@Matrix.Rotation(math.radians(24)+a*.25,4,'X')@Matrix.Rotation(math.radians(-14),4,'Z')@Matrix.Diagonal((.55,.7,.7,1)); j=int(min(4,t*5)) if f>=22 else -1; [setattr(o,'hide_render',i!=j) for i,o in enumerate(F_)]
    return dict(n=86,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.pennello')+F_,mar=.03)
@ripresa
def b12_infila():
    base12(((7,14,40),(1.6,-.2,0),44,8,(0,.8,2))); B=Bicchiere12(18)
    def anim(f): e=1-sm(fra(f,3,24)); t=sm(fra(f,26,58)); B.posa(.6*(1-t)+XB*t+9*e,1.4*e,3*e,26*math.sin(t*math.pi*2.0)*(1-t*.6))
    return dict(n=68,anim=anim,camp=8,lastra=52,mobili=B.oggetti,mar=.03)
def riga12(x,nome='segno12'): n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); o=cil(nome,[(RS+.004,x-.04),(RS+.009,x),(RS+.004,x+.04)],n_,72); lungo_x(o); o['nome']=nome; return o
@ripresa
def b12_indietro():
    base12(((-.6,14,30),(-3.6,-.1,0),50,8,(-4.6,.8,2))); B=Bicchiere12(18); s=riga12(XB-.06); A_,c=attrezzo('pennarello')
    def anim(f): v=1-sm(fra(f,2,16))+sm(fra(f,46,60)); t=fra(min(44,max(18,f)),18,44); a=-.5+2.3*t; c.matrix_basis=W0@asse_y((XB-.08-4*v,2.03*math.cos(a-.8)+5*v,2.03*math.sin(a-.8)*.9+.45+7*v),(-.42,.70,.58)); s.hide_render=bool(f<38); B.posa(XB+1.0*sm(fra(f,60,84)))
    return dict(n=94,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.pennarello')+[s]+B.oggetti,mar=.03)
def gomma12s(k):
    r=RS; L=lambda a,b: (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k); return [(r+.36,.82),(r+.36,1.55),L((r+.16,1.55),(r+.20,1.56)),L((r+.13,1.42),(r+.17,1.50)),L((r-.10,1.66),(r+.055,2.00)),L((r-.13,1.60),(r+.015,1.97)),L((r+.04,1.20),(r+.06,1.30)),(r+.13,.84)]
def gomma12m(xt):
    r=RS; k=min(1,max(0,(xt-1.05)/.9)); G=gomma12s(0); c0=(r+.16,1.30); c1=(r-.17-.10*k,max(1.30,xt+.36)); w=math.radians(-96*k); cx=c0[0]+(c1[0]-c0[0])*k; cy=c0[1]+(c1[1]-c0[1])*k; return [(cx+(a-c0[0])*math.cos(w)-(b-c0[1])*math.sin(w),cy+(a-c0[0])*math.sin(w)+(b-c0[1])*math.cos(w)) for a,b in G]
def sez12(cam,fondo=(.62,.60,.57)):
    sala_sez(cam,fondo); P=Piano((0,0,0),(0,-1,0),(1,0,0),(0,0,-1)); T=tinta_taglio; m=m_pp12(); r=RS; b=giro(P,[(r+.10,0),(r+.26,0),(r+.30,.06),(r+.30,.55),(r+.55,.75),(r+.55,1.55),(r+.24,1.80),(r+.22,PB),(r,PB+.75),(r,16),(r-.18,16),(r-.18,PB+.72),(r+.035,PB-.02),(r+.04,1.85),(r+.37,1.58),(r+.37,.80),(r+.10,.60)],0,0,0,m,T('bic12',(.50,.52,.56)),'bicchiere12',72); return P,b
def tubo12s(P,smusso=True): r=RS; return giro(P,[(r-.18,-14),(r,-14),(r,-.32),(r-.13,-.01),(r-.18,-.01)] if smusso else [(r-.18,-14),(r,-14),(r,0),(r-.18,0)],0,0,0,m_pp12(),tinta_taglio('tub12',(.30,.32,.36)),'tubo_pp',72)
def corre12(smusso,male):
    P,b=sez12(((1.6,2.25,11.5),(1.6,2.05,0),74,11,(1.4,2.1,0))); t_=tubo12s(P,smusso); M0=t_.matrix_world.copy(); go=tinta_taglio('gom3',(.62,.10,.06)); X0,X1=-.35,3.25; N_=30 if male else 9; G=[[polig(P,[(s_*a,c) for a,c in (gomma12m(X0+(X1-X0)*i/N_) if male else gomma12s(i/N_))],go,-.012,'gomma12') for s_ in (1,-1)] for i in range(N_+1)]
    def anim(f): x=X0+(X1-X0)*sm(fra(f,6,52)); t_.matrix_world=Matrix.Translation(v3(x,0,0))@M0; j=int(round((x-X0)/(X1-X0)*N_)) if male else int(round(min(1,max(0,(x-1.0)/.75))*N_)); [setattr(o,'hide_render',i!=j) for i,q in enumerate(G) for o in q]
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=[t_]+[o for q in G for o in q],mar=.03)
@ripresa
def b12_dentro(): return corre12(True,False)
@ripresa
def b12_ribaltata(): return corre12(False,True)
def scorre12(contrario):
    P,b=sez12(((2.2,.5,17.5),(2.2,-.2,0),56,11,(2.2,-1,0))); r=RS; t_=tubo12s(P); t_.matrix_world=Matrix.Translation(v3(PB-1.0,0,0))@t_.matrix_world; go=tinta_taglio('gom3',(.62,.10,.06)); [polig(P,[(s_*a,c) for a,c in gomma12s(1.)],go,-.012,'gomma12') for s_ in (1,-1)]; aq=tinta_taglio('acq1',(.16,.42,.52)); X=PB-1.0; polig(P,[(r-.95,-12),(r-.18,-12),(r-.18,X),(r+.02,X),(r+.02,PB-.04),(r-.19,PB+.70),(r-.19,15),(r-.95,15)],aq,.03,'acqua'); fr=tinta_taglio('fre12',(.80,.92,.96)); sg=-1 if contrario else 1; F=[]
    for x0 in (-4.5,-.5,3.5,7.5): q=polig(P,[(r-.62,x0-.7*sg),(r-.62,x0+.35*sg),(r-.74,x0+.35*sg),(r-.56,x0+.85*sg),(r-.38,x0+.35*sg),(r-.50,x0+.35*sg),(r-.50,x0-.7*sg)],fr,-.02,'freccia12'); F.append((q,q.matrix_world.copy()))
    S=[]
    if contrario:
        spo=tinta_taglio('spo12',(.20,.13,.07)); rg=np.random.default_rng(6)
        for i in range(26): a=rg.uniform(r-.55,r+.02); c=X+rg.uniform(.02,.62)*(1-.5*(r-a)); q=rg.uniform(.05,.12); S.append(polig(P,[(a+q*math.cos(t)*rg.uniform(.7,1.2),c+q*math.sin(t)*rg.uniform(.7,1.2)) for t in np.linspace(0,2*math.pi,9)[:-1]],spo,-.03-.0005*i,'sporco12'))
    def anim(f): d=((f%24)/24.)*4.0*sg; [setattr(q,'matrix_world',Matrix.Translation(v3(d if abs(d)<4 else 0,0,0))@m0) for q,m0 in F]; [setattr(q,'hide_render',i>f*.6) for i,q in enumerate(S)]
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=[q for q,_ in F]+S,mar=.03)
@ripresa
def b12_verso(): return scorre12(False)
@ripresa
def b12_contrario(): return scorre12(True)
@ripresa
def b12_carta():
    base12(((1,14,34),(-2.0,-.2,0),46,8,(-3.4,.8,2.4))); B=Bicchiere12(18); B.posa(XB+1.0); riga12(XB-.06); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); a=.5*math.sin(max(0,f-28)*.14); o.location=v3(XB+1.2+8*s,-.4-3*s+.5*a,3.0+9*s); o.rotation_euler=(.10+.4*a,.05,.06); o.scale=(.42,.42,.42)
    return dict(n=54,anim=anim,camp=8,lastra=52,mobili=[o],mar=.03)
