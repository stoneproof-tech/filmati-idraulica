
for _p in ('/home/claude/corso/lezioni/N02/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
BU3={1:(107.4,23.1),2:(103.1,27.4),3:(96.9,27.4),4:(92.6,23.1),5:(92.6,16.9),6:(96.9,12.6),7:(103.1,12.6),8:(107.4,16.9)}; CN3=((56,122,86),(12,99,19),44,9,(12,100,22))
@ripresa
def n03_goccia():
    Z=lineaN(((50,104,82),(12,96,19),44,8,(12,96,22))); g=goccia_mesh(); q=goccia_mesh(); p0=(11.5,89.6,20.)
    def anim(f): u=f%30; r=.12+.26*min(1,u/23.); g.location=v3(p0[0],p0[1]-r*.8,p0[2]); g.scale=(r*K,)*3; g.hide_render=u>23; w=(u-23)/24.; y=p0[1]-.5-490*w*w; q.hide_render=not(w>=0 and y>70); q.location=v3(p0[0],y,p0[2]); q.scale=(.040,.040,.050)
    return dict(n=60,anim=anim,camp=10,lastra=72,mobili=[g,q],mar=.03)
def flan3(P,x,y,k,ap_s,ap_g,gua=(.62,.40,.18),bul=True):
    T=tinta_taglio; ve,ac=T('tubv',(.05,.24,.12)),T('acs2',(.62,.64,.67)); O=[]; H=3.4*k
    for e in (-1,1):
        a=(x+e*ap_s/2,y+H); b=(x+e*ap_g/2,y-H); t=1.0*k; O.append(polig(P,[a,(a[0]+e*t,a[1]),(b[0]+e*t,b[1]),b],ve,.002,'flangia9')); m1=(a[0]*.5+b[0]*.5+e*t); O.append(polig(P,[(m1,y+1.7*k),(m1+e*4.2*k,y+1.7*k),(m1+e*4.2*k,y-1.7*k),(m1,y-1.7*k)],ve,.004,'tubo_n'))
    O.append(polig(P,[(x-ap_s/2,y+2.5*k),(x+ap_s/2,y+2.5*k),(x+ap_g/2,y-2.5*k),(x-ap_g/2,y-2.5*k)],T('gua3',gua),.0,'guarn_fl')); 
    if bul: [O.append(polig(P,[(x-1.9*k,yy-.22*k),(x+1.9*k,yy-.22*k),(x+1.9*k,yy+.22*k),(x-1.9*k,yy+.22*k)],ac,-.004,'bullone9')) or O.append(quadri_p(P,[[(x+e*1.35*k,yy-.5*k),(x+e*1.85*k,yy-.5*k),(x+e*1.85*k,yy+.5*k),(x+e*1.35*k,yy+.5*k)] for e in (-1,1)],T('ott1',(.80,.58,.20)),-.006,'bullone9')) for yy in (y+2.95*k,y-2.95*k)]
    return O
@ripresa
def n03_misura():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; L=[]
    for x,a,b,ta,tb,t,c in ((-6.4,.62,.62,'2,0','2,0','UGUALE',(.45,.85,.50)),(6.4,1.05,.36,'3,1','1,2','DIVERSA',(.95,.35,.25))):
        flan3(P,x,0,1.12,a,b); L.append([testo_p(P,x,4.9,.95,ta+' mm',T('ge1',(.95,.85,.35)),-.03,'misura6'),*freccia_p(P,[(x,4.4),(x,3.75)],.16,T('ge1',(.95,.85,.35)),-.02,'misura6'),testo_p(P,x,-5.0,.95,tb+' mm',T('ge1',(.95,.85,.35)),-.03,'misura6'),*freccia_p(P,[(x,-4.4),(x,-3.75)],.16,T('ge1',(.95,.85,.35)),-.02,'misura6'),testo_p(P,x,-6.5,.80,t,T('si9' if x<0 else 'no9',c),-.03,'gradi5')])
    def anim(f): [setattr(o,'hide_render',f<6+k*22) for k,Q in enumerate(L) for o in Q]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=[o for Q in L for o in Q],mar=.03)
