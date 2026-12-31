

if 'Mano9' not in globals(): exec(compile(open('/home/claude/corso/lezioni/E01/nuove9.py').read(),'nuove9.py','exec'),globals())
if 'Specchio' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/acque.py').read(),'acque.py','exec'),globals())
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
# ---------- gli attrezzi in fila ----------
def gomma_fila18(): o=anello_g('gomma_nuova_m'); o.scale=(1.25,)*3
def detersivo18_cm(D,e):
    ve=mat('deters18',c=(.045,.33,.075),r=.22,coat=.4)[0]; bi=mat('deters_b18',c=(.82,.82,.80),r=.35)[0]; gi=mat('deters_g18',c=(.86,.66,.05),r=.4)[0]; B=[(0,3.1,2.0,2.7),(.35,3.55,2.35,2.7),(2.5,3.7,2.5,2.7),(6.5,3.55,2.4,2.7),(10.5,3.05,2.1,2.7),(13.5,3.35,2.25,2.7),(16.5,3.35,2.2,2.6),(18.6,2.5,1.85,2.3),(19.6,1.45,1.4,2),(20.2,1.3,1.3,2)]
    corpo_cm('detersivo',B,ve,'detersivo',64,40,e); lar=lambda y,k: float(np.interp(y,[b[0] for b in B],[b[k] for b in B])); [corpo_cm('detersivo',[(y,lar(y,1)+sp,lar(y,2)+sp,2.7) for y in np.linspace(a,b,9)],m,'detersivo',64,40,e) for a,b,m,sp in ((2.2,9.4,bi,.035),(3.0,4.2,gi,.055),(7.6,8.4,gi,.055))]
    corpo_cm('detersivo',[(20.1,1.55,1.55,2),(21.9,1.5,1.5,2),(22.3,1.0,1.0,2),(22.6,.62,.62,2),(24.4,.50,.50,2),(24.8,.36,.36,2)],bi,'detersivo',48,40,e)
fila_attrezzi('e05_attrezzi',['guanti','occhiali','bacinella','cacciavite_taglio','torcia','straccio',('detersivo',_in_piedi_fila(detersivo18_cm),dict(dritto=True)),'carta',('gomma_nuova_m',gomma_fila18,dict(dritto=True))])
@ripresa
def e05_versa():
    for q in ('nuove10.py','piletta_vera.py'): exec(compile(open('/home/claude/corso/lezioni/E10/'+q).read(),q,'exec'),globals())
    S=casa10(C10C,doccia=False,sotto=False); S.P['griglia'].hide_render=True; w=S.P['acqua']; Mw=w.matrix_world.copy(); y0=YB+.38; A_,c=attrezzo('brocca'); g,pg=getto10(S.D,XP+.3,-1.5,9.5,-9.,.85); T=acqua_tubo(S.D,.55); T=[q for q in (T if isinstance(T,(list,tuple)) else [T]) if hasattr(q,'hide_render')]
    def anim(f):
        a=sm(fra(f,3,18)); r=sm(fra(f,18,28)); s=sm(fra(f,66,76)); v=sm(fra(f,76,90)); k=fra1(f,30,60); on=26<f<72; w.matrix_world=Matrix.Translation(v3(0,y0,0))@Matrix.Diagonal((1,1,max(.02,k),1))@Matrix.Translation(-v3(0,y0,0))@Mw; w.hide_render=k<.02; [setattr(q,'hide_render',not 52<f<82) for q in T]
        c.matrix_basis=W0@Matrix.Translation((XP-.5-32*(1-a)-34*v,10.2+16*(1-a)+20*v,-1.5))@Matrix.Rotation(math.radians(44-80*r*(1-s)),4,'Z'); g.hide_render=not on
        if on: pg(f)
    return dict(n=98,anim=anim,camp=10,lastra=80,mobili=A_.oggetti('a.brocca')+[g,w]+T,mar=.02)
