

exec(compile(open('/home/claude/corso/lezioni/F04/mani19.py').read(),'mani19.py','exec'),globals())
ROSSO9,BLU9='#a3231b','#2f6fb0'
v9=lambda *a: np.array(a,float); uni9=lambda a: np.array(a,float)/np.linalg.norm(a)
nel19=lambda M: Matrix((W0N19@M@np.linalg.inv(W0N19)).tolist())
def strada9(P,i):
    if i<=P[0][0]: return np.array(P[0][1],float)
    for (a,A_),(b,B_) in zip(P,P[1:]):
        if i<=b: w=sm((i-a)/float(b-a)); return np.array(A_,float)*(1-w)+np.array(B_,float)*w
    return np.array(P[-1][1],float)
PIATTA9=np.array([5,10,12,6, 1,10,12,6, -4,11,13,6, -9,13,14,7, 18,6,-4,10,10],float)
# ---------- premere lo sciacquone: il dito sul tasto grande ----------
@ripresa
def f04_premi():
    Z,S=bagno_f04('intero',((24,128,92),(0,101,0),44,7,(0,104,1))); bpy.context.view_layer.update(); L=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.get('nome')=='placca' and len(o.material_slots) and o.material_slots[0].material.name.startswith('cromo')]; ta=min(L,key=lambda o: sum((o.matrix_world@Vector(q)).x for q in o.bound_box)); M0=ta.matrix_world.copy(); R_=Man19('right'); p=v9(-3.4,103.6,1.47); go=v9(24,80,50)
    g,T0=presa19('preme',lambda: R_.prendi({'i':(p,(0,0,-1.))},palmo19(R_,(-.12,.34,-1.),(0,-1.,-.25),p+v9(1.2,-3.6,9.6)),sdf=cassa19(-12.5,12.5,95.7,112.3,-6,1.45),go=go,g0=[0,14,8,4, 0,66,76,40, 0,70,80,42, 0,74,82,44, 12,26,4,30,34],fermo=.05,dita=3.,dice='preme'))
    def anim(f):
        i=f/1.25; a=1-va(i,2,10)+va(i,19.5,27.5); giu=.22*(va(i,10,12.6)-va(i,16,18.6)); ta.matrix_world=Matrix.Translation(v3(0,0,-giu))@M0; d=v9(15,-17,34)*a+v9(0,0,-giu); R_.posa(g,tra19(*d)@T0,go+d); R_.H.mo.hide_render=bool(a>.985)
    return dict(n=36,anim=anim,camp=10,lastra=44,mobili=[ta]+R_.O,mar=.03,fuori_no=('mano','placca'))
# ---------- il secchio tenuto con due mani: la destra sotto il fondo, la sinistra sull'orlo. Tutto nel sistema del secchio (fondo in y=0, asse y): poi le mani lo seguono ----------
def sec_sdf9(P):
    r=np.hypot(P[:,0],P[:,2]); y=P[:,1]; Rm=9.07+3.4*np.clip(y/24.4,0,1); la=np.hypot(np.maximum(0,np.abs(r-Rm)-.14),np.maximum(0,np.maximum(-y,y-25.6))); la=np.where((np.abs(r-Rm)<.14)&(y>0)&(y<25.6),np.abs(r-Rm)-.14,la); fo=np.hypot(np.maximum(0,r-9.1),np.maximum(0,np.abs(y-.1)-.15)); fo=np.where((r<9.1)&(np.abs(y-.1)<.15),np.abs(y-.1)-.15,fo); ot=np.hypot(np.maximum(0,np.abs(r-13.0)-.6),np.maximum(0,np.abs(y-25.2)-.75)); return np.minimum(np.minimum(la,fo),ot)
def sec_pieno9(P):
    r=np.hypot(P[:,0],P[:,2]); y=P[:,1]; a=r-(9.24+3.4*np.clip(y/24.4,0,1)); b=np.maximum(y-25.6,-.05-y); d=np.where((a>0)&(b>0),np.hypot(np.maximum(a,0),np.maximum(b,0)),np.maximum(a,b)); return np.minimum(d,np.hypot(np.maximum(0,np.abs(r-13.0)-.6),np.maximum(0,np.abs(y-25.2)-.75)))