@ripresa
def n03_lontano():
    P=foglio_s(((0,0,44),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; pe=T('pe1',(.72,.45,.22)); H=[]
    for x,ok in ((-7.2,True),(7.2,False)):
        flan3(P,x,1.2,.86,.9 if ok else .22,.22 if ok else .9); polig(P,cerchio_p(x,-4.4,.8,22),pe,.0,'chi_lavora'); polig(P,[(x-1.3,-5.3),(x+1.3,-5.3),(x+1.6,-7.4),(x-1.6,-7.4)],pe,.0,'chi_lavora'); [polig(P,[(x+a-.09,-4.2),(x+a+.09,-4.2),(x+a+.09,-4.0),(x+a-.09,-4.0)],T('sis',(.20,.22,.25)),-.003,'chi_lavora') for a in (-.28,.28)]; s=1 if ok else -1; H+=[Sciame(P,[(x,1.2+s*2.0),(x+d*.5,1.2+s*3.6),(x+d*1.6,1.2+s*5.8)],9,.15,T('sil2',(.24,.60,.82)),-.01,'perdita',4+i,.18) for i,d in enumerate((-1.2,0,1.2))]; testo_p(P,x+(4.6 if not ok else -4.6),-6.4,.80,'SÌ' if ok else 'NO',T('si9' if ok else 'no9',(.45,.85,.50) if ok else (.95,.35,.25)),-.03,'gradi5')
    def anim(f): [h.posa(f/16.,f>10) for h in H]
    return dict(n=52,anim=anim,camp=8,lastra=48,mobili=[o for h in H for o in h.o],mar=.03)
def via_bul(Z,i,u): Z.metti(f'l.bull_{i}',Matrix.Translation((9*u*u if False else 0,0,0))@Matrix.Translation((0,-3*u*u,24*u*u))@Matrix.Translation((7*min(1,u*2.2),0,0))@Z.MW[f'l.bull_{i}'])
@ripresa
def n03_apre():
    Z=lineaN(CN3); O=(1,8,2,7,3,6)
    def anim(f):
        for k,i in enumerate(O): u=sm(fra(f,4+k*7,18+k*7)); via_bul(Z,i,u); [setattr(o,'hide_render',u>=1) for o in Z.oggetti(f'l.bull_{i}')]
        s=1.6*sm(fra(f,56,68)); Z.metti('l.fl_b',Matrix.Translation((s,0,0))@Z.MW['l.fl_b']); g=sm(fra(f,68,96)); Z.metti('l.guarn',Matrix.Translation((s*.5+2*g,26*g,8*g*g))@Z.MW['l.guarn'])
    return dict(n=102,anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*[f'l.bull_{i}' for i in O],'l.fl_b','l.guarn'),mar=.03)
@ripresa
def n03_pulisci():
    Z=lineaN(((44,114,64),(11,101,19),54,8,(11,103,24)),via=('l.guarn',)+tuple(f'l.bull_{i}' for i in (1,8,2,7,3,6)),mostra=('l.residui',)); Z.metti('l.fl_b',Matrix.Translation((9,0,0))@Z.MW['l.fl_b']); A_,u=attrezzo('spatola'); R=Z.oggetti('l.residui'); R0=[(o,o.matrix_world.copy()) for o in R]
    def anim(f): e=1-sm(fra(f,3,18))+sm(fra(f,72,84)); t=fra1(f,18,72); a=math.radians(200-250*t+14*math.sin(t*math.pi*10)); r=6.4; u.matrix_basis=W0@Matrix.Translation((11.0+7*e,100+r*math.sin(a)+8*e,20+r*math.cos(a)+12*e))@Matrix.Rotation(math.radians(-62),4,'Z')@Matrix.Rotation(math.radians(20)*math.sin(t*math.pi*10),4,'Y'); [setattr(o,'hide_render',t>(i+1)/max(1,len(R0))-.02) for i,(o,_) in enumerate(R0)]
    return dict(n=88,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.spatola')+R,mar=.03)
@ripresa
def n03_nuova():
    Z=lineaN(CN3,via=('l.guarn',)+tuple(f'l.bull_{i}' for i in (1,8,2,7,3,6)),mostra=('l.guarn_nuova',))
    def anim(f): g=1-sm(fra(f,4,38)); s=1.6*(1-sm(fra(f,44,58))); Z.metti('l.fl_b',Matrix.Translation((s,0,0))@Z.MW['l.fl_b']); Z.metti('l.guarn_nuova',Matrix.Translation((s*.5+2*g,26*g,8*g*g))@Z.MW['l.guarn_nuova'])
    return dict(n=64,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('l.fl_b','l.guarn_nuova'),mar=.03)
@ripresa
def n03_ordine():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; ve,ac,bi,gi=T('tubv',(.05,.24,.12)),T('acs2',(.62,.64,.67)),T('sc3',(.97,.97,.95)),T('sig',(.95,.78,.12)); cx,cy=-4.4,0.; polig(P,cerchio_p(cx,cy,6.0,64),ve,.006,'flangia9'); polig(P,cerchio_p(cx,cy,3.0,48),T('int9',(.10,.12,.14)),.004,'tubo_n'); po=lambda n: (cx+4.6*math.sin((n-1)*math.pi/4),cy+4.6*math.cos((n-1)*math.pi/4)); OR=(1,5,3,7,2,6,4,8); B=[];N=[]
    for n in range(1,9): x,y=po(n); B.append(polig(P,cerchio_p(x,y,.86,24),ac,.0,'bullone9')); B[-1]['k']=n
    S_=[]
    for k,n in enumerate(OR): x,y=po(n); S_.append([polig(P,cerchio_p(x,y,.86,24),gi,-.004,'bullone9'),testo_p(P,x,y,.95,str(k+1),T('sc4',(.05,.05,.06)),-.03,'bullone9')]+([nastro_l(P,[po(OR[k-1]),(x,y)],.12,gi,-.002,'croce9')] if k%2 else []))
    BR=[]
    for j,(t,h) in enumerate((('30%',1.6),('60%',3.2),('100%',5.3))): x=5.0+j*2.9; BR.append([polig(P,[(x-.8,-4.6),(x+.8,-4.6),(x+.8,-4.6+h),(x-.8,-4.6+h)],gi,.0,'passata9'),testo_p(P,x,-5.6,.80,t,bi,-.03,'passata9'),testo_p(P,x,-4.6+h+.8,.80,f'{j+1}ª',bi,-.03,'passata9')])
    def anim(f): [setattr(o,'hide_render',f<4+k*8) for k,L in enumerate(S_) for o in L]; [setattr(o,'hide_render',f<72+j*8) for j,L in enumerate(BR) for o in L]
    return dict(n=100,anim=anim,camp=8,lastra=48,mobili=[o for L in S_+BR for o in L],mar=.03)
@ripresa
def n03_storta():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); D=[]
    for x,ok in ((-6.6,False),(6.6,True)): D.append([flan3(P,x,0,1.15,(1.1-.62*u) if ok else (1.1-.98*u),(1.1-.62*u) if ok else (1.1+.10*u)) for u in np.linspace(0,1,9)])
    T=tinta_taglio; [testo_p(P,x,-6.3,.85,t,T(n,c),-.03,'gradi5') for x,t,n,c in ((-6.6,'TUTTO DA UNA PARTE','no9',(.95,.35,.25)),(6.6,'A CROCE','si9',(.45,.85,.50)))]
    def anim(f): j=min(8,int(fra1(f,6,46)*8.99)); [cambia(S,j) for S in D]
    return dict(n=56,anim=anim,camp=8,lastra=48,mobili=[o for S in D for L in S for o in L],mar=.03)
@ripresa
def n03_stringi():
    Z=lineaN(((58,128,80),(13,99,20),46,8,(14,100,22)),via=('l.guarn',),mostra=('l.guarn_nuova',)); A_,u=attrezzo('chiave_dinamometrica')
    def anim(f):
        k=0 if f<44 else 1; n=(1,5)[k]; t=f-44*k; y,z=BU3[n]; e=1-sm(fra(t,2,14))+sm(fra(t,36,44)); g=math.radians(46)*sm(fra(t,16,34)); gira_p(Z,f'l.bull_{n}',(11.5,y,z),(1,0,0),-g); u.matrix_basis=W0@Matrix.Translation((14.6+15*e,y+2*e,z))@Matrix.Rotation(-g+math.radians(40 if n==1 else 20),4,'X')@Matrix.Rotation(math.radians(90),4,'Y')
    return dict(n=90,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.chiave_dinamometrica')+Z.oggetti('l.bull_1','l.bull_5'),mar=.03)
@ripresa
def n03_finita(): return ferma_n(CN3,via=('l.guarn',),mostra=('l.guarn_nuova',))