# ---------- la stanza con il sifone vero (bagno_e01 lo mette da solo: nuove9.py della E01) e il buco vero nel muro. Le misure del buco e della gomma sono quelle del muro tagliato (nuove5.py): così da fuori e da dentro è lo stesso pezzo ----------
YA18=53.
PZ18=(*SIF,'sifone.tubo','sifone.ghiera_tubo','sifone.rosone')
PASSO18,GIRI18,GIU18=.23,6.,1.7
IN18=lambda z=0.,g=0.: Matrix.Translation((0,YA18,z))@gx9(g,'Z')@gx9(-90,'X')
def buco18(Z):
    Z.mostra('bocca_lavabo',False); Z.mostra('scarico_lavabo',False); bu=mat('buio18',c=(.006,.006,.006),r=1.)[0]
    for o in [q for q in Z.oggetti('muro') if q.type=='MESH']:
        ms=[x.material for x in o.material_slots]; t=torn9('t',[(0,-3),(2.94,-3),(2.94,40.),(0,40.)],bu); posa9(t,IN18()); bpy.context.view_layer.update(); G9['scava'](o,[t]); me=o.data; me.materials.clear(); [me.materials.append(m) for m in ms]; [setattr(x,'link','DATA') for x in o.material_slots]; me.polygons.foreach_set('material_index',[0]*len(me.polygons)); [me.attributes.remove(a) for a in list(me.attributes) if 'normal' in a.name and not a.is_required]; me.polygons.foreach_set('use_smooth',[False]*len(me.polygons)); me.update()
    gr=mat('pp_g18',c=(.36,.38,.40),r=.40)[0]; B=[torn9('scarico_lavabo',[(2.62,-.05),(2.70,-.12),(2.86,-.12),(2.93,-.05),(2.93,5.2),(2.05,6.1),(2.05,34.),(1.80,34.),(1.80,5.75),(2.62,4.9)],gr),torn9('scarico_lavabo',[(0,33.),(1.9,33.),(1.9,33.2),(0,33.2)],bu)]; posa9(B,IN18()); return B
PG18=[(1.60,0),(1.74,.22),(1.64,.55),(1.74,.85),(1.64,1.15),(1.74,1.45),(1.64,1.75),(1.80,2.05),(2.58,2.1),(2.60,1.8),(2.48,1.6),(2.48,.35),(2.60,.02),(3.05,.0),(3.05,-.30),(2.96,-.36),(2.05,-.36),(1.70,-.22)]
class Gomma18:
    def __init__(s,vecchia=True,n=200):
        if vecchia: a=anello_g('x',True); m=a.data.materials[0]; bpy.data.objects.remove(a)
        else: m=mat('gomma_n18',c=(.022,.022,.024),r=.40)[0]
        nome='gomma_vecchia_m' if vecchia else 'gomma_nuova_m'; s.n,s.k=n,len(PG18); A=2*math.pi*np.arange(n)/n; k=.985 if vecchia else 1.; R=np.array([[r*(k if j<8 else 1.) for j,(r,w) in enumerate(PG18)]]*n); W=np.array([[w for r,w in PG18]]*n); s.A=np.repeat(A[:,None],s.k,1)
        if vecchia:
            R=R*(1-.020*np.maximum(0,np.sin(3*A+1))[:,None]*(R>2.7)); W=W+.05*np.sin(2*A+.6)[:,None]*(W<.1)
            for g,w in ((2.15,.030),(-.55,.022),(.62,.012)): d=(A-g+math.pi)%(2*math.pi)-math.pi; q=np.exp(-(d/w)**4)[:,None]; W=np.where(W<.1,W+q*(.55-W),W); R=np.where((W<.6)&(R>1.9),R-.55*q*(R>2.7),R)
        s.R,s.W=R,W; q=s.k; F=[(i*q+j,i*q+(j+1)%q,((i+1)%n)*q+(j+1)%q,((i+1)%n)*q+j) for i in range(n) for j in range(q)]; s.o=oggetto(nome,[(0,0,0)]*(n*q),F,m); s.o['nome']=nome; s.posa()
        bm=bmesh.new(); bm.from_mesh(s.o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(e,'smooth',e.calc_face_angle(0)<.75) for e in bm.edges]; bm.to_mesh(s.o.data); bm.free()
    def posa(s,leva=0.,fuori=0.,pende=0.,dove=90.,su=(0,0,0),asse=(1,0,0),libera=0.,giro=0.,largo=.62):
        d=(s.A-math.radians(dove)+math.pi)%(2*math.pi)-math.pi; b=np.exp(-(d/largo)**2); r=s.R-leva*b*.95*np.clip((s.R-.6)/1.4,.6,1.); r=r+leva*.10*(1-b); w=s.W-leva*b*(.95+.25*np.clip(s.W,0,2)); a=s.A+math.radians(giro); X,Y,Z_=r*np.cos(a),r*np.sin(a),-w
        P=np.stack([X,Y,Z_],-1).reshape(-1,3); Rm=np.array(Matrix.Rotation(math.radians(pende),3,Vector(asse).normalized())); c=np.array([0,0,-1.]); P=(P-c)@Rm.T+c; P[:,2]+=fuori+.05
        if libera<1:
            q=np.hypot(P[:,0],P[:,1]); dentro=P[:,2]<-.02; k=np.where(dentro&(q>2.60),2.60/np.maximum(q,1e-6),1.); P[:,0]*=k; P[:,1]*=k
        P+=np.array([0,YA18,0])+np.array(su,float); s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); return P.reshape(s.n,s.k,3)