class DueMani9:
    def __init__(s,sx=24.,gv=(26,4,22),nome='orlo4'):
        s.L=Man19('left'); s.R=Man19('right'); s.O=s.L.O+s.R.O; q=math.radians(sx); n=v9(-math.sin(q),0,math.cos(q)); t=v9(-math.cos(q),0,-math.sin(q)); w=lambda y,da,r=0.: (lambda b: v9(-math.sin(b),0,math.cos(b))*(9.2+3.4*y/24.4+r)+v9(0,y,0))(math.radians(sx+da)); k=lambda da: (lambda b: v9(-math.sin(b),0,math.cos(b)))(math.radians(sx+da))
        s.gl,s.Tl=presa19('%s_%d'%(nome,sx),lambda: s.L.prendi({'i':(w(21.6,14),-k(14)),'m':(w(19.3,16),-k(16)),'a':(w(17.1,15),-k(15)),'t':(k(-7)*12.75+v9(0,25.98,0),(0,-1.,0))},palmo19(s.L,t+v9(0,.06,0),-n,w(20.2,-15,2.7)),sdf=sec_pieno9,go=w(20,0)+v9(*gv),dita=1.2,fermo=.01,storta=.15,dice='orlo'))
        s.gr,s.Tr=presa19('fondo5',lambda: s.R.prendi({'i':(v9(5.0,-.08,-5.4),(0,1.,0)),'m':(v9(3.0,-.08,-6.3),(0,1.,0)),'a':(v9(1.0,-.08,-5.8),(0,1.,0)),'p':(v9(-1.0,-.08,-4.1),(0,1.,0))},palmo19(s.R,(0,.03,-1.),(0,1.,0),v9(2.2,-1.1,3.4)),sdf=sec_pieno9,go=v9(5,-5,38),g0=PIATTA9,fermo=.02,storta=.2,dita=1.5,dice='fondo')); s.Tr=rot19((1,0,0),3.4,(0,-.08,-5.5))@s.Tr
    def posa(s,M,gl,gr): s.L.posa(s.gl,M@s.Tl,gl); s.R.posa(s.gr,M@s.Tr,gr)
    def via(s,si): [setattr(o,'hide_render',bool(si)) for o in s.O]
