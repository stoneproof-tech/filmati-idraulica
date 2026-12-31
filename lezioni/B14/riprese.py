
for _p in ('/home/claude/corso/lezioni/B13/riprese.py','/home/claude/corso/lezioni/comuni/cantina.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
XA,XB14,XD=-45.,45.,105.
C14_L=((30,152,165),(4,127,2),38,10,(0,130,4)); C14_A=((-26,140,42),(-44.0,129.5,3),50,8,(-45,130,4)); C14_M=((14,146,92),(2,128,2),42,9,(0,130,4))
def collari14(posti=(XA,XB14),viti=1.,apre=0.): L=[]; [L.append(Collare14()) or L[-1].posa(x,apre=apre,viti=viti) for x in posti]; return L
@ripresa
def b14_pancia():
    cantina(((26,146,205),(2,124,2),38,11,(0,128,4))); rame_pancia(-88,88,6.5); 
    for x in (-88,88): c=Collare14(gomma=False,ruggine=True); c.posa(x)
    return dict(n=1,anim=lambda f:None,camp=18,lastra=84)
@ripresa
def b14_ruggine():
    cantina(((-74,137,36),(-87.0,129,3),52,8,(-88,130,4))); rame_pancia(-88,88,6.5); c=Collare14(gomma=False,ruggine=True); c.posa(-88); return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b14_cerca():
    cantina(((26,150,115),(4,131,2),42,9,(10,132,3))); A_,c=attrezzo('cercatubi'); ro,_=mat('led_r14',c=(.9,.03,.02),r=.3); n=_; n.su('Emission Color',(1,.05,.02,1)); n.b.inputs['Emission Strength'].default_value=6.; ve,n=mat('led_v14',c=(.05,.8,.15),r=.3); n.su('Emission Color',(.1,1,.2,1)); n.b.inputs['Emission Strength'].default_value=4.; L=[o for o in A_.oggetti('a.cercatubi') if 'led' in nomi_m(o)]; s=Linea([(17,139,.05),(22,144,.05)],r=.022,nome='segno14',m=mat('grafite',c=(.03,.03,.035),r=.5)[0]); s2=Linea([(22,139,.05),(17,144,.05)],r=.022,nome='segno14',m=mat('grafite',c=(.03,.03,.035),r=.5)[0])
    def anim(f):
        q=1-sm(fra(f,2,16)); x=-30+50*sm(fra(f,16,62)); y=131.5; c.matrix_basis=W0@Matrix.Translation((x-6*q,y+4*q,.05+16*q))@Matrix.Rotation(math.radians(90),4,'X'); r=14<x
        for o in L: o.material_slots[0].link='OBJECT'; o.material_slots[0].material=ro if r else ve
        s.metti(sm(fra(f,66,72))); s2.metti(sm(fra(f,74,80)))
    return dict(n=86,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.cercatubi')+[s.o,s2.o],mar=.03)
Y_L=YT
def linea14(k=1.,x0=-70.,x1=70.): L=Linea([(x0,Y_L,.05),(x1,Y_L,.05)],r=.010,nome='segno14',m=mat('grafite',c=(.03,.03,.035),r=.5)[0]); L.metti(k); return L
@ripresa
def b14_linea():
    cantina(((10,146,88),(0,132.5,1),40,9,(0,132,2))); L=linea14(0.,-18.5,18.5); A_,c=attrezzo('livella'); B_,p=attrezzo('matita')
    def anim(f):
        q=1-sm(fra(f,2,18)); g=3.2*(1-sm(fra(f,18,34)))*math.cos(max(0,f-18)*.35); c.matrix_basis=W0@Matrix.Translation((0,Y_L-5.15+7*q,1.35+22*q))@Matrix.Rotation(math.radians(g),4,'Z'); k=fra(min(80,max(48,f)),48,80); v=1-sm(fra(f,34,46))+sm(fra(f,82,94)); L.metti(k if f>=48 else 0); x=-18.5+37*k; p.matrix_basis=W0@asse_y((x+5*v,Y_L+.1+5*v,.10+12*v),(.35,.55,.76))
    return dict(n=98,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.livella')+B_.oggetti('a.matita')+[L.o],mar=.03)
@ripresa
def b14_misura():
    cantina(((6,146,190),(0,128,1),34,10,(0,130,2))); linea14(1.,-92,92); O,E=metro_v(154); E.matrix_world=Matrix.Translation(v3(-75,YT-3.2,.6)); m_,_=mat('grafite',c=(.03,.03,.035),r=.5); [Linea([(x,YT-2.2,.05),(x,YT+2.6,.05)],r=.022,nome='segno14',m=m_) for x in (-75,75)]; return dict(n=1,anim=lambda f:None,camp=18,lastra=88)
@ripresa
def b14_fora():
    cantina(((-4,146,64),(-40,130,8),42,9,(-45,130,4))); linea14(); A_,c=attrezzo('tassellatore'); F=foro14(XA); F.hide_render=True; gi,_=mat('nas_g',c=(.75,.55,.02),r=.5); N_=cil('nastro_punta',[(.42,5.2),(.46,5.2),(.46,6.6),(.42,6.6)],gi,32,True); N_['nome']='nastro_punta'; S=Schegge(120,lambda t:(XA,YT-.4,.4),30,112,(.03,.10),4,-.0,((.62,.59,.53),(.50,.47,.42),(.45,.20,.11)),'polvere14',(0,60))
    def anim(f):
        q=1-sm(fra(f,3,24))+sm(fra(f,122,140)); t=fra(min(112,max(30,f)),30,112); d=5.1*t if f<112 else 5.1*(1-sm(fra(f,112,122))); vib=.05*math.sin(f*2.9)*(30<f<112); M=Matrix.Translation((XA+vib+5*q,YT+vib*.6+2*q,.05-d+22*q))@Matrix.Rotation(math.radians(90),4,'X'); c.matrix_basis=W0@M; N_.matrix_world=Matrix.Translation(v3(XA+vib+5*q,YT+vib*.6+2*q,.05-d+22*q))@Matrix.Rotation(math.pi/2,4,'X'); F.hide_render=f<34; S.metti(f)
    return dict(n=144,anim=anim,camp=8,lastra=52,mobili=A_.oggetti('a.tassellatore')+[F,N_]+S.oggetti,mar=.03)
@ripresa
def b14_tassello():
    cantina(C14_A); linea14(1.,-70,-20); foro14(XA); C=Collare14(); [setattr(o,'hide_render',True) for o in C.davanti]; ny,_=mat('tass14',c=(.36,.37,.38),r=.55); T=cil('tassello14',[(.001,-4.6),(.36,-4.6),(.46,-3.8),(.50,-3.0),(.44,-2.6),(.50,-2.0),(.44,-1.6),(.50,-1.0),(.48,-.1),(.66,-.02),(.66,.10),(.40,.12),(.40,-.5),(.001,-.5)],ny,32); T['nome']='tassello14'; R0=Matrix.Rotation(math.pi/2,4,'X')
    def anim(f):
        e=1-sm(fra(f,2,18)); t=sm(fra(f,18,36)); C.posa(XA,d=(5*(1-sm(fra(f,36,54))),0,20*(1-sm(fra(f,36,54)))+3.0*(1-fra(min(98,max(54,f)),54,98))),giro=0); C.A.matrix_world=C.A.matrix_world@Matrix.Rotation(math.radians(-1080*(1-fra(min(98,max(54,f)),54,98))),4,'Y'); C.t.hide_render=True; T.matrix_world=Matrix.Translation(v3(XA+3*e,YT+2*e,4.6*(1-t)+16*e))@R0
    return dict(n=106,anim=anim,camp=8,lastra=52,mobili=[o for o in C.oggetti if o not in C.davanti]+[T],mar=.03)
@ripresa
def b14_appoggia():
    cantina(((12,158,118),(0,128.5,3),35,10,(0,130,4))); C=collari14((XA,XB14)); [setattr(o,'hide_render',True) for q in C for o in q.davanti]; O=rame14(-150,150); B=[(o,o.matrix_world.copy()) for o in O]
    def anim(f): e=1-sm(fra(f,3,30)); t=sm(fra(f,30,48)); [setattr(o,'matrix_world',Matrix.Translation(v3(0,2.2*(1-t)+5*e,5.0*(1-t)+16*e))@b) for o,b in B]
    return dict(n=56,anim=anim,camp=8,lastra=52,mobili=O,mar=.03)
@ripresa
def b14_chiudi():
    cantina(C14_A); linea14(1.,-70,-20); rame14(-150,150); C=Collare14(); A_,c=attrezzo('cacciavite_croce')
    def anim(f):
        e=1-sm(fra(f,3,24)); a=sm(fra(f,24,38)); v0=sm(fra(f,52,76)); v1=sm(fra(f,92,116)); C.posa(XA,apre=14*e+.35*(1-a)+.18*(1-(v0+v1)/2)*a,viti=0.); 
        for k,v in ((0,v0),(1,v1)):
            w,sg,_=C.V[k]; w.matrix_world=Matrix.Translation(v3(0,0,14*e+.35*(1-a)+.18*(1-(v0+v1)/2)*a))@C.A.matrix_world@Matrix.Translation(v3(0,sg*(C.R+.72),.02+(1-v)*.75))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(-(1-v)*4*math.pi,4,'Z')
        q=1-sm(fra(f,38,50))+sm(fra(f,118,130)); u=sm(fra(f,78,90)); p0,p1=C.testa(0),C.testa(1); p=[p0[i]*(1-u)+p1[i]*u for i in range(3)]; c.matrix_basis=W0@Matrix.Translation((p[0]+4*q,p[1]-2*q,p[2]+12*q+2.5*math.sin(u*math.pi)))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(-(v0+v1)*4*math.pi,4,'Y')
    return dict(n=134,anim=anim,camp=8,lastra=52,mobili=C.davanti+A_.oggetti('a.cacciavite_croce'),mar=.03)
@ripresa
def b14_giusto():
    cantina(((-36,133.5,25),(-44.6,130,3.4),62,8,(-45,130,4.6))); C=collari14((XA,)); O=rame14(-150,150); n_,_=mat('inch_p',c=(.012,.012,.02),r=.5); s=cil('segno14',[(.904,-.10),(.908,0),(.904,.10)],n_,48); lungo_x(s); su_muro(s,x=XA+2.6); s['nome']='segno14'; L=O+[s]; B=[(o,o.matrix_world.copy()) for o in L]
    def anim(f): x=.9*math.sin(fra(min(56,max(10,f)),10,56)*2*math.pi); [setattr(o,'matrix_world',Matrix.Translation(v3(x,0,0))@b) for o,b in B]
    return dict(n=62,anim=anim,camp=8,lastra=56,mobili=L,mar=.03)
@ripresa
def b14_troppo():
    cantina(((-36,133.5,25),(-44.6,130,3.4),62,8,(-45,130,4.6))); C=collari14((XA,)); rame14(-150,150); go,_=mat('gomma14',c=(.028,.028,.030),r=.62)
    for sg in (1,-1):
        N1,N2=96,16; V=[];
        for i in range(N1):
            t=2*math.pi*i/N1; g=.62+.20*math.sin(3*t+sg)+.13*math.sin(7*t+2*sg)+.07*math.sin(11*t); w=(.30+.42*g); h=.15+.13*g
            for j in range(N2): u=math.pi*2*j/N2; x=1.0+w*(.5+.5*math.cos(u)); r=1.03+h*(1+math.sin(u))*(1 if math.cos(u)<.2 else 1-.35*math.cos(u)); V.append(v3(XA+sg*x,YT+r*math.sin(t),ZT+r*math.cos(t)))
        o=oggetto('gomma14',V,[(i*N2+j,((i+1)%N1)*N2+j,((i+1)%N1)*N2+(j+1)%N2,i*N2+(j+1)%N2) for i in range(N1) for j in range(N2)],go); o['nome']='gomma14'
    return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def b14_isola():
    cantina(C14_M); C=collari14((XA,XB14)); rame14(-150,150); G=Guaina14(XA+1.4,-.05); H=Guaina14(.05,XB14-1.4)
    def anim(f):
        for g,t0 in ((G,3),(H,48)): e=1-sm(fra(f,t0,t0+22)); k=sm(fra(f,t0+22,t0+40)); g.metti(k,(0,1.5*e,2.6*(1-k)*1.0+18*e)); g.o.hide_render=f<t0
    return dict(n=98,anim=anim,camp=8,lastra=52,mobili=G.oggetti+H.oggetti,mar=.03)
def isolato14(coperto=True,x0=-150,x1=150,giunte=True):
    C=collari14((XA,XB14)); O=rame14(-160,160); G=[Guaina14(-150,XA-1.4),Guaina14(XA+1.4,-.05),Guaina14(.05,XB14-1.4),Guaina14(XB14+1.4,150)]
    if giunte: nastro14(0.)
    if coperto: G+=[Guaina14(x-4.2,x+4.2,2.35,3.55,'guaina14b') for x in (XA,XB14)]
    return C,G
@ripresa
def b14_nastro():
    cantina(((10,138,48),(0,129.8,3),46,8,(0,130,5))); isolato14(False,giunte=False); N_=[nastro14(0.,k=k) for k in (.2,.4,.6,.8,1.)]; bo,_=mat('nasr14',c=(.05,.05,.055),r=.35,coat=.3); R=cil('nastro14',[(1.5,-1.2),(2.6,-1.2),(2.6,1.2),(1.5,1.2)],bo,48,True); R['nome']='nastro14'
    def anim(f): e=1-sm(fra(f,3,20)); t=fra(min(66,max(20,f)),20,66); u=sm(fra(f,68,82)); a=math.radians(-150+330*t); [setattr(o,'hide_render',not(f>=20 and i==min(4,int(t*5)))) for i,o in enumerate(N_)]; R.matrix_world=Matrix.Translation(v3(6*e,YT+5.0*math.sin(a)*1.0+4*e+8*u,ZT+5.0*math.cos(a)*.6+3.2+8*e+10*u))@Matrix.Rotation(math.pi/2,4,'Y')
    return dict(n=88,anim=anim,camp=8,lastra=52,mobili=N_+[R],mar=.03)
@ripresa
def b14_copri():
    cantina(C14_A); isolato14(False); G=Guaina14(XA-4.2,XA+4.2,2.35,3.55,'guaina14b')
    def anim(f): e=1-sm(fra(f,3,26)); k=sm(fra(f,26,48)); G.metti(k,(0,1.5*e,3.2*(1-k)+18*e))
    return dict(n=58,anim=anim,camp=8,lastra=52,mobili=G.oggetti,mar=.03)
@ripresa
def b14_condensa():
    cantina(((-32,132.5,27),(-41.0,128.6,3),50,10,(-41,130,4.6))); collari14((XA,)); rame14(-150,150); gocce14(-62,-20,2100); w,n=mat('cond14',c=(.90,.96,.98),r=.02); G=Gocce((8,30,52,20,44),.21,w,'condensa14',30.); P=(-48.5,-38.6,-35.2,-41.0,-37.4)
    def anim(f):
        for i,(o,t) in enumerate(zip(G.o,G.T)): u=(f-t)/24.; y=490*u*u if u>0 else 0; o.hide_render=not(-6/24.<=u and y<30); o.location=v3(P[i],YT-1.05-y,ZT); o.scale=(1,1,1.2)
    return dict(n=62,anim=anim,camp=10,lastra=60,mobili=G.oggetti,mar=.04)
@ripresa
def b14_finito():
    cantina(C14_L); isolato14(True); return dict(n=1,anim=lambda f:None,camp=18,lastra=88)
