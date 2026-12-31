
for _p in ('/home/claude/corso/lezioni/N14/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def n15_conto():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; bi,ve,gr,ge=T('sc3',(.97,.97,.95)),T('siv',(.18,.55,.26)),T('gri9',(.26,.29,.32)),T('ge1',(.95,.85,.35)); bl=T('ghb',BLU9); polig(P,sagoma(1.0,4.2,5.4,.9,6) if False else [(-6.0,1.2),(4.0,1.2),(4.0,4.4),(-6.0,4.4)],bl,.002,'compressore9'); [polig(P,cerchio_p(x,2.8,1.6,34),bl,.001,'compressore9') for x in (-6.0,4.0)]; polig(P,[(-3.4,4.4),(.6,4.4),(.6,6.0),(-3.4,6.0)],T('ghi9',GHI9),.0,'compressore9'); G=Girante_s(P,2.4,5.3,.5,False); lu=[polig(P,cerchio_p(-1.4,2.8,.8,24),T(n_,c),-.004,'spia9') for n_,c in (('lu0',(.40,.10,.08)),('lu1',(.25,.90,.35)))]; B=[]; ac=(1,4,8)
    for i in range(10): x=-9.0+i*2.0; polig(P,[(x-.85,-3.4),(x+.85,-3.4),(x+.85,-1.4),(x-.85,-1.4)],gr,.002,'minuto9'); B.append(polig(P,[(x-.85,-3.4),(x+.85,-3.4),(x+.85,-1.4),(x-.85,-1.4)],ve if i in ac else T('gri8',(.44,.47,.50)),.0,'minuto9')); testo_p(P,x,-4.2,.70,str(i+1),bi,-.03,'minuto9')
    te=testo_p(P,0,-6.4,1.05,'3 minuti su 10',ge,-.03,'gradi5')
    def anim(f): u=max(0,(f-4)/7.); j=int(u); su=j in ac and u<10; [setattr(o,'hide_render',i>j or (i==j and False)) for i,o in enumerate(B)]; lu[0].hide_render=su; lu[1].hide_render=not su; G.gira(-(f*.6 if su else 0)); te.hide_render=f<78
    return dict(n=92,anim=anim,camp=8,lastra=48,mobili=B+lu+[G.g,te],mar=.03)
@ripresa
def n15_bolle():
    P=foglio_s(((0,0,38),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; az,ot,gr=T('azz9',(.10,.42,.72)),T('ott1',(.80,.58,.20)),T('zin9',(.58,.60,.62)); polig(P,[(-11.4,-2.0),(-2.4,-2.0),(-2.4,1.0),(-11.4,1.0)],az,.002,'tubo_a15'); polig(P,[(2.4,-2.0),(11.4,-2.0),(11.4,1.0),(2.4,1.0)],az,.002,'tubo_a15'); polig(P,[(-2.8,-2.8),(2.8,-2.8),(2.8,1.8),(-2.8,1.8)],ot,.0,'raccordo3'); [polig(P,[(-2.8,y),(2.8,y),(2.8,y+.14),(-2.8,y+.14)],T('ott3',(.55,.40,.14)),-.002,'raccordo3') for y in (-1.5,-.3,.9)]; S=[polig(P,cerchio_p(2.6+a,1.2+b,r,20),T('sap9',(.80,.90,.95)),-.006,'bolla9',[cerchio_p(2.6+a,1.2+b,r*.86,18)]) for a,b,r in ((-.5,.8,.30),(.1,.95,.36),(.7,.7,.26),(1.1,.2,.22))]; B=[]; 
    for k,(a,b,rm) in enumerate(((.35,1.6,1.9),(-.4,1.3,1.1),(1.1,1.0,.9))): R_=[polig(P,cerchio_p(2.6+a,1.0+b+r*.55,r,40),T('sap9',(.80,.90,.95)),-.008-.001*k,'bolla9',[cerchio_p(2.6+a,1.0+b+r*.55,r*.93,38)]) for r in np.linspace(.15,rm,12)]; B.append([[o] for o in R_])
    te=testo_p(P,-6.6,4.6,.95,'QUI ESCE',T('ge1',(.95,.85,.35)),-.03,'gradi5'); fr=freccia_p(P,[(-3.6,4.6),(.6,3.4)],.22,T('ge1',(.95,.85,.35)),-.02,'gradi5')
    def anim(f):
        for k,(S_,per) in enumerate(zip(B,(30,22,18))): t=(f-10+k*7)%per; [setattr(o,'hide_render',f<12 or i!=min(11,int(t/per*12))) for i,L in enumerate(S_) for o in L]
        [setattr(o,'hide_render',f<6) for o in S]; [setattr(o,'hide_render',f<34) for o in [te]+fr]
    return dict(n=66,anim=anim,camp=8,lastra=48,mobili=[o for S_ in B for L in S_ for o in L]+S+[te]+fr,mar=.03)
@ripresa
def n15_foro(): return dict(n=73,**senza_n(lavagna_o((('un foro da 3 millimetri',1.15,3.9,'b'),('a 7 bar',.95,2.2,'b'),('compressore sempre acceso',.95,.7,'b'),('-',0,-.5,'b'),("4.000 € all'anno",1.6,-2.3,'r'),('di corrente',.95,-4.3,'b')),ogni=11)))
@ripresa
def n15_condensa():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; az,aq=T('azz9',(.10,.42,.72)),T('acq1',(.16,.42,.52)); in_=T('ari2',(.72,.80,.86)); 
    a=lambda x: 3.6-.10*(x+12); L=[(-12.8,a(-12.8)),(9.6,a(9.6)),(9.6,-5.0)]; nastro_l(P,L,1.5,az,.010,'tubo_a15'); nastro_l(P,L,1.05,in_,.008,'aria2'); ve=nastro_l(P,[(-12.8,a(-12.8)-.36),(9.2,a(9.2)-.36)],.26,aq,.006,'condensa9'); ve2=nastro_l(P,[(9.6,-3.0),(9.6,-4.8)],.9,aq,.006,'condensa9'); polig(P,[(8.4,-6.4),(10.8,-6.4),(10.8,-5.0),(8.4,-5.0)],T('sig',(.95,.78,.12)),.0,'scarico_c15'); W=Sciame(P,[(-12.6,a(-12.6)-.4),(9.2,a(9.2)-.4),(9.5,-1.0),(9.6,-4.6)],16,.17,T('sil2',(.24,.60,.82)),-.006,'condensa9',4,.05)
    for x,ok in ((-7.4,True),(.6,False)):
        q=curva2([(x,a(x)+.4),(x,a(x)+2.0),(x+1.6,a(x)+2.0),(x+1.6,-3.4)],.9) if ok else [(x+1.6,a(x)-.4),(x+1.6,-3.4)]; nastro_l(P,q,.72,az,.012,'presa15'); nastro_l(P,q,.42,in_,.0075,'presa15'); polig(P,[(x+.9,-5.0),(x+2.3,-5.0),(x+2.3,-3.4),(x+.9,-3.4)],T('ghi9',GHI9),.0,'attacco15'); testo_p(P,x+1.6,-6.3,.85,"DALL'ALTO" if ok else 'DA SOTTO',T('si9' if ok else 'no9',(.45,.85,.50) if ok else (.95,.35,.25)),-.03,'gradi5')
    G=Sciame(P,[(2.2,a(.6)-.4),(2.2,-3.4),(2.2,-5.6)],10,.18,T('sil2',(.24,.60,.82)),-.007,'condensa9',5,.08)
    def anim(f): W.posa(f/60.); G.posa(f/22.)
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=W.o+G.o,mar=.03)
exec(compile(open('/home/claude/corso/lezioni/comuni/fogli_veri.py').read(),'fogli_veri.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/N15/vere.py').read(),'N15/vere.py','exec'),globals())
