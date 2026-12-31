

veste_fogli18()
def altra18(lez):
    k='_altra18_'+lez; g=globals()
    if k not in g: d={a:b for a,b in g.items() if not a.startswith('_altra18_')}; d['ripresa']=lambda f: f; exec(compile(open(f'/home/claude/corso/lezioni/{lez}/riprese.py').read(),lez,'exec'),d); g[k]=d
    return g[k]
g18=lambda a,b,*q,**k: riga18(a*1.25,b*1.25,*q,**k)
# ---------- 1. Il foglio del sopralluogo: le domande a sinistra, le cinque prove a destra, in basso le tre cose da guardare prima di uscire
XF18=(12.2,17.3,26.7,28.7); YF18=[4.0,5.0]+[5.0+1.75*k for k in range(1,6)]
DOM18=(('Che cosa cambia?',5.2),('Chi usa il bagno?',7.4),('Anno della casa',9.6),('Amministratore: nome e telefono',11.8))
GIRO18=(('1. Acqua','la valvola chiude?'),('2. Tubi','di che cosa sono?'),('3. Scarico','dov’è la colonna?'),('4. Pressione','quanti bar?'),('5. Misure','il water, la stanza'))
USC18=(('acqua aperta',8.6),('lavatrice attaccata',15.0),('tutto asciutto',23.0))
def modulo18(B,W):
    d=ImageDraw.Draw(B); stampa18(d,W,1.2,1.75,'SOPRALLUOGO',1.15,'stb',NERO); filo18(d,W,1.2,28.7,3.45); d.rectangle((1.2*W,4.0*W,11.5*W,5.0*W),fill=(222,226,222)); stampa18(d,W,1.5,4.5,'PRIMA LE DOMANDE',.66,'stb',NERO,'lm')
    for t,y in DOM18: stampa18(d,W,1.3,y,t,.62,'st',(76,82,88)); filo18(d,W,1.2,11.5,y+1.95)
    griglia18(d,W,XF18,YF18,('IL GIRO','CHE COSA HO TROVATO','FATTO'),.62)
    for (a,b),y in zip(GIRO18,YF18[1:]): stampa18(d,W,XF18[0]+.25,y+.18,a,.80,'stb',NERO); stampa18(d,W,XF18[0]+.25,y+1.02,b,.52,'st',(96,102,108)); d.rounded_rectangle(((XF18[2]+.50)*W,(y+.38)*W,(XF18[2]+1.50)*W,(y+1.38)*W),5,outline=(60,66,72),width=4)
    stampa18(d,W,1.3,15.35,'PRIMA DI USCIRE',.70,'stb',NERO,'lm')
    for t,x in USC18: d.rounded_rectangle((x*W,14.85*W,(x+1.)*W,15.85*W),5,outline=(60,66,72),width=4); stampa18(d,W,x+1.4,15.35,t,.70,'st',NERO,'lm')
    return B
# ---------- 0. La borsa, un attrezzo per volta: 0 fermi, poi 6 metro, 18 manometro, 30 torcia, 42 cacciavite, 54 telefono, 66 bacinella con dentro straccio, pinza e guanti, 78 la tavoletta con i fogli e la penna (84 è la fine)
def tavoletta_o1():
    cartellina(0,0,0,33.,23.5); Q=Foglio(29.7,21.,1.5,-1.15,-1.6,y=.35,ppc=20,seme=3,nome='cartellina',ruga=.2); Q.mostra(quadretti(Q.vuoto(),20)); C=Foglio(29.7,21.,-.4,.9,0,y=.40,ppc=36,seme=4,nome='cartellina',ruga=.3); C.mostra(modulo18(C.vuoto(),C.ppc)); P=Penna(nome='cartellina'); P.giu(6.4,6.2,38.); P.p.matrix_world=Matrix.Translation(v3(0,.46,0))@P.p.matrix_world
fila_attrezzi('o01_attrezzi',['metro','manometro_prova','torcia','cacciavite_taglio','telefono',('bagnato18',gruppo18((lambda: bacinella(),0,0,0,1.),('straccio',-9.6,-3.2,24,.66,.5),('pappagallo',4.6,-6.4,84,.80,.5),(fila_guanti18,3.6,2.4,-4,.60,.5)),dict(dritto=True,tilt=16)),('cartellina',tavoletta_o1,dict(gira=0,scala=.66))],dove='tavolo')
# ---------- 1b. Il foglio del sopralluogo, con tutte le scritte. R1: i tempi della prima riga
def foglio_o1(R1=((61,68,71,75),)):

    tavolo_vero(((3,47,30),(.4,0,-5.6),50,9,(0,.4,-5)),tazza=False); cartellina(0,1.2,1.0,33.,23.5); Q=Foglio(29.7,21.,1.1,.75,-.9,y=.37,ppc=20,seme=3,nome='quadretti18',ruga=.2); Q.mostra(quadretti(Q.vuoto(),20)); C=Foglio(29.7,21.,0,1.8,1.0,y=.42,ppc=44,seme=4,nome='foglio18',ruga=.4); W=C.ppc; B=modulo18(C.vuoto(),W); d=ImageDraw.Draw(B); stampa18(d,W,28.6,1.85,'Bagno, signora Carla',1.0,'mano',BLU,'ra'); X=XF18; r=lambda k: YF18[1+k]+.42
    G=[g18(5,17,1.5,DOM18[0][1]+.76,'water in fondo, doccia nuova',9.8,.95),g18(20,31,1.5,DOM18[1][1]+.76,'in due. È l’unico bagno',9.8,.92),g18(35,40,1.5,DOM18[2][1]+.76,'1956',9.8,.95),g18(45,56,1.5,DOM18[3][1]+.76,'sig. Verdi, 000 000 000',9.8,.92)]
    due=lambda k,a,b,c,e,t,u,co,cu: [g18(a,b,X[1]+.3,YF18[1+k]+.08,t,8.8,.72,co),g18(c,e,X[1]+.3,YF18[1+k]+.84,u,8.8,.70,cu)]
    sp=lambda k,c,e: spunta18(c*1.25,e*1.25,X[2]+.56,YF18[1+k]+.46,.86)
    a,b,c,e=R1[0]; G+=[g18(a,b,X[1]+.3,r(0),'chiude bene',8.8,1.0,BLU),sp(0,c,e),g18(79,88,X[1]+.3,r(1),'piombo: da cambiare',8.8,1.0,ROSSO),sp(1,90,93)]
    G+=due(2,96.5,102.5,103.3,109,'a 4 m: gradino di 10 cm, muratore','taglio della porta, amministratore',ROSSO,ROSSO)+[sp(2,109.8,111.6),g18(115,124,X[1]+.3,r(3),'6 bar: ci va il riduttore',8.8,1.0,ROSSO),sp(3,126,129)]+due(4,142.5,148.8,131.5,138.5,'stanza 1,80 × 4,60, alta 2,70','water: da misurare',BLU,ROSSO)
    G+=[spunta18(a*1.25,b*1.25,x+.06,14.93,.86) for (a,b),(_,x) in zip(((152,155),(157,160),(162,165)),USC18)]
    G=posa_penna18(G,(2,32,42,58,76,94,112,130,140,150,168),28.9,16.0)
    zone18(C,{'domande18':(1.2,4.0,11.5,13.8),'cosa18':(1.2,DOM18[0][1],11.5,DOM18[0][1]+1.95),'anno18':(1.2,DOM18[2][1],11.5,DOM18[2][1]+1.95),'ammin18':(1.2,DOM18[3][1],11.5,DOM18[3][1]+1.95),'giro18':(X[0],4.0,X[3],YF18[-1]),'acqua18':(X[0],YF18[1],X[3],YF18[2]),'misure18':(X[0],YF18[5],X[3],YF18[6]),'vuota18':(X[2],YF18[5],X[3],YF18[6]),'uscire18':(1.1,14.6,28.7,16.1)})
    return C,B,G,dict(zona=(.9,1.5,28.9,16.2),anche=[C.dove(14.8*W,-.9*W)],da=(.03,.88,.47),marg=(.035,.035))