class Getto9(Getto4):
    def posa(s,l,fondo,testa,coda,i,v0=(-46.,-10.),r0=2.1,largo=1.9):
        s.o.hide_render=bool(testa-coda<.04)
        if s.o.hide_render: return
        H=l[1]-fondo; T_=(v0[1]+math.sqrt(v0[1]**2+2*981*H))/981.; t=np.linspace(coda,testa,s.q)*T_; X=l[0]+v0[0]*t; Y=l[1]+v0[1]*t-490.5*t*t; r=r0*(1-.42*t/T_)*np.clip(np.minimum(t-t[0],t[-1]-t)/(.10*T_)+.25,0,1)**.5; a=np.arange(s.n)*2*math.pi/s.n
        w=1+.15*np.sin(3*a[None]+t[:,None]*52-i*1.9)+.08*np.sin(5*a[None]-t[:,None]*80+i*2.7); V=np.stack([X[:,None]+r[:,None]*w*np.cos(a)[None]*.55,np.broadcast_to(Y[:,None],w.shape),l[2]+r[:,None]*w*np.sin(a)[None]*largo],-1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def schizzi9(n=26): return [goccia_mesh('schizzo9') for _ in range(n)]
def schizzi9_posa(L,i,c,forza,alto=5.,largo=7.):
    rg=np.random.default_rng(int(i*3)+11)
    for j,o in enumerate(L): a=rg.uniform(0,6.28); d=abs(rg.normal())*largo*.5+.6; h=rg.uniform(.1,1)*alto*math.exp(-d/largo); o.hide_render=bool(forza<.1 or j>len(L)*forza); o.location=v3(c[0]+d*math.cos(a),c[1]+h,c[2]+d*math.sin(a)); r=rg.uniform(.012,.034); o.scale=(r,r,r)
class AcquaSec9:
    def __init__(s,m,liv=20.5,n=72): s.n,s.liv=n,liv; s.o=oggetto('acqua_in9',[(0,0,0)]*(n+1),[(n,(i+1)%n,i) for i in range(n)],m); s.o['nome']='acqua'
    def posa(s,M,cala=0.):
        I=np.linalg.inv(M); Ri=lambda y: 8.90+3.4*y/24.4; lb=(M@v9(-12.0,25.3,0,1))[1]; le=min((M@v9(0,s.liv,0,1))[1],lb-.12)-cala; c=None
        for y in np.arange(24.,.4,-.7):
            x=0. if abs(M[1,0])<.03 else (le-M[1,1]*y-M[1,3])/M[1,0]
            if abs(M[1,0])<.03: y=(le-M[1,3])/M[1,1]
            if abs(x)<Ri(y)-.5 and .4<y<25.: c=(M@v9(x,y,0,1))[:3]; break
        s.o.hide_render=c is None
        if c is None: return
        th=np.arange(s.n)*2*math.pi/s.n; D=np.c_[np.cos(th),0*th,np.sin(th)]; a,b=np.zeros(s.n),np.full(s.n,60.)
        for _ in range(22): m=(a+b)/2; Q=(np.c_[c+D*m[:,None],np.ones(s.n)]@I.T)[:,:3]; ok=(np.hypot(Q[:,0],Q[:,2])<Ri(np.clip(Q[:,1],0,26)))&(Q[:,1]>.3)&(Q[:,1]<25.4); a=np.where(ok,m,a); b=np.where(ok,b,m)
        V=np.r_[c+D*a[:,None],[c]]; s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
# ---------- la prova della colonna: il secchio pulito nella doccia ----------
CVE9=eval(os.environ.get('CVE9') or '((-50,88,122),(8.5,18,45),34.5,8,(4,8,47))')
@ripresa
def f04_versa():
    exec(compile(open('/home/claude/corso/lezioni/E06/riprese.py').read(),'/home/claude/corso/lezioni/E06/riprese.py','exec'),globals()); Z=doccia(D6_ALTO,flac=False); cam_cm(*CVE9); am=acqua(sporca=.10,nome='acqua_pul',tinta=(.86,.93,.96)); w,V=acqua_piatto(5.9,am,190); r=np.hypot(V[:,0],V[:,2]-47); th=np.arctan2(V[:,2]-47,V[:,0]); s=secchio(BLU9); SO=[s]+list(s.children_recursive); [o.__setitem__('nome','secchio2') for o in SO]; D=DueMani9(24.,(21,9,26),'orlo5'); J=Getto9(acqua(sporca=.30,nome='getto_v9',tinta=(.80,.90,.94))); G=schizzi9(); IN=AcquaSec9(am,17.); IN.o['nome']='secchio2'
    P=[(0,(6.8,40.1,46,0)),(3,(6.8,40.1,46,0)),(9.5,(6.5,33.,46,34)),(33.5,(6.5,28.,46,88)),(36,(6.5,28.,46,88)),(44,(13.5,47.,58,14)),(52,(32.,68.,112,0))]
    def anim(f):
        i=f/1.25; x,y,z,a=strada9(P,i); M=tra19(x,y,z)@rot19((0,0,1),a)@tra19(13.2,-25.6,0); s.matrix_world=nel19(M); q=min(1.,a/90.); D.posa(M,(M@v9(-6,20,12,1))[:3]+v9(21,9,26)*(1-q)+v9(6,24,34)*q,(M@v9(2,0,4,1))[:3]+v9(4,-3,36)*(1-q)+v9(4,6,36)*q); via=bool(i>51.); D.via(via); [setattr(o,'hide_render',via) for o in SO]; IN.posa(M); IN.o.hide_render=bool(IN.o.hide_render or i>33.6)
        l=(M@v9(-13.2,25.6,0,1))[:3]; fo=va(i,9.,12.5)-va(i,28.,34.); J.posa(l+v9(.6,.4,0),3.4+1.0*fo,va(i,8.8,11.4),va(i,32.5,36.),i,v0=(-32.,-12.)); c=v9(l[0]-6.2,3.6,46.); schizzi9_posa(G,i,c,.9*(va(i,11.,13.)-va(i,32.5,36.5)))
        t=va(i,11.,25.)-va(i,34.,58.); yy=3.05+1.35*t+min(1.,t*2.2)*(.11*np.sin(r*.95+f*.95+1.2*np.sin(th*2+f*.11))+.08*np.sin(V[:,0]*.9-f*.7)*np.cos(V[:,2]*.8+f*.5))+.35*fo*np.sin(np.hypot(V[:,0]-c[0],V[:,2]-46)*1.3-f*1.2)*np.exp(-np.hypot(V[:,0]-c[0],V[:,2]-46)/9.)-(.45+.25*t)*np.exp(-(r/3.3)**2)*(1+.25*np.sin(th*2-f*.9)); w.data.vertices.foreach_set('co',np.stack([V[:,0]*K,-V[:,2]*K,yy*K],1).astype(np.float32).ravel()); w.data.update(); w.hide_render=bool(t<=.015)
    return dict(n=78,anim=anim,camp=8,lastra=44,mobili=SO+D.O+[w,J.o,IN.o]+G,mar=.02,fuori_no=('mano','secchio','acqua'))
# ---------- la prova del water: l'acqua sporca torna dal secchio rosso. L'acqua è quella già calcolata (f04_sec): il secchio fa la stessa strada di prima ----------
CSE9=eval(os.environ.get('CSE9') or '((-52,126,122),(11,53,42),32.5,8,(4,44,42))')
@ripresa
def f04_rimetti():
    Z,S=bagno_f04('intero',CSE9); w=FX.AcquaF('f04_sec',acqua(sporca=.34,nome='acqua_v',tinta=(.50,.47,.35))); s=secchio(ROSSO9); O=[s]+list(s.children_recursive); n=math.ceil(SEC/PASSO); D=DueMani9(24.); IN=AcquaSec9(grigia('acqua_in9',.45),13.); IN.o['nome']='secchio'
    def anim(f):
        k=round(f/PASSO); i=f/1.25; w.posa(min(k,n-1)); e=va(i,0,12); u=sm(fra(f,SEC-22,SEC-4)); a=(20+24*e+42*min(1.,max(0.,(i-12.4)/38.)))*(1-.85*u); q=v9(mix(46,11.2,e)+36.5*u,mix(70,56.2,e)+18.5*u,44); M=tra19(*q)@rot19((0,0,1),a)@tra19(13.0,-25.5,0); s.matrix_world=nel19(M); IN.posa(M); IN.o.hide_render=bool(IN.o.hide_render or i>51.); b=min(1.,a/90.); D.posa(M,(M@v9(-6,20,12,1))[:3]+v9(30,8,24)*(1-b)+v9(4,24,34)*b,(M@v9(2,0,4,1))[:3]+v9(6,-4,30)*(1-b)+v9(14,8,30)*b)
    return dict(n=96,anim=anim,camp=8,lastra=40,mobili=[w.o,IN.o]+O+D.O,mar=.02,fuori_no=('mano','secchio'))
# ---------- per F01 e F02 (chiesto il 27/12): mezzo secchio d'acqua pulita in UN COLPO SOLO, come uno sciacquone. L'acqua è f04_but: tre bocche larghe per un secondo, circa quattro litri e mezzo (il conto senza Blender: /tmp/f04w/buttata.py) ----------
BLUF01='#3d79a8'
def acqua_buttata():
    n=math.ceil(SEC/PASSO); Z,S,fl=flusso_alto('f04_but',n,23.2,6.3)
    for z,dy,vx,vy,q in ((40.1,.02,-6.0,-.5,1),(44.0,0.,-6.7,.1,0),(47.9,.02,-6.0,.7,1)): a=v3(13.0,59.8,z); fl.fonte((a[0],a[1],a[2]+dy),.27,(vx,vy,-1.8),da=23+q,a=48+q,apre=3,agita=.10)
    fl.lancia(); os.environ.get('SOLO') or FX.pelli('f04_but')
R_ACQUA['f04_but']=acqua_buttata
@ripresa
def f04_secchio():
    Z,S=bagno_f04('intero',CSE9); w=FX.AcquaF('f04_but',acqua(sporca=.05,nome='acqua_v')); s=secchio(BLUF01); O=[s]+list(s.children_recursive); n=math.ceil(SEC/PASSO); D=DueMani9(24.); IN=AcquaSec9(acqua(sporca=.10,nome='acqua_in9c',tinta=(.86,.93,.96)),13.); IN.o['nome']='secchio'
    def anim(f):
        k=round(f/PASSO); i=f/1.25; w.posa(min(k,n-1)); e=va(i,0,11); u=va(i,28,44); a=(20+25*e+37*min(1.,max(0.,(i-11.)/11.))+18*va(i,21,26))*(1-.85*u); q=v9(mix(46,11.,e)+36.7*u,mix(70,55.9,e)+18.8*u,44); M=tra19(*q)@rot19((0,0,1),a)@tra19(13.0,-25.5,0); s.matrix_world=nel19(M); IN.posa(M); IN.o.hide_render=bool(IN.o.hide_render or i>22.); b=min(1.,a/90.); D.posa(M,(M@v9(-6,20,12,1))[:3]+v9(30,8,24)*(1-b)+v9(4,24,34)*b,(M@v9(2,0,4,1))[:3]+v9(6,-4,30)*(1-b)+v9(14,8,30)*b)
    return dict(n=96,anim=anim,camp=8,lastra=40,mobili=[w.o,IN.o]+O+D.O,mar=.02,fuori_no=('mano','secchio'))
# ---------- la sonda: una mano tiene fermo il tubo, l'altra lavora ----------
class Pugno9:
    def __init__(s,lato,nuda=False,manica=34.): s.m=Man19(lato,manica,nuda); s.O=s.m.O; s.dx=lato=='right'
    def presa(s,c,asse,r,F,pol=None,gomito=None):
        a,F=uni9(asse),uni9(F); s.g,s.T=s.m.pugno(c,a,np.cross(a,F) if s.dx else np.cross(F,a),r); s.g=s.g.copy()
        if pol is not None: s.g[16:21]=pol
        s.c=np.array(c,float); s.go=s.c+uni9(F if gomito is None else gomito)*32.; return s
    def sposta(s,v,apre=0.): v=np.array(v,float); s.m.posa(s.g+APRE19*apre,tra19(*v)@s.T,s.go+v); return s
    def segue(s,M,go,apre=0.): s.m.posa(s.g+APRE19*apre,M@s.T,go); return s
    def via(s,si=True): [setattr(o,'hide_render',bool(si)) for o in s.O]
POL9=eval(os.environ.get('POL9') or '(14.,34.,8.,48.,46.)')
SU9,GIU9=11.5,5.5
@ripresa
def f04_gira():
    Z,S=bagno_f04('intero',CGI4); pelo_dentro(Z,[S.dentro],(0,L_GIU,42),grigia()); G,A,giu,d=sonda_intera4(S); C=A[0].parent; cm=lambda p: np.array([p[0],p[2],-p[1]])/K; top=cm(forma4(S,47.)[0][0]); ax=cm(d)*K; A0=math.radians(160); e=lambda: cm(C.matrix_world@Vector((10.5*K,0,11.1*K)))
    L_=Pugno9('left').presa(top-ax*4.4,ax,1.70,(-.90,.12,.40)); giu(20.5-SU9,A0); p0=e(); R_=Pugno9('right').presa(p0,ax,1.50,(.46,.14,.88)); L_.sposta((0,0,0))
    def anim(f): i=f/1.25; giu(20.5-SU9+GIU9*(va(i,17,47)-va(i,49,79)),A0-2*math.pi*i/16.); R_.sposta(e()-p0)
    return dict(n=102,anim=anim,camp=8,lastra=52,mobili=A+R_.O,mar=.02,fuori_no=('mano','manovella4','asta4'))
CIN9=eval(os.environ.get('CIN9') or '((-48,140,130),(0,46,38),40,9,(0,44,40))')
@ripresa
def f04_infila():
    Z,S=bagno_f04('intero',CIN9); pelo_dentro(Z,[S.dentro],(0,L_GIU-3.,42),grigia()); G,A,giu,d=sonda_intera4(S); C=A[0].parent; cm=lambda p: np.array([p[0],p[2],-p[1]])/K; top=cm(forma4(S,47.)[0][0]); ax=cm(d)*K; giu(1.,math.radians(160)); bpy.context.view_layer.update(); W_=[(o,o.matrix_world.copy()) for o in G+[C]]
    L_=Pugno9('left').presa(top-ax*4.4,ax,1.70,(-.90,.12,.40)); R_=Pugno9('right').presa(top-ax*21.,ax,.90,(.52,.12,.85))
    def anim(f): i=f/1.25; s=ax*27.*(1-va(i,3,19)); [setattr(o,'matrix_world',Matrix.Translation(v3(*s))@m) for o,m in W_]; L_.sposta(s); R_.sposta(s)
    return dict(n=31,anim=anim,camp=8,lastra=48,mobili=G+A+L_.O+R_.O,mar=.02,fuori_no=('mano','sonda','guaina2','impugnatura4','asta4','manovella4'))
# ---------- l'oggetto si stacca dal ricciolo, e va nel sacco ----------
def giro19(ax,g,c): return rot19(ax,g,c)
def scatola_sdf9(c,X,h):
    X=np.array([uni9(x) for x in X]); h=np.array(h,float)
    def f(P): q=np.abs((P-c)@X.T)-h; return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)
    return f
