
for _p in ('/home/claude/corso/lezioni/M05/riprese.py','/home/claude/corso/lezioni/comuni/linea.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
@ripresa
def n01_linea(): lineaN(CL1); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def n01_ordine():
    P=foglio_s(((0,0,40),(0,0,0),56,11,(0,0,0))); R_=fila_n(P,(('avviso','AVVISO'),('stop','FERMO'),('valvola','CHIUDO'),('lucchetto','BLOCCO'),('goccia9','SCARICO'),('zero','VERIFICO'),('riavvio','LAVORO')),passo=3.72,k=1.18,h=.56)
    def anim(f): [setattr(o,'hide_render',f<3+k*12) for k,L in enumerate(R_) for o in L]
    return dict(n=88,anim=anim,camp=8,lastra=48,mobili=[o for L in R_ for o in L],mar=.03)
@ripresa
def n01_volantino():
    Z=lineaN(((-46,172,96),(-88,132,18),40,8,(-90,138,20)))
    def anim(f): gira_p(Z,'l.sar.volantino',(-90,142,20),(0,1,0),-2*math.pi*2.25*sm(fra(f,4,70)))
    return dict(n=76,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('l.sar.volantino'),mar=.03)
@ripresa
def n01_farfalla():
    Z=lineaN(((96,146,92),(60,106,18),46,8,(60,110,20)))
    def anim(f): a=-math.radians(90)*sm(fra(f,6,30)); gira_p(Z,'l.farf.leva',(57.5,115,20),(0,1,0),a); gira_p(Z,'l.farf.disco',(57.5,100,20),(0,1,0),a)
    return dict(n=38,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('l.farf.leva','l.farf.disco'),mar=.03)
@ripresa
def n01_lucchetto():
    Z=lineaN(((-52,150,82),(-82,130.5,20),52,8,(-80,134,24)),mostra=('l.lucchetto','l.cartello')); bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('l.sar.volantino') if o.type=='MESH' and len(o.data.vertices)])/K; P_=np.c_[V[:,0],V[:,2],-V[:,1]]; q=P_[np.argmin(np.hypot(P_[:,0]+79,P_[:,2]-26))]; yb=P_[np.hypot(P_[:,0]-q[0],P_[:,2]-q[2])<2.0]; y0,y1=yb[:,1].min(),yb[:,1].max(); ac,_=mat('cavetto1',c=(.55,.06,.03),r=.4,coat=.3); rg_=lambda s: [(-79+(q[0]+79)*w+9*s,138.6*(1-w)+w*(y1+1.0)-7*s,25.0+d+(q[2]-25)*w+18*s) for w,d in ((0.,0.),(.45,2.4),(.85,2.6),(1.,0.),(.85,-2.6),(.45,-2.4),(0.,0.))]; cv=CavoV(rg_(0),.26,ac,'l.lucchetto'); cx,cz=float(P_[:,0].min()+P_[:,0].max())/2,float(P_[:,2].min()+P_[:,2].max())/2; gi_=lambda s: [(-79*(1-w)+w*(cx+dx)+9*s,138.4*(1-w)+w*135.2-7*s,25.0*(1-w)+w*(cz+dz)+18*s) for w,dx,dz in ((0.,0.,0.),(1.,2.6,1.0),(1.,1.8,-2.2),(1.,-.6,-2.7),(1.,-2.6,-1.0),(1.,-1.6,2.4),(0.,0.,0.))]; cw=CavoV(gi_(0),.26,ac,'l.lucchetto')
    def anim(f):
        for i,a,b in (('l.lucchetto',3,28),('l.cartello',38,62)): s=1-sm(fra(f,a,b)); Z.metti(i,Matrix.Translation((9*s,-7*s,18*s))@Z.MW[i])
        cv.posa(rg_(1-sm(fra(f,3,28)))); cw.posa(gi_(1-sm(fra(f,3,28))))
    return dict(n=74,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('l.lucchetto','l.cartello')+[cv.o,cw.o],mar=.03)
