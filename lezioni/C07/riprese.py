
for _p in ('/home/claude/corso/lezioni/C06/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
C7_V=((10,70,90),(0,60,-1.5),40,8,(0,60,-2)); LIV1,LIV2=-2.35,-1.02
def tubi7():
    posa_t(guaina(20,115,BLU,nome='tubo_freddo'),PX_F); posa_t(guaina(44.6,76.4,BLU,r=2.05,ri=1.6,nome='tubo_freddo'),PX_F); posa_t(guaina(20,115,ROS,nome='tubo_caldo'),PX_C)
def muro7(cam=C7_V,um=None,bagnato=0.):
    P=Parete(cam,umido=um); P.C.o.hide_render=False; senza1(P,1,2,3,4); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='fughe']
    for a,b,c_,d in ((-100,-20.05,0,140),(20.05,100,0,140),(-20.05,20.05,0,40),(-20.05,20.05,80,140)): q=scatola('stucco',v3((a+b)/2,(c_+d)/2,-.62),((b-a)*K,.08,(d-c_)*K),P.st); q['nome']='fughe'
    tubi7(); P.col=P.colori(P.Hf); P.C.metti(P.Hf,P.col*(1-.48*bagnato)); torcia_luce((14,86,84),(0,60,-4),16); return P
COL_F=np.array((.30,.285,.255)); COL_S=np.array((.56,.54,.50))
def m_malta(nome='malta7',r=.62): return mat_strati(nome,r,46.,.55)
def scia7(L,X,Y,larg,t0=0.,t1=1.):
    P=np.array(L,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=int(d[-1]/1.2); q=np.linspace(0,d[-1],n); C=np.c_[np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1])]; T=np.full(X.shape,9.)
    for i,(x,y) in enumerate(C): m=(np.abs(X-x)<larg[0])&(np.abs(Y-y)<larg[1]); T=np.where(m,np.minimum(T,i/(n-1)),T)
    return T,(lambda t: (float(np.interp(t*d[-1],d,P[:,0])),float(np.interp(t*d[-1],d,P[:,1]))))
