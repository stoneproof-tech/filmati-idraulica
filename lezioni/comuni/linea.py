
CL1=((90,170,330),(-14,80,0),30,9,(0,90,10)); LEN=('l.sar.volantino','l.sar.dado_1','l.sar.dado_2','l.sar.premistoppa','l.sar.baderna','l.lucchetto','l.cartello','l.sfi.leva','l.scar.leva','l.farf.leva','l.farf.disco','l.farf','l.man_a.lancetta','l.man_b.lancetta','l.filtro.cestello','l.filtro.sporco','l.filtro.tappo','l.filtro.guarn','l.fl_b','l.guarn','l.guarn_nuova')
def lineaN(cam=CL1,via=(),mostra=(),forza=.8,nome='N01'):
    Z=importa(nome,togli=('cas','telo'),nomi={'muro':'muro_ind','fascia':'muro_ind','pavimento':'pavimento'}); luce_bagno(forza=forza); area('davanti',v3(cam[0][0]+60,cam[0][1]+70,cam[0][2]+40),v3(*cam[1]),(9,9),900,(1,.98,.95)); [Z.mostra(i,False) for i in ('l.lucchetto','l.cartello','l.guarn_nuova','l.residui')+tuple(via) if i in Z.P and i not in mostra]; [Z.mostra(i,True) for i in mostra if i in Z.P]; L=list(LEN)+[f'l.bull_{i}' for i in range(1,9)]+[f'l.fb_{i}' for i in range(1,9)]+[f'l.filtro.vite_{i}' for i in range(1,5)]; [Z.libera(i) for i in L if i in Z.P and Z.P[i].parent is not None]; [ago_rosso(Z,i) for i in ('l.man_a.lancetta','l.man_b.lancetta') if i in Z.P]; cam_cm(*cam); return Z
def gira_p(Z,i,c,asse,ang,dx=(0,0,0)): c=Vector(c); Z.metti(i,Matrix.Translation(c+Vector(dx))@Matrix.Rotation(ang,4,Vector(asse).normalized())@Matrix.Translation(-c)@Z.MW[i])
MAN_N={'l.man_a.lancetta':(-63.2,111.8,20.7),'l.man_b.lancetta':(2.6,111.8,20.7)}
def ago_n(Z,i,bar,b0=None,mx=10.): b0=lettura(Z,i,mx); gira_p(Z,i,MAN_N[i],(0,0,1),-math.radians(270/mx*(bar-b0)))
BLU9,GHI9=(.08,.20,.46),(.30,.33,.36)
class SarS:
    def __init__(s,P,x=0.,y=-3.2,k=1.,anelli=4,corsa=.75,lungo=9.,baderna=(.62,.44,.20)):
        T=tinta_taglio; s.P,s.k=P,k; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; bl,in_,aq,ac,ot,sc=T('ghb',BLU9),T('int9',(.10,.12,.14)),T('acq1',(.16,.42,.52)),T('acs2',(.62,.64,.67)),T('ott1',(.80,.58,.20)),T('sis',(.20,.22,.25)); ve=T('tubv',(.05,.24,.12))
        for e in (-1,1): polig(P,q([(e*2.9,-1.95),(e*lungo,-1.95),(e*lungo,1.95),(e*2.9,1.95)]),ve,.012,'tubo_n'); polig(P,q([(e*2.5,-2.7),(e*2.95,-2.7),(e*2.95,2.7),(e*2.5,2.7)]),bl,.004,'saracinesca9'); polig(P,q([(e*2.95,-2.7),(e*3.4,-2.7),(e*3.4,2.7),(e*2.95,2.7)]),ve,.004,'flangia9')
        polig(P,q([(-2.6,-2.1),(-1.4,-2.7),(1.4,-2.7),(2.6,-2.1),(2.6,2.1),(1.7,2.6),(1.7,5.4),(-1.7,5.4),(-1.7,2.6),(-2.6,2.1)]),bl,.006,'saracinesca9'); s.m=polig(P,q([(-lungo,-1.55),(-.62,-1.55),(-.62,1.55),(-lungo,1.55)]),aq,.004,'acqua'); s.vu=polig(P,q([(.62,-1.55),(lungo,-1.55),(lungo,1.55),(.62,1.55)]),in_,.0045,'tubo_n'); s.v=polig(P,q([(.62,-1.55),(lungo,-1.55),(lungo,1.55),(.62,1.55)]),aq,.004,'acqua'); polig(P,q([(-.95,-1.95),(.95,-1.95),(.95,5.0),(-.95,5.0)]),in_,.005,'saracinesca9'); s.mezzo=polig(P,q([(-.95,-1.95),(.95,-1.95),(.95,4.6),(-.95,4.6)]),aq,.0045,'acqua')
        prima=set(bpy.data.objects); polig(P,q([(-.62,1.95),(.62,1.95),(.50,-1.80),(-.50,-1.80)]),ot,.001,'cuneo9'); polig(P,q([(-.17,1.95),(.17,1.95),(.17,11.0),(-.17,11.0)]),ac,.001,'stelo9'); s.G=[(o,o.matrix_world.copy()) for o in bpy.data.objects if o not in prima]
        [polig(P,q([(e*.17,5.0),(e*1.15,5.0),(e*1.15,6.9),(e*.80,6.9),(e*.80,5.35),(e*.17,5.35)]),bl,.0,'saracinesca9') for e in (1,-1)]; s.an=[[polig(P,q([(e*.20,5.40+i*.31),(e*.78,5.40+i*.31),(e*.78,5.68+i*.31),(e*.20,5.68+i*.31)]),T('bad9',baderna),-.001,'baderna9') for e in (1,-1)] for i in range(anelli)]; y0=5.40+anelli*.31; s.pr=[polig(P,q([(e*.20,y0),(e*.76,y0),(e*.76,y0+corsa),(e*1.9,y0+corsa),(e*1.9,y0+corsa+.36),(e*.20,y0+corsa+.36)]),T('ghi9',GHI9),-.002,'premistoppa9') for e in (1,-1)]; s.da=[polig(P,q([(e*1.35,5.6),(e*1.55,5.6),(e*1.55,y0+corsa+.95),(e*1.35,y0+corsa+.95)]),ac,-.0015,'dado9') for e in (1,-1)]+[polig(P,q([(e*1.12,y0+corsa+.36),(e*1.78,y0+corsa+.36),(e*1.78,y0+corsa+.72),(e*1.12,y0+corsa+.72)]),ot,-.003,'dado9') for e in (1,-1)]; s.p0=[(o,o.matrix_world.copy()) for o in s.pr+s.da[2:]]
        s.vo=[polig(P,q([(-2.7,9.0),(2.7,9.0),(2.7,9.36),(-2.7,9.36)]),T('sir',(.78,.10,.05)),-.004,'volantino9'),polig(P,q([(-.42,8.8),(.42,8.8),(.42,9.56),(-.42,9.56)]),T('sir2',(.60,.07,.04)),-.005,'volantino9')]; s.apri(1.)
    def apri(s,u): [setattr(o,'matrix_world',Matrix.Translation(v3(0,(3.45*u-3.45*0)*s.k,0))@m) for o,m in s.G]; s.v.hide_render=u<.04; s.vu.hide_render=u>=.04
    def stringi(s,u): [setattr(o,'matrix_world',Matrix.Translation(v3(0,-u*s.k,0))@m) for o,m in s.p0]
    def oggetti(s): return [o for o,_ in s.G]+[s.v,s.vu]+[o for o,_ in s.p0]
