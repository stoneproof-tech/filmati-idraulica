
for _p in ('/home/claude/corso/lezioni/B07/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
B8_V=((3.4,10,24),(.6,-.1,0),50,8,(0,.6,1.2)); B8_L=((9,15,42),(2.6,.9,0),43,9,(0,.6,1.2)); EP=1.6
def base8b(cam=B8_V,x1=0.,mor=-10.,riga=True,tubo_=True):
    banco_b(cam,True,mor); go,_=mat('gomma_n2',c=(.02,.02,.02),r=.55); [nm(scatola('gomma',v3(mor,-.1,s*1.42),(.72,.03,.26),go,.004),'morsa') for s in (1,-1)]; T=tubo8(-26,x1) if tubo_ else []; g=riga8(x1-EP) if riga else None; return T,g
def riga8(x,nome='segno8'): n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); o=cil(nome,[(RP+.004,x-.035),(RP+.008,x),(RP+.004,x+.035)],n_,64); lungo_x(o); o['nome']=nome; return o
@ripresa
def b08_banco():
    base8b(((8,29,56),(7.6,-4.6,0),42,10,(4,-4,3)),riga=False); T=tubo8(0,15,'tubo_ppr2'); [setattr(o,'matrix_world',Matrix.Translation(v3(-.5,-7.75,10.0))@Matrix.Rotation(.10,4,'Z')@o.matrix_world) for o in T]; M=Manica8(); M.E.matrix_world=Matrix.Translation(v3(2.0,-7.2,5.4))@Matrix.Rotation(-.4,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); P=Piastra8(); P.E.matrix_world=Matrix.Translation(v3(11.0,-5.4,-5.0))@Matrix.Rotation(math.radians(6),4,'Z')@Matrix((Vector((0,1,0)),Vector((0,0,1)),Vector((1,0,0)))).transposed().to_4x4(); ac,_=mat('sup8',c=(.10,.10,.11),r=.5); b=scatola('piastra8',v3(14.0,-8.85,-5.8),(1.3,.62,.03),ac,.008); b['nome']='piastra8'; return dict(n=1,anim=lambda f:None,camp=16,lastra=76)
@ripresa
def b08_taglia():
    base8b(((4.5,20,30),(1.2,-.6,0),48,8,(0,.4,1.2)),riga=False); T=tubo8(.02,6.,'scarto8'); s=riga8(0.); S=Cesoia(); S.E.scale=(1.18,)*3; B=[o.matrix_world.copy() for o in T]
    def anim(f):
        v=1-sm(fra(f,2,16))+sm(fra(f,50,66)); S.E.matrix_world=su_x((0+3*v,28*v,1+4*v),34)@Matrix.Scale(1.22,4); S.apri(40*(1-sm(fra(f,20,40))+sm(fra(f,44,52)))); u=max(0,f-41)/24.; y=-min(7.7,490*u*u*.6); s.hide_render=bool(f>40); [setattr(o,'matrix_world',Matrix.Translation(v3(.8*min(1,u*2),y,.3*min(1,u*2)))@b) for o,b in zip(T,B)]
    return dict(n=72,anim=anim,camp=8,lastra=52,mobili=S.oggetti+T+[s],mar=.03)