@ripresa
def c07_aperto(): muro7(); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def c07_bagna():
    P=muro7(); X,Y=P.C.X,P.C.Y; PT=[(-14,76),(14,75),(15,67),(-14,66),(-15,58),(14,57),(14,48),(-14,46)]; T_,dov=scia7(PT,X,Y,(5.4,5.2)); T_=T_+.02*(rum2(X,Y,3,4,3)-.5); A_,c=attrezzo('spugna'); G=[goccia_mesh('acqua') for _ in range(6)]; [g.__setitem__('nome','acqua') for g in G]
    def anim(f):
        t=fra(min(92,max(12,f)),12,92); x,y=dov(t); v=1-sm(fra(f,2,12))+sm(fra(f,94,108)); k=np.clip((t-T_)/.05,0,1)[...,None]*(1 if f>12 else 0); P.C.metti(P.Hf,P.col*(1-.50*k)); c.matrix_basis=W0@Matrix.Translation((x+4*v,y-3*v,-1.4+14*v))@Matrix.Rotation(math.radians(12*math.sin(f*.5)),4,'Z')@Matrix.Rotation(math.radians(90),4,'X')
        for i,g in enumerate(G): u=((f+i*9)%54)/24; yy=y-4-490*u*u; g.hide_render=bool(f<16 or f>92 or yy<41); g.location=v3(x+(i-2.5)*1.1,yy,-.9); g.scale=(.030,.030,.042)
    return dict(n=112,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.spugna')+[P.C.o]+G,mar=.02)
class Malta7:
    def __init__(s,P,H0,H1,T_,nome='malta7',m=None): s.P=P; s.H0,s.H1,s.T=H0,H1,T_; s.M=Campo(-20.05,20.05,39.95,80.05,.22,m or m_malta(),nome); assert s.M.X.shape==H1.shape,(s.M.X.shape,H1.shape)
    def metti(s,t,C,larg=.05,gobba=.5): k=np.clip((t-s.T)/larg,0,1); k=k*k*(3-2*k); g=np.exp(-((t-s.T-larg*.6)/(larg*.6))**2)*gobba; H=np.where(k<=0,s.H0-.6,s.H0*(1-k)+s.H1*k+g*(k>0)); s.M.metti(H,C)
def griglia7(): x=np.linspace(-20.05,20.05,int(round(40.1/.22))+1); y=np.linspace(39.95,80.05,int(round(40.1/.22))+1); return np.meshgrid(x,y)
def prima7(X,Y):
    n1=rum2(X,Y,4.5,31,5)-.5; n2=rum2(X,Y,1.2,33,4)-.5; st=np.sin((Y*.8+X*.45)*1.1+4*n1)*.06; b=np.minimum(np.minimum(X+20.05,20.05-X),np.minimum(Y-39.95,80.05-Y)); return LIV1+.42*n1+.16*n2+st+np.where(b<1.0,-.25*(1-b),0),n1,n2
def fondo7(P,X,Y):
    from scipy.ndimage import map_coordinates; j=(Y-39.8)/.22*((P.C.X.shape[0]-1)/(40.4/.22)); i=(X+20.2)/.22*((P.C.X.shape[1]-1)/(40.4/.22)); return map_coordinates(P.Hf,[j,i],order=1,mode='nearest')
@ripresa
def c07_malta():
    P=muro7(bagnato=1.); X,Y=griglia7(); H1,n1,n2=prima7(X,Y); PT=[(-15,44),(0,45),(15,45),(14,54),(0,54),(-15,54),(-14,63),(1,64),(15,64),(14,73),(0,74),(-14,75)]; T_,dov=scia7(PT,X,Y,(6.6,6.2)); T_=T_*.93+.13*(rum2(X,Y,5.5,15,4)-.5)+.03; Q=Malta7(P,fondo7(P,X,Y),H1,T_); C=COL_F*(1+.22*n2[...,None]+.16*n1[...,None]); A_,c=attrezzo('cazzuola'); m=m_malta(); g=grumo(.42,3,'malta7'); g.data.materials[0]=mat('malta_g',c=tuple(COL_F),r=.6)[0]; g.hide_render=False
    def anim(f):
        t=fra(min(128,max(16,f)),16,128); x,y=dov(t); v=1-sm(fra(f,2,16))+sm(fra(f,130,146)); w=math.sin(f*.9)*.6*(v<.02); Q.metti(t if f>16 else -.2,C,.045,.35); c.matrix_basis=W0@Matrix.Translation((x+w,y+4.5-6*v,-1.75+14*v))@Matrix.Rotation(math.radians(180+16*math.sin(f*.21)),4,'Z')@Matrix.Rotation(math.radians(13),4,'X'); g.location=v3(x+.8*w,y+.6-6*v,-1.6+14*v); g.scale=(.42*(1-.0*t),.34,.24)
    return dict(n=150,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.cazzuola')+[Q.M.o,g],mar=.02)
def secca7(P,col=None): X,Y=griglia7(); H1,n1,n2=prima7(X,Y); u1=np.abs(np.sin((X*.62+Y*.78+1.2*n1)*.62)); u2=np.abs(np.sin((X*.62-Y*.78+1.2*n1)*.62)); r=(u1<.085); r2=(u2<.085); H=np.where(r|r2,H1-.42,np.where((u1<.15)|(u2<.15),H1+.10,H1)); M=Campo(-20.05,20.05,39.95,80.05,.22,m_malta('malta_s7',.95),'malta7'); C=(COL_S if col is None else col)*(1+.20*n2[...,None]+.12*n1[...,None])*np.where(r|r2,.62,1.)[...,None]; M.metti(H,C); return M,H,C
@ripresa
def c07_secca(): P=muro7(); secca7(P); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
@ripresa
def c07_liscia():
    P=muro7(); M,H0,_=secca7(P,COL_S*.72); X,Y=griglia7(); n1=rum2(X,Y,7,41,4)-.5; n2=rum2(X,Y,1.0,43,3)-.5; H1=LIV2+.05*n1+.025*n2; PT=[(-12,50),(-12,72),(-1,73),(-1,48),(11,48),(12,71),(4,70),(-10,58),(8,52),(12,66)]; T_,dov=scia7(PT,X,Y,(6.6,12.2)); T_=T_+.03*(rum2(X,Y,5,17,3)-.5)+.01; Q=Malta7(P,H0,H1,T_,m=m_malta('malta_l7',.55)); C=np.array((.36,.345,.31))*(1+.12*n2[...,None]+.08*n1[...,None]); A_,c=attrezzo('frattazzo')
    def anim(f):
        t=fra(min(120,max(16,f)),16,120); x,y=dov(t); v=1-sm(fra(f,2,16))+sm(fra(f,122,136)); Q.metti(t if f>16 else -.2,C,.05,.35); c.matrix_basis=W0@Matrix.Translation((x+4*v,y-4*v,LIV2+.10+13*v))@Matrix.Rotation(math.radians(10*math.sin(f*.16)),4,'Z')@Matrix.Rotation(math.radians(90-3),4,'X')
    return dict(n=140,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.frattazzo')+[Q.M.o],mar=.02)
def finita7(P,col=(.50,.465,.41)): X,Y=griglia7(); n1=rum2(X,Y,7,41,4)-.5; n2=rum2(X,Y,1.0,43,3)-.5; M=Campo(-20.05,20.05,39.95,80.05,.22,m_malta('malta_f7',.95),'malta7'); M.metti(LIV2+.05*n1+.025*n2,np.array(col)*(1+.10*n2[...,None]+.08*n1[...,None])); return M
@ripresa
def c07_staggia():
    P=muro7(((7,83,50),(0,62.5,0),42,8,(0,63,0))); finita7(P); al,_=mat('allum7',c=(.66,.67,.68),m=1.,r=.30); o=scatola('staggia',(0,0,0),(6.4,.50,.18),al,.012); o['nome']='staggia7'; sp=scatola('spes',v3(3.0,62.0,-.5),(.8,.10,.05),mat('ottone_r',c=(.70,.50,.20),m=1.,r=.26)[0],.004); sp['nome']='spessore7'; sp.hide_render=True
    def anim(f): a=1-sm(fra(f,3,24)); b=sm(fra(f,32,56)); o.location=v3(0,75-24*b+3*a,2.5+13*a)
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[o],mar=.03)
@ripresa
def c07_secchio():
    luce_stanza('apartment',330,.75,[('f',(-9,-9,12),(0,0,.3),(6,6),1300,(1,.985,.96)),('r',(10,-7,8),(0,0,.3),(6,6),420,(.97,.98,1))]); cartone2(-70,70,-60,50); go,_=mat('secchio7',c=(.025,.025,.028),r=.55); V,F=tornio([(.001,.0),(1.05,.0),(1.12,.04),(1.42,2.55),(1.50,2.60),(1.50,2.68),(1.38,2.70),(1.02,.10),(.001,.10)],72); o=oggetto('secchio7',V,F,go); o.location=v3(0,.6,0); o['nome']='secchio7'; w=mat('acqua_s7',c=(.36,.35,.32),r=.03,coat=.8,spec=.7)[0]; q=oggetto('acqua_s7',*tornio([(1.28,1.72),(.001,1.72)],72),w); q.location=v3(0,.6,0); q['nome']='acqua_s7'; ac,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); t=tubo([Vector((1.52*math.cos(a),-1.52*math.sin(a)*.35-.10*math.sin(a),2.6-1.25*math.sin(a)*.4)) for a in np.linspace(0,math.pi,40)],.030,10,ac,'manico'); t.location=v3(0,.6,0); t['nome']='secchio7'; A_,c=attrezzo('cazzuola'); c.matrix_basis=W0@Matrix.Translation((22,1.4,12))@Matrix.Rotation(math.radians(-38),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X'); B_,d=attrezzo('frattazzo'); d.matrix_basis=W0@Matrix.Translation((-27,1.0,14))@Matrix.Rotation(math.radians(24),4,'Y'); rg=np.random.default_rng(4); mg=mat('malta_g',c=tuple(COL_S),r=.9)[0]
    for i in range(46): g=grumo(rg.uniform(.03,.16),i*1.3,'malta7'); g.data.materials[0]=mg; g.location=v3(rg.uniform(-34,34),.9,rg.uniform(14,32)); g.hide_render=False
    cam_cm((10,62,86),(0,11,4),42,11,(0,14,6)); return dict(n=1,anim=lambda f:None,camp=18,lastra=80)