C18=eval(_os.environ.get('CAM18','((62,37,78),(0,55.4,14),51,9,(0,54,16))'))
def ghiera18(g):
    return min(g,GIRI18)*PASSO18
RU18=('arresto_c.comando','arresto_f.comando')
def chiusi18(Z,si=True): [Z.muovi(k,giri=-.25 if si else 0.) for k in RU18]; return Z
class Carta18:
    def __init__(s,R=2.86,L=15.,H=8.8): s.f=Fascia(R=R,L=L,H=H); s.o=s.f.o
    def posa(s,M,avvolta,giro=0.,R=None): s.f.R=R or s.f.R; s.o.matrix_world=Matrix.Identity(4); s.f.posa((0,0,0),avvolta,giro); s.o.matrix_world=W0@M@W9i
MI18=lambda a,b,k: (lambda p,q: Matrix.Translation(p[0].lerp(q[0],k))@p[1].slerp(q[1],k).to_matrix().to_4x4())(a.decompose(),b.decompose())
@ripresa
def e05_smonta():
    Z=bagno_e02(C18); buco18(Z); G=Gomma18(True); C_=Carta18(); L=Mano9('left'); D=Mano9('right'); D.pmin=.8; U=(0,1,0); N=(0,0,1); an=lambda g: ang9(g,'y'); pr=(0,46.4,26); gl=(-30,26,62); gt=(58,44,6); yt=59.3; ra=2.74; a1,a2=-126,-76; fu=(54,46,20); fg=(100,34,30)
    KL=[P9(32.6,(-40,34,44),U,an(170),3.62,.3,(-80,14,70)),P9(33.6,pr,U,an(155),3.62,.4,gl,via=1.),P9(34,pr,U,an(150),3.62,1.,gl),P9(94,pr,U,an(150),3.62,1.,gl)]
    KD=[P9(34,(0,yt,26),U,an(a1),ra,1.,gt),P9(35,(0,yt,26),U,an(a1),ra,1.,gt),P9(41,(0,yt,26),U,an(a2),ra,1.,gt),P9(41.8,(0,yt,26),U,an(a2),ra,.45,gt,via=.4),P9(44.6,(0,yt,26),U,an(a1),ra,.45,gt,via=.4),P9(45.6,(0,yt,26),U,an(a1),ra,1.,gt),P9(52,(0,yt,26),U,an(a2),ra,1.,gt),P9(57,(0,yt,26),U,an(a2),ra,1.,gt)]
    KE=[P9(57.2,(0,yt,26),U,an(a1),ra,1.,gt),P9(58.5,(0,yt,26),U,an(a1),ra,1.,gt),P9(63,(0,yt,26),U,an(a2),ra,1.,gt),P9(64.6,(0,yt,26),U,an(a2),ra,1.,gt),P9(65.4,(0,yt,26),U,an(a2),ra,.4,gt,via=.8),P9(70,fu,U,an(-30),ra,.3,fg)]
    KT=[P9(70,(40,20,34),N,ang9(46),1.62,.3,(76,-27,51)),P9(74,(0,YA18,12.5),N,ang9(46),1.62,.35,(36,6,29),(4,-3,3),via=.6),P9(75.4,(0,YA18,12.5),N,ang9(46),1.62,1.,(36,6,29)),P9(94,(0,YA18,12.5),N,ang9(46),1.62,1.,(36,6,29))]

    M1=Matrix.Translation((0,60.3,26)); M2=Matrix.Translation((0,YA18,5.8))@gx9(90,'X'); M0=Matrix.Translation((44,51,24)); M3=Matrix.Translation((25,47,36))@gx9(34,'Y')@gx9(-24,'X'); vc=-60; zt=10.6
    KC=[P9(0,(44,50,24),U,an(vc),3.0,.4,(100,40,30),via=1.),P9(5,(0,yt+.3,26),U,an(vc),3.0,.4,gt,via=1.2),P9(7,(0,yt+.3,26),U,an(vc),3.0,1.,gt),P9(10.5,(0,yt+.3,26),U,an(vc-34),3.0,1.,gt),P9(14,(0,yt+.3,26),U,an(vc),3.0,1.,gt),P9(15.5,(0,yt+.3,26),U,an(vc),3.0,.4,gt,via=1.2),
        P9(19.8,(0,YA18,zt),N,ang9(48),1.80,.4,(50,35,40),(26,-4,13),via=1.2),P9(21,(0,YA18,zt),N,ang9(48),1.80,1.,(50,35,40)),P9(23.5,(0,YA18,zt),N,ang9(78),1.80,1.,(50,35,40)),P9(26,(0,YA18,zt),N,ang9(48),1.80,1.,(50,35,40)),P9(27.2,(0,YA18,zt),N,ang9(48),1.80,.10,(50,35,40),via=1.9),P9(31.5,(30.5,47.5,37.5),N,ang9(51),1.80,.4,(81,29.5,65),(9,3,3),via=.3)]
    def carta(i):
        h=lambda a,b: sm(fra(i,a,b))
        if i<=15.6: k=h(0,5); return MI18(M0,M1,k),.16+.66*h(5,7)-.66*h(14,15.5),90-vc-180+34*(h(7,10.5)-h(10.5,14)),2.88
        k=h(15.6,19.8); q=h(27.2,31.5); return (Matrix.Translation(Vector((26,-4,13))*math.sin(math.pi*k))@MI18(M1,M2,k) if q<=0 else Matrix.Translation(Vector((9,-5,3))*math.sin(math.pi*q))@MI18(M2,M3,q)),.16+.66*h(19.8,21)-.66*h(26,27.2),mix(90-vc-180,42,k)-30*(h(21,23.5)-h(23.5,26)),1.68
    def anim(f):
        i=f/1.25; pa=(a2-a1)/360.; g=pa*(sm(fra(i,35,41))+sm(fra(i,45.6,52))) if i<57.1 else GIRI18-pa*(1-sm(fra(i,58.5,63))); q=ghiera18(g); giu=q+(GIU18-GIRI18*PASSO18)*sm(fra(i,63.2,65.4)) if i>57.1 else q; av=9.*sm(fra(i,77,90))
        chiusi18(Z,i>32.6)
        for k in PZ18: Z.muovi(k,su=(0,-giu if k=='sifone.ghiera_alta' else 0,av),giri=g if k=='sifone.ghiera_alta' else 0.)
        mossa9(L,i,KL,piu=(0,0,av)); [setattr(o,'hide_render',bool(i<32.7)) for o in L.O]; C_.o.hide_render=bool(i>32.5 or i<.05)
        if i<=32.5: M_,w_,g_,r_=carta(i); C_.posa(M_,w_,g_,r_); D.pz=-.9 if i<=15.6 else -2.2; mossa9(D,i,KC)
        elif i<57.1: D.pz=-.9; mossa9(D,i,KD,piu=(0,-giu,0))
        elif i<=69.5: D.pz=-.9; mossa9(D,i,KE,piu=(0,-giu if i<66 else -GIU18,0))
        else: D.pz=-2.2; mossa9(D,i,KT,piu=(0,0,av if i>75 else 0))
        [setattr(o,'hide_render',bool(i<.05 or 32.5<i<33.9 or 69.4<i<70.1)) for o in D.O]
    return dict(n=118.75,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*PZ18)+Z.oggetti(*RU18)+[C_.o]+L.O+D.O,mar=.03,fuori_no=('mano','carta')+tuple(PZ18))