@ripresa
def o01_foglio(): C,B,G,k=foglio_o1(); return scrive(212,C,B,G,**k)

@ripresa
def o01_scrive():
    C,B,G,k=foglio_o1(); via=[g for g in G if g[1]<60*1.25]; ri=[g for g in G if 60*1.25<=g[1]<75.4*1.25]; t=lambda g,a,b: (g[0],a*1.25,b*1.25)+tuple(g[3:]); G2=[t(g,-30+j,-29.5+j) for j,g in enumerate(via)]+[t(ri[0],6,14),t(ri[1],17,20)]
    return scrive_mano18(35,C,B,G2,k,_M18['Mano']('right',k=K),(.3,5.5),(21,27))
# ---------- le mani: una presa che segue il pezzo. M: come si è mosso il pezzo (cm); via: quanto la mano è lontana; apre: quanto le dita sono aperte
tra18,rot18,APRE18=_M18['tra'],_M18['rot'],_M18['APRE10']
class Presa18:
    def __init__(s,lato,T0,ct=None,sdf=None,go=(0,0,0),da=(0,0,1),presa=None,**k):
        s.H=Man18(lato); s.go=np.array(go,float); s.da=np.array(da,float)/np.linalg.norm(da); s.O=s.H.O
        if presa: s.g,s.T=s.H.pugno(*presa,**k)
        else: s.g,s.T=s.H.prendi({a:(np.array(b,float),np.array(c,float)) for a,(b,c) in ct.items()},T0(s.H),sdf,go=s.go,**k)
    def posa(s,M=None,via=0.,apre=0.,segue=.5): T=np.array((np.eye(4) if M is None else M)@s.T); d=T[:3,3]-s.T[:3,3]; T[:3,3]+=s.da*via; s.H.posa(s.g+APRE18*apre,T,s.go+d*segue+s.da*via*.8)
def fermo18(p,n): p=np.array(p,float); n=np.array(n,float)/np.linalg.norm(n); return lambda P:(P-p)@n
def zona3d18(nome,*P): o=oggetto('zona9',[tuple(v3(*p)) for p in P],[(0,1,2,3)],None,False); o['nome']=nome; o['zona']=1; o.hide_render=True; return o
# ---------- 3. La valvola generale: la mano arriva, chiude, e se ne va. All'indietro è la mano che riapre

@ripresa
def o01_chiude():
    D=altra18('D06'); S=D['generale'](eval(__import__('os').environ.get('CAMO1C','((18,98,78),(2.7,91.4,6),38,10,(0,95,7))'))); S.leva['nome']='leva_generale'; S.gir['nome']='stella18'; PV=(0,98,8.6); c=np.array([0,105.0,9.55]); x=1.0
    H=Presa18('right',lambda m: palmo18(m,(-.10,.12,-1.),(-.62,-.05,-.78),c+[2.6,-.6,7.2]),{'t':(c+[-x,-1.2,.05],(1,0,0)),'i':(c+[x,2.2,.05],(-1,0,0)),'m':(c+[x,.1,.05],(-1,0,0)),'a':(c+[x,-1.9,.05],(-1,0,0))},unione18(scatola_sdf18(c,(x,3.9,.36)),cil18((0,0,4.5),(0,1,0),1.5)),go=(62,90,40),da=(.90,-.12,.42),dice='leva generale',polso=60.)
    q=lambda i,a,b: sm(fra(i,a,b))
    def anim(f): i=f/1.25; t=q(i,10.5,21); S.posa(t); u=min(9.,max(0.,i-12)); S.gir.rotation_euler=(math.pi/2,.40*(min(i,12)+u-u*u/18.),0); H.posa(rot18((0,0,1),-90*t,PV),58*(1-q(i,.3,8.5))+60*q(i,23,30),1-q(i,7,9.8)+q(i,21.5,24))
    return dict(n=40,anim=anim,camp=10,lastra=64,mobili=[S.leva,S.gir]+H.O,mar=.02,fuori_no=('mano','leva_generale','stella18'))