class FarfS:
    def __init__(s,P,x=0.,y=0.,k=1.,lungo=9.,sede=(.10,.10,.11)):
        T=tinta_taglio; s.P,s.k,s.x,s.y=P,k,x,y; q=s.q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; bl,in_,aq,ve=T('ghb',BLU9),T('int9',(.10,.12,.14)),T('acq1',(.16,.42,.52)),T('tubv',(.05,.24,.12))
        for e in (-1,1): polig(P,q([(e*1.0,-2.35),(e*lungo,-2.35),(e*lungo,2.35),(e*1.0,2.35)]),ve,.012,'tubo_n'); polig(P,q([(e*1.0,-3.3),(e*1.55,-3.3),(e*1.55,3.3),(e*1.0,3.3)]),ve,.008,'flangia9')
        polig(P,q([(-lungo,-1.95),(-.0,-1.95),(-.0,1.95),(-lungo,1.95)]),aq,.004,'acqua'); s.v=polig(P,q([(0,-1.95),(lungo,-1.95),(lungo,1.95),(0,1.95)]),aq,.0042,'acqua'); s.vu=polig(P,q([(0,-1.95),(lungo,-1.95),(lungo,1.95),(0,1.95)]),in_,.0045,'tubo_n')
        for e in (-1,1): polig(P,q([(-.80,e*2.35),(.80,e*2.35),(.80,e*3.6),(-.80,e*3.6)]),bl,.002,'farfalla9'); polig(P,q([(-.98,e*1.92),(.98,e*1.92),(.98,e*2.36),(-.98,e*2.36)]),T('gomf%.2f'%sede[0],sede),.001,'sede9')
        s.d=polig(P,q([(-.20,-1.92),(.20,-1.92),(.30,0),(.20,1.92),(-.20,1.92),(-.30,0)]),T('acs2',(.62,.64,.67)),-.002,'disco9'); s.d0=s.d.matrix_world.copy(); polig(P,q(cerchio_p(0,0,.36,20)),T('ott1',(.80,.58,.20)),-.004,'stelo9'); s.gira(0)
    def gira(s,u): c=v3(s.x,s.y,0); s.d.matrix_world=Matrix.Translation(c)@Matrix.Rotation(math.radians(90*u),4,'Y')@Matrix.Translation(-c)@s.d0; s.v.hide_render=u<.04; s.vu.hide_render=u>=.04
