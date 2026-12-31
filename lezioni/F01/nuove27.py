

# ---------- LA CASSETTA SI SVUOTA: la mano alza la valvola, la tiene su, poi la lascia: la valvola torna giù, e l'acqua non torna ----------
CFRO27=eval(_ev1('CAMF','((124,92,104),(85.2,59.6,7),56,9,(84,60,10))')); GOV27=np.array([112.,108.,34.]); AVU27=20.
def moto_vuota27(P,q):
    su=2.4*(cresce18(q,7.3,11)-cresce18(q,52.3,56.5)); e=1-cresce18(q,.3,5.2)+cresce18(q,58,67.5); c=cresce18(q,4.8,7.3)*(1-cresce18(q,56.3,58.6)); v=np.array([20.*e,34.*e+1.2*(1-c),9.*e]); g,T=P['valvola']; return dict(su=su,R=(g+APRE18*.7*(1-c),tra18(v+np.array([0,su,0]))@rot18((0,1,0),AVU27,AXV18)@T,GOV27+v))

# ---------- DUE DITA SOTTO IL GALLEGGIANTE: la mano scende accanto, l'indice e il medio si piegano sotto l'orlo, e lo alzano ----------
CALZ27=eval(_ev1('CAMA','((113,82.6,95),(78.8,57.3,7.5),58,9,(71,56,9))')); GOA27=np.array([86.,110.,20.])
DRITTE27=np.array([0,-34,-40,-14, 0,-34,-40,-14, 0,-6,-4,0, 0,-6,-4,0, 0,0,0,0,0],float)
def moto_alza27(P,q):
    su=-6.9*(1-cresce18(q,7,24)); e=1-cresce18(q,.2,4.8); c=cresce18(q,3.6,7.); g,T=P['galleggiante']; v=np.array([.25*(1-c),su+34.*e-.9*(1-c),.2*(1-c)]); return dict(su=su,R=(g+DRITTE27*(1-c),tra18(v)@T,GOA27+v))

# ---------- SI SVITA IL PULSANTE, CON UNA MANO: sei prese corte verso sinistra, più di mezzo giro in tutto (il polso resta a destra: il braccio non entra nel muro, e non passa davanti al pulsante); poi la mano lo alza e lo porta via. All'indietro si riavvita. Stessi tempi di prima (53 fotogrammi) ----------
CPUL27=((103,126,72),(86,79,9),56,7,(85,81,8)); GOP27=np.array([128.,112.,44.]); PASSOV27=.82
def _prese27(q,da=5.,gira=3.5,torna=2.1,n=6,arco=42.):
    h=a=0.; c=0.
    for k in range(n):
        t0=da+k*(gira+torna); u=cresce18(q,t0,t0+gira); a+=arco*u
        if q>=t0: h=-arco/2+arco*u; c=1.
        if k<n-1 and q>=t0+gira: r=cresce18(q,t0+gira+.5,t0+gira+torna-.4); h=arco/2-arco*r; c=1-math.sin(math.pi*min(1.,max(0.,(q-t0-gira)/torna)))
    return a,(h if q>=da else -arco/2),c
def moto_pulsante27(P,q):
    a,h,c=_prese27(q); e=.82*arriva18(q,0,4.9); c=cresce18(q,3.8,5.2) if q<5.2 else c; s=cresce18(q,37.5,52); up=PASSOV27*a/360; su=np.array([52.*s*s,34.*s,16.*s*s]); v=np.array([38.,24.,10.])*e; g,T=P['anello']; M=tra18(su+np.array([0,up,0]))@rot18((0,1,0),a,AXP18)
    return dict(giri=a/360,lungo=up,su=su,pulsante=M,R=(g+APRE18*.75*(1-c),tra18(v+su+np.array([0,up+.35*(1-c),0]))@rot18((0,1,0),h-29,AXP18)@T,gomito18(AXP18,30-.3*h,56.)+v+su))
# ---------- IL COPERCHIO SI ALZA CON DUE MANI, prese ai due lati corti, sotto l'orlo che sporge. Stessi tempi di prima (40 fotogrammi) ----------
CCOP27=((99,152,84),(85,64,9.5),58,8,(85,68,9))
def prese_coperchio27(L,R_):
    ogg=unione18(cassa18(65.2,104.8,78,80.4,-.5,17.1),cassa18(66,104,30,78,0,16.05))
    def lato(m,g): s=lambda b,y=78.3: (np.array([85+g*19.86,y,8.3+b]),(-g*.80,.60,0)); return m.prendi({'i':s(1.8),'m':s(4.0),'a':s(6.2),'t':(np.array([85+g*17.2,80.4,8.3+2.2]),(0,-1.,0))},palmo18(m,(-g*.45,-.10,-.88),(-g*.75,.62,.2),(85+g*23.4,79.4,14.0)),ogg,go=np.array([85+g*32,92.,62.]),dice='coperchio in alto '+('destra' if g>0 else 'sinistra'),fermo=.03,polso=40.)
    return dict(R=presa18('coperchio_su_dx',lambda: lato(R_,1)),L=presa18('coperchio_su_sx',lambda: lato(L,-1)))
def moto_coperchio27(P,q):
    e=.66*arriva18(q,0,5.); c=cresce18(q,3.8,6.3); v=np.array([0,13.*cresce18(q,6.5,25)+52.*cresce18(q,19.5,40),0]); r=dict(coperchio=tra18(v))
    for k,g in (('R',1),('L',-1)): a,T=P[k]; d=v+np.array([g*(20.*e+1.0*(1-c)),-5.*e-.5*(1-c),52.*e]); r[k]=(a+APRE18*np.r_[.5*np.ones(16),1.1*np.ones(5)]*(1-c),tra18(d)@T,np.array([85+g*32,92.,62.])+d)
    return r

# ---------- IL DITO PASSA SUL BORDO IN FONDO: il polso resta quasi fermo in mezzo, e l'indice fa tutto il giro (la cassetta è tagliata davanti, la valvola è fuori) ----------
CDIT27=eval(_ev1('CAMDI','((101,82,64),(85.5,47.5,8),62,10,(85,45,10))')); GODI27=np.array([97.,102.,12.])
def verso27(a,b):
    a=np.array(a,float); b=np.array(b,float); a/=np.linalg.norm(a); b/=np.linalg.norm(b); v=np.cross(a,b); s=np.linalg.norm(v); M=np.eye(4)
    if s>1e-9: M[:3,:3]=asse18(v/s,math.degrees(math.atan2(s,a@b)))
    return M
def prese_dito27(R_):
    pugn=MOLLE18.copy(); pugn[0:4]=[0,12,10,6]; pugn[4:16]=[0,66,80,44,0,72,86,48,0,74,88,50]; pugn[16:21]=[10,26,0,36,32]; pg=np.ones(21); pg[4:]=2.5; p0=np.array([85.,42.82,8.])
    return dict(dito=presa18('dito_bordo',lambda: R_.prendi({'i':(p0,(-.05,-1,0),3.)},palmo18(R_,(-.06,-1,.0),(-.6,.05,-.8),p0+np.array([1.2,16.,.4])),unione18(MURI18,CARICO18),go=GODI27,g0=pugn,pg=pg,dice='dito sul bordo',fermo=.10,storta=.6,polso=30.)))
RD27=.55; SD27=4.5
def moto_dito27(P,q):
    e=1-cresce18(q,.8,7.6)+cresce18(q,27.5,34.5); a=60+372*cresce18(q,8,27.5)*.5+372*min(1.,max(0.,(q-8)/19.5))*.5; g,T=P['dito']; W=T[:3,:3]@np.array([2.2,4.6,1.2])+T[:3,3]; p0=np.array([85.,42.82,8.]); h=sm((math.cos(math.radians(a))-.45)/.35); r=3.28-RD27*h; W2=W-np.array([SD27*h,0,0]); p=np.array([85+r*math.cos(math.radians(a)),43.93,8+r*math.sin(math.radians(a))]); u,v=p0-W,p-W2; M=tra18(*W2)@verso27(u,v)@tra18(*-W); d=v/np.linalg.norm(v)*(np.linalg.norm(v)-np.linalg.norm(u)); w=np.array([4.*e,38.*e,0]); return dict(p=p,R=(g,tra18(d+w)@M@T,GODI27+w))