XP18,ZP18,RP18=0.,9.,1.32; FI18=math.radians(16)
# ---------- 5. Il manometro sul rubinetto della lavatrice: la sinistra tiene fermo il rubinetto, la destra gira il dado (tre prese). Poi la destra apre la manopola, e la lancetta sale a sei

XR18,ZR18=58.,4.4
class Mano18due:
    def __init__(s,A,B): s.A,s.B=A,B
@ripresa
def o01_pressione():
    D=altra18('D14'); Z=D['lavanderia'](None); [Z.mostra(i_,False) for i_ in ('tubo_carico','tubo_carico.dado','bacinella') if i_ in Z.P]; [Z.mostra(i_,False) for i_ in ('tubo_scarico_lav','scarico_lav') if i_ in Z.P];
    q=lambda i,a,b: sm(fra(i,a,b)); YT_=74.70; PASSO=.1814
    A_,ct_=attrezzo('manometro_prova'); L=[o for o in A_.oggetti('a.manometro_prova') if o.type=='MESH']; [o.__setitem__('nome','manometro18') for o in L]; bb=lambda o: np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices])/K; ct_.matrix_basis=W0; bpy.context.view_layer.update(); mis=[(o,bb(o)) for o in L]; dado=min(mis,key=lambda q_:q_[1][:,2].max())[0]; lan=min(mis,key=lambda q_:q_[1][:,1].min())[0]; B0={o:o.matrix_world.copy() for o in L}
    nl=bb(lan); n_=np.c_[nl[:,0],nl[:,2]]-np.array([0,7.4]); far=n_[np.argmax(np.linalg.norm(n_,axis=1))]; p0=(225-math.degrees(math.atan2(far[1],far[0])))/27.
    G=rot18((0,0,1),180)
    def monta(giri,bar):
        M=tra18(XR18,YT_+PASSO*giri,ZR18)
        for o in L: X=M@G; X=X@rot18((0,1,0),-360*giri)@np.diag([1.40,1.,1.40,1.]) if o is dado else X@rot18((0,0,1),-27*(bar-p0),(0,7.4,0))@tra18(0,7.4,0)@np.diag([.79,.79,1.,1.])@tra18(0,-7.4,0) if o is lan else X; o.matrix_world=nel18(X)@B0[o]
    cor=unione18(tronco18((XR18,78,0),(0,0,1),1.42,0,6.2),tronco18((XR18,73.2,ZR18),(0,1,0),1.36,0,5.),tronco18((XR18,78,6.),(0,0,1),2.12,0,2.),tronco18((XR18,78,0),(0,0,1),2.9,0,.8),fermo18((0,0,.0),(0,0,1))); sotto=unione18(tronco18((XR18,YT_-1.7,ZR18),(0,1,0),1.66,0,1.6),tronco18((XR18,YT_-4.6,ZR18),(0,1,0),.78,0,3.2),tronco18((XR18,YT_-7.4,ZR18-1.2),(0,0,1),3.42,0,2.5))
    Si=Presa18('left',lambda m: palmo18(m,(.80,-.45,-.40),(.30,-.92,-.10),(53.6,83.0,6.6)),{'i':((XR18+1.40,78.1,4.7),(-1,0,0)),'m':((XR18+1.40,78.1,2.6),(-1,0,0)),'t':((XR18-1.40,77.4,4.2),(1,0,0))},unione18(cor,sotto),go=(16,92,42),da=(-.70,.35,.62),dice='tiene il rubinetto',polso=60.)
    yd=YT_-.85; az=lambda g_,r_,y_: np.array([XR18+r_*math.cos(math.radians(g_)),y_,ZR18+r_*math.sin(math.radians(g_))]); ve=lambda g_: (-math.cos(math.radians(g_)),0,-math.sin(math.radians(g_)))
    De=Presa18('right',lambda m: palmo18(m,(-.30,.02,-.95),(-.95,-.05,.30),(XR18+5.0,yd-1.0,ZR18+2.6)),{'t':(az(105,1.68,yd),ve(105)),'i':(az(-112,1.68,yd+.1),ve(-112)),'m':(az(-118,.80,yd-1.85),ve(-118))},unione18(cor,sotto),go=(XR18+42,66,62),da=(.75,-.15,.64),dice='gira il dado',polso=60.)
    ma=np.array([XR18,78.,7.0]); k_=lambda g_: np.array([math.cos(math.radians(g_)),math.sin(math.radians(g_)),0.]); gM,TM=De.H.prendi({a:(ma+k_(g_)*2.12,-k_(g_)) for a,g_ in (('t',215),('i',130),('m',85),('a',40))},palmo18(De.H,(-.82,.34,-.46),(-.42,-.02,-.91),ma+np.array([5.2,-2.6,6.2])),unione18(cor,fermo18((0,0,0),(0,0,1))),go=(XR18+54,72,50),dice='gira la manopola',polso=60.); PM=Presa18.__new__(Presa18); PM.__dict__.update(De.__dict__); PM.g,PM.T,PM.go,PM.da=gM,TM,np.array((XR18+54,72,50.)),np.array((.80,-.05,.60))
    cam_cm(*eval(__import__('os').environ.get('CAMO1M','((50,68,74),(59.9,71.4,5),63,10,(58,70,5.5))'))); PR=((1,8),(11,18),(21,27)); AM=30.; GI=3*2*AM/360.; KN=((40,45.5),(48.5,53.5))
    Z.libera('rub_lav.comando') if Z.P['rub_lav.comando'].parent is not None else None
    def anim(f):
        i=f/1.25; fatto=0.; an=-AM; ap=0.; lon=0.
        for k,(a,b) in enumerate(PR):
            e_=q(i,a,b); fatto+=e_*2*AM/360.
            if i>=a: an=-AM+2*AM*e_
            if k<2 and b<i<PR[k+1][0]: r=q(i,b+.4,PR[k+1][0]-.4); an=AM-2*AM*r; ap=math.sin(math.pi*min(1.,max(0.,(i-b)/(PR[k+1][0]-b)))); lon=1.7*ap
        kn=0.; ak=-30.; apk=0.
        for k,(a,b) in enumerate(KN):
            e_=q(i,a,b); kn+=60*e_
            if i>=a: ak=-30+60*e_
            if k<1 and b<i<KN[1][0]: r=q(i,b+.3,KN[1][0]-.3); ak=30-60*r; apk=math.sin(math.pi*min(1.,max(0.,(i-b)/(KN[1][0]-b))))
        monta(fatto-GI,6.*q(i,42,53)); Z.metti('rub_lav.comando',Matrix(tra18(*ma).tolist())@Matrix.Rotation(math.radians(kn),4,'Z')@Matrix(tra18(*-ma).tolist())@Z.MW['rub_lav.comando'])
        Si.posa(None,46*q(i,28,34),q(i,27,29.5))
        if i<34: De.posa(rot18((0,1,0),an,(XR18,0,ZR18)),lon+46*q(i,28,34),ap*.30+q(i,27,29.5),0.)
        else: PM.posa(rot18((0,0,1),ak,ma),46*(1-q(i,34,40))+50*q(i,54.5,60),1-q(i,38,40)+apk*.8+q(i,53.6,55.5),0.)
    return dict(n=76,anim=anim,camp=10,lastra=64,mobili=L+Z.oggetti('rub_lav.comando')+Si.O+De.O,mar=.02,fuori_no=('mano','manometro18','rub_lav.comando'))