def simb_n(P,che,x,y,k=1.,d=-.02):
    T=tinta_taglio; q=lambda Q: [(x+a*k,y+b*k) for a,b in Q]; bi,sc,bl,ro,ve,gi,ot=T('sib',(.92,.92,.90)),T('sis',(.20,.22,.25)),T('sil',(.14,.42,.62)),T('sir',(.78,.10,.05)),T('siv',(.18,.55,.26)),T('sig',(.95,.78,.12)),T('ott1',(.80,.58,.20)); O=[]; A=lambda Q,m,dd=0.: O.append(polig(P,q(Q),m,d-dd,che))
    if che=='avviso': A(cerchio_p(-.55,.72,.42,20),T('pe1',(.72,.45,.22))); A([(-1.15,.2),(.05,.2),(.15,-1.2),(-1.25,-1.2)],T('pe1',(.72,.45,.22))); A([(.35,.2),(1.35,.2),(1.35,1.15),(.30,1.15)],bi,.001); A([(.35,.2),(.62,.2),(.22,-.10)],bi,.001); [A([(.5,b),(1.2,b),(1.2,b+.12),(.5,b+.12)],sc,.003) for b in (.45,.78)]
    elif che=='stop': A(cerchio_p(0,0,1.2,30),gi); A(cerchio_p(0,0,.85,28),ro,.002); A([(-.4,-.4),(.4,-.4),(.4,.4),(-.4,.4)],bi,.004)
    elif che=='lucchetto': A([(-.85,-1.1),(.85,-1.1),(.85,.25),(-.85,.25)],ro); O.append(nastro_l(P,q([(-.52,.2),(-.52,.85)]+[(.52*math.cos(t),.85+.42*math.sin(t)) for t in np.linspace(math.pi,0,12)]+[(.52,.2)]),.24*k,T('acs2',(.62,.64,.67)),d+.002,che)); A(cerchio_p(0,-.35,.20,14),sc,.003); A([(-.08,-.8),(.08,-.8),(.08,-.4),(-.08,-.4)],sc,.003)
    elif che=='cartello': A([(-.85,-1.2),(.85,-1.2),(.85,.9),(.45,1.25),(-.45,1.25),(-.85,.9)],bi); A(cerchio_p(0,.88,.14,12),sc,.002); A([(-.85,.05),(.85,.05),(.85,.55),(-.85,.55)],ro,.002); [A([(-.6,b),(.6,b),(.6,b+.10),(-.6,b+.10)],sc,.003) for b in (-.35,-.65,-.95)]
    elif che=='goccia9': O.append(goccia_p(P,x,y-.05*k,.95*k,bl,d,che))
    elif che=='zero': A(cerchio_p(0,0,1.15,30),sc); A(cerchio_p(0,0,.98,30),bi,.002); O.append(testo_p(P,x+.0*k,y+.30*k,.62*k,'0',sc,d-.006,che)); A([(-.62,-.72),(-.50,-.80),(.10,.02),(-.02,.10)],ro,.005)
    elif che=='riavvio': A(cerchio_p(0,0,1.2,30),ve); A([(-.42,-.62),(.72,0),(-.42,.62)],bi,.003)
    return O
def fila_n(P,L,y=0.,passo=3.6,k=1.05,h=.62):
    n=len(L); x0=-(n-1)*passo/2; R_=[]
    for i,(che,t) in enumerate(L):
        x=x0+i*passo; O=(simb_n if che in ('avviso','stop','lucchetto','cartello','goccia9','zero','riavvio') else simbolo)(P,che,x,y+.7,k,-.01); prima=set(bpy.data.objects); polig(P,cerchio_p(x,y+3.1,.62,24),tinta_taglio('num5',(.10,.42,.22)),-.02,'numero5'); testo_p(P,x,y+3.1,.80,str(i+1),tinta_taglio('sc3',(.97,.97,.95)),-.03,'numero5'); [testo_p(P,x,y-1.7-.9*j,h,r,tinta_taglio('sc3',(.97,.97,.95)),-.03,'gradi5') for j,r in enumerate(t.split('|'))]; R_.append(list(O)+[o for o in bpy.data.objects if o not in prima])
    return R_
def quota6(P,a,b,t,dx=0.,dy=0.,h=.82):
    T=tinta_taglio; m=((a[0]+b[0])/2,(a[1]+b[1])/2); return freccia_p(P,[m,a],.14,T('ge1',(.95,.85,.35)),-.02,'misura6',4.)+freccia_p(P,[m,b],.14,T('ge1',(.95,.85,.35)),-.02,'misura6',4.)+[testo_p(P,m[0]+dx,m[1]+dy,h,t,T('ge1',(.95,.85,.35)),-.03,'misura6')]
