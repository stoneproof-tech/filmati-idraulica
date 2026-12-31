
for _p in ('/home/claude/corso/lezioni/N11/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def n12_pompa():
    Z=importa('N12',togli=('cas','telo','pannello_attrezzi','bar')); luce_bagno(forza=.75); area('davanti',v3(60,170,130),v3(-10,100,5),(9,9),700,(1,.98,.95)); [Z.libera(i) for i in ('g.leva','g.asta','g.man.lancetta') if i in Z.P and Z.P[i].parent is not None]; ago_rosso(Z,'g.man.lancetta'); cam_cm((22,134,104),(-10,103,9),40,9,(-8,104,12)); c=(-1.6,112.5,14.1); l=(-7.4,111.4,9.)
    def anim(f): a=math.radians(16)*(.5-.5*math.cos(2*math.pi*f/24.)); gira_p(Z,'g.leva',l,(0,0,1),a); Z.metti('g.asta',Matrix.Translation((0,1.6*(.5-.5*math.cos(2*math.pi*f/24.)),0))@Z.MW['g.asta']); b=14.3*min(1,(int(f/24)+sm(fra(f%24,10,24)))/3.); gira_p(Z,'g.man.lancetta',c,(0,0,1),-math.radians(270/16.*(b-lettura(Z,'g.man.lancetta',16.))))
    return dict(n=76,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('g.leva','g.asta','g.man.lancetta'),mar=.03)
def tubo12(P): T=tinta_taglio; L=[(-11.4,-4.6),(-6.6,-4.6),(-6.6,1.6),(0.,1.6),(0.,-2.0),(6.6,-2.0),(6.6,3.6),(10.6,3.6)]; nastro_l(P,L,1.5,T('tubv',(.05,.24,.12)),.012,'tubo_n'); nastro_l(P,L,1.05,T('int9',(.10,.12,.14)),.010,'tubo_n'); return L
@ripresa
def n12_aria():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; aq=T('acq1',(.16,.42,.52)); L=tubo12(P); C=[(v.x,v.y) for v in curva([Vector((a,b,0)) for a,b in L],.1,.05)]; S_=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(C,C[1:])])]; X=[c[0] for c in C]; Y=[c[1] for c in C]; W=[nastro_l(P,tratto_l(X,Y,S_,0,max(.1,S_[-1]*u)),1.05,aq,.008,'acqua') for u in np.linspace(.02,1,26)]; zi=T('zin9',(.58,.60,.62)); [nastro_l(P,[(x,y),(x,y+2.0)],.5,zi,.014,'sfiato9') for x,y in ((-6.6,2.2),(6.6,4.2))]; K_=[Chiave_s(P,x,y,.42) for x,y in ((-6.6,3.4),(6.6,5.4))]; A_=[Sciame(P,[(x,y),(x,y+1.2),(x+.2,y+2.8)],7,.15,T('bolle_t',(.86,.93,.97)),-.012,'aria3',4+i,.25) for i,(x,y) in enumerate(((-6.6,3.0),(6.6,5.0)))]; nastro_l(P,[(-11.4,-4.6),(-12.8,-4.6)],.6,zi,.014,'tubo_n')
    def anim(f): u=fra1(f,4,78); [setattr(o,'hide_render',i!=min(25,int(u*25.99))) for i,o in enumerate(W)]; A_[0].posa(f/12.,.02<u<.36); A_[1].posa(f/12.,.02<u<.90); K_[0].apri(1-sm(fra(f,34,42))); K_[1].apri(1-sm(fra(f,72,80)))
    return dict(n=90,anim=anim,camp=8,lastra=48,mobili=W+[o for a in A_ for o in a.o]+[k.o for k in K_],mar=.03)