def lon5(p,off,s,S=1.1):
    if s<=1e-4: return 0.
    c=bpy.context.scene.camera; M=(c.matrix_world if c.matrix_world.translation.length>1e-6 else c.matrix_basis).inverted(); k=c.data.lens/36.; off=Vector(off); PP=[Vector(q) for q in (p if isinstance(p,list) else [p])]
    def pr(p,v): q=M@v3(*(p+off*v)); return None if q[2]>-.05 else Vector((q[0]/-q[2]*k,q[1]/-q[2]*k,0))
    A=[pr(p,0.) for p in PP]; lo,hi=0.,6.
    for _ in range(26): m=(lo+hi)/2; Q=[pr(p,m) for p in PP]; lo,hi=(m,hi) if all(q is not None and a is not None and (q-a).length<s*S for q,a in zip(Q,A)) else (lo,m)
    return lo
# ---------- la gomma vecchia esce dal muro, il bordo si pulisce, lo straccio chiude il buco ----------
CG18=eval(_os.environ.get('CAMG18','((15,56,43),(1.0,51.0,3),57,14,(0,53,1))'))
FI18=math.radians(-70); RV18=Vector((math.cos(FI18),math.sin(FI18),0)); TV18=Vector((-math.sin(FI18),math.cos(FI18),0)); NV18=Vector((0,0,1)); AV18=Vector((0,YA18,0)); IF18=lambda G: int(round((FI18%(2*math.pi))/(2*math.pi)*G.n))%G.n
def lama18(G,te,s,o=0.):
    a=math.radians(te); dd=RV18*math.sin(a)+NV18*math.cos(a); rq=2.60-.07/math.cos(a)+o; p=AV18+RV18*rq+NV18*.12-dd*s; f=IF18(G); L=0.
    for L in np.arange(0,1.7,.01):
        r,w=G.R[f,8:15],G.W[f,8:15]; r1=r-L*.95*np.clip((r-.6)/1.4,.6,1.); z1=.05-w+L*(.95+.25*np.clip(w,0,2))
        if not ((z1>=p.z-.02)&(r1>rq+(z1-.12)*math.tan(a)-.07/math.cos(a))).any(): break
    return p,dd,float(L)