CSA9=eval(os.environ.get('CSA9') or '((2,92,144),(45,37.5,58),39.5,9,(46,36,60))')
@ripresa
def f04_sacco():
    from types import SimpleNamespace; Z,S0=bagno_f04('intero',CSA9); sacco_fila4(); sa=[o for o in bpy.data.objects if o.name.startswith('sacco_f')][-1]; sa.matrix_basis=W0@Matrix.Translation((42,.1,60)); [o.__setitem__('nome','sacco') for o in bpy.data.objects if o.parent==sa]
    S=SimpleNamespace(P=Piano((0,0,0),(0,0,1),(0,1,0),(-1,0,0))); G,A,giu,d=sonda_intera4(S); giu(1.,math.radians(90)); bpy.context.view_layer.update(); C=A[0].parent; E=v9(53,41,60); M9=tra19(*E)@rot19((0,0,1),20)@rot19((0,1,0),90)@tra19(2.2,-FINE4[1],-FINE4[0]); [setattr(o,'matrix_world',nel19(M9)@o.matrix_world) for o in G+[C]]
    s=v9(-math.cos(math.radians(36)),-math.sin(math.radians(36)),0); su=v9(-math.sin(math.radians(36)),math.cos(math.radians(36)),0); tu=v9(-.174,.985,0); M=Molla4(12.); M.posa(np.array([E-s*.4+s*q for q in np.arange(0,7.,.12)]),1.9,40.); T_,L=macchinina(); c0=E+s*(3.4+5.0); X,Z_=dB4(s),dB4(su); Y=Z_.cross(X); Q=Matrix((X,Y,Z_)).transposed().to_4x4(); Q.translation=v3(*c0); Q=Q@Matrix.Diagonal((AUTO,AUTO,AUTO,1))
    R_=Pugno9('right').presa(E+tu*17.5,tu,.90,(.74,.08,.67)); R_.sposta((0,0,0)); H=Man19('left'); go=v9(10,20,86); n=v9(0,0,1.)
    g,Tg=presa19('giocattolo',lambda: H.prendi({'t':(c0+s*.3+n*2.25+su*.1,-n),'i':(c0-s*1.6-n*2.25+su*.6,n),'m':(c0+s*.4-n*2.25-su*.1,n),'a':(c0+s*2.3-n*2.25-su*.6,n)},palmo19(H,-s+v9(0,0,-.25),n,c0+s*4.2-n*3.6),sdf=scatola_sdf9(c0,(s,n,su),(5.1,2.2,2.0)),go=go,dita=1.5,dice='giocattolo'))
    def anim(f):
        i=f/1.25; a=75.*va(i,11,18)+75.*va(i,26,33); m=-58.+74.*va(i,11,18)-74.*va(i,19.5,25)+74.*va(i,26,33); sv=.25*va(i,11,18)+.35*va(i,26,33)+4.2*va(i,33.5,37); po=va(i,36,41); cade=max(0.,i-41.6); y=-7.*po; ab=(1-va(i,7,10.5))+(va(i,18,19.5)-va(i,24.5,26))+va(i,41,42.6); lo=1-va(i,2,9.5)+va(i,43,52)
        dt=s*sv+v9(-.5*po,y,0); t_=min(cade/12.,math.sqrt(2*22.5/981)*1.15); giu_=min(22.5,490*t_*t_*.9); T_.matrix_world=nel19(tra19(*(dt+v9(0,-giu_,0)))@rot19(s,a+70*t_*4,c0))@Q
        d_=dt+v9(-22,-4,26)*lo+(s*2.0-n*1.2)*(va(i,18,19.5)-va(i,24.5,26))+(s*1.5)*va(i,41,43); H.posa(g+APRE19*.9*min(1.,ab),tra19(*d_)@rot19(s,m,c0)@Tg,go+d_*.7); H.H.mo.hide_render=bool(lo>.985)
    return dict(n=68,anim=anim,camp=8,lastra=48,mobili=[T_]+L+H.O,mar=.02,fuori_no=('mano','giocattolo'))