@ripresa
def n12_gradini():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi,ge,ve=T('sc3',(.97,.97,.95)),T('ge1',(.95,.85,.35)),T('siv',(.18,.55,.26)); X0,Y0=-9.8,-5.2; nastro_l(P,[(X0,Y0),(11.6,Y0)],.12,bi,.0,'asse9'); nastro_l(P,[(X0,Y0),(X0,6.4)],.12,bi,.0,'asse9'); yb=lambda b: Y0+b*.72; [ (testo_p(P,X0-1.5,yb(b),.80,t,bi,-.03,'asse9'),nastro_l(P,[(X0,yb(b)),(11.4,yb(b))],.04,T('gri1',(.55,.55,.54)),.002,'asse9')) for b,t in ((4,'4'),(8,'8'),(14.3,'14,3'))]; L=[(X0,Y0),(-7.8,yb(4)),(-4.8,yb(4)),(-3.4,yb(8)),(-.4,yb(8)),(1.6,yb(14.3)),(10.8,yb(14.3))]; C=[]; 
    for a,b in zip(L,L[1:]): C+=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,14)[:-1]]
    C.append(L[-1]); S_=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(C,C[1:])])]; X=[c[0] for c in C]; Y=[c[1] for c in C]; W=[nastro_l(P,tratto_l(X,Y,S_,0,max(.1,S_[-1]*u)),.32,ge,-.004,'curva9') for u in np.linspace(.01,1,40)]; E=[]
    for x,b in ((-6.3,4),(-1.9,8)): E.append([polig(P,[(x+.62*math.cos(t),yb(b)+1.05+.36*math.sin(t)) for t in np.linspace(0,2*math.pi,26)[:-1]],bi,-.004,'occhio9'),polig(P,cerchio_p(x,yb(b)+1.05,.24,16),T('sil',(.14,.42,.62)),-.006,'occhio9')])
    E.append([testo_p(P,6.4,yb(14.3)-1.1,.90,'30 minuti',bi,-.03,'curva9')]); qu=(-4.8,-.4,10.8); sx=lambda x: next(s for s,xx in zip(S_,X) if xx>=x-1e-6)/S_[-1]; qs=[.27,.52,.9]
    def anim(f): u=fra1(f,4,80); j=min(39,int(u*39.99)); [setattr(o,'hide_render',i!=j) for i,o in enumerate(W)]; u2=np.linspace(.01,1,40)[j]*S_[-1]; px=np.interp(u2,S_,X); [setattr(o,'hide_render',bool(px<q)) for q,G in zip((-6.0,-1.6,6.),E) for o in G]
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=W+[o for G in E for o in G],mar=.03)
@ripresa
def n12_vuoto():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ac,aq,in_=T('acs2',(.62,.64,.67)),T('acq1',(.16,.42,.52)),T('int9',(.10,.12,.14)); D=[]
    for x,ok in ((-6.6,False),(6.6,True)):
        S=[]; 
        for u in np.linspace(0,1,12):
            c=0 if ok else max(0,(u-.35)/.65); ys=np.linspace(-3.6,3.6,30); r=[3.1-c*(1.5*math.exp(-((y-.4)/1.5)**2)+.35*math.sin(y*2.6)) for y in ys]; r2=[3.1-c*(1.15*math.exp(-((y+.7)/1.3)**2)+.30*math.sin(y*2.1+1)) for y in ys]; con=lambda d: [(x+a-d,y) for a,y in zip(r,ys)]+[(x-b+d,y) for b,y in zip(r2[::-1],ys[::-1])]; h=-3.6+7.0*(1-u); O=[polig(P,con(0),ac,.004,'serbatoio_n9'),polig(P,con(.28),in_,.002,'serbatoio_n9')]; yy=[y for y in ys if y<=h]; 
            if len(yy)>1: O.append(polig(P,[(x+r[i]-.28,ys[i]) for i in range(len(yy))]+[(x-r2[i]+.28,ys[i]) for i in range(len(yy))][::-1],aq,.0,'acqua'))
            S.append(O)
        [polig(P,[(x-3.12,y),(x+3.12,y),(x+3.12,y+.28),(x-3.12,y+.28)],ac,-.001,'serbatoio_n9') for y in (-3.75,3.47)]; polig(P,[(x-.35,-5.4),(x+.35,-5.4),(x+.35,-3.7),(x-.35,-3.7)],T('zin9',(.58,.60,.62)),.006,'scarico9'); nastro_l(P,[(x,3.5),(x,5.4)],.5,T('zin9',(.58,.60,.62)),.006,'sfiato9'); k=Chiave_s(P,x,4.6,.44); k.apri(1 if ok else 0); G=Sciame(P,[(x,-3.4),(x,-5.2),(x,-7.4)],10,.16,aq,-.006,'acqua',4,.12); A_=Sciame(P,[(x+.6,6.8),(x,5.6),(x,3.0),(x+.6,1.0)],8,.14,T('bolle_t',(.86,.93,.97)),-.012,'aria3',5,.3) if ok else None; F=[freccia_p(P,[(x+e*5.4,y),(x+e*3.7,y)],.26,T('ro1',(.98,.45,.30)),-.02,'aria_peso9') for e in (1,-1) for y in (1.4,-1.4)] if not ok else []; D.append((ok,S,G,A_,F))
    def anim(f):
        u=fra1(f,6,66); j=min(11,int(u*11.99))
        for ok,S,G,A_,F in D: cambia(S,j); G.posa(f/12.,0<u<1); A_ and A_.posa(f/20.,0<u<1); [setattr(o,'hide_render',not(.3<u<.95)) for q in F for o in q]
    return dict(n=78,anim=anim,camp=8,lastra=48,mobili=[o for d in D for L in d[1] for o in L]+[o for d in D for o in d[2].o]+[o for d in D if d[3] for o in d[3].o]+[o for d in D for q in d[4] for o in q],mar=.03)
exec(compile(open('/home/claude/corso/lezioni/comuni/fogli_veri.py').read(),'fogli_veri.py','exec'),globals())
