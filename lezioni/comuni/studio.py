
SIMO=('tubo','scarico','manometro','metro','documento','euro','telo','telefono','scopa','orologio','furgone','casa','lente','negozio','scatola','cartuccia','spunta','croce','attenzione','torre','doccia9','idro','manichetta','busta','polizza','calendario','secchiello')
def simb_o(P,che,x,y,k=1.,d=-.02):
    T=tinta_taglio; q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; bi,sc,bl,ro,ve,gi,ot,ac,gr=T('sib',(.92,.92,.90)),T('sis',(.20,.22,.25)),T('sil',(.14,.42,.62)),T('sir',(.78,.10,.05)),T('siv',(.18,.55,.26)),T('sig',(.95,.78,.12)),T('ott1',(.80,.58,.20)),T('acs2',(.62,.64,.67)),T('gri1',(.55,.55,.54)); O=[]; A=lambda Q,m,dd=0.: O.append(polig(P,q(Q),m,d-dd,che)); N=lambda L,w,m,dd=0.: O.append(nastro_l(P,q(L),w*k,m,d-dd,che)); C=cerchio_p
    if che=='tubo': N([(-1.3,-.9),(.1,-.9),(.1,1.2)],.62,T('ram8',(.72,.36,.18))); A([(-.45,-1.35),(.05+.5,-1.35),(.55,-.45),(-.45,-.45)],ot,.002); 
    elif che=='scarico': N(curva2([(-.6,1.3),(-.6,-.6),(.35,-.6),(.35,.2),(1.3,.2)],.5),.46,bi)
    elif che=='manometro': A(C(0,.1,1.15,30),sc); A(C(0,.1,.95,30),bi,.002); [A([(.72*math.cos(t)-.05,.1+.72*math.sin(t)-.05),(.72*math.cos(t)+.05,.1+.72*math.sin(t)-.05),(.72*math.cos(t)+.05,.1+.72*math.sin(t)+.05),(.72*math.cos(t)-.05,.1+.72*math.sin(t)+.05)],sc,.003) for t in np.linspace(-.7,3.84,8)]; A([(-.09,.04),(.62,.62),(.03,.18)],ro,.004)
    elif che=='metro': A([(-1.3,-.42),(1.3,-.42),(1.3,.42),(-1.3,.42)],gi); [A([(a-.03,-.42),(a+.03,-.42),(a+.03,.05 if i%2 else -.12),(a-.03,.05 if i%2 else -.12)],sc,.003) for i,a in enumerate(np.linspace(-1.1,1.1,12))]
    elif che=='documento': A([(-.9,-1.25),(.9,-1.25),(.9,.75),(.4,1.25),(-.9,1.25)],bi); [A([(-.62,b),(.62,b),(.62,b+.12),(-.62,b+.12)],gr,.003) for b in (.45,.10,-.25,-.60)]; N([(-.5,-.98),(-.2,-.88),(0,-1.02),(.35,-.86)],.08,bl,.004)
    elif che=='euro': A(C(0,0,1.15,32),T('mon9',(.86,.62,.14))); A(C(0,0,.95,32),T('mon8',(.95,.74,.24)),.002); O.append(testo_p(P,x,y,1.25*k,'€',sc,d-.005,che))
    elif che=='telo': A([(-1.4,-.9),(1.4,-.9),(1.0,-.2),(-1.0,-.2)],bl); A([(-.75,-.45),(.35,-.45),(.85,-.25),(.85,.0),(.1,.15),(.1,.75),(-.75,.75)],T('cop9',(.45,.75,.95)),.003)
    elif che=='telefono': A([(-.62,-1.2),(.62,-1.2),(.62,1.2),(-.62,1.2)],sc); A([(-.52,-.88),(.52,-.88),(.52,.98),(-.52,.98)],bi,.002); A([(-.40,.1),(.38,.1),(.38,.72),(-.40,.72)],ve,.004)
    elif che=='scopa': N([(.75,1.3),(-.2,-.35)],.16,T('leg6',(.36,.24,.14))); A([(-.62,-.15),(.12,-.58),(-.05,-1.3),(-1.1,-.72)],gi,.002)
    elif che=='orologio': A(C(0,0,1.2,32),sc); A(C(0,0,1.0,32),bi,.002); N([(0,0),(0,.68)],.12,sc,.004); N([(0,0),(.46,-.22)],.12,sc,.004)
    elif che=='furgone': A([(-1.4,-.7),(1.4,-.7),(1.4,.05),(1.0,.75),(.35,.75),(.35,.95),(-1.4,.95)],bi); A([(.5,.05),(1.2,.05),(.9,.6),(.5,.6)],bl,.002); [A(C(a,-.72,.32,18),sc,.003) for a in (-.8,.85)]
    elif che=='casa': A([(-1.0,-1.1),(1.0,-1.1),(1.0,.3),(-1.0,.3)],T('casa5',(.80,.74,.62))); A([(-1.3,.3),(1.3,.3),(0,1.3)],T('tet5',(.60,.22,.13)),.001); A([(-.28,-1.1),(.28,-1.1),(.28,-.25),(-.28,-.25)],sc,.002)
    elif che=='lente': A(C(-.2,.25,.92,30),sc); A(C(-.2,.25,.70,28),bl,.002); N([(.45,-.4),(1.1,-1.1)],.30,sc)
    elif che=='negozio': A([(-1.15,-1.1),(1.15,-1.1),(1.15,.55),(-1.15,.55)],bi); [A([(-1.3+i*.52,.35),(-.78+i*.52,.35),(-.86+i*.48,1.05),(-1.30+i*.48+.12,1.05)],ro if i%2==0 else bi,.002) for i in range(5)]; A([(-.85,-.8),(.1,-.8),(.1,.1),(-.85,.1)],bl,.003); A([(.35,-1.1),(.85,-1.1),(.85,.1),(.35,.1)],sc,.003)
    elif che=='scatola': A([(-1.3,-.9),(1.3,-.9),(1.3,.9),(-1.3,.9)],bl); [A([(-1.15+i*.78,b),(-.45+i*.78,b),(-.45+i*.78,b+.72),(-1.15+i*.78,b+.72)],bi,.002) for i in range(3) for b in (-.78,.06)]; [ (A(C(-.80+i*.78,b+.36,.24-.04*i,16),sc,.004),A(C(-.80+i*.78,b+.36,.13-.02*i,14),bi,.005)) for i in range(3) for b in (-.78,.06)]
    elif che=='cartuccia': A([(-.75,-.9),(.75,-.9),(.75,.25),(-.75,.25)],bi); A([(-.55,.25),(.55,.25),(.55,.55),(-.55,.55)],bl,.001); A([(-.16,.55),(.16,.55),(.16,1.25),(-.16,1.25)],ac,.001); [A(C(a,-1.02,.18,12),ro,.002) for a in (-.4,.4)]
    elif che=='spunta': N([(-.9,.0),(-.25,-.75),(1.0,.9)],.38,ve)
    elif che=='croce': N([(-.8,-.8),(.8,.8)],.36,ro); N([(-.8,.8),(.8,-.8)],.36,ro)
    elif che=='attenzione': A([(-1.25,-.95),(1.25,-.95),(0,1.2)],gi); O.append(testo_p(P,x,y-.22*k,1.25*k,'!',sc,d-.005,che))
    elif che=='torre': A([(-1.05,-1.2),(1.05,-1.2),(.7,.7),(-.7,.7)],gr); A([(-.8,.7),(.8,.7),(.8,.95),(-.8,.95)],sc,.001); [A(C(a,b,r,16),T('nuv1',(.88,.90,.92)),.002) for a,b,r in ((-.3,1.35,.34),(.25,1.55,.40),(.0,1.15,.28))]
    elif che=='doccia9': N([(-.9,-1.2),(-.9,1.0),(.3,1.0)],.18,ac); A([(-.3,.95),(.95,.95),(.75,.6),(-.1,.6)],ac,.002); [N([(-.1+i*.24,.45),(-.16+i*.28,-1.0)],.08,bl,.003) for i in range(4)]
    elif che=='idro': A([(-1.3,-.35),(-.55,-.35),(-.55,.15),(.5,.15),(.5,.4),(-1.3,.4)],sc); [A([(.55,.26),(1.45,.26+a),(1.45,.42+a)],bl,.002) for a in (-.6,-.25,.1,.45)]
    elif che=='manichetta': [N([(r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,2*math.pi,34)],.20,bi if i%2 else ro) for i,r in enumerate((.35,.62,.89,1.14))]; N([(1.1,-.2),(1.5,-1.0)],.24,ro)
    elif che=='busta': A([(-1.3,-.85),(1.3,-.85),(1.3,.85),(-1.3,.85)],T('car1',(.93,.92,.88))); N([(-1.25,.8),(0,-.15),(1.25,.8)],.08,gr,.003)
    elif che=='polizza': A([(0,-1.3),(.95,-.55),(.95,.95),(0,1.25),(-.95,.95),(-.95,-.55)],bl); N([(-.45,.1),(-.1,-.35),(.55,.5)],.2,bi,.003)
    elif che=='calendario': A([(-1.1,-1.1),(1.1,-1.1),(1.1,1.0),(-1.1,1.0)],bi); A([(-1.1,.5),(1.1,.5),(1.1,1.0),(-1.1,1.0)],ro,.002); [A([(-.85+i*.46,-.85+j*.42),(-.53+i*.46,-.85+j*.42),(-.53+i*.46,-.57+j*.42),(-.85+i*.46,-.57+j*.42)],gr,.003) for i in range(4) for j in range(3)]
    elif che=='secchiello': A([(-.7,-1.1),(.7,-1.1),(.95,.6),(-.95,.6)],bl); N([(-.85,.5),(-.55,1.2),(.55,1.2),(.85,.5)],.10,ac,-.001)
    return O
