
for _p in ('/home/claude/corso/lezioni/N03/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CN4=((-70,152,76),(-90,127,18),62,8,(-90,128,22))
@ripresa
def n04_goccia():
    Z=lineaN(((-74,142,70),(-90,125,18),60,8,(-90,126,22))); g=goccia_mesh(); q=goccia_mesh(); bpy.context.view_layer.update(); T=bvh_mondo([o for i in ('l.sar.premistoppa','l.sar') for o in Z.oggetti(i) if o.type=='MESH']); h=T.ray_cast(v3(-88.6,60,23.6),Vector((0,0,1)),12)[0]; y0=(h.z/K if h else 122.); p0=(-88.6,y0,23.6)
    def anim(f): u=f%30; r=.10+.20*min(1,u/23.); g.location=v3(p0[0],p0[1]-r*.8,p0[2]); g.scale=(r*K,)*3; g.hide_render=u>23; w=(u-23)/24.; y=p0[1]-.4-490*w*w; q.hide_render=not(w>=0 and y>p0[1]-22); q.location=v3(p0[0],y,p0[2]); q.scale=(.030,.030,.038)
    return dict(n=60,anim=anim,camp=10,lastra=72,mobili=[g,q],mar=.03)
def bad4(P,corsa=.75,anelli=4,k=2.05,colore=(.62,.44,.20)): return SarS(P,0,-14.2,k,anelli=anelli,corsa=corsa,lungo=5.,baderna=colore)
@ripresa
def n04_stringe():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); S=bad4(P); S.apri(.35); T=tinta_taglio; G=[Sciame(P,[(e*.42,-3.6),(e*.42,-1.2),(e*.42,1.2),(e*.55,2.4),(e*2.0,2.45),(e*4.2,1.7),(e*4.3,-2.5)],12,.15,T('sil2',(.24,.60,.82)),-.012,'perdita',4,.10) for e in (1,-1)]; Q=quota6(P,(5.2,1.35),(5.2,-.15),'spazio',2.6,0,.85); A0=[[(o,o.matrix_world.copy()) for o in L] for L in S.an]; yb=-14.2+5.40*2.05
    def anim(f):
        u=.42*sm(fra(f,26,60)); S.stringi(u); sq=1-u/(4*.31)*.62
        for i,L in enumerate(A0):
            for o,m in L: o.matrix_world=Matrix.Translation(v3(0,yb,0))@Matrix.Diagonal((1,1,sq,1))@Matrix.Translation(-v3(0,yb,0))@m
        [g.posa(f/34.,f<52) for g in G]; [setattr(o,'hide_render',f>24) for o in Q]
    return dict(n=74,anim=anim,camp=8,lastra=48,mobili=S.oggetti()+[o for L in S.an for o in L]+[o for g in G for o in g.o]+Q,mar=.03)
@ripresa
def n04_fondo():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); S=bad4(P,corsa=.02,anelli=3,colore=(.20,.15,.11)); S.apri(.35); T=tinta_taglio; G=[Sciame(P,[(e*.42,-3.6),(e*.42,-1.2),(e*.42,.3),(e*.55,.95),(e*2.0,1.0),(e*4.2,.4),(e*4.3,-3.5)],14,.17,T('sil2',(.24,.60,.82)),-.012,'perdita',4,.10) for e in (1,-1)]
    def anim(f): [g.posa(f/26.) for g in G]
    return dict(n=40,anim=anim,camp=8,lastra=48,mobili=[o for g in G for o in g.o],mar=.03)