# ---------- 6. Il metro con due mani: la sinistra tiene il gancio contro il muro, la destra tira. Si legge ventidue al centro dello scarico

@ripresa
def o01_metro():
    d=o01_misura(); d['anim'](62.); bpy.context.view_layer.update(); O=[o for o in bpy.data.objects if o.get('nome')=='misura6' and o.type=='MESH']; [bpy.data.objects.remove(o,do_unlink=True) for o in O]; L=33.5; O,E=metro_v(L,cassa=True,nome='misura6',al=2.2); na=next(o for o in O if o.name.startswith('metro_v')); XM=1.30; RO=Matrix(((0,1,0,0),(0,0,1,0),(1,0,0,0),(0,0,0,1))); E.matrix_world=W0@Matrix.Translation((XM,.30,.0))@RO@W0.inverted(); bpy.context.view_layer.update()
    [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='wc']; n=len(na.data.vertices); V0=np.empty(n*3,np.float32); na.data.vertices.foreach_get('co',V0); V0=V0.reshape(-1,3); ca=[(o,o.matrix_basis.copy()) for o in O if o is not na and not o.name.startswith('gancio')]; zona3d18('numero18',(XM-1.15,.55,20.8),(XM+1.15,.55,20.8),(XM+1.15,.55,23.2),(XM-1.15,.55,23.2)); 
    pav=fermo18((0,.0,0),(0,1,0)); mur=fermo18((0,0,.1),(0,0,1)); zc=L+3.7; cas=scatola_sdf18((XM,3.3,zc),(2.0,3.2,3.5)); q=lambda i,a,b: sm(fra(i,a,b))
    Si=Presa18('left',lambda m: palmo18(m,(.84,-.50,-.20),(.42,-.88,.20),(XM-8.4,5.6,4.6)),{'m':((XM-.15,.36,1.8),(0,-1,0)),'i':((XM+.15,.36,3.9),(0,-1,0))},unione18(pav,mur),go=(-44,24,20),da=(-.80,.45,.40),dice='tiene il gancio',polso=60.)
    De=Presa18('right',lambda m: palmo18(m,(-.10,-.92,-.38),(-.90,-.05,.35),(XM+3.2,11.2,zc+2.2)),{'t':((XM-2.0,3.7,zc-.2),(1,0,0)),'i':((XM+2.0,3.9,zc-1.9),(-1,0,0)),'m':((XM+2.0,3.5,zc+.2),(-1,0,0)),'a':((XM+2.0,3.5,zc+2.2),(-1,0,0))},unione18(pav,cas),go=(24,46,72),da=(.40,.62,.68),dice='tira la cassa',polso=60.)
    cam_cm(*eval(__import__('os').environ.get('CAMO1T','((17,66,66),(2.2,1.0,17.5),50,11,(1.5,.6,20))')))
    def tira(s_):
        V=V0.copy(); V[:,0]=np.minimum(V[:,0],(s_+.9)*K); na.data.vertices.foreach_set('co',V.ravel()); na.data.update(); [setattr(o,'matrix_basis',Matrix.Translation(v3(s_-L,0,0))@m) for o,m in ca]
    def anim(f):
        i=f/1.25; e=q(i,13,33); s_=6.8+(L-6.8)*e; a=1-q(i,1.,9.); tira(s_); T=tra18(38*a,24*a,20*a); E.matrix_world=nel18(T)@(W0@Matrix.Translation((XM,.30,.0))@RO@W0.inverted()); De.posa(tra18(38*a,24*a,20*a+s_-L),0.,0.,1.); Si.posa(None,40*(1-q(i,3,11)),1-q(i,9,12))
    return dict(n=52,anim=anim,camp=10,lastra=64,mobili=O+Si.O+De.O,mar=.02,ombra=(.04,.04,.05,.02),fuori_no=('mano','misura6'))