def fila_o(P,L,y=0.,passo=4.6,k=1.35,h=.70,num=True):
    n=len(L); x0=-(n-1)*passo/2; R_=[]; NN=('avviso','stop','lucchetto','cartello','goccia9','zero','riavvio')
    for i,(che,t) in enumerate(L):
        x=x0+i*passo; O=(simb_o if che in SIMO else simb_n if che in NN else simbolo)(P,che,x,y+.6,k,-.01); prima=set(bpy.data.objects); (polig(P,cerchio_p(x,y+3.3,.66,24),tinta_taglio('num5',(.10,.42,.22)),-.02,'numero5'),testo_p(P,x,y+3.3,.84,str(i+1),tinta_taglio('sc3',(.97,.97,.95)),-.03,'numero5')) if num else None; [testo_p(P,x,y-2.2-.98*j,h,r,tinta_taglio('sc3',(.97,.97,.95)),-.03,'gradi5') for j,r in enumerate(t.split('|'))]; R_.append(list(O)+[o for o in bpy.data.objects if o not in prima])
    return R_
def ordine_o(L,passo=4.6,k=1.35,h=.70,ogni=14,z=42,num=True):
    P=foglio_s(((0,.3,z),(0,.3,0),56,11,(0,0,0))); R_=fila_o(P,L,passo=passo,k=k,h=h,num=num)
    def anim(f): [setattr(o,'hide_render',f<3+j*ogni) for j,Q in enumerate(R_) for o in Q]
    return dict(n=int((len(L)-1)*ogni+18),anim=anim,camp=8,lastra=48,mobili=[o for Q in R_ for o in Q],mar=.03)