def resti18():
    rg=np.random.default_rng(18); m=mat('gomma_r18',c=(.030,.028,.026),r=.85)[0]; O=[]
    for a,z,l,h in ((18,-.5,.34,.16),(62,.02,.26,.13),(104,-1.1,.42,.17),(150,-.2,.30,.15),(205,-.8,.38,.18),(248,.03,.24,.12),(296,-1.3,.36,.16),(336,-.3,.30,.15)):
        n,k=18,9; V=[]; F=[]
        for i in range(k):
            for j in range(n): t=math.pi*i/(k-1); q=2*math.pi*j/n; b=1+.35*rg.normal()*math.sin(t)*.5; x,y,w=l*b*math.sin(t)*math.cos(q),l*.8*b*math.sin(t)*math.sin(q),h*math.cos(t); r=2.66-max(-.05,w); A=math.radians(a)+x/2.6; V.append(tuple(v3(r*math.cos(A),YA18+r*math.sin(A),z+y)))
        F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]; o=oggetto('resti5',V,F,m,True); o['nome']='resti5'; O.append((o,a))
    return O
def curva18(P,n):
    P=np.array([list(p) for p in P],float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); t=np.linspace(0,1,24,endpoint=False)[:,None]; L=[]
    for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]): L.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    L=np.vstack(L+[P[-1:]]); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; k=np.linspace(0,u[-1],n); return np.stack([np.interp(k,u,L[:,j]) for j in range(3)],1),k,[u[24*j] for j in range(len(P))]
