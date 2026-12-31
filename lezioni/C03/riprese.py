
for _p in ('/home/claude/corso/lezioni/C02/riprese.py','/home/claude/corso/lezioni/comuni/tubi.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
C3_V=((10,69,66),(-3,60.5,-3),42,7,(-4,60,-4)); C3_P=((5,66,42),(-3.6,60.2,-4),46,8,(-4,60,-4)); YA,YB=65.,54.5
BLU=(.045,.16,.42); ROS=(.50,.045,.03)
def muro3(cam=C3_V,g0=44.5,g1=76.5,nudo=True,tubo_=True):
    P=parete2(cam,(1,2,3,4)); P.C.metti(P.Hf,P.colori(P.Hf)); torcia_luce((14,84,78),(-3,60,-4),20); posa_t([guaina(20,115,ROS,nome='tubo_caldo')]+multistrato(19,116,'tubo_caldo'),PX_C); posa_t([guaina(20,g0,BLU,nome='guaina'),guaina(g1,115,BLU,nome='guaina')],PX_F); T=None
    if tubo_: T=posa_t(multistrato(19,116,'tubo_freddo'),PX_F); 
    return P,T
def buco3(y=60.,z=PZ+1.0): bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); h=cil('foro',[(.17,.0),(.001,.0)],bu,20); h.matrix_world=Matrix.Translation(v3(PX_F+.10,y,z+.01))@Matrix.Rotation(math.radians(90),4,'X'); return h
@ripresa
def c03_chiodo():
    sala_sez(((4.6,1.4,33),(4.6,-.2,0),62,11,(4.6,0,0))); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio
    for nome,a,b,c in (('piastrelle',0,.8,(.86,.84,.78)),('muro',.8,1.15,(.66,.64,.60)),('muro',1.15,2.7,(.55,.52,.47)),('muro',2.7,3.05,(.62,.26,.13)),('muro',7.0,10.4,(.62,.26,.13))): polig(P,[(a,-8),(b,-8),(b,8),(a,8)],T('tg3_%d'%int(a*10),c),.3,nome)
    polig(P,[(3.05,-8),(7.0,-8),(7.0,8),(3.05,8)],T('tg3_vuoto',(.30,.28,.26)),.9,'muro')
    for a,b,c,n_ in ((3.25,4.0,(.08,.24,.60),'guaina'),(6.0,6.75,(.08,.24,.60),'guaina'),(4.0,4.09,(.86,.87,.87),'tubo_freddo'),(4.09,4.13,(.52,.53,.55),'tubo_freddo'),(4.13,4.2,(.86,.87,.87),'tubo_freddo'),(5.8,5.87,(.86,.87,.87),'tubo_freddo'),(5.87,5.91,(.52,.53,.55),'tubo_freddo'),(5.91,6.0,(.86,.87,.87),'tubo_freddo')): polig(P,[(a,-8),(b,-8),(b,8),(a,8)],T('tg3_%s%d'%(n_[:2],int(a*100)),c),.0,n_)
    F=Faccia(P,4.2,5.8,-8,8,.03,d=-.03); F.mostra(F.livello(F.zona([np.array([(4.2,-8),(5.8,-8),(5.8,8),(4.2,8)])]),9)); ac,_=mat('acciaio5',c=(.55,.56,.57),m=1.,r=.3); V,F_=tornio([(.001,-.62*K*10*.0),(.012,.0),(.016,.06),(.016,.60),(.034,.603),(.034,.622),(.001,.622)],24); ch=oggetto('chiodo3',V,F_,ac); ch['nome']='chiodo3'; bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); cn=polig(P,[(0,-.17),(4.3,-.17),(4.3,.17),(0,.17)],bu,-.04,'foro'); R=[Rivolo([(4.25-.06*i,.0,.10) for i in range(70)]+[(0-.10*i,-.0008*i*i,.10) for i in range(1,60)],None,.15,.12,m=filo_acqua(),norm=(0,0,1),onde=.35,nome='getto',seme=5)]
    def anim(f):
        a=sm(fra(f,6,12))*.35+sm(fra(f,18,24))*.35+sm(fra(f,30,36))*.30; u=sm(fra(f,46,58)); x=4.55*a-8.5*u; ch.matrix_world=Matrix.Translation(P(x,0,-.12))@Matrix.Rotation(-math.pi/2,4,'Y'); cn.hide_render=bool(f<47); R[0].posa(f*1.1,max(0,fra(f,50,62)))
    return dict(n=78,anim=anim,camp=8,lastra=44,mobili=[ch,cn]+[r.o for r in R],mar=.03)