@ripresa
def b08_segna():
    base8b(((1.2,11,22),(-.4,-.6,0),54,8,(-.6,.4,1.2)),riga=False); s=riga8(-EP); A_,c=attrezzo('pennarello'); O,E=metro_v(30); E.matrix_world=Matrix.Translation(v3(0,-2.15,1.75))@Matrix.Rotation(math.radians(-38),4,'X')@Matrix.Rotation(math.pi,4,'Y')@Matrix.Rotation(math.pi,4,'X') if False else Matrix.Translation(v3(-16.0,-2.15,1.75))@Matrix.Rotation(math.radians(-38),4,'X')
    def anim(f): v=1-sm(fra(f,2,16))+sm(fra(f,48,62)); t=fra(min(46,max(18,f)),18,46); a=-.5+2.3*t; c.matrix_basis=W0@asse_y((-EP+4*v,1.27*math.cos(a-.8)+5*v,1.27*math.sin(a-.8)*.9+.45+6*v),(.30,.72,.62)); s.hide_render=bool(f<40)
    return dict(n=66,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.pennarello')+[s],mar=.03)
@ripresa
def b08_pulisci():
    base8b(((4.2,10,24),(.8,-.2,0),50,8,(-.8,.6,1.2))); P=panno3() if 'panno3' in globals() else None; M=Manica8()
    m,n=mat('panno8',c=(.72,.72,.70),r=.9); V=[];F=[]; k=22; h=20
    for i in range(k):
        x=-1.3+2.6*i/(k-1)
        for j in range(h): g=math.radians(-150+300*j/(h-1)); r=1.40+.05*math.sin(i*1.3+j*.9)+.04*math.sin(j*2.1); q=abs(math.degrees(g))>128; V.append(v3(x+(.10 if q else .05)*math.sin(j*1.1),r*math.cos(g)-(1.5 if q else 0),r*math.sin(g)*(1.25 if q else 1)))
    F=[(i*h+j,(i+1)*h+j,(i+1)*h+j+1,i*h+j+1) for i in range(k-1) for j in range(h-1)]; T=oggetto('panno',V,F,m); s=T.modifiers.new('s','SOLIDIFY'); s.thickness=.02; T['nome']='panno'; [setattr(p,'use_smooth',True) for p in T.data.polygons]; M.posa(5.6,-7.2,5.5)
    def anim(f): q=1-sm(fra(f,3,18))+sm(fra(f,62,78)); t=fra(min(60,max(20,f)),20,60); T.matrix_world=Matrix.Translation(v3(-1.4+.9*math.sin(t*math.pi*3)+3*q,9*q,3*q))@Matrix.Rotation(.35*math.sin(t*13),4,'X')
    return dict(n=84,anim=anim,camp=8,lastra=52,mobili=[T],mar=.03)
X_P=.14; X_M=X_P+Piastra8.G+.10+.24
def fuso8(x0,x1,r=RP): m=m_ppr8(True); o=cil('fuso8',[(r-.33,x1+.004),(r-.05,x1+.006),(r+.012,x1-.05),(r+.016,x0+.06),(r+.002,x0)],m,64,False); lungo_x(o); o['nome']='fuso8'; return o
@ripresa
def b08_scalda():
    base8b(B8_L); P=Piastra8(); M=Manica8(); T=Timer8(12.6,-3.0,-14,.34)
    def anim(f):
        e=1-sm(fra(f,3,24)); a=1-sm(fra(f,26,48)); P.posa(X_P+(EP+.3)*a+9*e,3.0*e,0); b=1-sm(fra(f,26,48)); M.posa(X_M+(EP+.3)*(a+b)+16*e,2.0*e,0); T.metti(0 if f<50 else min(7,(f-50)/7.2))
    return dict(n=108,anim=anim,camp=8,lastra=52,mobili=P.oggetti+M.oggetti+T.oggetti,mar=.03)
@ripresa
def b08_stacca():
    base8b(B8_L); P=Piastra8(); M=Manica8(); F_=fuso8(-EP,0.); T=Timer8(12.6,-3.0,-14,.34)
    def anim(f):
        a=sm(fra(f,4,20)); u=sm(fra(f,18,36)); P.posa(X_P+(EP+.35)*a+2.*u,24*u*u,-3*u); M.posa(X_M+(EP+.35)*2*a+1.*u,0,0); T.metti(7 if f<6 else 0)
    return dict(n=42,anim=anim,camp=8,lastra=52,mobili=P.oggetti+M.oggetti+T.oggetti,mar=.03)
@ripresa
def b08_unisci():
    base8b(((4.2,9,24),(.8,-.1,0),50,8,(-.8,.6,1.2))); M=Manica8(); F_=fuso8(-EP,0.); C=Cordone8(-1)
    def anim(f): e=1-sm(fra(f,2,16)); t=sm(fra(f,16,36)); x=-EP+.06+(EP+.9)*(1-t)+3.0*e; M.posa(x,.0,0); C.metti(x,sm(fra(f,28,42)))
    return dict(n=56,anim=anim,camp=10,lastra=60,mobili=M.oggetti+C.oggetti+[F_],mar=.03)
def fatto8(cam,largo=360.,da=0.,due=False):
    base8b(cam,riga=True); M=Manica8(); M.posa(-EP+.06); C=Cordone8(-1); C.metti(-EP+.06,1.,da,largo)
    if due: d=Cordone8(1); d.metti(-EP+.06+M.L,1.); tubo8(-EP+.06+M.L-EP,22,'tubo_ppr2'); 
    return M,C
@ripresa
def b08_cordone(): fatto8(((1.6,6.0,15.5),(-1.0,.0,0),54,9,(-1.7,.6,1.2))); return dict(n=1,anim=lambda f:None,camp=22,lastra=92)
@ripresa
def b08_manca(): fatto8(((1.6,6.0,15.5),(-1.0,.0,0),54,9,(-1.7,.6,1.2)),150.,-52.); return dict(n=1,anim=lambda f:None,camp=22,lastra=92)
def sez8(cam,ch):
    sala_sez(cam,(.62,.60,.57)); P=Piano((0,0,0),(0,-1,0),(1,0,0),(0,0,-1)); T=tinta_taglio; m=m_ppr8(); ta=T('ppr8',(.06,.34,.15)); tb=T('ppr8b',(.12,.50,.24)); r=RP; i=r-.35
    n=18; bi=[(i-ch*math.sin(math.pi*k/n)**.8,-.02-.62*max(.25,ch/.62)*(k/n-.5)*-1-.0) for k in range(n+1)]
    giro(P,[(i,-8),(r,-8),(r,-1.60),(r,-.06),(i,-.06)],0,0,0,m,ta,'tubo_ppr',56); giro(P,[(r,-1.54),(r+.52,-1.54),(r+.52,-.98),(r+.57,-.90),(r+.57,2.4),(r+.52,2.36),(r,2.36),(r,.72),(i,.68),(i,-.04),(r,-.06)],0,0,0,m,tb,'manicotto8',56); giro(P,[(r,.76),(r,8),(i,8),(i,.76)],0,0,0,m,ta,'tubo_ppr2',56)
    for x0 in (-.05,.72): giro(P,[(i+.01,x0-.34*ch/.12*0-.16-ch*.35),(i-ch*.75,x0-.10-ch*.2),(i-ch,x0),(i-ch*.75,x0+.10+ch*.2),(i+.01,x0+.16+ch*.35)],0,0,0,m_ppr8(True),T('cor8',(.55,.90,.35)),'cordone8',56)
    for x0,sg in ((-1.54,-1),(2.36,1)): [giro(P,[(R+q*math.cos(t),x0+sg*dx+q*math.sin(t)) for t in np.linspace(0,2*math.pi,16)[:-1]],0,0,0,m_ppr8(True),T('cor8',(.55,.90,.35)),'cordone8',56) for R,q,dx in ((r+.06,.105,.13),(r+.50,.10,-.05))]
    return P
@ripresa
def b08_dentro(): sez8(((.2,.4,11.5),(.2,0,0),56,11,(.2,0,0)),.10); return dict(n=1,anim=lambda f:None,camp=16,lastra=80)
@ripresa
def b08_chiuso(): sez8(((.2,.4,11.5),(.2,0,0),56,11,(.2,0,0)),.62); return dict(n=1,anim=lambda f:None,camp=16,lastra=80)
@ripresa
def b08_secondo():
    base8b(((8,14,38),(3.6,-.1,0),48,9,(.6,.6,1.2))); M=Manica8(); M.posa(-EP+.06); C=Cordone8(-1); C.metti(-EP+.06,1.); T=tubo8(0,20,'tubo_ppr2'); r_=riga8(EP,'segno8'); F_=fuso8(-.0,EP); F_.matrix_world=Matrix.Translation(v3(EP,0,0))@Matrix.Rotation(math.pi,4,'Z')@F_.matrix_world; B=[(o,o.matrix_world.copy()) for o in T+[r_]]; D=Cordone8(1); XE=-EP+.06+M.L
    def anim(f): e=1-sm(fra(f,2,18)); t=sm(fra(f,18,40)); x=XE-EP+(EP+.9)*(1-t)+6*e; [setattr(o,'matrix_world',Matrix.Translation(v3(x,1.*e,1.5*e))@b) for o,b in B]; F_.hide_render=True; D.metti(XE,sm(fra(f,32,46)))
    return dict(n=60,anim=anim,camp=8,lastra=52,mobili=T+[r_]+D.oggetti,mar=.03)
@ripresa
def b08_aspetta():
    fatto8(((7.4,14,40),(4.8,-1.4,0),46,9,(1,.4,1)),due=True); C=Orologio(12.5,-1.6,3.0,6.,8.)
    def anim(f): C.ore(10+1.0*sm(fra(f,8,48)))
    return dict(n=58,anim=anim,camp=8,lastra=52,mobili=C.h,mar=.03)
