
for _p in ('/home/claude/corso/lezioni/M02/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CM3=((16,62,96),(-7,35,43),52,8,(-7,37,44))
@ripresa
def m03_tappo():
    Z=auto1(CM3); c=Vector((-7,37.3,43)); A_,u=attrezzo('chiave_rullino')
    def giro(f,C=18,F0=18):
        k=max(0.,(f-F0)/C); j=min(2,int(k)); u_=k-j; a=sm(min(1.,u_/.62)); t=sm(max(0.,min(1.,(u_-.62)/.38))) if j<2 else 0.
        return 60*(j+a),1.5*math.sin(math.pi*t),60*(a-t)
    def anim(f):
        e=1-sm(fra(f,2,16)); g,alza,th=giro(f); fu=sm(fra(f,66,80)); w=sm(fra(f,76,100)); s=sm(fra(f,98,116)); su=.5*g/180+1.0*w
        Z.metti('a.tappo_ad',Matrix.Translation(c+Vector((6*s,su+10*s,6*s)))@Matrix.Rotation(math.radians(g+430*w),4,'Y')@Matrix.Translation(-c)@Z.MW['a.tappo_ad'])
        u.matrix_basis=W0@Matrix.Translation(c+Vector((6*e+36*fu,.9+min(su,.5)+alza+9*e+12*fu,9*e+32*fu)))@Matrix.Rotation(math.radians(90+th),4,'Y')
    return dict(n=122,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_rullino')+Z.oggetti('a.tappo_ad'),mar=.03)
@ripresa
def m03_riempi():
    Z=auto1(((22,72,108),(-1.5,43.5,43),41,8,(-6,40,44)),via=('a.tappo_ad',)); A_,u=attrezzo('brocca'); B7=json.load(open('/home/claude/corso/fabbrica/misure_attrezzi.json'))['brocca']; m=acqua(sporca=.35,nome='chiara9b',tinta=(.62,.82,.92)); J=GettiD([(-7.0,43.1,43.3)],[(-.8,-5,-.6)],[.44],m=m,fondo=37.6,n=22,k=12,rompi=2.,seme=3); J2=GettiD([(-7+1.5*math.cos(a),37.5,43+1.5*math.sin(a)) for a in (.3,1.2,2.0)],[(9*math.cos(a),4,9*math.sin(a)) for a in (.3,1.2,2.0)],[.30,.36,.28],m=m,fondo=26.,n=22,k=9,rompi=1.2,seme=5)
    def anim(f): e=1-sm(fra(f,2,25))+sm(fra(f,75,95)); a=sm(fra(f,6,21))-sm(fra(f,73,90)); u.matrix_basis=W0@Matrix.Translation((-6.2+12*e,42.3+8*e,44.0+24*e))@Matrix.Rotation(math.radians(-40),4,'Y')@Matrix.Rotation(math.radians(-38+66*a),4,'Z')@Matrix.Rotation(math.pi,4,'Y'); J.posa(f,1. if 24<f<76 else 0,da=24,fino=74); J2.posa(f,sm(fra(f,52,60)),da=52,fino=80)
    return dict(n=96,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.brocca')+[J.o,J2.o],mar=.03)
@ripresa
def m03_vuota():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; D=[]; cu,aq,ar=T('zin9',(.58,.60,.62)),T('acq1',(.16,.42,.52)),T('ari2',(.72,.80,.86))
    for x0,ok in ((-6.0,False),(6.0,True)):
        polig(P,[(x0-5.2,-6.4),(x0-1.6,-6.4),(x0-1.6,-2.6),(x0-1.9,-2.6),(x0-1.9,-6.1),(x0-4.9,-6.1),(x0-4.9,-2.6),(x0-5.2,-2.6)],T('ser9',(.20,.36,.30)),.004,'serbatoio9'); polig(P,[(x0-4.9,-6.1),(x0-1.9,-6.1),(x0-1.9,-3.4),(x0-4.9,-3.4)],aq,.006,'acqua'); L=[(x0-3.4,-5.2),(x0-3.4,.8),(x0-.4,.8)]; nastro_l(P,L,.80,cu,.010,'tubo_t'); nastro_l(P,L if ok else [(x0-3.4,-5.2),(x0-3.4,-3.4)],.50,aq,.008,'acqua'); ok or nastro_l(P,[(x0-3.4,-3.4),(x0-3.4,.8),(x0-.4,.8)],.50,ar,.008,'aria3'); L2=[(x0,2.0),(x0,5.6),(x0+4.4,5.6)]; nastro_l(P,L2,.80,cu,.010,'tubo_t'); nastro_l(P,L2,.50,aq if ok else ar,.008,'acqua' if ok else 'aria3'); G=Girante_s(P,x0+.2,.8,.95); G.piena(ok); W=Sciame(P,L+[(x0+.2,.8)]+L2,18,.12,T('bolle_t',(.86,.93,.97)),-.012,'acqua',4,.12) if ok else None; B=[polig(P,cerchio_p(0,0,.13,10),T('bolle_t',(.86,.93,.97)),-.006,'aria3') for _ in range(9)] if not ok else []; D.append((ok,x0,G,W,[(b,b.matrix_world.copy(),i) for i,b in enumerate(B)]))
    def anim(f):
        for ok,x0,G,W,B in D:
            G.gira(-f*.62); 
            if W: W.posa(f/34.)
            for b,m0,i in B: a=f*.31+i*.7; r=.5+.9*((i*37%10)/10.); b.matrix_world=Matrix.Translation(v3(x0+.2+r*math.cos(a),.8+r*math.sin(a),0))@m0
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=[o for d in D for o in [d[2].g]+(d[3].o if d[3] else [])+[b[0] for b in d[4]]],mar=.03)
@ripresa
def m03_fondo():
    P=foglio_s(((0,0,36),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; cu,aq,ar=T('zin9',(.58,.60,.62)),T('acq1',(.16,.42,.52)),T('ari2',(.72,.80,.86)); x0=1.0; polig(P,[(x0-9.6,-6.2),(x0-2.4,-6.2),(x0-2.4,-1.6),(x0-2.75,-1.6),(x0-2.75,-5.85),(x0-9.25,-5.85),(x0-9.25,-1.6),(x0-9.6,-1.6)],T('ser9',(.20,.36,.30)),.004,'serbatoio9'); polig(P,[(x0-9.25,-5.85),(x0-2.75,-5.85),(x0-2.75,-2.6),(x0-9.25,-2.6)],aq,.006,'acqua'); L=[(x0-6.0,-3.6),(x0-6.0,2.4),(x0-.4,2.4)]; nastro_l(P,L,1.3,cu,.010,'tubo_t'); nastro_l(P,L,.86,ar,.0085,'aria3'); C=[(v.x,v.y) for v in curva([Vector((a,b,0)) for a,b in L],.1,.05)]; S_=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(C,C[1:])])]; X=[c[0] for c in C]; Y=[c[1] for c in C]; W=[nastro_l(P,tratto_l(X,Y,S_,0,S_[-1]*u),.86,aq,.008,'acqua') for u in np.linspace(1.,.10,18)]; G=Girante_s(P,x0+.4,2.4,1.1); polig(P,[(x0-6.9,-5.2),(x0-5.1,-5.2),(x0-5.1,-3.4),(x0-6.9,-3.4)],T('ott1',(.80,.58,.20)),.002,'fondo9',[[(x0-6.55,-4.95),(x0-5.45,-4.95),(x0-5.45,-3.6),(x0-6.55,-3.6)]]); polig(P,[(x0-6.55,-4.95),(x0-5.45,-4.95),(x0-5.45,-3.6),(x0-6.55,-3.6)],aq,.003,'acqua'); pi=polig(P,[(x0-6.45,-4.30),(x0-5.55,-4.30),(x0-5.55,-4.05),(x0-6.45,-4.05)],T('acs2',(.62,.64,.67)),-.002,'fondo9'); polig(P,cerchio_p(x0-6.3,-4.48,.17,9),T('sab3t',(.62,.22,.07)),-.004,'sabbia3'); fr=freccia_p(P,[(x0-6.0,-.2),(x0-6.0,-2.4)],.26,T('ro1',(.98,.45,.30)),-.014,'verso9'); lu=polig(P,[(9.0+1.3*math.cos(t),4.6+1.3*math.sin(t)) for t in np.linspace(-.9,2.6,24)]+[(9.0+.95*math.cos(t)+.55,4.6+.95*math.sin(t)+.1) for t in np.linspace(2.4,-.7,20)],T('ge1',(.95,.85,.35)),-.01,'notte9')
    def anim(f): t=fra1(f,10,66); j=min(17,int(t*17.99)); [setattr(o,'hide_render',i!=j) for i,o in enumerate(W)]; G.piena(t<.12); [setattr(o,'hide_render',not(6<f<66 and f%14<10)) for o in fr]
    return dict(n=78,anim=anim,camp=8,lastra=48,mobili=W+[G.ac,G.ar]+fr,mar=.03)
@ripresa
def m03_dieci():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; cu,aq=T('zin9',(.58,.60,.62)),T('acq1',(.16,.42,.52)); D=[]
    for x0,h,ok in ((-6.4,5.2,True),(6.4,10.6,False)):
        polig(P,[(x0-3.4,-6.9),(x0+1.4,-6.9),(x0+1.4,-4.6),(x0-3.4,-4.6)],aq,.01,'acqua'); y1=-5.4+h; nastro_l(P,[(x0-1.8,-6.2),(x0-1.8,y1),(x0+.6,y1)],.84,cu,.008,'tubo_t'); lim=min(y1,-5.4+7.6); W=[nastro_l(P,[(x0-1.8,-6.2),(x0-1.8,-5.4+(lim+5.4)*k)]+([(x0+.6,y1)] if ok and k==1 else []),.54,aq,.006,'acqua') for k in np.linspace(.12,1,12)]; G=Girante_s(P,x0+1.2,y1,.72); G.piena(ok); nastro_l(P,[(x0-3.0,-5.4),(x0-3.0,y1)],.10,T('sc3',(.97,.97,.95)),-.01,'altezza9'); testo_p(P,x0-4.75,(-5.4+y1)/2,.95,'5 m' if ok else '12 m',T('sc3',(.97,.97,.95)),-.02,'gradi5'); F=[freccia_p(P,[(x0+d,-3.0),(x0+d,-4.4)],.20,T('ro1',(.98,.45,.30)),-.014,'aria_peso9') for d in (-.5,.7)]; D.append((ok,W,G,F))
    def anim(f):
        for ok,W,G,F in D: j=min(11,int(fra1(f,8,50)*11.99)); [setattr(o,'hide_render',i!=j) for i,o in enumerate(W)]; G.gira(-f*.6)
    return dict(n=66,anim=anim,camp=8,lastra=48,mobili=[o for d in D for o in d[1]+[d[2].g]],mar=.03)