# ---------- lo schizzo di soda sulla pelle, con i rubinetti asciutti: l'acqua pulita della bottiglia ----------
def altra19(lez):
    g_=globals(); k='_L19_'+lez
    if k not in g_: d={a:b for a,b in g_.items() if not a.startswith('_L19_')}; p=f'/home/claude/corso/lezioni/{lez}/riprese.py'; exec(compile(open(p).read(),p,'exec'),d); g_[k]=d
    return g_[k]
cil=globals().get('cil') or _spazio_fila('parete.py')['cil']
def bottiglia9(x=0.,z=0.,tappo=True):
    pe,aq,ta=chiaro('pet9',(.86,.93,.97),.14,.03),chiaro('acqua9b',(.70,.86,.94),.05,.02),mat('tappo9',c=(.05,.22,.60),r=.38)[0]; P=[(.001,.55),(2.2,.55),(3.1,.0),(3.7,.12),(4.15,.9),(4.2,1.6)]
    for y in (4.,7.,10.): P+=[(4.2,y),(4.02,y+.45),(4.2,y+.9)]
    P+=[(4.2,14.),(3.95,14.6),(3.95,20.),(4.2,20.6),(4.2,22.),(3.6,25.2),(2.3,28.2),(1.45,29.8),(1.32,30.4),(1.32,31.6),(1.75,31.7),(1.75,32.0),(1.30,32.1),(1.30,32.9)]; alto=28.4 if tappo else 32.8; O=[cil('bottiglia6',P,pe,64),cil('acqua_b9',[(.001,.75)]+[(max(.001,r-.16),max(.75,y)) for r,y in P[2:] if y<alto]+[(2.05 if tappo else 1.1,28.5 if tappo else 32.85),(.001,28.5 if tappo else 32.85)],aq,64)]
    if tappo: O.append(cil('tappo_b9',[(1.36,31.95),(1.62,31.95),(1.66,32.1),(1.66,33.5),(1.55,33.7),(.001,33.7)],ta,40))
    [(o.__setitem__('nome','bottiglia6'),setattr(o,'matrix_world',Matrix.Translation(v3(x,0,z)))) for o in O]; return O