# ---------- LA GUARNIZIONE NUOVA: dopo che è entrata (0-46, come prima) la destra tiene la valvola, e il pollice della sinistra la preme tutto intorno (47-80) ----------
GOP27B=np.array([-34.,30.,44.])
def prese_pollice27(L):
    banco=cassa18(-60,60,-20,.35,-60,60); d=unione18(tronco18(C0G18,AXG18,3.55,-14,.25),banco); a=math.radians(178); pugn=MOLLE18.copy(); pugn[:16]=[0,58,74,40,0,64,80,44,0,68,82,46,0,70,84,48]; pugn[16:21]=[-6,2,0,4,6]; pg=np.ones(21); pg[:16]=2.
    return presa18('pollice_gomma',lambda: L.prendi({'t':(C0G18+np.array([2.75*math.cos(a),2.75*math.sin(a),0])+AXG18*.25,-AXG18,3.)},palmo18(L,(.55,.10,-.45),(.55,-.55,-.62),(-8.0,5.6,18.5)),d,go=GOP27B,g0=pugn,pg=pg,dice='pollice sulla gomma',fermo=.03,storta=.2,polso=45.))
POLL27=[(50.5,54.5,190.),(56.5,60.5,152.),(62.5,66.5,114.),(68.5,72.5,76.)]
def moto_metti27(P,q):
    if q<=46: return moto_guarn18(P,46-q,C2N18)
    e=.75*arriva18(q,46,50.3)+.8*parte18(q,73.5,80); c=cresce18(q,48.5,50.5)*(1-cresce18(q,72.5,75)); v=np.array([26.,20.,4.])*e+np.array([0,1.2*(1-c),0]); g,T=P['tiene']; R=(g+APRE18*.9*(1-c),tra18(v)@T,GOR18+v)
    k=next((i for i,(a,b,_) in enumerate(POLL27) if q<b),3); a,b,an=POLL27[k]; pr=POLL27[k-1] if k else None; g,T=P['pollice']; f=0.
    if q<a: u=cresce18(q,(pr[1] if pr else a-3),a); an=(pr[2]*(1-u)+an*u) if pr else an; f=1.1*math.sin(math.pi*min(1.,max(0.,(q-(pr[1] if pr else a-3))/(a-(pr[1] if pr else a-3))))) if pr else 1.6*(1-u)
    elif q>b: f=1.6*cresce18(q,b,b+2)
    e=.6*arriva18(q,46,50.4)+1.25*parte18(q,73.,80); v=np.array([-26.,8.,14.])*e+AXG18*f; M=rot18(AXG18,an-178.,C0G18); go=C0G18+(GOP27B-C0G18)+np.array([0,-6.*math.sin(math.radians(an-178.)),0]); return dict(gomma=np.eye(4),R=R,L=(g,tra18(v)@M@T,go+v))
# ---------- LE DUE FACCE DELLA GUARNIZIONE: la mano la tiene per un lato, fra pollice e indice, e gira il polso. Prima la faccia con le scritte, poi quella liscia ----------
CFAC27=eval(_ev1('CAMFA','((2.5,14.4,46),(-1.7,7.7,10),70,11,(0,7.8,10.5))')); C0F27=np.array([0,7.9,10.]); GOF27=np.array([-46.,6.3,13.])
def prese_facce27(L):
    B=np.array([0,6.6,10.]); d=unione18(tronco18(B,(0,0,1.),3.5,-.25,.25),cassa18(-60,60,-20,.3,-60,60)); g0=MOLLE18.copy(); g0[:4]=[0,30,30,14]; g0[4:16]=[0,62,78,44,0,68,84,48,0,70,86,50]; g0[16:21]=[6,8,0,14,14]; pg=np.ones(21); pg[:4]=.5; pg[16:]=.5; pg[4:16]=2.
    g,T=presa18('orlo_facce',lambda: L.prendi({'t':(B+np.array([-2.75,.35,.25]),(0,0,-1.)),'i':(B+np.array([-2.75,-.1,-.25]),(0,0,1.))},palmo18(L,(.96,.02,-.10),(.35,-.05,.92),(-9.2,5.6,8.6)),d,go=np.array([-46.,5.,13.]),g0=g0,pg=pg,dice='la guarnizione per un lato',fermo=.02,storta=.15,polso=40.)); return dict(facce=(g,tra18(C0F27-B)@T))
def moto_facce27(P,q):
    M=rot18((1,0,0),-180*cresce18(q,7,23),C0F27); g,T=P['facce']; return dict(gomma=M@tra18(*C0F27)@rot18((1,0,0),90)@tra18(-85,-43.05,-8),L=(g,M@T,GOF27))

# ---------- IL FOGLIO ASCIUTTO: la mano lo porta per il lato di sopra e lo appoggia alla parete di dietro. Stessi tempi di prima (36 fotogrammi) ----------
CASC27=((95,120,108),(85,29,39),48,8,(85,28,38)); GOS27=np.array([108.,92.,66.]); LON27=3.6; FX27=np.linspace(-5,5,22); FY27=np.linspace(36.6,26.4,22)
FB27=np.array([(86+x*.95+(-52)*0,52+(y-31),50+2*math.sin(x*.5)) for y in FY27 for x in FX27])+np.array([44.,30.,2.])
def foglio27(A0,t):
    V=FB27*(1-t)+A0*t; V[:,1]+=13.*math.sin(math.pi*t)*(1-t)**.5; return V
def sporge27(A0):
    n=np.cross(A0[11]-A0[10],A0[32]-A0[10]); n/=np.linalg.norm(n); n=n if n[2]>0 else -n; return A0+n*(LON27*(1-np.repeat(np.arange(22),22)/21.))[:,None],n
def prese_foglio27(R_,A0):
    S0,n=sporge27(A0); c=S0[10]
    return dict(foglio=presa18('foglio_su2',lambda: R_.prendi({'t':(c+np.array([.5,-1.0,0])+n*.05,-n),'i':(c+np.array([-.2,-1.0,0])-n*.05,n)},palmo18(R_,(-.40,-.90,-.15),(-.60,.10,-.80),c+np.array([4.8,10.0,2.6])),None,go=GOS27,dice='foglio',fermo=.03,polso=40.)))
def moto_asciutto27(P,A0,q):
    u=min(1.,max(0.,q/21.)); t=.34+.66*(1-(1-u)**2.2); S0,n=sporge27(A0); V=foglio27(S0,t); d=V[10]-S0[10]; s=cresce18(q,24.4,27.4); V=V+(A0-S0)*s; c=1-cresce18(q,21.3,23.6); e=cresce18(q,25.5,35); g,T=P['foglio']; d=d+np.array([46.*e,40.*e+6.5*cresce18(q,22.6,26.3),18.*e+1.6*(1-c)]); return dict(foglio=V,R=(g+APRE18*.7*(1-c),tra18(d)@T,GOS27+d))

# ---------- L'ASTA E IL CAVETTO: in certe cassette sopra la valvola c'è un'asta di plastica attaccata a una leva, in altre un cavetto che va al pulsante. Due dita li sganciano. Due viste nella stessa ripresa: 0-28 l'asta, 30-55 il cavetto ----------
CAST27=eval(_ev1('CAMAS','((103,137,60),(85.6,74.2,9.6),86,10,(85,73,9))')); GOT27=np.array([118.,112.,34.]); GAN27=np.array([85.,76.9,8.6])
def filo27(P,r,n=16):
    P=np.array(P,float); r=np.broadcast_to(np.array(r,float),(len(P),)); g=np.gradient(P,axis=0); g/=np.maximum(np.linalg.norm(g,axis=1),1e-9)[:,None]; up=np.cross(g[0],[0.,0.,1.]) if abs(g[0][2])<.9 else np.cross(g[0],[1.,0.,0.]); V=[]; x=np.arange(n)*2*math.pi/n
    for a,e,q in zip(P,g,r): up=up-e*up.dot(e); up/=max(np.linalg.norm(up),1e-9); w=np.cross(e,up); V.append(a+q*(np.cos(x)[:,None]*up+np.sin(x)[:,None]*w))
    m=len(P); return np.concatenate(V),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((m-1)*n+j for j in range(n))]