@ripresa
def c03_nastro():
    P,T=muro3(C3_P); na,n=mat('nastro3',c=(.20,.21,.22),r=.42,coat=.2); O=[]
    for k in range(9): y=57.6+.62*k; o=cil('nastro3',[(1.02,y-.42),(1.075+.02*(k%2),y-.40),(1.085+.02*(k%2),y+.40),(1.02,y+.42)],na,40); o.matrix_world=Matrix.Translation(v3(PX_F,0,PZ))@Matrix.Translation((0,0,y*K))@Matrix.Rotation(.10*(1 if k%2 else -1),4,'Y')@Matrix.Translation((0,0,-y*K)); O.append(o)
    B=bvh_di(O+T); R=[]
    for i,(x0,y0,s) in enumerate(((-4.3,62.6,3),(-3.5,57.4,6),(-4.0,58.6,8))):
        L=[]
        for y in np.linspace(y0,45.2,24): h=B.ray_cast(v3(x0+.16*math.sin(y*.7+i),y,6),Vector((0,1,0)),3)[0]; L.append((x0+.16*math.sin(y*.7+i),y,(-h.y/K if h else -3.9)+.03))
        R.append(Rivolo(L,None,.34,.14,m=acqua(sporca=.42,nome='getto_i',tinta=(.86,.88,.88)),norm=(0,0,1),onde=.8,nome='perdita',seme=s))
    def anim(f): [r.posa(f*.8,sm(fra(f,4+i*8,30+i*8))) for i,r in enumerate(R)]
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=[r.o for r in R],mar=.03)
@ripresa
def c03_guaina():
    P,T=muro3(C3_V); g=guaina(44.5,76.5,BLU,nome='guaina'); posa_t(g,PX_F); fo=buco3(60,PZ+1.74); A_,c=attrezzo('cutter'); bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); t_=scatola('fessura3',(0,0,0),(.014,.02,1),bu); t_['nome']='guaina'; G=gruppo_t([g,t_,fo],None); buco3()
    def anim(f):
        t=fra(min(52,max(12,f)),12,52); y=76-31*t; v=1-sm(fra(f,2,12))+sm(fra(f,53,64)); c.matrix_basis=W0@asse_y((PX_F+.9+7*v,y+3*v,PZ+1.42+13*v),(.30,.52,.80),90); h=max(.02,31.4*t); t_.matrix_basis=Matrix.Translation(v3(PX_F+.9,76.4-h/2,PZ+1.50))@Matrix.Rotation(.55,4,'Z')@Matrix.Diagonal((1,1,h*K,1)); e=sm(fra(f,66,92)); G.matrix_world=Matrix.Translation(v3(9*e,-4*e,26*e))@Matrix.Translation(v3(PX_F,60,PZ))@Matrix.Rotation(-.5*e,4,'Y')@Matrix.Translation(-v3(PX_F,60,PZ)); [setattr(o,'hide_render',bool(e>.98)) for o in (g,t_,fo)]
    return dict(n=98,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.cutter')+[g,t_,fo],mar=.03)
def tubi3(y0=None,y1=None):
    return posa_t(multistrato(19,YB if y0 is None else y0,'tubo_freddo'),PX_F),posa_t(multistrato(YA if y1 is None else y1,116,'tubo_freddo'),PX_F)
@ripresa
def c03_taglia():
    P,_=muro3(((10,101,47),(-2.6,61.0,-2.5),40,7,(-4,61,-4)),tubo_=False); tubi3(); M=posa_t(multistrato(YB+.02,YA-.02,'tratto3'),PX_F); fo=buco3(); S=Cesoia()
    def anim(f):
        g=f if f<62 else f-62; y=YA if f<62 else YB; v=1-sm(fra(g,2,14))+sm(fra(g,40,54)); S.posa(PX_F+5*v,y+1.5*v,PZ+17*v,58,0); S.apri(40*(1-sm(fra(g,18,34))+sm(fra(g,36,42)))); d=.05*(sm(fra(f,30,34))+0); 
        for o in M: o.location=v3(PX_F,-.03*(f>34)-.0*(f>96),PZ)
    return dict(n=120,anim=anim,camp=8,lastra=48,mobili=S.oggetti+M,mar=.03)
@ripresa
def c03_togli():
    P,_=muro3(C3_V,tubo_=False); tubi3(); M=posa_t(multistrato(YB+.05,YA-.05,'tratto3'),PX_F); fo=buco3(); E=gruppo_t(M+[fo],None); G=[goccia_mesh('goccia') for _ in range(5)]
    def anim(f):
        e=sm(fra(f,3,34)); b=v3(PX_F,60,PZ); E.matrix_world=Matrix.Translation(v3(8*e,2.5*e,26*e))@Matrix.Translation(b)@Matrix.Rotation(.42*e,4,'Y')@Matrix.Rotation(-.10*e,4,'X')@Matrix.Translation(-b)
        for i,g in enumerate(G): u=(f-8-i*4)/24; y=YA-.3-490*u*u; g.hide_render=bool(u<0 or y<40); g.location=v3(PX_F+.1*(i%3-1),y,PZ+.4); g.scale=(.030,.030,.042)
    return dict(n=44,anim=anim,camp=8,lastra=52,mobili=M+[fo]+G,mar=.03)
@ripresa
def c03_calibra():
    P,_=muro3(C3_P,tubo_=False); tubi3(); C=Calibratore(.80); wh,_=mat('truc3',c=(.86,.87,.87),r=.5); S=Schegge(26,lambda t:(PX_F,YB+.1,PZ),24,60,(.02,.07),3,40.,((.86,.87,.87),(.80,.81,.82)),'truciolo',(-20,60),False)
    def anim(f): t=fra(min(64,max(20,f)),20,64); v=1-sm(fra(f,4,18)); u=sm(fra(f,66,84)); C.posa(PX_F+2*(v+u),YB-2.62+.10*(1-t)+9.5*(v+u),PZ+1.0*(v+u),-360*2.6*t); S.metti(f)
    return dict(n=90,anim=anim,camp=8,lastra=48,mobili=C.oggetti+S.oggetti,mar=.03)
# ---------- tagliato: il bordo vivo taglia la gomma, il bordo smussato no; e come chiude la pressatura ----------
def sez3(cam):
    from types import SimpleNamespace; S=SimpleNamespace(); sala_sez(cam); P=S.P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; ot,_=mat('ottone_2',c=(.72,.50,.19),m=1.,r=.26); ino,_=mat('inox_p',c=(.56,.57,.58),m=1.,r=.24); bi,_=mat('multi_b',c=(.80,.81,.81),r=.33); S.T=T
    S.ins=giro(P,[(.58,-3.4),(.76,-3.4),(.76,-2.62),(.66,-2.55),(.66,-2.18),(.76,-2.11),(.76,-1.52),(.66,-1.45),(.66,-1.08),(.76,-1.01),(.76,-.1),(1.32,-.1),(1.32,1.4),(.58,1.4)],0,0,0,ot,T('ott3',(.80,.58,.20)),'inserto3',56); return S
def tubo_sez3(S,smusso,nome='tubo3'):
    P=S.P; T=S.T; bi,_=mat('multi_b',c=(.80,.81,.81),r=.33); q=[(.80,-7),(1.0,-7),(1.0,0),(.80,0)] if not smusso else [(.80,-7),(1.0,-7),(1.0,-.05),(.97,0),(.93,0),(.80,-.22)]; o=giro(P,q,0,0,0,bi,T('mul3',(.88,.89,.89)),nome,56); a=polig(P,[(.885,-7),(.925,-7),(.925,-.02 if not smusso else -.03),(.885,-.02 if not smusso else -.08)],T('alu3',(.46,.47,.49)),-.02,nome); b=polig(P,[(-.885,-7),(-.925,-7),(-.925,-.02),(-.885,-.02 if not smusso else -.08)],T('alu3',(.46,.47,.49)),-.02,nome); return [o,a,b]
@ripresa
def c03_bordo():
    return bordo3(False)
@ripresa
def c03_smusso():
    return bordo3(True)
def bordo3(sm_):
    S=sez3(((1.5,-1.55,11.2),(.62,-1.75,0),62,10,(.7,-1.7,0))); P=S.P; T=S.T; O=tubo_sez3(S,sm_); B=[o.matrix_world.copy() for o in O]; up=P.asse(P.v); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); G=[]
    def anello(y,w,h,r0=.66): R_=[(r0,y-h/2)]+[(r0+w*math.sin(math.pi*k/12)**.7,y-h/2+h*k/12) for k in range(1,12)]+[(r0,y+h/2)]; return R_
    for y in (-2.365,-1.265): G.append((giro(P,anello(y,.20,.34),0,0,0,go,T('gom3',(.62,.10,.06)),'gomma3',48),giro(P,anello(y,.14,.40),0,0,0,go,T('gom3',(.62,.10,.06)),'gomma3',48),giro(P,[(.66,y-.17),(.80,y-.15),(.80,y+.02),(.70,y+.05),(.66,y+.10)],0,0,0,go,T('gom3',(.62,.10,.06)),'gomma3',48),y))
    C=[polig(P,q,T('gom3',(.62,.10,.06)),-.05,'gomma3') for q in ([(.79,.0),(.90,.10),(1.02,.04),(.97,-.05),(.88,-.0)],[(-.79,.0),(-.90,.10),(-1.02,.04),(-.97,-.05),(-.88,-.0)])] if not sm_ else []; MC=[c.matrix_world.copy() for c in C]
    def anim(f):
        t=fra(min(62,max(4,f)),4,62); y=-3.7+3.55*t; [setattr(o,'matrix_world',Matrix.Translation(up*y*K)@b) for o,b in zip(O,B)]
        for a,b,c,yy in G: q=y>yy-.12; a.hide_render=bool(q); b.hide_render=bool(not q or not sm_); c.hide_render=bool(not q or sm_)
        for o,b in zip(C,MC): o.matrix_world=Matrix.Translation(up*(max(y,-2.3))*K+up*.10*K)@b; o.hide_render=bool(y<-2.4)
    return dict(n=70,anim=anim,camp=8,lastra=44,mobili=O+[q for g in G for q in g[:3]]+C,mar=.03)