@ripresa
def n01_scarico():
    Z=lineaN(((86,88,96),(41,62,18),38,8,(41,70,20))); bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('l.scarico','l.scar')])/K; q=V[V[:,2]<V[:,2].min()+.25]; p0=(q[:,0].mean(),q[:,2].min(),-q[:,1].mean()); J=GettiD([p0],[(0,-40,0)],[.55],m=acqua(sporca=.5,nome='ind9',tinta=(.62,.74,.74)),fondo=8.,n=30,k=14,rompi=3.,seme=4)
    def anim(f): a=sm(fra(f,4,20)); gira_p(Z,'l.scar.leva',(41,85,23.5),(0,1,0),-math.radians(90)*a); J.posa(f,a*(1-.93*sm(fra(f,44,76))),da=8,fino=84)
    return dict(n=92,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('l.scar.leva')+[J.o],mar=.03)
@ripresa
def n01_zero():
    Z=lineaN(((-22,138,112),(-30,106,18),38,8,(-30,111,21)))
    def anim(f): b=5.2*(1-sm(fra(f,6,52))); ago_n(Z,'l.man_a.lancetta',b,0.); ago_n(Z,'l.man_b.lancetta',b,0.)
    return dict(n=62,anim=anim,camp=10,lastra=72,mobili=Z.oggetti('l.man_a.lancetta','l.man_b.lancetta'),mar=.03)
def tratto_n(P,x0,x1,y,h=1.0): T=tinta_taglio; polig(P,[(x0,y-h-.3),(x1,y-h-.3),(x1,y+h+.3),(x0,y+h+.3)],T('tubv',(.05,.24,.12)),.02,'tubo_n'); polig(P,[(x0,y-h),(x1,y-h),(x1,y+h),(x0,y+h)],T('int9',(.10,.12,.14)),.016,'tubo_n')
@ripresa
def n01_svuota():
    P=foglio_s(((0,-.2,40),(0,-.2,0),56,11,(0,0,0))); T=tinta_taglio; aq,ot=T('acq1',(.16,.42,.52)),T('ott1',(.80,.58,.20)); y=.4; tratto_n(P,-12.6,12.6,y,1.5); [polig(P,[(e*7.0,y-1.5),(e*12.6,y-1.5),(e*12.6,y+1.5),(e*7.0,y+1.5)],aq,.012,'acqua') for e in (1,-1)]; W=[[polig(P,[(-7.0,y-1.5),(7.0,y-1.5),(7.0,y-1.5+3.*u),(-7.0,y-1.5+3.*u)],aq,.012,'acqua')] for u in np.linspace(1,.0,14)[:-1]]+[[]]; [polig(P,[(x-.7,y-2.0),(x+.7,y-2.0),(x+.7,y+2.0),(x-.7,y+2.0)],T('ghb',BLU9),.004,'saracinesca9') for x in (-7.0,7.0)]; [polig(P,[(x-.22,y-1.5),(x+.22,y-1.5),(x+.22,y+1.5),(x-.22,y+1.5)],ot,.002,'cuneo9') for x in (-7.0,7.0)]; [simb_n(P,'lucchetto',x,y+3.2,.72,-.01) for x in (-7.0,7.0)]
    nastro_l(P,[(3.6,y+1.7),(3.6,y+4.2)],.62,T('zin9',(.58,.60,.62)),.018,'sfiato9'); nastro_l(P,[(-3.6,y-1.7),(-3.6,y-4.6)],.62,T('zin9',(.58,.60,.62)),.018,'scarico9'); KS=Chiave_s(P,3.6,y+2.9,.5); KG=Chiave_s(P,-3.6,y-2.9,.5); M=Mano_s(P,0.,y+4.0,1.5,8); nastro_l(P,[(0,y+1.6),(0,y+2.6)],.36,T('zin9',(.58,.60,.62)),.018,'tubo_n'); G=Sciame(P,[(-3.6,y-1.4),(-3.6,y-4.4),(-3.65,y-7.4)],14,.17,aq,-.012,'acqua',5,.10); A_=Sciame(P,[(3.6,y+5.6),(3.6,y+1.6),(2.6,y+.9),(-1.6,y+.9)],14,.13,T('bolle_t',(.86,.93,.97)),-.012,'aria3',4,.25)
    def anim(f): a=sm(fra(f,4,16)); b=sm(fra(f,18,28)); KS.apri(1-0 if False else a); KG.apri(b); t=fra1(f,24,78); cambia(W,min(13,int(t*13.99))); M.posa(5.*(1-sm(fra(f,18,40)))); G.posa(f/11.,.0<t<1); A_.posa(f/26.,0<t<1)
    return dict(n=90,anim=anim,camp=8,lastra=48,mobili=[o for L in W for o in L]+[KS.o,KG.o,M.o]+G.o+A_.o,mar=.03)