def dolce27(P,n=10): P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); return np.array([.5*((2*Q[i])+(Q[i+1]-Q[i-1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(3*Q[i]-Q[i-1]-3*Q[i+1]+Q[i+2])*t**3) for i in range(1,len(Q)-2) for t in np.linspace(0,1,n,endpoint=False)]+[P[-1]])
def scatola27(c,d,M=None):
    c=np.array(c,float); h=np.array(d,float)/2; b=min(h)*.35; V=[]; F=[]
    for y,k in ((-h[1],b),(-h[1]+b,0),(h[1]-b,0),(h[1],b)):
        for x,z in ((h[0]-k,h[2]-b-k),(h[0]-b-k,h[2]-k),(-h[0]+b+k,h[2]-k),(-h[0]+k,h[2]-b-k),(-h[0]+k,-h[2]+b+k),(-h[0]+b+k,-h[2]+k),(h[0]-b-k,-h[2]+k),(h[0]-k,-h[2]+b+k)): V.append((x,y,z))
    V=np.array(V); n=8; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(3) for j in range(n)]+[tuple(range(n))[::-1],tuple(3*n+j for j in range(n))]; V=V if M is None else V@np.array(M)[:3,:3].T; return V+c,F
def unisci27(*L):
    V=[];F=[];k=0
    for v,f in L: V.append(np.array(v,float)); F+=[tuple(i+k for i in q) for q in f]; k+=len(v)
    return np.concatenate(V),F
def pezzi_asta27():
    d=np.array([85.,75.7,8.2])-np.array([77.2,75.0,15.2]); L=np.linalg.norm(d); a=math.degrees(math.atan2(-d[2],d[0])); M=asse18((0,1,0),a); m=(np.array([85.,75.7,8.2])+np.array([77.2,75.0,15.2]))/2
    leva=unisci27(scatola27(m,(L+1.2,.42,1.15),M),filo27([(77.2,75.0,14.2),(77.2,75.0,17.6)],.62,20),scatola27((75.2,74.7,17.75),(6.4,1.35,.7),asse18((0,0,1),6)),filo27([(85.0,75.55,8.2),(85.0,75.95,8.2)],.75,20))
    asta=unisci27(filo27(dolce27([(85,70.3,8.),(85,73.,8.02),(85,75.6,8.9),(85,76.6,9.25),(85,77.0,8.75),(85,76.75,8.1),(85,76.0,7.75),(85,75.1,7.72)],8),.27),filo27([(84.1,70.45,8.),(85.9,70.45,8.)],.26,14))
    attacco=unisci27(scatola27((84.15,70.3,8.),(.38,1.5,1.0)),scatola27((85.85,70.3,8.),(.38,1.5,1.0)))
    gancetto=unisci27(scatola27((85,70.7,8.),(1.5,1.9,1.25)),filo27([(85,71.6,8.),(85,72.5,8.)],[.42,.36],16)); return leva,asta,attacco,gancetto
def cavo27(u):
    a=np.array([85.,72.4,8.])+u; return filo27(dolce27([a,a+np.array([-.15,1.5,-.35]),a*.62+np.array([92.,81.5,1.9])*.38,(93.,81.4,2.3),(99.5,81.2,2.9),(104.6,80.2,3.8),(107.2,74.,4.8),(107.8,60.,6.),(108.,44.,8.)],12),.30,14)
def prese_asta27(R_):
    muri=unione18(MURI18,tronco18(AXV18,(0,1,0),3.65,60,68.6),cassa18(76.5,86,75.2,76.0,7.4,15.5)); g0=MOLLE18.copy(); g0[8:16]=[0,56,70,40,0,60,74,42]; pg=np.ones(21); pg[8:16]=2.
    def asta(): c=np.array([85.,73.6,8.3]); return R_.prendi({'i':(c+np.array([-.10,.35,-.27]),(.15,0,1.)),'t':(c+np.array([.10,-.1,.30]),(-.15,0,-1.))},palmo18(R_,(-.86,-.42,-.10),(-.10,-.55,.10),c+np.array([7.4,5.2,1.0])),muri,go=GOT27,g0=g0,pg=pg,dice='asta',fermo=.03,polso=40.)
    def cavo(): c=np.array([85.,70.9,8.]); return R_.prendi({'i':(c+np.array([-.1,.2,-.63]),(.1,0,1.)),'t':(c+np.array([.1,0,.63]),(-.1,0,-1.))},palmo18(R_,(-.70,-.70,-.10),(-.4,-.4,.1),c+np.array([5.6,7.2,1.0])),unione18(MURI18,tronco18(AXV18,(0,1,0),3.65,60,68.6)),go=GOT27,g0=g0,pg=pg,dice='gancetto del cavetto',fermo=.03,polso=40.)
    return dict(asta=presa18('asta',asta),cavo=presa18('cavetto',cavo))
def moto_asta27(P,q):
    if q<29:
        s=cresce18(q,9,13); b=cresce18(q,13,20); M=rot18((0,0,1),-52*b,(85,70.45,8))@tra18(0,1.15*math.sin(math.pi*min(1.,max(0.,(q-9)/7.)))*(1-b)+.0,0)@rot18((1,0,0),-11*s*(1-.55*b),(85,70.45,8)); e=.8*arriva18(q,0,6.6)+cresce18(q,21,27.5); c=cresce18(q,6,8.6)*(1-cresce18(q,20,22)); v=np.array([30.*e,16.*e+.5*(1-c),7.*e]); g,T=P['asta']; w=(M@np.array([85.,73.6,8.3,1.]))[:3]-np.array([85.,73.6,8.3]); R2=rot18((0,0,1),-13*b,(85.,73.6,8.3)); return dict(asta=M,gancetto=None,cavo=None,R=(g+APRE18*.7*(1-c),tra18(v+w)@R2@T,GOT27+v+w))
    s=cresce18(q,38.5,43); b=cresce18(q,42,52); u=np.array([9.*b,2.6*s+5.5*b,1.5*b]); e=.8*arriva18(q,30,36.6)+.6*parte18(q,48.5,55); c=cresce18(q,36,38.4)*(1-cresce18(q,48,50)); v=np.array([30.*e,16.*e+.4*(1-c),7.*e+.9*(1-c)]); g,T=P['cavo']; T=rot18((0,0,1),7*(1-b),(85,73,8))@T; return dict(asta=None,gancetto=tra18(*u)@rot18((0,0,1),-24*b,(85,71,8)),cavo=u,R=(g+APRE18*.7*(1-c),tra18(v+u)@rot18((0,0,1),-24*b,(85,71,8))@T,GOT27+v+u))

# ---------- IL DITO PREME IL PULSANTE, E IL PULSANTE TORNA SU (f01_premi, stessi tempi: 31 fotogrammi) ----------
def moto_premi27(P,q): giu=-.8*(cresce18(q,4,9)-cresce18(q,14,19.5)); e=.52*arriva18(q,0,4.5)+.55*parte18(q,17.5,28); g,T=P['preme']; v=np.array([30.,20.,8.])*e+np.array([0,giu+.38+1.0*cresce18(q,15,18.5),0]); return dict(giu=giu,R=(g,tra18(v)@T,GOP18+v))
# ---------- LA SPUGNA: pollice e due dita la stringono, e la mano intera va in tondo sul bordo. Gli stessi tempi di prima (72 fotogrammi): 1-10 arriva · 10-61 strofina · 61-71 se ne va ----------
SPU27=(1.75,2.4,3.0); FSP27=49.; YSP27=42.86; GSP27=np.array([87.,102.,13.])
RSP27=(1.45,1.75)
def giro_spugna27(f):
    a=min(63.,max(0.,f-13))*.29+.6; k=sm(fra(f,8,15))*(1-sm(fra(f,75,82))); s=1-sm(fra(f,1,13.5))+sm(fra(f,76,89)); return np.array([85+3*s+RSP27[0]*math.cos(a)*k,YSP27+27*s,8+(.35+RSP27[1]*math.sin(a))*k]),FSP27+14*math.sin(a-.9)*k
def prese_spugna27(R_):
    h,w,t=SPU27; a=math.radians(FSP27); P=np.array([-math.cos(a),0,math.sin(a)]); A=np.cross(P,[0,-1.,0]); C=np.array([85.,YSP27,8.]); I_=np.linalg.inv(tra18(C)@rot18((0,1,0),FSP27)); D=np.array([-P[0]*.18,-1,-P[2]*.18]); c=lambda s,b,y: C+P*s*h+A*b+np.array([0,y,0])
    ganci=unione18(cassa18(88.7,90.3,42.3,48.6,7.2,8.8),cassa18(79.7,81.3,42.3,48.6,7.2,8.8)); banco=lambda q: cassa18(-h,h,0,t,-w,w)(q@I_[:3,:3].T+I_[:3,3])
    return dict(spugna=presa18('spugna',lambda: R_.prendi({'i':(c(-1,-.95,2.1),P-[0,.25,0]),'m':(c(-1,.95,2.1),P-[0,.25,0]),'t':(c(1,-.3,2.2),-P-[0,.25,0])},palmo18(R_,D,P,C-P*1.2+A*.5+np.array([0,11.5,0])),unione18(MURI18,CARICO18,ganci,banco),go=GSP27,dice='spugna',fermo=.04,polso=45.)))
def moto_spugna27(P,q):
    p,g=giro_spugna27(q*1.25); C=np.array([85.,YSP27,8.]); M=tra18(p)@rot18((0,1,0),g-FSP27)@tra18(-C); v=p-C; k=np.clip(abs(v[1])/12.,0,1); gg,T=P['spugna']; return dict(p=p,g=g,spugna=tra18(p)@rot18((0,1,0),g),R=(gg,M@T,GSP27+v*(.35+.65*k)))

# ---------- LO STRACCIO: la mano lo porta piegato, tenendo insieme i due lati; lo appoggia, apre le dita, e lo straccio si adagia. Stessi tempi di prima (51 fotogrammi): 2-30 scende · 30-32 la mano lascia · 31-40 si adagia · 31-45 la mano se ne va. All'indietro lo toglie ----------
GST27=np.array([80.,102.,14.]); ZST27=11.4
def via_straccio27(q):
    t=min(1.,max(0.,fra(q,1.5,30))); s=1-(1-t)**1.7; p=np.array([88.5,67.,8.2])*(1-s)+np.array([85,42.86,8.])*s; return p,math.radians(74)*(1-sm(fra(q,30.5,37))),sm(fra(q,31,40)),.16*(1-sm(fra(t,.1,.7))),.12*(1-sm(fra(t,.1,.7)))
def orli27(V,z=ZST27):
    m=V[abs(V[:,2]-z)<.9]; y=m[:,1].max(); s=m[(m[:,1]>y-1.9)&(m[:,1]<y-.7)]; return s[:,0].min(),s[:,0].max(),y
def prese_straccio27(R_,V0):
    x0,x1,y=orli27(V0); y-=1.25; z=ZST27; ganci=unione18(cassa18(88.7,90.3,42.3,48.6,7.2,8.8),cassa18(79.7,81.3,42.3,48.6,7.2,8.8)); st=lambda q: cassa18(x0+.15,x1-.15,42.9,y+1.2,1.6,14.4)(q)
    return dict(straccio=presa18('straccio',lambda: R_.prendi({'t':(np.array([x0,y,z-.2]),(1,-.15,0)),'i':(np.array([x1,y,z-.95]),(-1,-.15,0)),'m':(np.array([x1,y,z+.95]),(-1,-.15,0))},palmo18(R_,(.12,-1,-.06),(-1,-.12,.25),((x0+x1)/2+.6,y+11.4,z+.2)),unione18(MURI18,CARICO18,ganci,st),go=GST27,dice='straccio',fermo=.02,polso=50.)))
def moto_straccio27(P,q):
    p,th,d,g,pi_=via_straccio27(q); C=np.array([85.,42.86,8.]); M=tra18(p)@rot18((0,1,0),math.degrees(g))@rot18((0,0,1),math.degrees(pi_))@tra18(-C); v=p-C; c=1-cresce18(q,29.6,31.4); e=cresce18(q,30.4,45); w=v*np.array([1,1,1.])+np.array([7.*e,50.*e,0]); k=np.clip(abs(w[1])/12.,0,1); gg,T=P['straccio']
    return dict(p=p,th=th,d=d,giro=g,piega=pi_,R=(gg+APRE18*.75*(1-c),tra18(7.*e,50.*e,0)@M@T,GST27+w*(.35+.65*k)))

# ---------- LA BOCCETTA DEL COLORANTE: la mano la tiene a testa in giù, fra il pollice e due dita, e conta dieci gocce. Stessi tempi di prima (61 fotogrammi): 2-13 arriva · 14-36 le gocce · 38-48 se ne va ----------
GBO27=np.array([134.,108.,36.])
def boccia27(f):
    e=sm(fra(f,2,16)); u=sm(fra(f,48,60)); return tra18(93+14*(1-e)+16*u,104-16*e+18*u,9.5+10*(1-e))@rot18((0,0,-1),math.degrees(.18+.3*(1-e)))@rot18((1,0,0),math.degrees(.25))
def prese_boccia27(R_):
    M=boccia27(30.); I_=np.linalg.inv(M); p=lambda x,y,z: (M@np.array([x,y,z,1.]))[:3]; d=lambda *a: M[:3,:3]@np.array(a,float); bo=lambda q: tronco18((0,0,0),(0,1,0),1.86,3.5,11.9)(q@I_[:3,:3].T+I_[:3,3])
    return dict(boccetta=presa18('boccetta',lambda: R_.prendi({'i':(p(-.35,8.9,-1.86),d(.1,0,1)),'m':(p(-.35,6.9,-1.86),d(.1,0,1)),'t':(p(-.1,8.0,1.86),d(0,0,-1))},palmo18(R_,d(-1,.02,-.16),d(-.12,-.05,1),p(6.6,7.9,-1.0)),bo,go=GBO27,dice='boccetta',fermo=.03,polso=40.)))
def moto_boccia27(P,q):
    M=boccia27(q*1.25); D=M@np.linalg.inv(boccia27(30.)); g,T=P['boccetta']; v=D[:3,3]+D[:3,:3]@np.array([93.,88.,9.5])-np.array([93.,88.,9.5]); st=.35*sum(math.sin(math.pi*min(1.,max(0.,(q*1.25-16-3*i)/3.))) for i in range(10)); a=np.zeros(21); a[[2,6,19]]=1.6*st; return dict(boccetta=M,R=(g+a,D@T,GBO27+v))
# ---------- IL PRIMO FOGLIO ASCIUGA: la mano, con un foglio di carta piegato, strofina la parete di dietro del water, dall'alto in basso. 32 fotogrammi: 0-7 arriva · 7-24 tre passate · 24-31 se ne va ----------
GOW27=np.array([100.,95.,60.]); SPC27=1.1; PAW27=12.
def parete27(A0,x,y):
    G=A0.reshape(22,22,3); i=(36.6-y)/10.2*21; j=(x-81.)/10.*21; ii=np.clip(i,0,20.999); jj=np.clip(j,0,20.999); a,b=int(ii),int(jj); p,q=ii-a,jj-b; P=G[a,b]*(1-p)*(1-q)+G[a+1,b]*p*(1-q)+G[a,b+1]*(1-p)*q+G[a+1,b+1]*p*q; du=G[a,b+1]-G[a,b]; dv=G[a+1,b]-G[a,b]; P=P+du*(j-jj)+dv*(i-ii)
    ga,gb=min(max(a,2),18),min(max(b,2),18); n=np.cross(G[ga,gb+2]-G[ga,gb-2],G[ga+2,gb]-G[ga-2,gb]); n/=np.linalg.norm(n); return P,(n if n[2]>0 else -n)
def tampone27(seme=3,nu=72,nv=40):
    rg=np.random.default_rng(seme); u=np.linspace(0,2*math.pi,nu,endpoint=False); v=np.linspace(-1,1,nv); V=[]; f=rg.uniform(0,6.28,12)
    for q in v:
        r=(1-abs(q)**5)**(1/5.) if abs(q)<1 else 0.
        for a in u: c,s=math.cos(a),math.sin(a); e=(abs(c)**5+abs(s)**5)**(-1/5.); x,y=4.4*r*e*c,4.0*r*e*s; z=SPC27*.5*(q*.98+1.02); w=.10*math.sin(1.9*x+f[0])*math.sin(1.4*y+f[1])+.07*math.sin(3.7*x-2.1*y+f[2])+.05*math.sin(5.9*y+1.3*x+f[3]); V.append((x+.07*math.sin(5*y+f[4]),y+.07*math.sin(4*x+f[5]),z+w*max(0.,min(1.,(z-.25)/.5))*r))
    F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv-1) for i in range(nu)]; return np.array(V),F+[tuple(range(nu))[::-1],tuple((nv-1)*nu+i for i in range(nu))]