class Straccio18:
    def __init__(s,na=150,nu=110):
        A_,c=attrezzo('straccio'); q=[o for o in A_.oggetti('a.straccio') if o.type=='MESH'][0]; m=q.material_slots[0].material; [bpy.data.objects.remove(o) for o in A_.oggetti('a.straccio')]; s.na,s.nu=na,nu; s.a=2*math.pi*np.arange(na)[None]/na
        F=[(i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j) for i in range(nu-1) for j in range(na)]+[tuple((nu-1)*na+j for j in range(na))]; s.o=oggetto('straccio',[(0,0,0)]*(na*nu),F,m,True); s.o['nome']='straccio'
    def posa(s,P,stretto=1.,pieno=0.):
        C,u,up=curva18(P,s.nu); up=up[2]; a=s.a; u=u[:,None]; S_=lambda x: (lambda q: q*q*(3-2*q))(np.clip(x,0,1)); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; X=np.zeros_like(C); x=np.array([1.,0,0]); x-=T[0]*(x@T[0])
        for i in range(s.nu): x=x-T[i]*(x@T[i]); x/=np.linalg.norm(x); X[i]=x
        Y=np.cross(T,X); w=np.clip(u/1.25,0,1); r=1.45*np.sqrt(1-(1-w)**2)-(.12+.44*stretto)*np.exp(-((u-up)/1.05)**2)*S_(u/1.2); co=u-up; rx=r+1.05*S_((co-.4)/5); ry=r*(1-.86*S_((co-.3)/4.2))
        f=.5*np.cos(5*a+.7+.5*u)+.35*np.cos(8*a+2.1-.6*u)+.3*np.cos(11*a+4+.9*u)+.25*np.cos(3*a+1+.3*u); am=(.05+.10*S_(u/1.5)+.05*S_(co/2))*S_(u/.8); x_=(rx+am*f)*np.cos(a); y_=(ry+am*f*(1-.6*S_(co/4)))*np.sin(a)+S_((co-.8)/3.2)*(.34*np.cos(2.2*x_+.55*u+1)+.17*np.cos(4.3*x_-.5*u)); Q=C[:,None]+x_[...,None]*X[:,None]+y_[...,None]*Y[:,None]
        z=Q[...,2]; dx,dy=Q[...,0],Q[...,1]-YA18; rr=np.hypot(dx,dy)+1e-6; g=S_((.50-z)/.65); bo=2.52+.05*f; pie=np.clip(bo*np.sqrt(np.clip(1-np.clip((-z-3.0)/1.45,0,1)**2,0,1)),.0,9); nr=np.minimum(rr,bo); nr=nr+np.maximum(0,pie-nr)*pieno*S_(u/1.3); k=1+(nr/rr-1)*g; Q[...,0]=dx*k; Q[...,1]=YA18+dy*k; fuo=(rr>2.6)&(u>2.5); Q[...,2]=np.where(fuo,np.maximum(z,.12),z)
        s.o.data.vertices.foreach_set('co',(np.stack([Q[...,0],-Q[...,2],Q[...,1]],-1).reshape(-1,3)*K).astype(np.float32).ravel()); s.o.data.update()
def tenuto18(p,d):
    p,d=Vector(p),Vector(d).normalized(); g=Vector((0,-1,0)); return [p,p+d*1.7,p+d*3.4,p+d*4.7+TV18*1.5,p+d*5.0+TV18*3.4+g*1.7,p+d*4.9+TV18*3.9+g*5.2]