# ---------- 2. La stanza vista dall'alto, sul foglio a quadretti: un quadretto sono dieci centimetri. Lunga 4,60 e stretta 1,80: dalla colonna al water nuovo ci sono i quattro metri. I muri finiti a 34, porta finestra e colonna a 62, doccia e water a 80, le misure a 96
@ripresa
def o01_pianta():
    tavolo_vero(((2.6,39,26),(.4,0,-.2),50,9,(0,0,0)),tazza=False); C=Foglio(29.7,21.,0,2.,-1.0,ppc=48,seme=3,nome='pianta18',ruga=.6); W=C.ppc; B=quadretti(C.vuoto(),W); d=ImageDraw.Draw(B); q=.5; x0,y0=4.5,4.0; x1,y1=x0+46*q,y0+18*q; stampa18(d,W,1.2,.95,'Il bagno, visto dall’alto',.95,'mano',BLU); d.line((20.6*W,1.6*W,(20.6+q)*W,1.6*W),fill=NERO,width=6); [d.line((a*W,1.35*W,a*W,1.85*W),fill=NERO,width=6) for a in (20.6,20.6+q)]; stampa18(d,W,21.5,1.6,'un quadretto = 10 cm',.72,'mano',BLU,'lm')
    L=lambda a,b,*P,**k: L_(a*1.25,b*1.25,*P,**{'c':NERO,'g':.16,**k}); pa,pb=x0+17*q,x0+24*q; ar=[(pa+7*q*math.cos(t),y1-7*q*math.sin(t)) for t in np.linspace(math.pi/2,0,14)]
    fa,fb=x0+22*q,x0+30*q; dx0,dx1=x0+7*q,x0+15*q; wx=x1-7*q; G=[L(4,11,(x0,y0),(x1,y0)),L(12,15,(x1,y0),(x1,y1)),L(16,20,(x1,y1),(pb,y1)),L(22,26,(pa,y1),(x0,y1)),L(27,32,(x0,y1),(x0,y0)),
       L(36,37.5,(pa,y1),(pa,y1-7*q),c=BLU,g=.10),L(38,40,*ar,c=BLU,g=.05),g18(41,44,pa+.35,y1-1.25,'porta 70',2.6,.80),L(46,48,(fa,y0-.24),(fb,y0-.24),c=BLU,g=.10),g18(49,52,fa+.35,y0+.15,'finestra',3.4,.80),O_(54*1.25,56*1.25,x0+.62,y0+.62,.45,.45,ROSSO,.12),g18(57,60.5,x0+.20,y0+1.35,'colonna',2.8,.80,ROSSO),
       L(63.5,67,(dx0,y0+.1),(dx0,y0+8*q),(dx1,y0+8*q),(dx1,y0+.1),c=BLU,g=.08),g18(67.5,70,dx0+.45,y0+1.35,'doccia',3.2,.85),O_(72*1.25,74*1.25,wx+1.3,y0+1.75,.75,1.05,BLU,.10),g18(75,79,wx-.2,y0+3.15,'water',3.0,.90),
       L(81.5,83.5,(x0+.62,y0-1.05),(wx+1.3,y0-1.05),c=ROSSO,g=.06),g18(84,86.5,(x0+wx)/2-.4,y0-2.35,'4 metri',4.,1.05,ROSSO,'manob'),g18(87.3,89.5,(x0+x1)/2-1.0,y1+.35,'4,60',4.,1.25,BLU,'manob'),g18(90.3,92.5,x0-2.75,(y0+y1)/2-.7,'1,80',2.4,1.20,BLU,'manob'),g18(93,95.6,x1-7.6,y1-1.6,'alta 2,70',5.,1.0)]
    zone18(C,{'pianta18':(x0-.4,y0-.5,x1+.4,y1+.4),'doccia18':(dx0-.3,y0-.2,dx1+.3,y0+4.3),'water18':(wx-.5,y0+.4,x1,y0+4.4)}); return scrive(121,C,B,posa_penna18(G,(2,34,62,80,96),28.8,15.2),zona=(.9,.7,28.9,15.4),da=(.04,.86,.51),marg=(.03,.03))
# ---------- 6b. Il tubo di piombo sotto il lavandino: prima la torcia fa luce dove esce dal muro, poi una mano lo tiene fermo e l'altra lo gratta tre volte con il cacciavite, e il segno brilla