def stendi27(A0,V,x,y,su=0.):
    P0,n0=parete27(A0,x,y); M=base27(P0,n0); G=A0.reshape(22,22,3); Q=P0+V[:,:1]*M[:3,0]+V[:,1:2]*M[:3,1]; i=(36.6-Q[:,1])/10.2*21; j=(Q[:,0]-81.)/10.*21; ii=np.clip(i,0,20.999); jj=np.clip(j,0,20.999); a=ii.astype(int); b=jj.astype(int); p=(ii-a)[:,None]; q=(jj-b)[:,None]
    W=G[a,b]*(1-p)*(1-q)+G[a+1,b]*p*(1-q)+G[a,b+1]*(1-p)*q+G[a+1,b+1]*p*q; W=W+(G[a,b+1]-G[a,b])*(j-jj)[:,None]+(G[a+1,b]-G[a,b])*(i-ii)[:,None]; ga=np.clip(a,2,18); gb=np.clip(b,2,18); N_=np.cross(G[ga,gb+2]-G[ga,gb-2],G[ga+2,gb]-G[ga-2,gb]); N_/=np.linalg.norm(N_,axis=1)[:,None]; N_*=np.sign(N_[:,2:3]); N_=N_*.6+n0*.4; N_/=np.linalg.norm(N_,axis=1)[:,None]; return W+N_*(V[:,2:]+su+.05)
def base27(P,n):
    y=np.array([0,1.,0])-n*n[1]; y/=np.linalg.norm(y); x=np.cross(y,n); M=np.eye(4); M[:3,:3]=np.c_[x,y,n]; M[:3,3]=P; return M