FERMO18=[Vector(x) for x in ((0,YA18,-4.4),(0,YA18,-2.3),(0,YA18-.05,-.2),(.25,YA18-.8,1.25),(.55,YA18-3.4,1.5),(.75,YA18-6.7,1.15))]
mescola18=lambda A,B,k: [x.lerp(y,k) for x,y in zip(A,B)]
@ripresa
def e05_gomma():
    Z=chiusi18(bagno_e02(CG18)); Z.mostra('sifone.acqua',False); [Z.mostra(k,False) for k in PZ18]; buco18(Z); torcia_luce((-15,56,52),(0,53,0),16); G=Gomma18(True); RE=resti18(); A_,ca=attrezzo('cacciavite_taglio'); OC=A_.oggetti('a.cacciavite_taglio'); S=Straccio18(); D=Mano9('right'); f_=IF18(G); axp=Vector((math.sin(FI18),-math.cos(FI18),0)); h=lambda i,a,b: sm(fra(i,a,b))
    PO18=[AV18+NV18*3.5,AV18+Vector((-3,-6,10))]
    TE=[(7.5,24),(11.5,24),(15,44),(17,33),(22,57)]; SE=[(7.5,-.35),(8.6,0.),(9.6,0.),(11.5,.75),(15,.98),(17,1.22),(22,1.38)]; OE=[(8.6,.52),(9.8,0.)]; LE=[(8.6,0.),(9.6,.10),(11.5,.34),(15,.74),(17,.68),(22,1.12)]; PIZ=dict(r=.70,indice=(40,0,34,14),medio=(28,0,34,16),zb=.5); PI2=dict(r=.86,indice=(40,0,34,14),medio=(45,0,40,18),zb=.5); d5=(NV18*.97+RV18*.24).normalized(); v5=NV18*math.cos(math.radians(54))+RV18*math.sin(math.radians(54)); via5=Vector((15,-22,22))
    def su(T,i): return next((a[1]+(b[1]-a[1])*h(i,a[0],b[0]) for a,b in zip(T,T[1:]) if a[0]<=i<=b[0]),T[0][1] if i<T[0][0] else T[-1][1])
    Lm=1.12; LR=.84; fo1=Vector((.85,-.28,.45)); dc=(Vector((.45,-.62,.64))).normalized()
    def cacciavite(i):
        p,dd,L=lama18(G,su(TE,i),su(SE,i),su(OE,i)); L=max(L,su(LE,i)) if 7.5<i<=22.3 else 0.; v=40*lon5(p,(dd*.75+dc*.45)*40,1-h(i,.3,7.5) if i<15 else h(i,22.6,28.2),1.0); return p+(dd*.75+dc*.45)*v+dd*1.4*h(i,22.3,22.9),dd,(L if i<=22.3 else mix(Lm,LR,h(i,22.3,23.6)))
    def pulisce(i):
        a=math.radians(100-540*fra(i,54.4,68.4)); e=h(i,52.2,54.)*(1-h(i,68.9,70.2)); ro=1.05*h(i,53.6,54.8)*(1-h(i,68.4,69.4)); return AV18+Vector((ro*math.cos(a),ro*math.sin(a),mix(3.5,-1.5+.4*h(i,62,65),e)))+via5*lon5(PO18,via5,1-h(i,48.1,53.4) if i<60 else h(i,69.4,74.),1.25)
    def anim(f):
        i=f/1.25; tolto=i>47.9

        p,dd,L=cacciavite(i); on=.4<i<28.1; [setattr(o,'hide_render',not on) for o in OC]
        if on: xx=TV18; zz=xx.cross(dd); ca.matrix_basis=W0@Matrix.Translation(p)@Matrix((xx,dd,zz)).transposed().to_4x4()
        k1,k2,k3=h(i,33.,37.2),h(i,36.8,41),h(i,42.4,47.9); pe=15*k1+7*k2-10*k3; fu=.45*k1+2.15*k2; via=RV18*(1.6*h(i,40.2,42.5))+Vector((14,-22,24))*lon5(AV18+NV18*3.,(14,-22,24),k3,1.25)
        for o in (G.o,): o.hide_render=tolto
        P=None if tolto else G.posa(leva=L,dove=math.degrees(FI18),fuori=fu,pende=pe,asse=axp,su=tuple(via+NV18*1.6*h(i,40.2,42.5)),libera=0. if i<40.6 else 1.,largo=mix(.62,.95,h(i,31.8,33.2)))
        for o,a in RE: o.hide_render=bool(i>pas[a] or (i>47.9 and a in (62,248)))

        D.pizzico=D.preme=None; vis=True
        if i<=28.1: c=p+dd*14.2; D.pz=None; D.pmin=0.; F_=-(fo1-dd*fo1.dot(dd)).normalized(); D.piega_braccio=tuple(d9(fo1.normalized())); D.presa(v3(*c),d9(-dd),d9(-((-dd).cross(F_))),1.08,1.); allunga9(D); vis=i>.4
        elif i<=47.9:
            D.pizzico=PIZ; q=P[f_]; R_=Matrix.Rotation(math.radians(pe*.4),3,axp); as_,ve=R_@TV18,R_@(NV18*math.cos(math.radians(30))+RV18*math.sin(math.radians(30))); c=(Vector(q[17])+Vector(q[12]))/2+R_@NV18*.22; c=c+Vector((15,-22,22))*lon5(c,(15,-22,22),1-h(i,28.,32.6),1.25)+NV18*2.0*(1-h(i,31.9,33.2)); D.piega_braccio=tuple(d9(Vector((.42,-.82,.40)).normalized())); D.presa(v3(*c),d9(as_),d9(ve),0.,.35+.65*h(i,31.8,33.)); allunga9(D); vis=28.1<i<47.9
        else:
            D.pizzico=PI2; st=1.
            if i<=74: p_=pulisce(i); S.posa(tenuto18(p_,d5)); c=p_+d5*3.4; vis=48.2<i<73.9
            else:
                p_=AV18+NV18*mix(3.5,-1.9,h(i,78.,80.6))+via5*lon5(PO18,via5,1-h(i,74.1,79.),1.25); k=h(i,82.4,85.); H_=tenuto18(p_,d5); F_=[*FERMO18[:3],*[x+(FERMO18[2]-(AV18+d5*1.0))*.9 for x in tenuto18(AV18-NV18*1.9,d5)[3:]]]; Q=mescola18(H_,F_,k); Q=mescola18(Q,FERMO18,h(i,85.6,89.)); S.posa(Q,1-.8*h(i,80.4,81.2),h(i,78.5,85.))
                c=p_+d5*(3.4+1.9*h(i,80.6,82.2)-1.9*k); st=1-.55*h(i,80.3,80.8)+.55*h(i,81.9,82.5)-.55*h(i,85.2,86); c=c+NV18*4.5*h(i,85.4,87.6)+via5*lon5(PO18,via5,h(i,86.4,93.8),1.25); vis=74.2<i<93.7
            D.piega_braccio=tuple(d9(Vector((.40,-.78,.48)).normalized())); D.presa(v3(*c),d9(TV18),d9(v5),0.,st); allunga9(D)
        S.o.hide_render=not (48.2<i<73.9 or i>74.2); [setattr(o,'hide_render',not vis) for o in D.O]
    pas={a: next((x for x in np.arange(54.4,68.5,.1) if (100-540*fra(x,54.4,68.4)-a)%360<14 and x>55.),68.3) for o,a in RE}
    return dict(n=118.75,anim=anim,camp=8,lastra=48,mobili=[G.o,S.o]+[o for o,_ in RE]+OC+D.O,mar=.03,fuori_no=('mano','straccio','cacciavite_taglio','gomma_vecchia_m'))