class AcquaBot9:
    def __init__(s,o): s.o=o; V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); s.V=np.c_[V[:,0],V[:,2],-V[:,1]]/K; s.F=[tuple(p.vertices) for p in o.data.polygons]; o.matrix_world=Matrix.Identity(4)
    def posa(s,M,y):
        W_=(np.c_[s.V,np.ones(len(s.V))]@M.T)[:,:3]; bm=bmesh.new(); vs=[bm.verts.new(p) for p in W_]; [bm.faces.new([vs[j] for j in f]) for f in s.F]; q=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,y,0),plane_no=(0,1,0),clear_outer=True); e=[x for x in q['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]
        if e: bmesh.ops.contextual_create(bm,geom=e)
        for v in bm.verts: x_,y_,z_=v.co; v.co=(x_*K,-z_*K,y_*K)
        me=s.o.data; m=me.materials[0]; bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.update(); s.o.hide_render=len(me.polygons)<3
CSC9=eval(os.environ.get('CSC9') or '((-36,136,84),(5,96,24),37,8,(2,93,27))')
@ripresa
def f04_sciacqua():
    Z=importa('D02',togli=('asciugamano','lavabo.acqua','lavabo.mulinello')); luce_bagno(); cam_cm(*CSC9); B=bottiglia9(tappo=False); AB=AcquaBot9(B[1]); ag=acqua(sporca=.42,nome='getto_s9',tinta=(.72,.84,.92)); J=Getto9(ag,n=14,q=26); J2=[Getto9(ag,n=10,q=22) for _ in range(5)]; G=schizzi9(18); P=[(0,(10.5,109,28.5,58)),(10,(6.,105.,28.5,99)),(44,(6.,105.4,28.5,110))]; H=Man19('left',nuda=True); R_=Pugno9('right',nuda=True)
    pose=lambda q: tra19(q[0],q[1],q[2])@rot19((0,0,1),q[3])@tra19(0,-32.9,0); M1=pose(P[1][1]); F=v9(.60,-.12,.79); R_.presa((M1@v9(0,15.5,0,1))[:3],(M1@v9(0,1,0,0))[:3],4.3,F); Tl=np.linalg.inv(M1)@R_.T; R_.T=Tl; gH=v9(-5,8,12,8, -1,9,13,9, 4,11,15,10, 9,13,17,11, 12,8,0,10,10); TH=palmo19(H,(.92,-.22,-.05),(-.15,-.82,-.50),v9(1.5,95.4,27.5)); goH=v9(-39,103,44);
    PD,_,_,_=H.punti(gH,TH); FO=[(*(PD[k]-v9(0,.55,0)),fo) for k,fo in (('i',75.),('m',74.),('p',76.),('t',76.5))]+[(.6,90.9,31.3,76.)]
    def anim(f):
        i=f/1.25; q=strada9(P,i); M=pose(q); B[0].matrix_world=nel19(M); bo=(M@v9(0,32.9,0,1))[:3]; lev=bo[1]+1.0-2.0*va(i,14,44); AB.posa(M,min(lev,(M@v9(0,24.,0,1))[1]+6.*(1-va(i,0,8)))); R_.segue(M,(M@v9(0,15.5,0,1))[:3]+F*32.); H.posa(gH,TH@tra19(0,0,0),goH); k=va(i,8.6,10.6)
        J.posa(bo+v9(.1,-.5,0),96.9,va(i,8.6,10.4),0.,i,v0=(-20.,-24.),r0=.95,largo=1.); schizzi9_posa(G,i,(bo[0]-2.2,97.1,28.5),.8*k,2.6,2.6)
        for j,(g_,(x,y,z,fo)) in enumerate(zip(J2,FO)): g_.posa(v9(x,y,z),fo,va(i,10.+j*.6,13.+j*.6),0.,i+j*7,v0=(2.*(x-1)/8.,-8.),r0=.34+.10*(j%3),largo=1.)
    return dict(n=56,anim=anim,camp=8,lastra=48,mobili=B[:2]+R_.O+H.O+[J.o]+[g_.o for g_ in J2]+G,mar=.02,fuori_no=('mano','bottiglia6','acqua'))
# ---------- il rubinetto della cassetta: la mano nuda gira il cacciavite. Stessi tempi di f02_arresto: 0-41 si chiude, all'indietro si apre ----------
@ripresa
def f04_arresto():
    D=altra19('F01'); Z,_=D['bagno_wc'](((74,88,62),(58.5,73,3),62,7,(58,72,5)),coperchio=True,pulsante=True); A_,c=attrezzo('cacciavite_taglio'); R_=Pugno9('right',nuda=True); F=v9(.42,-.42,.80); R_.presa(v9(0,14.6,0),(0,-1.,0),1.05,(.30,.85,.42)); T0=R_.T
    def anim(f):
        e=sm(fra(f,2,14)); g=sm(fra(f,16,34)); u=sm(fra(f,38,48)); d=5.7+(1-e)*24+u*24; p=v9(58+(1-e)*7+u*9,72-(1-e)*9-u*9,d); M=tra19(*p)@rot19((1,0,0),90)@rot19((0,1,0),90*g); c.matrix_basis=W0@Matrix(M.tolist()); Z.muovi('arresto_wc.comando',giri=-.25*g); R_.segue(tra19(*p)@rot19((1,0,0),90)@rot19((0,1,0),90*g-45),p+v9(0,0,14.6)+F*32.)
    return dict(n=52,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('arresto_wc.comando')+R_.O,mar=.03,fuori_no=('mano','a.cacciavite_taglio'))
# ---------- gli attrezzi in fila: due secchi (rosso: acqua sporca; blu: acqua pulita) e due bottiglie di acqua pulita ----------
def bottiglie_fila9(): bottiglia9(-5.2,0.); bottiglia9(5.2,1.5)
fila_attrezzi('f04_attrezzi',[('guanti',guanti_fila4,dict(dritto=True)),('occhiali',occhiali_fila4,dict(dritto=True,tilt=17)),('straccio',stracci_fila4,dict(dritto=True)),('sacco',sacco_fila4,dict(dritto=True)),('brocca',brocca_fila4),('secchio',lambda: secchio(ROSSO9),dict(dritto=True)),('secchio2',lambda: secchio(BLU9),dict(dritto=True)),('bottiglia6',bottiglie_fila9,dict(dritto=True)),'cacciavite_taglio',('ventosa_wc',ventosa_fila4,dict(gira=0)),('sonda',sonda_fila4,dict(dritto=True))])