PASS27=[(86.6,34.8),(86.8,28.6),(84.8,35.0),(84.6,28.2),(83.0,34.8),(82.8,28.6)]
def dove_asciuga27(q):
    t=min(5.,max(0.,(q-7.)/17.*5)); i=min(4,int(t)); k=sm(t-i); a,b=PASS27[i],PASS27[i+1]; su=(i%2)*1.1*math.sin(math.pi*k); return a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,su
def prese_asciuga27(R_,A0):
    P,n=parete27(A0,86.,32.5); M=base27(P,n); c=lambda x,y: stendi27(A0,np.array([[x,y,SPC27+.03]]),86.,32.5)[0]; D=np.array([-.28,-.84,-.47]); Pm=np.array([-.25,.25,-.93])
    par=lambda q: ((q-P)@n)-SPC27*((abs((q-P)@M[:3,0])<4.2)&(abs((q-P)@M[:3,1])<3.8))
    return dict(asciuga=presa18('asciuga',lambda: R_.prendi({'i':(c(1.5,-1.5),-n),'m':(c(-.3,-1.9),-n),'a':(c(-2.0,-1.5),-n),'t':(c(3.5,1.2),-n)},palmo18(R_,D,Pm,P+n*4.6+np.array([2.0,6.8,2.6])),unione18(par,cassa18(66,104,37.2,52,8,25.6),cassa18(94,106,37.5,45,8,34)),go=GOW27,dice='foglio che asciuga',fermo=.03,polso=45.)))
def moto_asciuga27(P,A0,q):
    x,y,su=dove_asciuga27(q); p0,n0=parete27(A0,86.,32.5); p,n=parete27(A0,x,y); M0,M=base27(p0,n0),base27(p,n); ex=1-cresce18(q,.3,5.2)+cresce18(q,26.5,31.5); ey=1-cresce18(q,1.,7.2)+cresce18(q,24,30.5); w=np.array([44.*ex,42.*ey,16.*ex]); v=w+n*su; g,T=P['asciuga']; D=tra18(v)@M@np.linalg.inv(M0)@rot18((1,0,0),PAW27,stendi27(A0,np.array([[0,-1.6,SPC27]]),86.,32.5)[0]); return dict(x=x,y=y,su=su,v=w,R=(g,D@T,GOW27+(p-p0)*.4+v))

# ---------- SI VERSA IN FONDO: la mano tiene la brocca per il manico e la inclina; l'acqua sale e copre i denti della valvola. 46 fotogrammi: 0-8 arriva · 8-13 si inclina · 12-34 versa · 34-45 se ne va ----------
CVER27=eval(_ev1('CAMV','((119,103,126),(90.5,70.5,7),41,9,(85,62,9))')); GVE27=np.array([136.,104.,52.]); BECCO27=np.array([95.5,84.6,8.6])
def brocca27(q):
    a=-46*(1-cresce18(q,7.5,13.5))+17*cresce18(q,13,33)-60*cresce18(q,33.5,39); e=1-cresce18(q,.3,8)+cresce18(q,36,45); return tra18(BECCO27+np.array([46.*e,12.*e+10.*(1-cresce18(q,7.2,13.2))+10.*cresce18(q,33.5,39),10.*e]))@rot18((0,0,1),a)@rot18((0,1,0),180),cresce18(q,12.6,15)*(1-cresce18(q,32.5,34.5))
def prese_brocca27(R_):
    B=tra18(BECCO27)@rot18((0,1,0),180); I_=np.linalg.inv(B); p=lambda *a: (B@np.array([*a,1.]))[:3]; d=lambda *a: B[:3,:3]@np.array(a,float); u=np.array([.883,.469,0]); n=np.array([-.469,.883,0]); m=np.array([-11.55,11.25,0])
    corpo=lambda q: unione18(tronco18(m-u*3.2,u,.80,0,6.4),tronco18((-15.2,.0,0),u,5.0,0,15.5),tronco18(m-u*3.6,-n*.98+u*.1,.8,0,5.5),tronco18(m+u*3.6,-n*.8+u*.6,.8,0,5.))(q@I_[:3,:3].T+I_[:3,3])
    return dict(brocca=presa18('brocca',lambda: R_.prendi({k:(p(*(m+u*s-n*.80+np.array([0,0,z]))),d(*(n+np.array([0,0,b])))) for k,s,z,b in (('i',2.1,.10,-.2),('m',.25,.10,-.2),('a',-1.6,.10,-.2),('p',-3.2,.05,-.2))}|{'t':(p(*(m+u*3.0+n*.45+np.array([0,0,-.66]))),d(*(-n*.5+np.array([0,0,1.]))))},palmo18(R_,d(*(n*.10+np.array([0,0,1.])+u*.12)),d(*(-n)),p(*(m+n*2.5-u*.2+np.array([0,0,-1.6])))),corpo,go=GVE27,dice='manico della brocca',fermo=.03,polso=45.)))
def moto_versa27(P,q):
    J,v=brocca27(q); B=tra18(BECCO27)@rot18((0,1,0),180); D=J@np.linalg.inv(B); g,T=P['brocca']; w=(D@np.append(BECCO27+np.array([11.5,11.,0]),1.))[:3]-(BECCO27+np.array([11.5,11.,0])); return dict(brocca=J,versa=v,livello=45.+3.*cresce18(q,13.5,35),R=(g,D@T,GVE27+w*.8))


def rete27(nome,VF,m,ang=35):
    V,F=VF; o=oggetto(nome+'_27',[tuple(v3(*[float(x) for x in p])) for p in V],F,m); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(ang)); o['nome']=nome; return o
sposta27=lambda M: Matrix(W0N18@np.array(M,float)@np.linalg.inv(W0N18))
@ripresa
def f01_vuota():
    Z,_=bagno_wc(CW_FRO,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); Z.muovi('arresto_wc.comando',giri=-.25); R_=Man18('right'); P=dict(valvola=presa18('valvola',None))
    def anim(f):
        q=f/PASSO; m=moto_vuota27(P,q); t=min(1.,max(0.,(q-9.)/40.)); l=mix(LC,45.0,t**.8); on=[.18*math.sin(i*.9+f*.7)*math.sin(math.pi*t) for i in range(24)]; C.livello(l,on); galleggia(Z,max(l,58.5)); alza_valvola(Z,m['su']); R_.posa(*m['R'])
    return dict(n=88,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o]+Z.oggetti('wc.campana','wc.galleggiante','wc.guarnizione')+R_.O,mar=.02,ricalco=False,fuori_no=('mano','campana','guarnizione_c'))
@ripresa
def f01_alza():
    Z,_=bagno_wc(CW_ALZ,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); Y=45.6; C.livello(Y); w=Pelo9(C); G=getto_dritto(acqua(sporca=.58,nome='getto_c',tinta=(.36,.60,.69)),'getto',26,24); G[0]['nome']='acqua_cassetta'; R_=Man18('right'); P=dict(galleggiante=presa18('galleggiante',None))
    def anim(f):
        q=f/PASSO; k=1-sm(fra(q,23.5,27)); m=moto_alza27(P,q); getto_dritto_posa(G,tuple(v3(70.5,49.8,8.)),v3(0,Y-.25,0).z,.078*(.20+.80*k) if q<26.9 else 0.,f*1.3,strozza=.24,trem=.12); w.posa(Y,f,1. if q<=24 else max(0.,1-fra(q,24,36))**1.5); galleggia(Z,LC+m['su']); R_.posa(*m['R'])
    return dict(n=51,anim=anim,camp=10,lastra=44,mobili=[G[0],w.o]+Z.oggetti('wc.galleggiante')+R_.O,mar=.02,ricalco=False,fuori_no=('mano','galleggiante'))
@ripresa
def f01_pulsante():
    Z,_=bagno_wc(CPUL27); R_,L=Man18('right'),Man18('left'); g,T=presa18('anello_pulsante',None); P=dict(anello=(g,rot18((0,1,0),-45,AXP18)@T)); P2=prese_ferma18(L)
    def anim(f): m=moto_pulsante27(P,f/PASSO); Z.muovi('wc.pulsante',giri=m['giri'],lungo=m['lungo'],su=tuple(m['su'])); R_.posa(*m['R']); L.posa(*moto_ferma18(P2,f/PASSO,0.,4.6,39.5,50.))
    return dict(n=66,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('wc.pulsante')+R_.O+L.O,mar=.04,ricalco=False,fuori_no=('mano','pulsante'))
@ripresa
def f01_coperchio():
    Z,_=bagno_wc(CCOP27,pulsante=False); L,R_=Man18('left'),Man18('right'); P=prese_coperchio27(L,R_)
    def anim(f): m=moto_coperchio27(P,f/PASSO); Z.metti('wc.coperchio',Matrix(m['coperchio'])@Z.MW['wc.coperchio']); R_.posa(*m['R']); L.posa(*m['L'])
    return dict(n=50,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('wc.coperchio')+L.O+R_.O,mar=.03,ricalco=False,fuori_no=('mano','coperchio'))