@ripresa
def n01_due():
    P=foglio_s(((0,0,42),(0,0,0),56,11,(0,0,0))); T=tinta_taglio; aq,ot,pe=T('acq1',(.16,.42,.52)),T('ott1',(.80,.58,.20)),T('pe1',(.72,.45,.22)); H=[]
    for y,due in ((3.4,False),(-3.2,True)):
        tratto_n(P,-12.8,7.2,y,1.05); x1=-6.0; polig(P,[(-12.8,y-1.05),(x1,y-1.05),(x1,y+1.05),(-12.8,y+1.05)],aq,.012,'acqua'); X=[x1]+([1.6] if due else [])
        for x in X: polig(P,[(x-.6,y-1.6),(x+.6,y-1.6),(x+.6,y+1.6),(x-.6,y+1.6)],T('ghb',BLU9),.004,'saracinesca9'); polig(P,[(x-.2,y-.82),(x+.2,y-.82),(x+.2,y+1.05),(x-.2,y+1.05)],ot,.002,'cuneo9')
        if due: nastro_l(P,[(-2.2,y-1.2),(-2.2,y-3.4)],.56,T('zin9',(.58,.60,.62)),.018,'scarico9'); Chiave_s(P,-2.2,y-2.1,.42)
        L=[(x1-.8,y-.95),(x1+.6,y-.95),(-2.2,y-.92)]+([(-2.2,y-2.4),(-2.25,y-4.2)] if due else [(4.,y-.92),(7.0,y-.92),(7.7,y-1.7),(8.0,y-3.0)]); H.append(Sciame(P,L,18,.14,T('sil2',(.24,.60,.82)),-.01,'perdita',5,.12)); gi=T('elm9',(.93,.70,.07)); polig(P,[(10.4+1.42*math.cos(a_),y-.55+1.50*math.sin(a_)) for a_ in np.linspace(0,math.pi,30)],gi,.0,'chi_lavora'); polig(P,[(8.72,y-.92),(12.08,y-.92),(12.14,y-.74),(11.9,y-.55),(8.9,y-.55),(8.66,y-.74)],gi,-.002,'chi_lavora'); polig(P,[(10.4+1.50*math.cos(a_),y-.55+1.62*math.sin(a_)) for a_ in np.linspace(math.radians(76),math.radians(104),8)]+[(10.05,y+.62),(10.75,y+.62)],T('elm8',(.80,.58,.05)),-.004,'chi_lavora')
    si=quadri_p(P,[[(8.2,-6.0),(8.6,-6.4),(9.5,-5.5),(9.1,-5.1)][:0] or [(8.0,-5.9),(8.35,-6.25),(8.95,-5.65),(8.6,-5.3)],[(8.35,-6.25),(8.7,-6.25),(10.1,-4.6),(9.75,-4.35)]],T('si9',(.45,.85,.50)),-.02,'giusto9') if False else None
    def anim(f): [h.posa(f/30.) for h in H]
    return dict(n=64,anim=anim,camp=8,lastra=48,mobili=[o for h in H for o in h.o],mar=.03)
exec(compile(open('/home/claude/corso/lezioni/comuni/fogli_veri.py').read(),'fogli_veri.py','exec'),globals())