@ripresa
def n04_dadi():
    Z=lineaN(CN4); A_,u=attrezzo('chiave_fissa'); C=((-94.6,128,20),(-85.4,128,20))
    def anim(f):
        k=0 if f<42 else 1; t=f-42*k; c=C[k]; e=1-sm(fra(t,2,14))+sm(fra(t,33,42)); g=-math.radians(60)*sm(fra(t,16,31)); g0=-math.radians(60) if (k==1) else 0.; gira_p(Z,'l.sar.dado_1',C[0],(0,1,0),g if k==0 else g0,(0,-.10*(sm(fra(f,16,31))),0)); gira_p(Z,'l.sar.dado_2',C[1],(0,1,0),g if k==1 else 0.,(0,-.10*(sm(fra(f,58,73))),0)); u.matrix_basis=W0@Matrix.Translation(Vector(c)+Vector((3*e,.3+9*e,14*e)))@Matrix.Rotation(g+math.radians(122),4,'Y')
    return dict(n=86,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_fissa')+Z.oggetti('l.sar.dado_1','l.sar.dado_2'),mar=.03)
@ripresa
def n04_estrai():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); S=bad4(P,corsa=2.2,colore=(.20,.15,.11)); S.apri(.35); T=tinta_taglio; ac,ot=T('acs2',(.62,.64,.67)),T('sir',(.78,.10,.05)); yb=-14.2+5.40*2.05
    cv=[tratti_p(P,[(1.0+(.26 if i%2 else -.26),i*.30) for i in range(9)],.13,ac,-.012,'cavatappi9'),polig(P,[(.92,2.5),(1.08,2.5),(1.08,6.2),(.92,6.2)],ac,-.012,'cavatappi9'),polig(P,[(-.1,6.2),(2.1,6.2),(2.1,6.75),(-.1,6.75)],ot,-.013,'cavatappi9')]; C0=[(o,o.matrix_world.copy()) for o in cv]; A0=[[(o,o.matrix_world.copy()) for o in L] for L in S.an][::-1]; n=[testo_p(P,-8.6,2.2,2.2,str(i+1),T('sc3',(.97,.97,.95)),-.03,'gradi5') for i in range(4)]
    def anim(f):
        for i,L in enumerate(A0):
            t=f-4-i*21; u=sm(fra(t,9,20)) if t<21 else 1.; [setattr(o,'matrix_world',Matrix.Translation(v3(7.2*sm(fra(t,14,20)) if t<21 else 0,6.4*u,0))@m) for o,m in L]; [setattr(o,'hide_render',t>=20) for o,_ in L]
        i=min(3,max(0,int((f-4)//21))); t=f-4-i*21; yt=yb+(3-i)*.31*2.05; dy=(3.2*(1-sm(fra(t,0,7)))+0)+6.4*(sm(fra(t,9,20)) if t<21 else 1.); [setattr(o,'matrix_world',Matrix.Translation(v3(7.2*sm(fra(t,14,20)),yt+dy,0))@m) for o,m in C0]; [setattr(o,'hide_render',(f-4-k*21)<9 or (f-4-(k+1)*21)>=9 and k<3) for k,o in enumerate(n)]
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=[o for L in S.an for o in L]+cv+n,mar=.03)
@ripresa
def n04_taglio():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ac,ba,ne=T('acs2',(.62,.64,.67)),T('bad9',(.62,.44,.20)),T('sis',(.20,.22,.25)); polig(P,[(-11,-1.5),(3.4,-1.5),(3.4,1.5),(-11,1.5)],ac,.004,'stelo9'); n=6; B=[polig(P,[(-9.2+i*1.55,-1.95),(-8.3+i*1.55,-1.95),(-7.3+i*1.55,1.95),(-8.2+i*1.55,1.95)],ba,0.,'baderna9') for i in range(n)]; ta=nastro_l(P,[(-9.6,-.7),(.8,.7)][:0] or [(-8.9,.62),(.6,-.62)],.14,ne,-.006,'taglio9'); L_=polig(P,[(0,0),(3.4,1.5),(3.8,1.1),(3.4,.6)],T('acs2',(.62,.64,.67)),-.02,'cutter'); L2=polig(P,[(3.4,.6),(3.8,1.1),(7.2,2.9),(7.9,2.0),(3.9,.3)],T('sig',(.95,.78,.12)),-.02,'cutter'); C0=[(o,o.matrix_world.copy()) for o in (L_,L2)]
    an=[]
    for y,ok in ((3.9,True),(-3.9,False)):
        ro=lambda t0,t1: [(8.2+1.9*math.cos(t),y+1.9*math.sin(t)) for t in np.linspace(t0,t1,44)]; g=.06 if ok else .34; an+=[nastro_l(P,ro(math.pi/2+g,math.pi/2+2*math.pi-g),.85,ba,0.,'baderna9'),testo_p(P,3.6,y,.85,'GIUSTO' if ok else 'CORTO',T('si9' if ok else 'no9',(.45,.85,.50) if ok else (.95,.35,.25)),-.03,'gradi5')]
    def anim(f): t=fra1(f,8,40); x=-9.2+10.2*t; y=.62-1.24*t; [setattr(o,'matrix_world',Matrix.Translation(v3(x,y,0))@m) for o,m in C0]; [setattr(o,'hide_render',f>46) for o in (L_,L2)]; ta.hide_render=f<42; [setattr(o,'hide_render',f<52) for o in an]
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=[L_,L2,ta]+an,mar=.03)
@ripresa
def n04_ore():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ba,ac=T('bad9',(.62,.44,.20)),T('acs2',(.62,.64,.67)); S=[]
    for i,(a,t) in enumerate(((90,'ore 12'),(0,'ore 3'),(-90,'ore 6'),(180,'ore 9'))):
        x=-9.0+i*6.0; a0=math.radians(a); prima=set(bpy.data.objects); nastro_l(P,[(x+1.9*math.cos(t_),.6+1.9*math.sin(t_)) for t_ in np.linspace(a0+.07,a0+2*math.pi-.07,48)],.85,ba,0.,'baderna9'); polig(P,cerchio_p(x,.6,1.42,30),ac,-.001,'stelo9'); nastro_l(P,[(x+1.40*math.cos(a0),.6+1.40*math.sin(a0)),(x+2.75*math.cos(a0),.6+2.75*math.sin(a0))],.24,T('ge1',(.95,.85,.35)),-.01,'taglio9'); testo_p(P,x,-4.9,.85,t,T('sc3',(.97,.97,.95)),-.03,'gradi5'); S.append([o for o in bpy.data.objects if o not in prima])
    def anim(f): [setattr(o,'hide_render',f<4+k*14) for k,L in enumerate(S) for o in L]
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L],mar=.03)
@ripresa
def n04_riga():
    P=foglio_s(((0,0,36),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ac,ba=T('acs2',(.62,.64,.67)),T('bad9',(.62,.44,.20)); H=[]
    for x,ok in ((-6.0,True),(6.0,False)):
        polig(P,[(x-1.6,-6.4),(x+1.6,-6.4),(x+1.6,6.4),(x-1.6,6.4)],ac,.0,'stelo9'); [polig(P,[(x+e*(1.68 if ok or e<0 else 2.0),-2.2+i*1.15),(x+e*3.2,-2.2+i*1.15),(x+e*3.2,-1.2+i*1.15),(x+e*(1.68 if ok or e<0 else 1.85),-1.2+i*1.15)],ba,.002,'baderna9') for e in (1,-1) for i in range(4)]
        if not ok: [tratti_p(P,[(x+a,-6.2),(x+a+.1,-2),(x+a-.06,2),(x+a+.05,6.2)],.13,T('sc4',(.05,.05,.06)),-.004,'righe9') for a in (-.7,.1,.75,1.3)]; H.append(Sciame(P,[(x+1.75,-3.4),(x+1.78,0),(x+1.8,3.4),(x+2.6,3.2),(x+3.6,1.0)],12,.15,T('sil2',(.24,.60,.82)),-.012,'perdita',4,.08))
    def anim(f): [h.posa(f/30.) for h in H]
    return dict(n=44,anim=anim,camp=8,lastra=48,mobili=[o for h in H for o in h.o],mar=.03)