@ripresa
def f01_dito():
    Z,_=bagno_wc(CDIT27,taglio='fronte',coperchio=False,pulsante=False); senza_acqua(Z); Z.mostra('wc.campana',False); Z.mostra('wc.guarnizione',False); R_=Man18('right'); P=prese_dito27(R_)
    def anim(f): R_.posa(*moto_dito27(P,f/PASSO)['R'])
    return dict(n=45,anim=anim,camp=10,lastra=48,mobili=R_.O,mar=.03,ricalco=False,fuori_no=('mano',))
def cartoncino27(x,z,g=10.):
    from PIL import Image,ImageDraw,ImageFont
    w,h=520,760; I=Image.new('RGB',(w,h),(240,238,230)); d=ImageDraw.Draw(I); f=lambda k: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',k); d.rectangle((0,0,w,205),fill=(20,70,138)); d.ellipse((w/2-24,12,w/2+24,60),fill=(120,124,128)); d.text((w/2,108),'GUARNIZIONE',font=f(62),fill=(255,255,255),anchor='mm'); d.text((w/2,168),'batteria WC',font=f(44),fill=(255,255,255),anchor='mm'); d.text((w/2,h-42),'70 x 38 x 5',font=f(46),fill=(52,56,64),anchor='mm')
    A=np.ones((h,w,4),np.float32); A[...,:3]=np.asarray(I,np.float32)[::-1]/255.; im=bpy.data.images.new('carta_n27',w,h); im.colorspace_settings.name='sRGB'; im.pixels.foreach_set(A.ravel()); im.update(); m,n=mat('carta_nuova27',c=(.9,.9,.86),r=.55); t=n('ShaderNodeTexImage',{'Vector':n('ShaderNodeTexCoord').outputs['UV']}); t.image=im; n.su('Base Color',t.outputs[0])
    a,b=4.8,7.0; nx,nz=9,13; R=asse18((0,1,0),g); P=[(u,v) for v in np.linspace(0,1,nz) for u in np.linspace(0,1,nx)]; V=[R@np.array([(u-.5)*2*a,.05+.10*max(0.,abs(v-.5)*2-.75)**2*4+.02*math.sin(u*5+v*3),(.5-v)*2*b])+np.array([x,0,z]) for u,v in P]; o=oggetto('cartoncino27',[tuple(v3(*q)) for q in V],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)],m); uv=o.data.uv_layers.new(name='UVMap'); J=np.empty(len(o.data.loops),np.int32); o.data.loops.foreach_get('vertex_index',J); uv.data.foreach_set('uv',np.array(P,np.float32)[J].ravel()); o['nome']='cartoncino'; return o
def gomma_vecchia():
    O=sorted([o for o in bpy.data.objects if o.type=='MESH' and len(o.data.vertices) and str(o.get('nome','')).startswith('guarnizione')],key=lambda o: o['nome']!='guarnizione_c'); V=np.array([v.co[:] for v in O[0].data.vertices]); lo,hi=V.min(0),V.max(0); d=hi-lo; k=int(np.argmin(d)); R=float(d.max())/2; sc=[1/R]*3; sc[k]=0.
    m,n=mat('gomma_vec27',c=(.07,.028,.024),r=.62,spec=.35); co=n('ShaderNodeTexCoord').outputs['Object']; vm=lambda o_,a,b: n('ShaderNodeVectorMath',{0:a,1:b},operation=o_).outputs[0]; op=lambda o_,a,b: n('ShaderNodeMath',{0:a,1:b},operation=o_).outputs[0]; ra=lambda v,a,b,A=0.,B=1.: n('ShaderNodeMapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':A,'To Max':B}).outputs[0]; u=vm('MULTIPLY',vm('SUBTRACT',co,tuple(float(x) for x in (lo+hi)/2)),tuple(sc)); r=n('ShaderNodeVectorMath',{0:u},operation='LENGTH').outputs['Value']; p=vm('SCALE',co,(0,0,0)); p.node.inputs['Scale'].default_value=.35/R
    no=lambda s_,de=6.,ro=.65: n('ShaderNodeTexNoise',{'Vector':p,'Scale':s_,'Detail':de,'Roughness':ro}).outputs[0]; so=ra(op('ABSOLUTE',op('SUBTRACT',r,.925),0.),.062,.038); cal=op('MULTIPLY',ra(op('ADD',no(7.),op('MULTIPLY',no(26.,3.),.18)),.60,.70),op('SUBTRACT',1.,op('MULTIPLY',so,.75)))
    def mx(k_,a,b):
        x=n('ShaderNodeMix',{0:k_},data_type='RGBA')
        for i_,c_ in ((6,a),(7,b)):
            if isinstance(c_,tuple): x.inputs[i_].default_value=(*c_,1)
            else: n.t.links.new(c_,x.inputs[i_])
        return x.outputs[2]
    b_=mx(so,mx(no(11.),(.050,.022,.020),(.115,.046,.036)),(.022,.012,.012)); n.su('Base Color',mx(cal,b_,(.70,.665,.585))); n.su('Roughness',ra(op('SUBTRACT',cal,so),-1.,1.,.34,.92)); h=op('SUBTRACT',op('ADD',cal,op('MULTIPLY',no(40.,4.),.35)),op('MULTIPLY',so,1.3)); n.su('Normal',n('ShaderNodeBump',{'Height':h,'Strength':.65,'Distance':.028}).outputs[0]); return m
@ripresa
def f01_metti():
    Z=banco_wc(CGU18); campana_banco(Z); pulita18(Z); cartoncino27(C2N18[0]-.4,C2N18[2]-1.6); L,R_=Man18('left'),Man18('right'); P=prese_guarn18(L,R_); P['pollice']=prese_pollice27(L)
    def anim(f): m=moto_metti27(P,f/PASSO); Z.metti('wc.guarnizione',Matrix(m['gomma']@MCB18)@Z.MW['wc.guarnizione']); R_.posa(*m['R']); L.posa(*m['L'])
    return dict(n=101,anim=anim,camp=10,lastra=48,mobili=Z.oggetti('wc.guarnizione')+L.O+R_.O,mar=.03,ricalco=False,fuori_no=('mano','guarnizione_c','campana'))
def scritte27(testo,r=2.42,h=.60,su=.045,y=43.3):
    V=[]; F=[]; k=0; fo=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True); passo=2*math.pi/len(testo)
    for i,ch in enumerate(testo):
        if ch==' ': continue
        c=bpy.data.curves.new('lett','FONT'); c.font=fo; c.body=ch; c.size=h*1.38; c.align_x='CENTER'; c.extrude=su/2; c.resolution_u=4; q=bpy.data.objects.new('lett',c); bpy.context.scene.collection.objects.link(q); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); A=np.array([v.co[:] for v in me.vertices]); a=math.pi*.98-i*passo; ca,sa=math.cos(a),math.sin(a); ra=r+A[:,1]; X=ra*ca+A[:,0]*sa; Y=ra*sa-A[:,0]*ca; V.append(np.c_[85+X,y+su/2+A[:,2]-.004,8-Y]); F+=[tuple(j+k for j in p.vertices) for p in me.polygons]; k+=len(A); bpy.data.objects.remove(q)
    return np.concatenate(V),F
@ripresa
def f01_facce():
    Z=banco_wc(CFAC27); Z.mostra('wc.campana',False); Z.mostra('wc.guarnizione'); pulita18(Z); L=Man18('left'); P=prese_facce27(L); s=rete27('guarnizione_c',scritte27('EPDM 70x38x5 ITALIA EPDM 70x38x5 '),mat('gomma_nuova_sc27',c=(.70,.24,.15),r=.5)[0],30)
    def anim(f): m=moto_facce27(P,f/PASSO); Z.metti('wc.guarnizione',Matrix(m['gomma'])@Z.MW['wc.guarnizione']); s.matrix_world=sposta27(m['gomma']); L.posa(*m['L'])
    return dict(n=38,anim=anim,camp=12,lastra=52,mobili=Z.oggetti('wc.guarnizione')+[s]+L.O,mar=.03,ricalco=False,fuori_no=('mano','guarnizione_c'))
