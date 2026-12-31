
for _p in ('/home/claude/corso/lezioni/I10/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
RAD8=('rad','sfiato','tappo_rad')
@ripresa
def i08_vecchio():
    Z=stanzaR(((44,64,120),(4,30,12),40,9,(4,34,14)),nome='I08'); T=bvh_mondo([o for o in Z.oggetti('rad') if not o.hide_render]); ru,_=mat('rug4',c=(.30,.075,.02),r=.35,coat=.5); ra,_=mat('rug5',c=(.24,.07,.025),r=.9); L=[(4.2+.3*math.sin(y*.7),y,22) for y in np.linspace(40,15,30)]; a=Rivolo(L,T,1.3,.012,m=ra,nome='ruggine4',verso=(30,40,120),onde=.5); a.posa(0,1.); b=Rivolo(L,T,.40,.05,m=ru,nome='ruggine4',verso=(30,40,120),onde=1.); b.posa(0,1.); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i08_interasse():
    Z=stanzaR(((62,54,112),(33,42,9),38,9,(34,42,10)),nome='I08'); O,E=metro_v(58); E.matrix_world=Matrix.Translation(v3(44.5,67,10.5))@Matrix.Rotation(math.pi/2,4,'Y'); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def i08_chiavi():
    Z=stanzaR(((66,92,74),(36,66,9),48,8,(36,67,10)),nome='I08',via=('valv.testa','valv.ghiera')); Z.libera('valv.bocch') if Z.P['valv.bocch'].parent is not None else None; c=Vector((35.4,67,9)); A_,u=attrezzo('chiave_rullino'); B_,w=attrezzo('chiave_fissa')
    def anim(f):
        e=1-sm(fra(f,2,16)); g=sm(fra(f,20,34))+sm(fra(f,46,60)); r=sm(fra(f,36,44)); t=g*math.radians(58); Z.metti('valv.bocch',Matrix.Translation(c+Vector((.5*g,0,0)))@Matrix.Rotation(t,4,'X')@Matrix.Translation(-c)@Z.MW['valv.bocch']); a=math.radians(28)+t-r*math.radians(58)
        u.matrix_basis=W0@Matrix.Translation(Vector((35.4+.5*g,67,9))+Vector((1*e,12*e+3.*math.sin(math.pi*r)*math.cos(a),10*e+3.*math.sin(math.pi*r)*math.sin(a))))@Matrix.Rotation(a,4,'X')@Matrix.Rotation(-math.pi/2,4,'Z')
        w.matrix_basis=W0@Matrix.Translation(Vector((38.2,67,9))+Vector((5*e,-6*e,12*e)))@Matrix.Rotation(math.radians(128),4,'X')@Matrix.Rotation(-math.pi/2,4,'Z')
    return dict(n=68,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_rullino')+B_.oggetti('a.chiave_fissa')+Z.oggetti('valv.bocch'),mar=.03)
@ripresa
def i08_togli():
    Z=stanzaR(((70,96,190),(0,52,10),32,9,(0,52,14)),nome='I08'); [Z.libera(i) for i in RAD8 if Z.P[i].parent is not None]
    def anim(f): a=sm(fra(f,4,26)); b=sm(fra(f,28,56)); [Z.metti(i,Matrix.Translation((-4*b,7*a,30*b))@Z.MW[i]) for i in RAD8]
    return dict(n=62,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*RAD8),mar=.03)
@ripresa
def i08_filetti():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; r=RadS(P,0,0,1.0,7,attacchi=False); w,h=r.w,r.H-.6; [polig(P,[(s_*(w-.05),y-.45),(s_*(w+.25),y-.45),(s_*(w+.25),y+.45),(s_*(w-.05),y+.45)],T('ni1',(.66,.68,.70)),.02,'rad_t') for s_ in (1,-1) for y in (h,-h)]; C=[]
    for s_ in (1,-1):
        for y in (h,-h): x=s_*(w+3.6); e=polig(P,[(x+a,y+b) for a,b in [(.95*math.cos(t),.95*math.sin(t)) for t in np.linspace(0,2*math.pi,7)[:-1]]],T('rid8d',(.16,.46,.66)) if s_>0 else T('rid8s',(.80,.42,.10)),-.004,'riduzione8'); q=testo_p(P,x,y,1.0,'D' if s_>0 else 'S',T('sc3',(.97,.97,.95)),-.010,'riduzione8'); C.append((e,q,e.matrix_world.copy(),q.matrix_world.copy(),s_,x,y))
    F=[]
    for s_ in (1,-1):
        for y in (h,-h): x=s_*(w+3.6); A=np.linspace(math.radians(200 if s_>0 else -20),math.radians(-20 if s_>0 else 200),22); F+=freccia_p(P,[(x+1.65*math.cos(a),y+1.65*math.sin(a)) for a in A],.26,T('fre8',(.95,.85,.25)),-.014,'verso8')
    def anim(f):
        t=fra1(f,8,64); g=t*2*math.pi*2.0; v=sm(fra(f,8,64))
        for e,q,m0,m1,s_,x,y in C: c=v3(x,y,0); D=Matrix.Translation(v3(-s_*2.95*v,0,0)); R=Matrix.Translation(c)@Matrix.Rotation(g*s_,4,'Y')@Matrix.Translation(-c); e.matrix_world=D@R@m0; q.matrix_world=D@R@m1
        [setattr(o,'hide_render',f>66 or f<4) for o in F]
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=[o for c in C for o in c[:2]]+F,mar=.03)
@ripresa
def i08_pendenza():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; W=[]; m=T('bolle_t',(.86,.93,.97))
    for x0,a in ((-7.0,-1),(7.0,1)):
        n0=len(bpy.data.objects); prima=set(bpy.data.objects); r=RadS(P,x0,.6,.92,6); r.stato(lambda i,u: .9); R=Matrix.Translation(v3(x0,.6,0))@Matrix.Rotation(math.radians(3.6*a)*-1,4,'Y')@Matrix.Translation(-v3(x0,.6,0)); [setattr(o,'matrix_world',R@o.matrix_world) for o in bpy.data.objects if o not in prima]; w,h=.92*r.w,.92*(r.H-.6); pt=lambda u,v: tuple((R@v3(x0+u,.6+v,0))[i]/K for i in (0,2)); alto=-w+.5 if a<0 else w-.5; W.append((Sciame(P,[pt(-alto*.6,-h*.6),pt(-alto*.6,h*.95),pt(alto*.5,h*1.0),pt(alto,h*1.02)]+([pt(-w-1.2,h),pt(-w-2.6,h+1.2)] if a<0 else []),14,.13,m,-.02,'aria_t',4,.10),a)); 
    T8=[polig(P,[(x-2.6,-5.35),(x+2.6,-5.35),(x+2.6,-4.45),(x-2.6,-4.45)],T(n_,c),-.01,'giudizio8') for x,n_,c in ((-7.0,'si8',(.16,.60,.28)),(7.0,'no8',(.75,.10,.05)))]; [testo_p(P,x,-4.9,.62,t,T('sc3',(.97,.97,.95)),-.02,'giudizio8') for x,t in ((-7.0,'ESCE'),(7.0,'RESTA'))]; bo=quadri_p(P,[[(7.0+.92*2.6-1.0+.55*i,4.05+.05*i),(7.0+.92*2.6-.5+.55*i,4.05+.05*i),(7.0+.92*2.6-.5+.55*i,4.5+.05*i),(7.0+.92*2.6-1.0+.55*i,4.5+.05*i)] for i in range(4)],m,-.018,'aria_t')
    def anim(f): [w.posa(f/50.,True,0,1. if a<0 else .92) for w,a in W]; bo.hide_render=f<44
    return dict(n=70,anim=anim,camp=8,lastra=48,mobili=[o for w,_ in W for o in w.o]+[bo],mar=.03)
@ripresa
def i08_riempi():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); r=RadS(P,.4,0,1.12); S=[r.stato((lambda a: lambda i,u: 'aria' if u>a else .30)(a)) for a in np.linspace(.0,1.02,14)]; x0=.4-1.12*r.w; y0=1.12*(r.H-.6); w=1.12*r.w; A_=Sciame(P,[(x0+2.5,y0+.1),(x0-.2,y0),(x0-1.05,y0),(x0-3.0,y0+.7),(x0-4.6,y0+1.4)],22,.13,tinta_taglio('bolle_t',(.86,.93,.97)),-.02,'aria_t',4,.10); W_=Sciame(P,[(.4+w+3.2,-y0),(.4+w+.9,-y0),(.4+w-.5,-y0)],10,.14,tinta_taglio('rt_y',colore_t(.30)),-.02,'acqua',5,.10)
    def anim(f): t=fra1(f,6,72); cambia(S,min(13,int(t*13.99))); A_.posa(f/24.,8<f<72); W_.posa(f/20.,4<f<74)
    return dict(n=82,anim=anim,camp=8,lastra=48,mobili=[o for L in S for o in L]+A_.o+W_.o,mar=.03)