# ---------- il raccordo telescopico ----------
def inclina3(g): b=v3(PX_F,80,PZ); return Matrix.Translation(b)@Matrix.Rotation(math.radians(g),4,'X')@Matrix.Translation(-b)
@ripresa
def c03_metti():
    P,_=muro3(C3_V,tubo_=False); a,b=tubi3(); R=Telescopico(); B=[o.matrix_world.copy() for o in b]
    def anim(f):
        t=sm(fra(f,20,42)); g=-12*sm(fra(f,4,16))*(1-sm(fra(f,50,66))); v=1-sm(fra(f,2,18)); I=inclina3(g); [setattr(o,'matrix_world',I@m) for o,m in zip(b,B)]; R.E.matrix_world=Matrix.Translation(v3(5*v,-2*v,14*v))@I@Matrix.Translation(v3(PX_F,YA-2.9*(1-t),PZ)); R.vede(0,t>.95)
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=R.oggetti+b,mar=.03)
@ripresa
def c03_finestra():
    P,_=muro3(((-1.2,67.5,20),(-3.9,64.7,-4),58,9,(-4,64.8,-3.6)),tubo_=False); a,b=tubi3(); R=Telescopico()
    def anim(f): t=sm(fra(f,4,34)); R.posa(PX_F,YA-1.9*(1-t),PZ); R.vede(0,t>.93)
    return dict(n=46,anim=anim,camp=10,lastra=64,mobili=R.su,mar=.03)