def carta27():
    m,n=mat('carta_f',c=(.42,.62,.80),r=.9); v=n('ShaderNodeTexVoronoi',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':9.0}); b=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.3,'Distance':.03}); n.su('Normal',b.outputs[0]); return m
@ripresa
def f01_asciutto():
    Z,_=bagno_wc(CW_VASO); Z.mostra('wc.acqua',False); acqua_dentro(Z,23.2); T=bvh_di(Z.O['wc']); A0=[]
    for y in FY27:
        for x in FX27: h=T.ray_cast(v3(86+x,y,38),Vector((0,1,0)),10)[0]; h=h+Vector((0,-1,0))*.012 if h else v3(86+x,y,24); A0.append((h.x/K,h.z/K,-h.y/K))
    A0=np.array(A0); o=oggetto('foglio',[tuple(v3(*p)) for p in A0],[(j*22+i,j*22+i+1,(j+1)*22+i+1,(j+1)*22+i) for j in range(21) for i in range(21)],carta27()); o['nome']='carta'; R_=Man18('right'); P=prese_foglio27(R_,A0)
    def anim(f): m=moto_asciutto27(P,A0,f/PASSO); V=m['foglio']; o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); o.data.update(); R_.posa(*m['R'])
    return dict(n=44,anim=anim,camp=8,lastra=44,mobili=[o]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','carta'))
@ripresa
def f01_asta():
    Z,_=bagno_wc(CAST27,coperchio=False,pulsante=False); senza_acqua(Z); torcia_luce((92,150,46),(82,52,8),30); L,A,T_,G=pezzi_asta27(); gr=mat('asta_gr27',c=(.17,.20,.24),r=.42)[0]; bi=mat('asta_bi27',c=(.72,.72,.69),r=.40)[0]; ac=mat('leva27',c=(.60,.61,.63),m=1.,r=.28)[0]; ne=mat('cavo27',c=(.022,.024,.028),r=.48)[0]
    leva=rete27('leva_cassetta',L,ac); asta=rete27('asta',A,gr); att=rete27('asta',T_,bi); gan=rete27('cavetto',G,mat('ganc27',c=(.62,.64,.64),r=.38)[0]); cav=rete27('cavetto',cavo27(np.zeros(3)),ne); R_=Man18('right'); P=prese_asta27(R_)
    def anim(f):
        q=f/PASSO; m=moto_asta27(P,q); a=m['asta'] is not None; [setattr(o,'hide_render',not a) for o in (leva,asta,att)]; [setattr(o,'hide_render',a) for o in (gan,cav)]; R_.posa(*m['R'])
        if a: asta.matrix_world=sposta27(m['asta'])
        else: H=m['gancetto']; gan.matrix_world=sposta27(H); u=(H@np.array([85,72.4,8.,1.]))[:3]-np.array([85,72.4,8.]); V=np.array(cavo27(u)[0]); cav.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); cav.data.update()
    return dict(n=70,anim=anim,camp=10,lastra=48,mobili=[leva,asta,att,gan,cav]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','asta','cavetto','leva_cassetta'))
@ripresa
def f01_premi():
    Z,_=bagno_wc(eval(_ev1('CAMP','((103,126,72),(85.4,80.2,8.4),104,11,(85,81,8))'))); L=Z.O['wc.pulsante']; m,nero=(q.material_slots[0].material for q in L[:2])
    for q in L[:2]: q.hide_render=True; q['nome']='x_'
    y_=lambda r: 81.4-.19*(min(r,2.9)/2.9)**2; g=torn_s('ghiera_p',PULS18[0],m,(85,0,8),n=128); d=torn_s('piatto_p',PULS18[1],m,(85,0,8),n=128); k=np.linspace(-2.93,2.93,41); b=oggetto('riga_p',[tuple(v3(85+s*.05,y_(abs(z))+.012,8+z)) for z in k for s in (-1,1)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(40)],nero,False); [q.__setitem__('nome','pulsante') for q in (g,d,b)]; R_=Man18('right'); P=dict(preme=presa18('indice_pulsante',None))
    def anim(f): x=moto_premi27(P,f/PASSO); d.location=b.location=(0,0,x['giu']*K); R_.posa(*x['R'])
    return dict(n=38,anim=anim,camp=10,lastra=44,mobili=[d,b,g]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','pulsante'))
def fondo27():
    Z,_=bagno_wc(CDIT27,taglio='fronte',coperchio=False,pulsante=False); senza_acqua(Z); Z.mostra('wc.campana',False); Z.mostra('wc.guarnizione',False); buco_scarico(Z); return Z,Croste(giro_punti((85,42.84,8),2.95,3.62,120,3)+giro_punti((85,42.66,8),3.7,4.10,60,5),(.10,.32))
@ripresa
def f01_sede():
    Z,K_=fondo27(); A_,c=attrezzo('spugna'); R_=Man18('right'); P=prese_spugna27(R_); h,w,s=SPU27; G_=np.diag([h*2/6.98,s/2.91,w*2/10.93,1.])@tra18(0,2.65,0)@rot18((1,0,0),180); T=[]
    for o,t in K_.O:
        x,z=o.location.x/K,-o.location.y/K; f0=16+44*t; ok=[]; vicino=(9e9,60.)
        for f in np.arange(15,74.1,.5):
            p,g=giro_spugna27(f); a=math.radians(g); u=(x-p[0])*math.cos(a)-(z-p[2])*math.sin(a); v=(x-p[0])*math.sin(a)+(z-p[2])*math.cos(a); d=max(abs(u)-h,abs(v)-w)
            if d<.12: ok.append(float(f))
            if f>30 and d<vicino[0]: vicino=(d,float(f))
        T.append(min(ok,key=lambda f: (f<f0,abs(f-f0))) if ok else vicino[1])
    def anim(f):
        m=moto_spugna27(P,f/PASSO); c.matrix_basis=Matrix(W0N18@m['spugna']@G_); R_.posa(*m['R'])
        for (o,_t),t in zip(K_.O,T): o.hide_render=bool(f>=t)
    return dict(n=90,anim=anim,camp=10,lastra=48,mobili=A_.oggetti('a.spugna')+K_.oggetti+R_.O,mar=.03,ricalco=False,fuori_no=('mano','spugna'))
@ripresa
def f01_aceto():
    Z,K_=fondo27(); s=Straccio9(); R_=Man18('right'); s.posa(np.array([85,42.86,8.]),math.radians(74),0.); V=np.empty(s.n*3,np.float32); s.o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)/K; P=prese_straccio27(R_,np.c_[V[:,0],V[:,2],-V[:,1]])
    def anim(f): m=moto_straccio27(P,f/PASSO); s.posa(m['p'],m['th'],m['d'],m['giro'],m['piega']); R_.posa(*m['R'])
    return dict(n=63,anim=anim,camp=10,lastra=48,mobili=[s.o]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','straccio'))
@ripresa
def f01_colore():
    Z,_=bagno_wc(CW_SOPRA,coperchio=False,pulsante=False); torcia_luce((92,130,40),(82,58,8),26); B_,O_=boccetta(); R_=Man18('right'); P=prese_boccia27(R_); p=(93,LC,9.5); a=AcquaColore('acqua_col',p); [setattr(o.material_slots[0],'material',a.m) for o in Z.oggetti('wc.acqua_cassetta')]; D=[goccia_mesh() for _ in range(10)]; m_,_=mat('goccia_blu',c=(.01,.06,.35),r=.05); [q.data.materials.__setitem__(0,m_) for q in D]
    def anim(f):
        e=sm(fra(f,2,16)); u=sm(fra(f,48,60)); B_.location=v3(93+14*(1-e)+16*u,mix(104,88,e)+18*u,9.5+10*(1-e)); B_.rotation_euler=(.25,.18+.3*(1-e),0); R_.posa(*moto_boccia27(P,f/PASSO)['R']); a.metti(max(0,(f-22)*.9) if f<70 else 60)
        for i,q in enumerate(D): t=(f-18-i*3)/24; q.hide_render=not(0<=t<.30); q.location=v3(93,87.4-490*t*t,9.5); q.scale=(.022,.022,.022)
    return dict(n=76,anim=anim,camp=8,lastra=40,mobili=O_+Z.oggetti('wc.acqua_cassetta')+D+R_.O,mar=.02,ricalco=False,fuori_no=('mano','colorante'))
@ripresa
def f01_asciuga():
    Z,_=bagno_wc(CW_VASO); Z.mostra('wc.acqua',False); acqua_dentro(Z,23.2); T=bvh_di(Z.O['wc']); A0=[]; G=[Rivolo(linea_vaso(T,x,s),T,l,.15,seme=s,verso=(85,30,42)) for x,s,l in ((82.6,1,.42),(86.2,3,.55),(89.6,5,.34))]
    for y in FY27:
        for x in FX27: h=T.ray_cast(v3(86+x,y,38),Vector((0,1,0)),10)[0]; h=h+Vector((0,-1,0))*.012 if h else v3(86+x,y,24); A0.append((h.x/K,h.z/K,-h.y/K))
    A0=np.array(A0); Vt,Ft=tampone27(); o=oggetto('tampone',[tuple(v3(*p)) for p in Vt],Ft,carta27()); o['nome']='carta'; R_=Man18('right'); P=prese_asciuga27(R_,A0); W=[]; Q=[(q,*dove_asciuga27(q)) for q in np.arange(7,24.3,.25)]
    for g in G:
        g.posa(0.); U=np.empty(len(g.o.data.vertices)*3,np.float32); g.o.data.vertices.foreach_get('co',U); U=U.reshape(-1,3); M=np.array(g.o.matrix_world); C=(U@M[:3,:3].T+M[:3,3])/K; X,Y=C[:,0],C[:,2]; tv=np.full(len(U),99.)
        for q,x,y,su in Q:
            if su<.3: k=(abs(X-x)<4.3)&(Y>y-3.9); tv[k]=np.minimum(tv[k],q)
        tv[Y<24.6]=np.minimum(tv[Y<24.6],np.where(X[Y<24.6]<91.2,11.,99.)); W.append((g.o,U,tv,np.array(M[:3,:3].T@np.array([0,1.,0]))*.05))
    def anim(f):
        q=f/PASSO; m=moto_asciuga27(P,A0,q); V=stendi27(A0,Vt,m['x'],m['y'],m['su'])+m['v']; o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); o.data.update(); R_.posa(*m['R'])
        for r,U,tv,d in W: r.data.vertices.foreach_set('co',(U+np.where(tv<=q,1.,0.)[:,None]*d).astype(np.float32).ravel()); r.data.update()
    return dict(n=40,anim=anim,camp=8,lastra=44,mobili=[o]+[r for r,*_ in W]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','carta'))
@ripresa
def f01_versa():
    Z,_=bagno_wc(CVER27,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); Z.muovi('arresto_wc.comando',giri=-.25); galleggia(Z,58.5); A_,c=attrezzo('brocca'); BO=A_.oggetti('a.brocca'); G=getto_dritto(acqua(sporca=.30,nome='getto_v27',tinta=(.70,.86,.92)),'getto',26,24); G[0]['nome']='acqua_cassetta'; R_=Man18('right'); P=prese_brocca27(R_)
    for o in Z.O['wc.campana']:
        if o.type=='MESH' and len(o.data.vertices) and o.dimensions.x>8.5*K: o['nome']='denti'
    def disco(o):
        V=np.array([q.co[:] for q in o.data.vertices]); c_=V.mean(0); s=np.linalg.svd(V-c_,compute_uv=False); return s[2]<.07*s[0] and any(np.linalg.norm(np.array(f.center[:])-c_)<.35*abs(V-c_).max() for f in o.data.polygons)
    pieno=[o for o in BO if o.type=='MESH' and len(o.data.vertices)>3 and disco(o)]
    def anim(f):
        q=f/PASSO; m=moto_versa27(P,q); J=m['brocca'][:3,3]; k=m['versa']; c.matrix_basis=Matrix(W0N18@m['brocca']); R_.posa(*m['R']); C.livello(m['livello'],[(.05+.17*k)*math.sin(i*.9+f*.8)*(1 if 12<q<40 else 0) for i in range(24)]); [setattr(o,'hide_render',bool(q>9)) for o in pieno]
        getto_dritto_posa(G,tuple(v3(J[0]-.35,J[1]-.1,J[2])),v3(0,m['livello']-.25,0).z,.055*k if k>.05 else 0.,f*1.3,strozza=.24,trem=.12)
    return dict(n=57,anim=anim,camp=10,lastra=44,mobili=[C.F.o,C.o,G[0]]+BO+R_.O,mar=.02,ricalco=False,fuori_no=('mano','brocca'))
# ---------- gli attrezzi in fila: tredici cose, 12 fotogrammi l'una. Il pezzo nuovo non è qui: si compra dopo, portando il vecchio ----------
def guanti_lunghi27():
    for lato,x,g in (('left',-8.2,5.),('right',8.2,-5.)):
        m=Man18(lato); a=math.radians(g); D=np.array([math.sin(a),0,-math.cos(a)]); T=palmo18(m,D,(0,-1.,0),(x,5.,0)); q=MOLLE18*np.r_[np.tile([1.,.25,.35,.35],4),np.ones(5)]; q[[0,4,8,12]]=np.array([-7.,-2.,3.,8.])*(1 if m.dx else 1); V=m.forma(q,T,np.array([x,5.,0])-D*70.); z0=V[:,2].min(); V[:,2]=(V[:,2]-z0)*.40+.03*K
        o=m.H.mo; o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index==1],context='FACES'); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.to_mesh(o.data); bm.free(); o.data.update(); bpy.data.objects.remove(m.H.pe18); m.H.pe18=None; o['nome']='guanti'