@ripresa
def o01_piombo():
    luce_bagno(); w=scatola('parete18',v3(0,60,-1.),(20.,.2,16.),piastrelle_t('pia_p18',(.63,.60,.51),(.47,.45,.40),15.)); w['nome']='parete18'; R=5.2; yc=44.2; g=np.random.default_rng(6)
    P=[(0,yc,z) for z in np.linspace(-1.,ZP18-R,6)]+[(0,yc+R-R*math.cos(a),ZP18-R+R*math.sin(a)) for a in np.linspace(.08,math.pi/2,14)]+[(0,y,ZP18) for y in np.linspace(yc+R+.6,92,60)]; r_=[RP18*K*(1+.012*float(v)) for v in np.interp(np.arange(len(P)),np.linspace(0,len(P),26),g.normal(size=26))]; pb,n=mat('piombo18',c=(.125,.130,.140),m=.55,r=.60); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':4.5,'Detail':7.}); rr=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=rr.color_ramp.elements; e[0].position=.34; e[0].color=(.085,.090,.098,1); e[1].position=.70; e[1].color=(.185,.190,.198,1); n.su('Base Color',rr.outputs[0]); pi=tubo([v3(*p_) for p_ in P],r_,48,pb,'piombo9'); pi['nome']='piombo9'
    st=me18('stucco18',c=(.44,.42,.38),r=.95); c_=cil('stucco',[(1.2,-.1),(3.0,-.1),(2.75,.10),(2.0,.22),(1.36,.55),(1.2,.55)],st,64,True); c_.matrix_world=nel18(tra18(0,yc,.0)@rot18((1,0,0),90)); c_['nome']='parete18'

    lu,ng=mat('graffio_m18',c=(.60,.62,.65),m=1.,r=.26); tg_=ng('ShaderNodeTexNoise',{'Vector':ng('ShaderNodeMapping',{'Vector':ng('ShaderNodeNewGeometry').outputs['Position'],'Scale':(95.,95.,4.)}).outputs[0],'Scale':1.,'Detail':5.,'Roughness':.65}); cg=ng('ShaderNodeValToRGB',{0:tg_.outputs[0]}); eg=cg.color_ramp.elements; eg[0].position=.36; eg[0].color=(.26,.27,.29,1); eg[1].position=.62; eg[1].color=(.80,.82,.85,1); ng.su('Base Color',cg.outputs[0]); ng.su('Roughness',ng('ShaderNodeMapRange',{'Value':tg_.outputs[0],'To Min':.42,'To Max':.16}).outputs[0]); ng.su('Normal',ng('ShaderNodeBump',{'Height':tg_.outputs[0],'Strength':.35,'Distance':.006}).outputs[0]);
    YA,YB=58.2,55.5; SEG=[]
    for k,(da,la,y0,y1) in enumerate(((-.105,.165,YA,YB),(.115,.150,YA-.25,YB+.2),(.0,.125,YA+.12,YB-.15))):
        V=[]; nx,ny=6,34
        for j in range(ny):
            y=y0+(y1-y0)*j/(ny-1); m_=la*(1.+.10*math.sin(j*.33+k*2.)+.03*g.normal()); m_*=min(1.,j/3.+.35,(ny-1-j)/7.+.10)
            for i in range(nx): a=FI18+da+m_*(2*i/(nx-1)-1); V.append((XP18+(RP18+.022)*math.sin(a),y,ZP18+(RP18+.022)*math.cos(a)))
        o=oggetto('graffio',[tuple(v3(*p_)) for p_ in V],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],lu,True); o['nome']='graffio18'; SEG.append((o,np.array(V),y0,y1))
    A_,ct_=attrezzo('cacciavite_taglio'); no=np.array([math.sin(FI18),0,math.cos(FI18)]); tg=np.array([math.cos(FI18),0,-math.sin(FI18)]); be=math.radians(26); u=no*math.cos(be)-np.array([0,1,0])*math.sin(be); T0=np.eye(4); T0[:3,0]=tg; T0[:3,1]=u; T0[:3,2]=np.cross(tg,u); T0[:3,3]=np.array([XP18,YA,ZP18])+no*(RP18+.03)
    De=_M18['grana_ferma'](_M18['Mano']('right',k=K)); DV=np.array((.55,-.42,.72)); Si=Presa18('left',None,go=(-44,60,16),da=(-.99,.12,.02),presa=((XP18,65.6,ZP18),(0,1,0),(-.96,0,-.28),RP18+.30)); cam_cm(*eval(__import__('os').environ.get('CAMO1P','((9,64,92),(2.6,55.6,9),58,11,(0,57,10))'))); q=lambda i,a,b: sm(fra(i,a,b)); PAS=((27,32),(35,40),(43,48)); To=Torcia18((-11.5,50.5,35.),(-.2,47.0,5.),(-40,24,78),(-.70,-.42,.58),en=700.,apre=38.)
    def anim(f):
        i=f/1.25; y=0.; su=0.
        for k,(a,b) in enumerate(PAS):
            o,V,y0,y1=SEG[k]; s_=q(i,a,b); W_e=V.copy(); W_e[:,1]=np.maximum(W_e[:,1],y0+(y1-y0)*s_); o.data.vertices.foreach_set('co',np.c_[W_e[:,0],-W_e[:,2],W_e[:,1]].astype(np.float32).ravel()*K); o.data.update(); o.hide_render=i<a
            if i>=a: y=(YB-YA)*s_
            if k<2 and i>b: r=q(i,b,PAS[k+1][0]); y=(YB-YA)*(1-r); su=.9*math.sin(math.pi*r)
        v=42*(1-q(i,17.5,26))+46*q(i,49,56); M=tra18(*(np.array([0,y,0])+no*su)); X=tra18(*(DV*v))@M@T0; ct_.matrix_basis=W0@Matrix(X.tolist()); scrive18(De,X[:3,3],u,(.35,-.90,-.10),11.2,.80,(.62,-.50,.60)); Si.posa(None,44*(1-q(i,17.2,23.6)),1.7*(1-q(i,23.8,26.6)));
        [setattr(o,'hide_render',i<17.2) for o in Si.O]; To.posa(1-q(i,1.,8.5)*(1-q(i,12.4,17.)),48,1.<i<16.5,i<.8 or i>17.1)
    return dict(n=72,anim=anim,camp=10,lastra=64,mobili=A_.oggetti('a.cacciavite_taglio')+De.O+Si.O+To.O+[o for o,*_ in SEG],mar=.02,fuori_no=('mano','cacciavite_taglio','graffio18','torcia'))
# ---------- 7. Il tubo della lavatrice, con le due mani: la sinistra tiene fermo il rubinetto, la destra gira il dado. Sotto, per terra, c'è la bacinella