@ripresa
def c03_allunga():
    P,_=muro3(C3_P,tubo_=False); tubi3(); R=Telescopico(); R.posa(PX_F,YA,PZ); R.vede(0,True)
    def anim(f): t=sm(fra(f,6,44)); R.apri(6.8+(YA-YB-6.8)*t); R.vede(1,t>.97)
    return dict(n=54,anim=anim,camp=8,lastra=48,mobili=R.giu,mar=.03)
def fatto3(pr=(True,True)): R=Telescopico(); R.posa(PX_F,YA,PZ); R.apri(YA-YB); [R.vede(k,True) for k in (0,1)]; [R.pressato(k,pr[k]) for k in (0,1)]; return R
@ripresa
def c03_pressa():
    P,_=muro3(C3_V,tubo_=False); tubi3(); R=fatto3((False,False)); T=Pressa()
    def anim(f):
        k=0 if f<66 else 1; g=f-66*k; y=YB-1.38 if k==0 else YA+1.38; v=1-sm(fra(g,2,16)) if k==0 or g>40 else 0; v=(1-sm(fra(g,2,16)) if k==0 else 0)+sm(fra(g,48,60))*(1 if k else .28); y0=YB-1.38; m=sm(fra(f,60,74)); yy=y0+(YA+1.38-y0)*m; a=16*(1-sm(fra(g,18,34))+sm(fra(g,38,46))) if k==0 else 16*(1-sm(fra(g,14,30))+sm(fra(g,34,42))); q=(1-sm(fra(f,2,16)))+.22*(sm(fra(f,48,56))-sm(fra(f,74,80)))+sm(fra(f,110,124)); T.posa(PX_F,yy+.12*math.sin(f*2.2)*(18<g<34),PZ+22*q,78); T.apri(a); R.pressato(1,f>=33); R.pressato(0,f>=66+29)
    return dict(n=126,anim=anim,camp=8,lastra=48,mobili=T.oggetti+R.oggetti,mar=.03)