# ---------- il sifone pieno si vuota nella bacinella ----------
CV18=eval(_os.environ.get('CAMV18','((14,50,128),(-1,31.,24),40,9,(0,34,26))'))
@ripresa
def e05_vuota():
    Z=chiusi18(bagno_e02(CV18)); m=acqua(sporca=.22,nome='acqua_v',tinta=(.62,.60,.50)); W_=Cascata((3,13,26),r=.72,y=1.0,v=(8,-40,0),m=m,bocca=(2.3,.9),verso=(0,0,1),seme=5,rompe=.8,sparge=3.); ba=[o for o in Z.oggetti('bacinella') if o.type=='MESH' and not o.hide_render and o.get('nome')!='bacinella.acqua']; pz=Specchio(ba,0,24,.66,4.4,m,nome='acqua'); L=Mano9('left'); D=Mano9('right'); D.pz=-2.2; h=lambda i,a,b: sm(fra(i,a,b)); giu=Matrix.Translation((0,-50,-26)); RY=gx9(-90,'Y'); ES=Vector((30.4,3.,0))
    def posto(i):
        ta=38*h(i,3,13)+58*h(i,13,29)+10*h(i,29,35); k=h(i,3,14); R_=gx9(-ta,'Z'); E=Vector((15.0,40.5,26)).lerp(Vector((3.2,13.4,26)),k); C=E-(R_.to_3x3()@ES); return Matrix.Translation(C)@R_@RY@giu,E,ta
    port=lambda te: float(min(1.,max(0.,te/.22))*min(1.,max(0.,(1.75-te)/.8)))
    def anim(f):
        i=f/1.25; M,E,ta=posto(i); M3=M.to_3x3(); [Z.metti(k,M@Z.MW[k]) for k in PZ18 if k in Z.MW]
        a=math.radians(ta); W_.p=np.array(E+gx9(-ta,'Z').to_3x3()@Vector((-.1,-1.05,0))); W_.v=np.array((38*math.cos(a),-38*math.sin(a)-6,0.)); vy=-W_.v[1]; q=W_.p[1]-1.0; W_.T=(-vy+math.sqrt(vy*vy+2*981*max(.5,q)))/981; t=(i-10.)/12.; W_.posa(t,port); y=.66+.72*h(i,13.5,33); pz.posa(y,f,getto=(float(W_.p[0])+3,24.),forza=.9 if 13<i<31 else .15)
        for H,c0,as0,ve0,r,el in ((L,(0,46.0,26),(0,1,0),(.55,0,.83),3.62,(-.52,-.52,.68)),(D,(0,YA18,13.5),(0,0,1),(.25,.97,0),1.62,(.90,.08,.42))):
            c=M@Vector(c0); H.piega_braccio=tuple(d9(Vector(el).normalized())); H.presa(v3(*c),d9(M3@Vector(as0)),d9(M3@Vector(ve0)),r,1.); allunga9(H)
    return dict(n=56.25,anim=anim,camp=8,lastra=48,mobili=Z.oggetti(*PZ18)+W_.oggetti+[pz.o]+L.O+D.O,mar=.03,fuori_no=('mano',)+tuple(PZ18))