def fogli27():
    m=carta27()
    for k,(dx,dz,g) in enumerate(((0,0,3.),(1.5,-1.1,-7.),(3.1,-2.4,-16.))): X,Y=np.meshgrid(np.linspace(-6.5,6.5,30),np.linspace(-6.5,6.5,30)); A=asse18((0,1,0),g); V=np.c_[X.ravel(),.10+.16*k+.07*np.sin(X.ravel()*.7+k)+.06*np.sin(Y.ravel()*.8+2*k)+.05,Y.ravel()]@A.T+np.array([dx,0,dz]); o=oggetto('fogli_27',[tuple(v3(*p)) for p in V],[(j*30+i,j*30+i+1,(j+1)*30+i+1,(j+1)*30+i) for j in range(29) for i in range(29)],m); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.004
fila_attrezzi('f01_attrezzi',[('guanti',guanti_lunghi27,dict(dritto=True,gira=0,scala=.82)),'occhiali',('asciugamano',lambda: asciugamano18(0,0,23.,16.5,4,1.1),dict(dritto=True,gira=0)),'telefono',('sacchetto',lambda: sacchetto18() and None,dict(dritto=True,gira=0)),('secchio',lambda: secchio('#3d79a8') and None,dict(dritto=True,scala=.62)),'cacciavite_taglio',('colorante',lambda: boccetta() and None,dict(lato='-y',dritto=True)),('carta',fogli27,dict(dritto=True,gira=0)),('aceto',aceto18,dict(dritto=True,gira=0)),'brocca','spugna','straccio'])
# ---------- DUE DITA (27/12, la terza prova dell'allievo): la misura più importante del lavoro, fatta con la mano. L'indice e il medio, di piatto, uno sopra l'altro: quello di sotto tocca l'acqua, quello di sopra arriva all'orlo del tubo in mezzo ----------
PD27=dict(g=np.array([2,4,6,3, -1,4,6,3, 2,76,94,50, 4,78,94,50, 32,44,0,38,34],float),punta=np.array([81.2,67.38,9.0]),go=np.array([38.,80.,64.]))
def posa_dita27(L):
    g=PD27['g']; T=palmo18(L,(math.cos(math.radians(31)),.05,-math.sin(math.radians(31))),(0,0,1.),(70,67.4,14)); P,_,C,r=L.punti(g,T); T[:3,3]+=PD27['punta']-np.array([P['i'][0],(C[:9,1].mean()+C[10:19,1].mean())/2,(P['i'][2]+P['m'][2])/2]); return g,T
def moto_due27(P,q): v=np.array([-40.,3.,17.])*arriva18(q,0,11); return P[0],tra18(v)@P[1],PD27['go']+v
@ripresa
def f01_dita2():
    Z,_=bagno_wc(CW_FRO,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); L=Man18('left'); P=posa_dita27(L); galleggia(Z,LC)
    def anim(f): q=f/PASSO; C.livello(LC,[.05*math.sin(i*1.1+f*.5)*(1 if q<13.5 else 0) for i in range(24)]); L.posa(*moto_due27(P,q))
    return dict(n=18,anim=anim,camp=8,lastra=40,mobili=[C.F.o,C.o]+L.O,mar=.02,ricalco=False,fuori_no=('mano','campana'))
# ---------- I DENTI, con la guarnizione vecchia quando si toglie e quella nuova quando si rimette ----------
@ripresa
def f01_denti():
    Z,_=bagno_wc(CW_DEN,taglio='fronte',coperchio=False,pulsante=False); senza_acqua(Z); bpy.context.view_layer.update()
    for o in Z.O['wc.campana']:
        if o.type=='MESH' and len(o.data.vertices) and o.dimensions.x>8.5*K: o['nome']='denti'
    pulita18(Z); nu=[(s,s.material) for o in Z.oggetti('wc.guarnizione') for s in o.material_slots if s.material]; ve=gomma_vecchia()
    def anim(f):
        q=f/PASSO; [setattr(s,'material',ve if q<45.4 else m) for s,m in nu]; t=q if q<45.4 else 126-q
        if q<45.4 or q>80.6: alza_valvola(Z,12*sm(fra(t,18,45)),.25*sm(fra(t,3,16)))
        else: alza_valvola(Z,GIOCO*(sm(fra(q,48,56)) if q<62 else 1-min(1.,max(0.,fra(q,62,66.5)))**2))
    return dict(n=158,anim=anim,camp=10,lastra=56,mobili=Z.oggetti('wc.campana','wc.guarnizione'),mar=.03)