@ripresa
def c03_dentro():
    S=sez3(((2.0,-1.0,20),(.25,-1.3,0),62,10,(.3,-1.3,0))); P=S.P; T=S.T; go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); ino,_=mat('inox_p',c=(.56,.57,.58),m=1.,r=.24); bi,_=mat('multi_b',c=(.80,.81,.81),r=.33); V=[]
    for pr in (0,1):
        d=.075 if pr else 0; L=[]; ond=lambda r,y: r-d*(math.exp(-((y+.95)/.24)**4)+math.exp(-((y+2.05)/.24)**4)); Y=np.linspace(-2.75,-.12,60); est=[(ond(1.17,y),y) for y in Y]; int_=[(ond(1.03,y),y) for y in Y[::-1]]; L.append(giro(P,est+int_,0,0,0,ino,T('ino3',(.50,.52,.55)),'boccola3',56)); Y2=np.linspace(-2.75,-.12,60); q=[(ond(1.0,y),y) for y in Y2]+[(ond(.80,y),y) for y in Y2[::-1]]; L.append(giro(P,[(.80,-7),(1.0,-7)]+q,0,0,0,bi,T('mul3',(.88,.89,.89)),'tubo3',56)); al=[(ond(.92,y),y) for y in np.r_[-7,Y2]]+[(ond(.885,y),y) for y in np.r_[-7,Y2][::-1]]; L.append(polig(P,al,T('alu3',(.46,.47,.49)),-.02,'tubo3')); L.append(polig(P,[(-a,b) for a,b in al],T('alu3',(.46,.47,.49)),-.02,'tubo3'))
        for y in (-2.365,-1.265): w,h=((.145,.34) if not pr else (.10,.37)); L.append(giro(P,[(.66,y-h/2)]+[(.66+w*min(1,1.5*math.sin(math.pi*k/12)),y-h/2+h*k/12) for k in range(1,12)]+[(.66,y+h/2)],0,0,0,go,T('gom3',(.62,.10,.06)),'gomma3',48))
        V.append(L)
    giro(P,[(1.02,-.10),(1.36,-.10),(1.36,.35),(1.02,.35)],0,0,0,bi,T('ott3',(.80,.58,.20)),'inserto3',56); F=Faccia(P,-1.4,1.4,-7,1.6,.02,d=-.03); F.mostra(F.livello(F.zona([np.array([(-.58,-3.4),(-.79,-3.5),(-.79,-7),(.79,-7),(.79,-3.5),(.58,-3.4),(.58,1.4),(-.58,1.4)])]),9)); ac,_=mat('gan3',c=(.42,.43,.45),m=1.,r=.35); J=[]
    for s_ in (1,-1):
        G=[(1.22,-3.0),(1.22,-2.32),(1.13,-2.24),(1.13,-1.86),(1.22,-1.78),(1.22,-1.22),(1.13,-1.14),(1.13,-.76),(1.22,-.68),(1.22,-.30),(3.1,-.30),(3.1,-3.0)]; o=polig(P,[(s_*a,b) for a,b in G],T('gan3',(.33,.34,.37)),-.10,'ganascia3'); J.append((o,o.matrix_world.copy(),s_))
    ux=P.asse(P.u)
    def anim(f): t=sm(fra(f,8,30)); u=sm(fra(f,44,58)); q=(1-t)*1.5+u*2.6; [setattr(o,'matrix_world',Matrix.Translation(ux*s_*(q+.0)*K*1.0)@m) for o,m,s_ in J]; [setattr(o,'hide_render',bool((f<30)!=(k==0))) for k in (0,1) for o in V[k]]
    return dict(n=66,anim=anim,camp=8,lastra=44,mobili=[o for o,*_ in J]+V[0]+V[1],mar=.03)