@ripresa
def o01_tubo():
    D=altra18('D14'); Z=D['lavanderia'](None); Z.mostra('bacinella'); [Z.mostra(i_,False) for i_ in ('bacinella.acqua','tubo_scarico_lav','scarico_lav') if i_ in Z.P]; D['prepara14'](Z); q=lambda i,a,b: sm(fra(i,a,b)); YD=73.2; RD=1.95
    cam_cm(*cam18('CAMO1U','((72,131,64),(59.0,57.5,10),34,11,(58,73,5))')); Z.libera('bacinella') if Z.P['bacinella'].parent is not None else None; Z.metti('bacinella',Matrix.Translation((2.,0,0))@Z.MW['bacinella'])
    cor=unione18(tronco18((XR18,78,0),(0,0,1),1.42,0,6.2),tronco18((XR18,73.2,ZR18),(0,1,0),1.36,0,5.),tronco18((XR18,78,6.),(0,0,1),2.12,0,2.),tronco18((XR18,78,0),(0,0,1),2.9,0,.8),fermo18((0,0,.0),(0,0,1))); sotto=unione18(tronco18((XR18,72.3,ZR18),(0,1,0),RD,0,1.8),tronco18((XR18,60.,ZR18),(0,1,0),1.15,0,12.4))
    Si=Presa18('left',lambda m: palmo18(m,(.80,-.45,-.40),(.30,-.92,-.10),(53.6,83.0,6.6)),{'i':((XR18+1.40,78.1,4.7),(-1,0,0)),'m':((XR18+1.40,78.1,2.6),(-1,0,0)),'t':((XR18-1.40,77.4,4.2),(1,0,0))},unione18(cor,sotto),go=(14,94,40),da=(-.70,.35,.62),dice='tiene il rubinetto',polso=60.)
    az=lambda g_,r_,y_: np.array([XR18+r_*math.cos(math.radians(g_)),y_,ZR18+r_*math.sin(math.radians(g_))]); ve=lambda g_: (-math.cos(math.radians(g_)),0,-math.sin(math.radians(g_)))
    De=Presa18('right',lambda m: palmo18(m,(-.34,.10,-.93),(-.92,-.10,.34),(XR18+5.4,YD-1.6,ZR18+3.0)),{'t':(az(108,RD,YD-.1),ve(108)),'i':(az(-108,RD,YD),ve(-108)),'m':(az(-116,RD*.72,YD-1.5),ve(-116))},unione18(cor,sotto),go=(XR18+42,62,60),da=(.74,-.20,.64),dice='gira il dado grande',polso=60.)
    AM=45.; PR=((0.,8.),(30.,34.),(37.,41.),(44.,48.)); GI=len(PR)*2*AM/360.; PASSO=.1814
    go=[goccia_mesh('goccia18') for _ in range(2)]; [o.__setitem__('nome','goccia') for o in go]; TG=(11.2,15.2)
    def anim(f):
        i=f/1.25; giri=0.; an=AM; ap=0.; lon=0.
        for k,(a,b) in enumerate(PR):
            e_=q(i,a,b); giri+=e_*2*AM/360.
            if i>=a: an=AM-2*AM*e_
            if k<len(PR)-1:
                c,d_=(PR[k+1][0]-4.,PR[k+1][0]) if k==0 else (b,PR[k+1][0])
                if c<i<d_: r=q(i,c+.4,d_-.4); an=-AM+2*AM*r; ap=math.sin(math.pi*min(1.,max(0.,(i-c)/(d_-c)))); lon=1.8*ap
        s=q(i,49.,57.5); w=q(i,8.2,11.)*(1-q(i,22.4,25.6)); y=-PASSO*giri*4.-8.5*s; d3=np.array((3.*s,y,6.*s)); Z.metti('tubo_carico.dado',Matrix.Translation(tuple(d3))@Matrix.Translation((XR18,YD,ZR18))@Matrix.Rotation(-giri*2*math.pi,4,'Y')@Matrix.Translation((-XR18,-YD,-ZR18))@Z.MW['tubo_carico.dado']); D['piega14'](Z,y,6.*s,3.*s)
        Si.posa(None,0.,0.); De.posa(tra18(*d3)@rot18((0,1,0),an,(XR18,0,ZR18)),lon+17.*w,ap*.35+.8*min(1.,3.*w),.6)
        for g,t0 in zip(go,TG):
            u=i-t0; cade=max(0.,u-2.2)/10.; r=.30+.50*min(1.,max(0.,u/2.)); yy=71.9-r*.7-165*cade*cade; g.hide_render=not(0<u and yy>1.4); g.location=v3(XR18+.4,yy,ZR18+1.6); g.scale=((r if cade<=0 else .80)*K,)*2+((r*1.1 if cade<=0 else 1.2)*K,)
    return dict(n=75,anim=anim,camp=10,lastra=64,mobili=Z.oggetti('tubo_carico.dado','tubo_carico')+Si.O+De.O+go,mar=.02,fuori_no=('mano','tubo_carico.dado'))
# ---------- 8. La colonna è nascosta nell'angolo che sporge: le nocche battono tre volte sul fianco del cassone, e suona vuoto. Si guarda di fianco, così si vede il colpo. fermi: 0 (l'angolo, senza mano), 22 (la mano è ancora lì)
def pia18(nome,c,fuga,assi,lato=15.):
    m,n=mat(nome,r=.18,coat=.35); s=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeNewGeometry').outputs['Position']}); v=n('ShaderNodeCombineXYZ',{0:s.outputs[assi[0]],1:s.outputs[assi[1]]}); b=n('ShaderNodeTexBrick',{'Vector':v.outputs[0],'Color1':(*c,1),'Color2':tuple(.90*x for x in c)+(1,),'Mortar':(*fuga,1),'Scale':1.,'Mortar Size':.018,'Mortar Smooth':.2,'Brick Width':lato*K,'Row Height':lato*K}); b.offset=0.; n.su('Base Color',b.outputs[0]); n.su('Normal',n('ShaderNodeBump',{'Height':b.outputs[1],'Strength':.35,'Distance':-.01}).outputs[0]); return m