def lavagna_o(righe,z=36,ogni=15):
    P=foglio_s(((0,0,z),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; CO={'b':T('sc3',(.97,.97,.95)),'g':T('ge1',(.95,.85,.35)),'r':T('ro1',(.98,.45,.30)),'v':T('si9',(.45,.85,.50))}; polig(P,[(-10.2,-6.0),(10.2,-6.0),(10.2,6.0),(-10.2,6.0)],T('leg6',(.36,.24,.14)),.004,'lavagna1'); polig(P,[(-9.8,-5.6),(9.8,-5.6),(9.8,5.6),(-9.8,5.6)],T('la1',(.08,.12,.11)),0.,'lavagna1'); R_=[]
    for t,h,y,c in righe: R_.append([testo_p(P,0 if not isinstance(t,tuple) else t[1],y,h,t if not isinstance(t,tuple) else t[0],CO[c],-.01,'conti1')] if t!='-' else [polig(P,[(-7.8,y-.06),(7.8,y-.06),(7.8,y+.06),(-7.8,y+.06)],CO['b'],-.008,'conti1')])
    def anim(f): [setattr(o,'hide_render',f<3+j*ogni) for j,Q in enumerate(R_) for o in Q]
    return dict(n=int((len(righe)-1)*ogni+18),anim=anim,camp=8,lastra=48,mobili=[o for Q in R_ for o in Q],mar=.03)
senza_n=lambda d: {k:v for k,v in d.items() if k!='n'}
def tondo_p(x0,y0,x1,y1,r=.7,n=6):
    Q=[]
    for cx,cy,a0 in ((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)): Q+=[(cx+r*math.cos(math.radians(a0+90*i/n)),cy+r*math.sin(math.radians(a0+90*i/n))) for i in range(n+1)]
    return Q
def persona_p(P,x,y,col,nome,cappello=False,k=1.0):
    T=tinta_taglio; pe=T('pel9',(.80,.58,.42)); O=[polig(P,[(x+a*k,y+b*k) for a,b in [(1.75,-2.6)]+[(.85+.9*math.cos(math.radians(g)),-.35+.9*math.sin(math.radians(g))) for g in range(0,91,15)]+[(-.85+.9*math.cos(math.radians(g)),-.35+.9*math.sin(math.radians(g))) for g in range(90,181,15)]+[(-1.75,-2.6)]],T('ves%d'%round(1000*sum(col)),col),.004,nome),polig(P,cerchio_p(x,y+1.75*k,1.05*k,36),pe,.001,nome)]
    if cappello: O+=[polig(P,[(x+1.08*k*math.cos(math.radians(a)),y+1.95*k+1.0*k*math.sin(math.radians(a))) for a in range(0,181,12)],T('cap9',(.86,.33,.05)),-.002,nome),polig(P,tondo_p(x-1.9*k,y+1.82*k,x+.4*k,y+2.12*k,.14*k),T('cap9',(.86,.33,.05)),-.004,nome)]
    return O
def fumetti(F,n,nomi=('IL CLIENTE','TU'),h=.86):
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi,ne=T('sc3',(.97,.97,.95)),T('sc4',(.05,.05,.06)); persona_p(P,-10.0,-2.4,(.45,.33,.50),'cliente9'); persona_p(P,10.0,-2.4,(.10,.26,.42),'idraulico9',True); [testo_p(P,e*10.0,-6.0,.62,t,bi,-.03,i) for e,t,i in ((-1,nomi[0],'cliente9'),(1,nomi[1],'idraulico9'))]; S=[]
    CO={'b':(.93,.92,.88),'v':(.52,.80,.52),'r':(.96,.62,.52)}
    for j,(f0,f1,la,y,R_,c,x_) in enumerate(F):
        w=max(5.0,.60*h*max(len(t) for t in R_)+1.7); H=1.42*h*len(R_)+.95; x0,x1=(-7.4,-7.4+w) if la=='sx' else (7.4-w,7.4); id_='detto9' if la=='sx' else ('detto_bene9' if c!='r' else 'detto_male9'); e=-1 if la=='sx' else 1; xb=x0 if la=='sx' else x1; co=T('fum'+c,CO[c]); d=-.0025*j
        L=[polig(P,tondo_p(x0,y-H/2,x1,y+H/2,.62),co,.002+d,id_),polig(P,[(xb-e*.25,y+.45),(xb-e*.25,y-.55),(xb+e*1.05,y-1.05)],co,.0012+d,id_)]+[testo_p(P,(x0+x1)/2,y+H/2-.55-h*.62-1.42*h*i+.06,h,t,ne,-.02+d,id_) for i,t in enumerate(R_)]
        cx,cy=(x0 if la=='dx' else x1),y+H/2-.1; X=[polig(P,cerchio_p(cx,cy,.95,32),T('no8',(.80,.07,.04)),-.035,id_),tratti_p(P,[(cx-.42,cy-.42),(cx+.42,cy+.42)],.24,bi,-.044,id_),tratti_p(P,[(cx-.42,cy+.42),(cx+.42,cy-.42)],.24,bi,-.045,id_)] if x_ else []
        S.append((f0,f1 or 10**6,L)); X and S.append((x_,f1 or 10**6,X))
    def anim(f): [setattr(o,'hide_render',not (a<=f<b)) for a,b,L in S for o in L]
    return dict(n=n,anim=anim,camp=8,lastra=48,mobili=[o for _a,_b,L in S for o in L],mar=.03)