@ripresa
def c03_carta():
    P,_=muro3(C3_V,tubo_=False); tubi3(); fatto3(); o,bagna_=carta1(); bagna_(-1.)
    def anim(f): s=1-sm(fra(f,3,24)); m=sm(fra(f,34,52)); o.location=v3(PX_F+.6+13*s,YB-1+12.0*m-6*s,PZ+2.4+15*s); o.rotation_euler=(-.10,.05+.12*math.sin(f*.4)*(1-s),.10); o.scale=(.62,.62,.62)
    return dict(n=60,anim=anim,camp=8,lastra=48,mobili=[o],mar=.03)
@ripresa
def c03_chiudi():
    P,_=muro3(C3_V,tubo_=False); tubi3(); fatto3(); g=guaina(44.6,76.4,BLU,r=2.1,ri=1.55,nome='guaina'); posa_t(g,PX_F); bu,_=mat('nastro_b3',c=(.06,.20,.50),r=.5); t_=scatola('fes',v3(PX_F+1.5,60.5,PZ+1.52),(.05,.02,3.1),bu,.004); t_.rotation_euler=(0,0,.78); t_['nome']='guaina'; E=gruppo_t([g,t_],None)
    def anim(f): s=1-sm(fra(f,3,34)); E.matrix_world=Matrix.Translation(v3(11*s,-3*s,24*s))
    return dict(n=44,anim=anim,camp=8,lastra=48,mobili=[g,t_],mar=.03)
def telefono3(M,img=None):
    n_,_=mat('tel_n',c=(.02,.02,.022),r=.25,coat=.4); a=scatola('tel',(0,0,0),(.76,.085,1.60),n_,.035); m=bpy.data.materials.new('tel_s'); n=N(m); n.n.remove(n.b); f=None
    if img and os.path.isdir(OUT+img): L=sorted(q for q in os.listdir(OUT+img) if q.endswith('.jpg')); f=OUT+img+'/'+L[-1] if L else None
    if f:
        im=cv2.imread(f); h,w=im.shape[:2]; c=int(h*.74/1.42); x0=int(w*.5-c/2); q=TMP+'tel3.png'; cv2.imwrite(q,im[:,x0:x0+c]); i=bpy.data.images.load(q,check_existing=False); t=n('ShaderNodeTexImage',image=i); e=n('ShaderNodeEmission',{'Color':t.outputs[0],'Strength':.95})
    else: e=n('ShaderNodeEmission',{'Color':(.30,.34,.38,1),'Strength':.9})
    n.t.links.new(e.outputs[0],n.o.inputs[0]); s_=oggetto('schermo3',[(-.345,-.0445,-.71),(.345,-.0445,-.71),(.345,-.0445,.71),(-.345,-.0445,.71)],[(0,1,2,3)],m,False); u=s_.data.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',np.array([(0,0),(1,0),(1,1),(0,1)],np.float32).ravel()); b,_=mat('tel_b',c=(.9,.9,.9),r=.3); V,F=tornio([(.001,0),(.055,0),(.060,.004)],32); k=oggetto('tasto3',[(x,-z,y) for x,y,z in V],F,b); k.location=(0,-.046,-.60); O=[a,s_,k]
    for o in O: o['nome']='telefono'; o.matrix_world=M@o.matrix_basis
    return O
@ripresa
def c03_foto():
    P,_=muro3(((14,74,94),(1,60,-2),40,7,(0,60,0)),tubo_=False); tubi3(); fatto3(); g=guaina(44.6,76.4,BLU,r=2.1,ri=1.55,nome='guaina'); posa_t(g,PX_F); A_,c=attrezzo('metro_lungo'); c.matrix_basis=W0@Matrix.Translation((-24,.4,.4))@Matrix.Rotation(math.radians(-90),4,'X'); telefono3(Matrix.Translation(v3(16,63,35))@Matrix.Rotation(math.radians(8),4,'Z')@Matrix.Rotation(math.radians(-6),4,'X'),'c03_chiudi'); return dict(n=1,anim=lambda f:None,camp=16,lastra=72)