@ripresa
def o01_batte():
    luce_bagno(amb=.42,forza=1.15); mu=me18('intonaco18',c=(.74,.72,.67),r=.93); CP,FU=(.50,.61,.62),(.80,.80,.77); fr,fi_=pia18('pia_f18',CP,FU,(0,2)),pia18('pia_s18',CP,FU,(1,2)); X0,Z0,L_,P_=-34.,-40.,30.,28.
    def lastra(c,d,m,chi): o=scatola('muro18b',v3(*c),(d[0]*K,d[2]*K,d[1]*K),m); o['nome']=chi; return o
    lastra((40,130,Z0-1.),(260,260,2.),mu,'muro9'); lastra((X0-1.,130,30),(2.,260,140),mu,'muro9'); lastra((X0+L_/2,130,Z0+P_/2),(L_,260,P_),mu,'angolo18'); pv=scatola('pavimento18',v3(30,-1,30),(260*K,200*K,.2),me18('pav_b18',c=(.36,.33,.29),r=.5)); pv['nome']='pavimento'
    lastra((40,130,Z0+.15),(260,260,.3),fr,'muro9'); lastra((X0+L_/2+.15,130,Z0+P_+.15),(L_+.3,260,.3),fr,'angolo18'); lastra((X0+L_+.15,130,Z0+P_/2),(.3,260,P_),fi_,'angolo18')
    cam_cm(*cam18('CAMO1B','((26,138,76),(1,120,-22),58,11,(-4,122,-26))')); H=Man18('right'); g=np.array([2,66,84,40, 0,70,88,42, 0,72,88,42, -2,72,84,40, 24,30,-10,34,30],float); xf=X0+L_+.3; pt=np.array((xf,122.,Z0+P_*.5)); T0=orienta18(H,(-.92,.34,.20),(-.26,-.88,.30)); M=H.giunti(g); nk=[M[H.ix[f+'-phalanx-intermediate']][:3,3]*100 for f in ('index-finger','middle-finger')]; c=np.mean(nk,0); T0[:3,3]=pt-T0[:3,:3]@c; V=None
    GO=np.array((66,96,-14.)); H.posa(g,T0,GO); bpy.context.view_layer.update(); W_=H.vertici(); sp=float(xf-W_[:,0].min()); T0[0,3]+=sp+.02
    def anim(f):
        i=f/1.25; v=1-sm(fra(i,.6,7.)); bat=0.
        for t in (9.,13.5,18.): u=(i-t)/2.1; bat=max(bat,(math.sin(math.pi*min(1.,max(0.,u+1.)))**1. if -1<=u<=0 else 0.)); 
        for t in (9.,13.5): u=(i-t)/2.4; bat=max(bat,math.sin(math.pi*u) if 0<=u<=1 else 0.)
        d=np.array((44.,-26.,30.))*v+np.array((5.2,-.8,1.2))*bat*(1-v); T=T0.copy(); T[:3,3]+=d; H.posa(g,T,GO+d*.55)
    return dict(n=28,anim=anim,camp=10,lastra=64,mobili=H.O,mar=.02,fuori_no=('mano',))
# ---------- 1c. Le prime due risposte, con la mano che scrive: arriva (0-5), «water in fondo, doccia nuova» (6-16), «in due. È l'unico bagno» (19-29), se ne va (30-37). Finisce come o01_foglio a 32
@ripresa
def o01_chiede():
    C,B,G,k=foglio_o1(); G=[g for g in G if g[0]=='w'][:2]; t=lambda g,a,b: (g[0],a*1.25,b*1.25)+tuple(g[3:]); return scrive_mano18(48,C,B,[t(G[0],6,16),t(G[1],19,29)],k,_M18['Mano']('right',k=K),(.3,5.5),(30,37))
# ---------- 0b. Il telefono: la signora chiede un prezzo. La sinistra tiene il telefono, l'indice della destra scrive (lezioni/comuni/mano_telefono.py). Stessi tempi di prima
@ripresa
def o01_telefono(): return chat_mano(82,'Signora Carla',((-20,'sx','Vorrei rifare il bagno. Più o meno, quanto mi costa?'),(66,'dx','Vengo a vedere. Mi bastano venti minuti.')),((9,42,'Cinquemila euro',30),(44,66,'Vengo a vedere. Mi bastano venti minuti.',0)))
@ripresa
def o01_porta(): return chat_mano(60,'Signora Carla',((-40,'sx','Grazie della visita.'),(-20,'sx','Allora, più o meno?'),(38,'dx','Le mando il preventivo scritto entro due giorni.')),((9,36,'Le mando il preventivo scritto entro due giorni.',0),))
# ---------- 7. Le foto di tutto, con il metro accanto (27/12): lo scarico appena misurato. La destra tiene ancora il metro, la sinistra arriva con il telefono (2-14), scatta (20), e la foto resta sullo schermo. Finito a 30

FOTO_SC18='/home/claude/corso/lezioni/O01/foto_scarico.jpg'
def schermo_foto18(p,k):
    W,H=Telefono.W,Telefono.H; I=Image.new('RGB',(W,H),(8,9,11)); d=ImageDraw.Draw(I); P=Image.open(p).convert('RGB') if os.path.exists(p) else Image.new('RGB',(900,1200),(150,140,130)); h=915; r=max(W/P.width,h/P.height); P=P.resize((int(P.width*r)+1,int(P.height*r)+1),Image.LANCZOS); a,b=(P.width-W)//2,(P.height-h)//2; P=P.crop((a,b,a+W,b+h)); I.paste(Image.blend(P,Image.new('RGB',P.size,(255,255,255)),.72) if k==1 else P,(0,210)); d.text((W/2,120),'FOTO',font=car('uib',44),fill=(250,206,60),anchor='mm'); x,y=W/2,1290; d.ellipse((x-78,y-78,x+78,y+78),outline=(255,255,255),width=9); e=52 if k==1 else 62; d.ellipse((x-e,y-e,x+e,y+e),fill=(255,255,255))
    if k==2: q=P.resize((120,160)).crop((0,20,120,140)); I.paste(q,(58,1230)); d.rectangle((56,1228,180,1352),outline=(255,255,255),width=4)
    return I
@ripresa
def o01_foto():
    D=mano_metro_scarico(); D['anim'](28*1.25); [setattr(o,'hide_render',False) for o in D['mobili']]; bpy.context.view_layer.update()
    C=np.array((43,42,96.)); f_=np.array((5.2,19.6,4.))-C; f_/=np.linalg.norm(f_); r_=np.cross(f_,(0,1,0)); r_/=np.linalg.norm(r_); u_=np.cross(r_,f_); p=C+52*f_-12.6*r_-3.0*u_; T=TelefonoInMano(p,C-p,lum=1.1,nuda=False); I=[schermo_foto18(FOTO_SC18,k) for k in (0,1,2)]; q=lambda i,a,b: sm(fra(i,a,b)); quale=lambda i: 0 if i<19.6 else 1 if i<21.4 else 2
    def anim(f): i=f/1.25; T.posa((r_*-15+u_*-27)*(1-q(i,1.8,14.))); T.mostra(I[quale(i)],quale(i)); T.via(i<1.5)
    return dict(n=39,anim=anim,camp=12,lastra=60,mobili=T.O,mar=.02,fuori_no=('mano','metro','telefono'),**solo_bozza18(schermo=dict(o=T.schermo,img=lambda f: I[quale(f/1.25)])))
