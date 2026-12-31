


DI=lambda f: f/1.25
def tutto11(): return [o for o in bpy.context.scene.objects if o.type=='MESH' and not o.hide_render]
# ---------- la piletta murata: tutto cemento intorno (in E10 invece c'è il vuoto) ----------
def murata18():
    ma=next(o for o in bpy.context.scene.objects if o.get('nome')=='massetto'); m=ma.data.materials[0]; scava(ma,[torn_s('t',[(0,-4.27),(6.92,-4.27),(6.92,3),(0,3)],m,(XP,0,0))])
    a=torn_s('massetto',[(5.66,YB-.12),(5.98,YB-.12),(5.98,-4.26),(5.66,-4.26)],m,(XP,0,0)); a['nome']='massetto'; scava(a,[bl('t',XP-20,XP+20,-40,20,-.003,40,m,0),tubo_s([(XP+3,YT,0),(XP+9,YT,0)],2.86,.1,m,'t',cavo=False)]); return ma
@ripresa
def e11_murato():
    casa10(C10C,doccia=False,sotto=False,vuoto=False); murata18(); return dict(n=1,anim=lambda f:None,camp=26,lastra=120)
# ---------- gli attrezzi per richiudere ----------
def torcia11(accesa=False):
    e=vuoto_cm('torcia11'); e.matrix_basis=W0.copy(); ne=mat('to_nero',c=(.028,.029,.032),r=.48)[0]; el,n=mat('to_elast',c=(.045,.05,.058),r=.92); g=n('ShaderNodeTexCoord').outputs['Object']; w=n('ShaderNodeTexWave',{'Vector':g,'Scale':5.5,'Distortion':.4}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.5,'Distance':.03}); n.su('Normal',b.outputs[0]); ri=mat('to_riga',c=(.78,.24,.02),r=.85)[0]; cr=mat('to_cromo',c=(.85,.86,.88),m=1.,r=.08)[0]; led,nl=mat('to_led',c=(.95,.92,.70),r=.35); nl.su('Emission Color',(1,.97,.90,1)); nl.su('Emission Strength',30. if accesa else 0.); ar=mat('to_tasto',c=(.80,.20,.015),r=.4)[0]
    t=np.linspace(0,2*math.pi,121)[:-1]; R=lambda q,d: ((8.6+d)*math.cos(q)+.25*math.sin(3*q),(6.9+d)*math.sin(q)+.2*math.cos(2*q)); on=lambda q: .10*math.sin(2*q+.6)+.05*math.sin(5*q)
    def fascia(y0,y1,d0,d1,m,nome):
        V=[]
        for q in t: a,b_=R(q,d0); c,d=R(q,d1); V+=[(a,y0+on(q),b_),(a,y1+on(q),b_),(c,y1+on(q),d),(c,y0+on(q),d)]
        k=len(t); F=[(4*i+j,4*i+(j+1)%4,4*((i+1)%k)+(j+1)%4,4*((i+1)%k)+j) for i in range(k) for j in range(4)]; o=oggetto(nome,V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.set_sharp_from_angle(angle=math.radians(40)); o['nome']='torcia11'; o.parent=e; o.matrix_parent_inverse=Matrix.Identity(4); return o
    fascia(.15,2.75,-.10,.12,el,'to_fascia'); fascia(.62,.86,.10,.16,ri,'to_riga'); fascia(2.04,2.28,.10,.16,ri,'to_riga')
    q=lambda c,d,m,sm,r=None: scatola_cm('to_p',c,d,m,'torcia11',sm,e,r); q((0,1.45,7.15),(5.6,3.3,.7),ne,.3); q((0,1.55,8.6),(4.9,3.5,2.3),ne,.75); q((0,3.42,8.5),(1.5,.35,.9),ar,.15)
    def disco(L,m,z): o=torn_s('to_d',L,m); o.parent=e; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=Matrix.Translation((0,1.55,z)); o.data.transform(Matrix.Scale(1/K,4)); o['nome']='torcia11'; return o
    disco([(1.62,0),(1.62,.42),(1.42,.46),(1.30,.30),(.45,-.35),(0,-.40)],cr,9.72); disco([(0,-.33),(.34,-.33),(.34,-.22),(0,-.20)],led,9.72)
    for x in (-3.0,3.0): q((x,1.45,7.0),(.55,2.9,1.2),ne,.2)
    return e
def piletta11():
    O=pezzi10(mats10()); [bpy.data.objects.remove(z) for k_ in ('piatto','tubo') for z in [*O[k_].children,O.pop(k_)]]
fila_attrezzi('e11_fila',['cazzuola','spatola_dentata',('livella',None,dict(lato='z')),('torcia11',torcia11,dict(dritto=True,gira=20)),('piletta11',piletta11,dict(dritto=True,gira=-28))])
# ---------- al cliente si dice prima ----------
C_TEL=((3.2,37,25.5),(.4,0,-.4),50,9,(0,.8,0))
@ripresa
def e11_cliente():
    d=a_parte18('telefono11','comuni/tavolo.py',funzioni=(('O01/vere.py','con_telefono'),('O01/vere.py','chat'))); T='Due giorni di rumore, e una settimana senza doccia. 1.400 euro, con il muratore.'
    return d['chat'](72,'Signor Piero',((-20,'sx','La macchia è tornata. Che cosa si fa?'),(47,'dx',T),(61,'sx','Va bene. Me lo manda scritto?')),((4,46,T,0),))
# ---------- il tubo bucato ----------
C11B=eval(_ev('CAM11B','((15.5,35,41),(9.2,-6.6,0),50,13,(8,-5,0))'))
@ripresa
def e11_buco():
    O,T=scena10(C11B); spacca10(T); T.metti(np.minimum(aperta10(T,True),T.H)); t=O['tubo']; X0,Z0=8.9,.62; yc=float(yc10(X0)); G=[(X0+a,Z0+b_) for a,b_ in ((-1.25,-.10),(-.95,-.42),(-.62,-.36),(-.30,-.60),(.05,-.48),(.42,-.66),(.70,-.36),(1.08,-.30),(1.30,.05),(.92,.24),(.66,.52),(.20,.44),(-.12,.66),(-.48,.42),(-.86,.46),(-1.02,.16))]; n=len(G)
    def prisma(): V=[tuple(v3(x,y,z)) for y in (yc+.5,yc+3.) for x,z in G]; F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; p=oggetto('t',V,F,O['_D']['pps'],False); bm=bmesh.new(); bm.from_mesh(p.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(p.data); bm.free(); return p
    dn=mat('dentro11',c=(.022,.020,.017),r=.55)[0]; de=tubo_s([(X0-4.5,float(yc10(X0-4.5)),0),(X0+6,float(yc10(X0+6)),0)],1.815,.03,dn,'buco11',cavo=True); de['nome']='buco11'; [scava_m(o,[prisma()]) for o in (t,de)]
    su=lambda x,z: (x,yc+math.sqrt(max(0,2.006**2-z*z))-.010,z); bu=mat('crepa11',c=(.030,.030,.034),r=.8)[0]; bi=mat('rotto11',c=(.66,.68,.70),r=.7)[0]
    for a,(dx,dz),l in ((0,(-1,-.10),2.1),(8,(1,.16),2.6),(5,(.35,-.94),1.1),(12,(-.25,.97),.95)): x,z=G[a]; o=tubo_s([su(x+dx*l*u+.07*math.sin(9*u+a)*u,z+dz*l*u+.07*math.sin(7*u+2*a)*u) for u in np.linspace(-.03,1,10)],.026,.02,bu,'buco11',.10,6,cavo=False); o['nome']='buco11'
    for i0,i1 in ((1,5),(6,9),(10,14)): o=tubo_s([su(x,z) for x,z in G[i0:i1]],.034,.03,bi,'buco11',.05,6,cavo=False); o['nome']='buco11'
    rg=np.random.default_rng(5)
    for i in range(6): x,z=X0+rg.normal(0,1.9),rg.choice([-1,1])*rg.uniform(2.5,3.7); s=oggetto('scheggia11',[tuple(v3(a*q,y,b_*q)) for y in (0,.17) for a,b_,q in ((-.34,-.16,1),(.10,-.24,1),(.36,.05,1),(.02,.20,1))],[(0,1,2,3)[::-1],(4,5,6,7)]+[(j,(j+1)%4,4+(j+1)%4,4+j) for j in range(4)],O['_D']['pps'],False); s.matrix_world=Matrix.Translation(v3(x,float(T.alto(np.array([x]),np.array([z]))[0])+.08,z))@Matrix.Rotation(rg.uniform(0,6),4,'Z')@Matrix.Rotation(rg.uniform(-.4,.4),4,'X'); s['nome']='tubo_scarico'
    return dict(n=1,anim=lambda f:None,camp=22,lastra=96)
# ---------- la prova con il pavimento aperto: la carta sotto il giunto ----------
class Fondo11:
    def __init__(s,O):
        o,X,Z,H,b=O['_M']; s.x0,s.z0,s.r=float(X[0,0]),float(Z[0,0]),float(X[0,1]-X[0,0]); s.H=H.astype(np.float32)
    def _q(s,A,x,z): from scipy.ndimage import map_coordinates; x,z=np.asarray(x,float),np.asarray(z,float); return map_coordinates(A,[((z-s.z0)/s.r).ravel(),((x-s.x0)/s.r).ravel()],order=1,mode='nearest').reshape(x.shape)
    def alto(s,x,z): return s._q(s.H,x,z)
    def telo(s,x,z):
        if not hasattr(s,'T'): G=lambda q,k: cv2.GaussianBlur(q,(0,0),k); d=cv2.dilate(s.H,np.ones((5,5),np.uint8)); s.T=G(np.maximum(G(d,4.2)+.06,cv2.dilate(s.H,np.ones((3,3),np.uint8))+.06),1.7)+.10
        return s._q(s.T,x,z)
class Carta11:
    def __init__(s,F,x0,x1,z0,z1,xm):
        s.F,s.z1,s.xm=F,z1,xm; nx,nz=72,72; s.X,s.Z=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(z0,z1,nz)); I=np.arange(nx*nz).reshape(nz,nx); s.o=oggetto('carta',np.zeros((nx*nz,3)).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m_spac('carta11',(.86,.86,.84),(.93,.93,.92),.95,8.,.5,.01)); s.o['nome']='carta'; q=s.o.modifiers.new('s','SOLIDIFY'); q.thickness=.004; q.offset=0
    def bordo(s,q,su): return float(s.F.telo(np.array([s.xm]),np.array([s.z1+q]))[0])+su
    def posa(s,q,su=0.):
        X,Z=s.X,s.Z; a=np.clip((Z-(s.z1-6.5))/6.5,0,1); H=s.F.telo(X,Z+q)+.05*np.sin(X*1.3+Z*.7)+.04*np.sin(X*.6-Z*1.9)+su*a**1.6*np.exp(-((X-s.xm)/5.2)**2); s.o.data.vertices.foreach_set('co',(np.stack([X,-(Z+q),H],-1)*K).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
def getto11(D,i0,i1,x=XP,z=0.,alto=42.,basso=-8.,r=.62):
    m,n=mat('get11',c=(.82,.90,.92),r=.02,spec=.8); n.su('Alpha',.42); o,posa=getto10({**D,'ge':m},x,z,alto,basso,r)
    def anim(i):
        o.hide_render=not i0<i<i1+4
        if o.hide_render: return
        posa(i*1.25); a,b=alto-(alto-basso)*min(1.,(i-i0)/3.)**1.6,alto-(alto-basso)*max(0.,(i-i1)/4.)**1.6; V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); V[:,2]=np.clip(V[:,2],a*K,b*K); o.data.vertices.foreach_set('co',V.ravel()); o.data.update()
    return o,anim
CG11=eval(_ev('CAM11G','((17.5,34.5,45.5),(5.0,-7,0),44,12,(3.5,-6,0))'))
@ripresa
def e11_carta():
    O=aperto10(CG11); allunga_buca10(O); D=O['_D']; F=Fondo11(O); O['gomma_tubo'].data.materials.clear(); O['gomma_tubo'].data.materials.append(D['go']); x0,x1=1.3,14.3
    for q in list(bpy.context.scene.objects):
        if q.get('nome')=='calcinacci' and x0-1.6<q.location.x/K<x1+1.6 and -8<-q.location.y/K<40: bpy.data.objects.remove(q)
    o_,X_,Z_,H_,b_=O['_M']; T_=F.telo(X_,Z_); g_=lambda a,l: np.clip(a/l,0,1); m_=g_(X_-x0+1.2,1.4)*g_(x1+1.2-X_,1.4)*g_(Z_-3.2,1.6)*g_(9.4-Z_,1.6); H_=H_+m_*np.maximum(0,T_-.36+.12*rumf(X_,Z_,1.5,331)-H_); m2=g_(X_-x0+.9,.5)*g_(x1+.9-X_,.5)*g_(Z_+6.5,.5)*g_(8.4-Z_,.5); H_=H_-m2*np.maximum(0,H_-(T_-.13)); quota10(o_,X_,Z_,H_); O['_M']=(o_,X_,Z_,H_,b_); F.H=H_.astype(np.float32)
    C=Carta11(F,x0,x1,-5.6,7.6,7.6); R_=Man10('right'); go=np.array([22.,44.,46.]); tu,da=tronco_((0,YT,0),(1,0,0),2.0,XP+8.2,60),tronco_((0,YT,0),(1,0,0),3.25,XP+8.4,XP+10.7); sdf=lambda P: np.minimum(np.minimum(P[:,1]-F.alto(P[:,0],P[:,2])-.05,tu(P)),da(P)); xd,zd=9.6,5.5; te=lambda x,z: float(F.telo(np.array([x]),np.array([z]))[0])
    D_=np.array([-.16,-.86,-.48]); g,T=R_.prendi({k:(np.array([xd+dx,te(xd+dx,zd+dz)+.06,zd+dz]),(0,-1,-.12)) for k,dx,dz in (('i',-1.9,.3),('m',0.,-.2),('a',1.8,.2))},palmo_a(R_,D_,np.array([-.05,-.48,.87]),np.array([xd,te(xd,zd),zd])-D_/np.linalg.norm(D_)*9.4+np.array([0,-.4,.9])),sdf,go=go,dice='spinge la carta',tt=1.4); w=torn_s('acqua',[(0,HL+.3),(5.25,HL+.3),(5.25,HL),(0,HL)],mat('acqs10',c=(.10,.12,.10),r=.04)[0],(XP,0,0)); a_,acq=getto11(D,24,50)
    def anim(f):
        i=DI(f); s=25.*(1-cresce(i,.6,17)); la=cresce(i,17,19); C.posa(s,.35*math.sin(math.pi*min(1,s/12.))); v=cresce(i,18.2,22.4); acq(i)
        R_.posa(g+APRE10*.8*la,tra(4*v,te(xd,zd+s)-te(xd,zd)+1.0*la+20*v,s+.6*la+34*v)@T,go+np.array([3*v,12*v,s*.8+34*v])); R_.mo.hide_render=i>22.3
    return dict(n=73,anim=anim,camp=8,lastra=64,mobili=[C.o,a_]+R_.O,mar=.02,ricalco=False,fuori_no=('mano','carta'))
# ---------- il metro nel buco di lato, e la freccia sul pavimento ----------
C11M=eval(_ev('CAM11M','((46,70,96),(21,0,-7),46,13,(12,-2,-4))'))
def metro11(corto=13.):
    A_,c=attrezzo('metro'); c.matrix_basis=W0; O=A_.oggetti('a.metro'); L=26.
    for o in O:
        W=np.array(o.matrix_basis); o.data=o.data.copy(); V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); P=np.c_[V.reshape(-1,3),np.ones(len(V)//3)]@W.T
        if P[:,2].max()<27 and P[:,1].max()<1.5 and P[:,2].max()>5: P[:,2]*=(L-corto)/L
        elif P[:,2].min()>20: P[:,2]-=corto
        P=P@np.linalg.inv(W).T; o.data.vertices.foreach_set('co',P[:,:3].astype(np.float32).ravel()); o.data.update()
    ne=mat('tacca11',c=(.015,.015,.017),r=.5)[0]; te=a_parte18('quadro','comuni/quadro.py',funzioni=(('D12/riprese.py','testo12'),))['testo12']; attacca=lambda o,M: (setattr(o,'parent',c),setattr(o,'matrix_parent_inverse',Matrix.Identity(4)),setattr(o,'matrix_basis',M),o.__setitem__('nome','metro'),O.append(o))
    for n in range(1,int(L-corto)):
        t=scatola('tacca',(0,0,0),(1.86,.014,.055),ne,0); attacca(t,Matrix.Translation((0,-.012,n))); t=te(n,1.02,ne,Matrix.Identity(4),'metro'); attacca(t,Matrix.Translation((.30,-.02,n+.50))@Matrix.Rotation(math.radians(90),4,'X'))
        for q in (.25,.5,.75): t=scatola('tacca',(0,0,0),(.42,.014,.03),ne,0); attacca(t,Matrix.Translation((-.70,-.012,n+q)))
    return O,c
@ripresa
def e11_misura():
    S=casa10(C11M,doccia=False,sotto=False,vuoto=False); murata18(); P=S.P; [setattr(q,'hide_render',True) for k in ('griglia','bicchiere') for q in (P[k],*P[k].children_recursive)]; b=torn_s('buco10',[(2.03,0),(2.20,0),(2.20,.10),(2.03,.10)],mat('orlo11',c=(.60,.62,.64),r=.35)[0],da=0.,a=math.pi); b.matrix_world=Matrix.Translation(v3(XP+5.22,YT,0))@Matrix.Rotation(math.radians(90),4,'Y')
    OM,c=metro11(); L=Man10('left'); xm,yt_,zm=XP+3.05,-4.55,-1.0; sc=lambda Q: np.max(np.abs(Q-np.array([xm,yt_+16.,zm-3.2]))-np.array([1.62,3.42,3.32]),1); sdf=lambda Q: np.where((np.abs(Q[:,0]-xm)<1.62),sc(Q),np.linalg.norm(np.maximum(0,np.abs(Q-np.array([xm,yt_+16.,zm-3.2]))-np.array([1.62,3.42,3.32])),axis=1)+np.minimum(0,sc(Q))); go=np.array([-36.,45.,46.]); ce=np.array([xm,yt_+16.6,zm-3.4]); DD=np.array([.06,-.60,-.80])
    g,T=L.prendi({'t':(ce+np.array([1.66,1.2,.8]),(-1,0,0)),'i':(ce+np.array([-1.66,1.4,-.9]),(1,0,0)),'m':(ce+np.array([-1.66,-.4,-.7]),(1,0,0)),'a':(ce+np.array([-1.66,-2.1,-.3]),(1,0,0))},palmo_a(L,DD,np.array([1.,0,0]),ce-DD/np.linalg.norm(DD)*7.4+np.array([-.9,0,0])),sdf,go=go,dice='metro')
    m=mat('pennar11',c=(.012,.012,.016),r=.35)[0]; ya=.03; TR=[([(38.2,-15.2),(54.2,-15.2)],36.,40.5),([(50.7,-18.6),(54.2,-15.2),(50.7,-11.8)],42.3,45.6),([(47.0,-11.0),(42.4,-4.7),(49.6,-4.7)],47.6,51.4),([(47.9,-8.4),(47.3,-1.7)],53.0,55.0)]; LI=[Linea([(x,ya,z) for x,z in q],.017,m,'freccia11',.25) for q,_,_ in TR]; B_,pe=attrezzo('pennarello'); OP=B_.oggetti('a.pennarello'); R_=Mano('right',k=K); d=Vector((.60,.74,.30)).normalized()
    def punta(i):
        for k,(_,a,z) in enumerate(TR):
            if i<=a:
                if k==0: return Vector(LI[0].dove(0.))
                p,z0=Vector(LI[k-1].dove(1.)),TR[k-1][2]; u=cresce(i,z0,a); return p.lerp(Vector(LI[k].dove(0.)),u)+Vector((0,2.*math.sin(math.pi*u),0))
            if i<=z: return Vector(LI[k].dove((i-a)/(z-a)))
        return Vector(LI[-1].dove(1.))
    def anim(f):
        i=DI(f); e=1-cresce(i,1.,14.); v=cresce(i,26.,33.); of=np.array([-9.5*e-30*v,10.*e+26*v,7.*e+20*v]); c.matrix_basis=W0@Matrix.Translation((xm+of[0],yt_+of[1],zm+of[2]))@Matrix.Rotation(math.radians(-90),4,'X'); L.posa(g,tra(*of)@T,go+of); [setattr(q,'hide_render',v>.99) for q in OM+L.O]
        for l,(_,a,z) in zip(LI,TR): l.metti((i-a)/(z-a))
        w=1-cresce(i,30.5,36.)+cresce(i,55.4,61.); p=punta(i)+Vector((20*w,11*w,46*w)); pe.matrix_basis=W0@asse10(tuple(p),d,1.); R_.piega_braccio=tuple(dB((Vector((p.x*.5+52,30,72))-p).normalized())); scrive10(R_,p,d,(.15,-1,.25),5.6,.62); [setattr(q,'hide_render',w>.99) for q in OP+R_.O]
    mob=lambda f: tutto11() if f==0 else (OM+L.O if DI(f)<33.8 else [])+(R_.O+OP+[l.o for l in LI] if DI(f)>30. else [])
    return dict(n=78,anim=anim,camp=8,lastra=80,mobili=mob,mar=.02,ricalco=False,fuori_no=('mano','metro','pennarello','freccia11'))
# ---------- la luce del bagno: si spegne da sola quando si abbassa il generale; il tasto non la riaccende; e allora la torcia in testa ----------
C11L=eval(_ev('CAM11L','((8,153,128),(-1,149,0),50,12,(6,150,2))'))
LAMP11,PLA11=(-17.,162.8),(17.,132.5)
def lampadina11(p,e,c,r): l=bpy.data.lights.new('lamp11','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('lamp11',l); bpy.context.scene.collection.objects.link(o); o.location=v3(*p); return o
def indice11(H,p,**k):
    d=a_parte18('dito11',funzioni=(('A02/nuove18.py','indice18'),)); d['dir2']=dB; d['allunga2']=allunga10; return d['indice18'](H,p,(-.40,.52,-.75),(.62,-.62,.48),**k)
@ripresa
def e11_luce():
    luce_stanza('apartment',330,.045,[('porta',(10,-14,15),(0,0,14.6),(3,6),95,(.74,.85,1.)),('davanti',(-3,-15,13),(1,0,14.),(2,2),22,(.80,.88,1.))]); [setattr(l,'visible_glossy',False) for l in bpy.data.objects if l.type=='LIGHT' and l.name.startswith('davanti')];
    mattonelle(-90,90,69.8,149.8,0,20,smalto_s((.40,.56,.60),'smalto10'),.3,1.,'piastrelle',True,0.); mu=bl('muro',-90,90,150.2,240,-2,-.3,M_PARETE((.80,.77,.70)),0); al=mat('profilo11',c=(.66,.67,.68),m=1.,r=.28)[0]; pr=bl('muro',-90,90,149.6,150.4,-1,.25,al,.06); MURI=[o for o in bpy.context.scene.objects if o.get('nome') in ('piastrelle','muro','fughe')]; cam_cm(*C11L)
    bi=mat('base11',c=(.82,.82,.80),r=.3,coat=.2)[0]; op,n=mat('opale11',c=(.88,.87,.84),r=.22,coat=.4); n.su('Emission Color',(1.,.89,.70,1)); RZ=lambda x,y,z=0.: Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(90),4,'X'); q_=.77; a=torn_s('luce_b',[(x*q_,y) for x,y in ((0,0),(12.8,0),(13.2,.4),(13.2,1.7),(12.8,2.1),(0,2.1))],bi); a.matrix_world=RZ(*LAMP11); b=torn_s('luce_b',[(x*q_,1.8+(y-1.8)*q_) for x,y in ((0,1.8),(12.2,1.8),(12.35,2.7),(12.1,3.7),(11.6,4.8),(10.7,5.9),(9.4,6.9),(7.6,7.8),(5.2,8.5),(2.6,8.9),(0,9.0))],op,n=96); b.matrix_world=RZ(*LAMP11); b.visible_shadow=False
    lu=lampadina11((LAMP11[0],LAMP11[1],15.),0.,(1.,.88,.70),1.15); A_,c=attrezzo('placca9'); c.matrix_basis=W0@Matrix.Translation((*PLA11,-.05)); OP=A_.oggetti('a.placca9'); [o.__setitem__('nome','tasto11') for o in OP]; ta=min((o for o in OP if 5000<len(o.data.vertices)<8000),key=lambda o: sum(v.co.x for v in o.data.vertices)/len(o.data.vertices)); mb=ta.matrix_basis.copy()
    H=Mano('right',k=K); T_=torcia11(accesa=True); OT=[o for o in T_.children]; sp=torcia_luce((0,150,120),(0,150,0),0.); sp.data.spot_size=math.radians(29); sp.data.spot_blend=.45; sp.data.shadow_soft_size=.12; px,py=PLA11[0]-2.27,PLA11[1]

    R_=Man10('right'); q0=math.radians(-62); pe=np.array([8.6*math.cos(q0),1.45,6.9*math.sin(q0)]); no=np.array([math.cos(q0)/8.6,0,math.sin(q0)/6.9]); no/=np.linalg.norm(no); gm=G_MOLLE.copy(); gm[8:16]=[0,52,66,36,0,56,70,40]; go0=np.array([22.,-26.,-30.]); g,T0=R_.prendi({'t':(pe-no*.12+np.array([0,.4,0]),no),'i':(pe+no*.14+np.array([0,.6,0]),-no),'m':(pe+no*.14+np.array([.3,-.9,0]),-no)},palmo_a(R_,np.array([-.25,.86,.34]),-no,pe+no*1.4+np.array([1.2,-7.2,-1.5])),None,go=go0,g0=gm,dice='torcia in mano')
    GIR=151.; Mt=lambda i: (lambda u,v: tra(26*(1-u)+6*u-7*v,102+44*u+70*v,70-8*u+30*v)@rot((0,1,0),GIR+(180-GIR)*v)@rot((1,0,0),-20*(1-v)))(cresce(i,34,40.5),cresce(i,42,47.5))
    def anim(f):
        i=DI(f); k=1. if 59.5<=i<67.6 else .25 if 67.6<=i<68.4 else 0.; op.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=4.2*k; lu.data.energy=265.*k; lu.hide_render=k<=0
        a1,a2=cresce(i,10,11.6),cresce(i,18,19.6); th=3.2*(-1+2*a1-2*a2); ta.matrix_basis=Matrix.Translation((0,0,.45))@Matrix.Rotation(math.radians(th),4,'X')@Matrix.Translation((0,0,-.45))@mb
        w=1-cresce(i,2,9)+cresce(i,22,30.5); s=cresce(i,13.4,16.6); p=Vector((px,py-1.35+2.7*s,1.34-.10+.9*(1-cresce(i,9,10))+.9*math.sin(math.pi*min(1.,max(0.,(i-12.4)/5.0)))+.9*cresce(i,20.6,22))); H.mo.hide_render=w>.995; indice11(H,p,via=Vector((16.,-26.,24.))*w)
        on=33.6<i<59; to=on and i<47.4; [setattr(o,'hide_render',not to) for o in OT]; R_.mo.hide_render=not to; M=Mt(i); T_.matrix_basis=W0@Matrix(M)
        if to: R_.posa(g,M@T0,(M@np.r_[go0,1])[:3])
        sp.data.energy=(430.+750.*cresce(i,42,47.5))*cresce(i,34,37) if on else 0.; sp.hide_render=not on
        if on:
            v=cresce(i,42,47); lp=(M@np.array([0,1.55,10.2,1]))[:3]; ld=(M[:3,:3]@np.array([0,0,1.])); mi=lp+ld*(lp[2]/max(.2,-ld[2])); lp=lp*(1-v)+np.array([-1.,167.,121.])*v; g_=cresce(i,48,56); fi=np.array([15.-31.*g_,134.+31.*g_+3*math.sin(math.pi*g_),0]); mi=mi*(1-v)+fi*v; sp.location=v3(*lp); sp.rotation_euler=(v3(*mi)-v3(*lp)).to_track_quat('-Z','Y').to_euler()
    mob=lambda f: MURI+OP+[a,b]+(OT+R_.O if DI(f)<47 else []) if DI(f)>33.5 else [ta]+H.O
    return dict(n=88,anim=anim,camp=10,lastra=96,mobili=mob,mar=.03,ricalco=False,fuori_no=('mano','torcia11','tasto11','luce_b'))
# ---------- la porta, vista da dentro: è da dentro che si lavora ----------
C11P=eval(_ev('CAM11P','((20,68,-120),(-3,20,-8),28,11,(0,10,-10))'))
def rotolo11(L=77.,r=2.5):
    nx,nk=150,34; x=np.linspace(-L/2,L/2,nx); a=np.arange(nk)*2*math.pi/nk; X,A=np.meshgrid(x,a,indexing='ij'); e=np.clip((L/2-np.abs(X))/1.6,0,1)**.5; R=r*(1+.10*rumf(X,A*1.2,7.,5)+.05*rumf(X,A*2.,2.2,6)+.05*np.sin(2.*A+X*.5))*(.30+.70*e); Y=np.maximum(.05,R*np.sin(A)+r*.93); Z=R*np.cos(A)*1.08; V=np.stack([X,Y,Z],-1).reshape(-1,3); I=np.arange(nx*nk).reshape(nx,nk); F=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4).tolist()+[tuple(I[0]),tuple(I[-1][::-1])]
    m,n=mat('spugna11',c=(.62,.70,.74),r=.95); g=n('ShaderNodeTexCoord').outputs['Object']; s=n('ShaderNodeSeparateXYZ',{0:g}); w=n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:s.outputs[0],1:5.2},operation='MULTIPLY').outputs[0]},operation='SINE'); q=n('ShaderNodeValToRGB',{0:n('ShaderNodeMapRange',{'Value':w.outputs[0],'From Min':-1.,'From Max':1.}).outputs[0]}); c=q.color_ramp.elements; c[0].position=.80; c[0].color=(.70,.74,.76,1); c[1].position=.86; c[1].color=(.10,.24,.42,1); n.su('Base Color',q.outputs[0]); t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':26.,'Detail':4.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.8,'Distance':.03}); n.su('Normal',b.outputs[0]); o=oggetto('straccio',[tuple(v3(*p)) for p in V],F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o['nome']='straccio'; return o
@ripresa
def e11_porta():
    A,_,gira=a_parte18('porta11','comuni/porta.py')['porta_c'](C11P); area('bagno11',(1,17,22),(0,1.5,6),(6,4),1700,(1,.985,.95)); S=rotolo11(); z1=-1.-4.4-2.75; M_=[(Man10('right',60.),-19.,1.),(Man10('left',60.),13.,-1.)]; PR=[m.pugno((x,2.55,0.),(v,0,0),(0,.74,-.67),2.60,u0=.75,stretta=.62)+(np.array([x*1.7+2,25.,-60.]),) for m,x,v in M_]
    def anim(f):
        i=DI(f); gira(1-cresce(i,2,23)); u=cresce(i,31.,41.); en=1-cresce(i,25.,31.); es=cresce(i,43.,49.5); z=z1-27*(1-u)-44*en; S.matrix_world=Matrix.Translation(v3(0,3*en,z)); S.hide_render=i<25.2
        for (m,x,v),(g,T,go) in zip(M_,PR): via=np.array([x*.5,9.,-46.])*es; ap=cresce(i,41.4,44.); m.posa(g+APRE10*1.2*ap,tra(0,3*en+1.2*ap,z)@tra(*via)@T,go+np.array([0,3*en,z])+via); m.mo.hide_render=i<25.2 or es>.99
    return dict(n=65,anim=anim,camp=8,lastra=72,mobili=lambda f: tutto11() if f==0 else A if DI(f)<24.8 else [S]+M_[0][0].O+M_[1][0].O,mar=.02,ricalco=False,fuori_no=('mano','straccio','porta9','maniglia9'))
# ---------- il cartone sulle mattonelle buone, e il vetro che si toglie in due ----------
C11V=eval(_ev('CAM11V','((130,90,128),(44,37,-4),32,12,(40,36,0))'))
GX11,GH11=34.,190.
def bagno11(cam,alto=200.):
    luce_stanza('apartment',330,.55,[('finestra',(-8,-13,17),(1,0,0),(6,6),2300,(1,.985,.95)),('riempi',(13,-12,9),(1,0,0),(8,8),760,(.95,.975,1))]); D=mats10(); GR=smalto_s((.52,.50,.47),'pavim10')
    mattonelle(-100,160,0,alto,0,20,smalto_s((.40,.56,.60),'smalto10'),.3,1.,'piastrelle',True,-41.)
    for x0,x1,z0,z1 in ((56.2,180,-41,124),(35.4,56.1,-41,124),(-100,-45.4,-41,124)): mattonelle(x0,x1,z0,z1,0,20.7,GR,.35,1.1,'pavimento')
    mattonelle(-45.2,35.2,41.2,124,0,20.1,smalto_s((.52,.50,.47),'pavim10c'),.35,1.1,'pavimento'); pi=piatto_intero10(D['pi']); s_=mat('sil10',c=(.80,.80,.78),r=.3)[0]
    for x in (-45.2,35.2): tubo_s([(x,.15,-41),(x,.15,41)],.45,.1,s_,'silicone',cavo=False,n=14)
    tubo_s([(-45,1.6,-40.7),(35,1.6,-40.7)],.45,.1,s_,'silicone',cavo=False,n=14); tubo_s([(-45,.15,41.0),(35,.15,41.0)],.45,.1,s_,'silicone',cavo=False,n=14); O=pezzi10(D); [bpy.data.objects.remove(q) for k in list(O) if k not in ('griglia','ghiera','gomma_su') for q in [*O[k].children,O.pop(k)]]
    for o in O.values(): o.matrix_world=Matrix.Translation(v3(XP,0,0))@o.matrix_world
    cam_cm(*cam); return dict(D=D,GR=GR,piatto=pi)
def m_vetro11():
    m,n=mat('vetro11',c=(1,1,1)); L=n.t.links; ro=n('ShaderNodeNewGeometry').outputs['Backfacing']; io=n('ShaderNodeMath',{0:ro,1:-.7158,2:1.42},operation='MULTIPLY_ADD'); fr=n('ShaderNodeFresnel',{0:io.outputs[0]}); q=n('ShaderNodeMath',{0:fr.outputs[0],1:.85},operation='MULTIPLY'); q=n('ShaderNodeMath',{0:q.outputs[0],1:.035},operation='ADD'); x=n('ShaderNodeMixShader',{0:q.outputs[0]}); L.new(n('ShaderNodeBsdfTransparent',{0:(.93,.972,.958,1)}).outputs[0],x.inputs[1]); L.new(n('ShaderNodeBsdfGlossy',{1:.03}).outputs[0],x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0]); return m
def lastra_(cx,z1,h=.4):
    return lambda P: np.where((np.abs(P[:,0]-cx)>h)&(P[:,2]>z1),np.hypot(np.maximum(0,np.abs(P[:,0]-cx)-h),np.maximum(0,P[:,2]-z1)),np.maximum(np.abs(P[:,0]-cx)-h,P[:,2]-z1))
def vetro_su11():
    al=mat('alluminio11',c=(.70,.71,.72),m=1.,r=.24)[0]; pf=bl('profilo11',GX11-1.6,GX11+1.6,1.55,GH11,-40.9,-36.9,al,.18); scava(pf,[bl('t',GX11-.55,GX11+.55,0,GH11+5,-39.8,-30,al,0)]); pf['nome']='profilo11'; gl=m_vetro11(); ed=mat('bordo11',c=(.17,.43,.35),r=.10,coat=.5)[0]
    V=[bl('vetro11',GX11-.4,GX11+.4,1.62,GH11,-39.5,38.,gl,0),bl('vetro11',GX11-.41,GX11+.41,1.62,GH11,37.86,38.02,ed,0),bl('vetro11',GX11-.41,GX11+.41,1.60,1.76,-39.5,38.,ed,0)]; bpy.context.view_layer.update(); return V
def m_cartone11():
    ca,n=mat('cartone11',c=(.50,.35,.20),r=.95); g_=n('ShaderNodeNewGeometry').outputs['Position']; w=n('ShaderNodeTexNoise',{'Vector':g_,'Scale':1.4,'Detail':6.}); q=n('ShaderNodeValToRGB',{0:w.outputs[0]}); e=q.color_ramp.elements; e[0].position=.3; e[0].color=(.42,.285,.155,1); e[1].position=.7; e[1].color=(.55,.39,.23,1); n.su('Base Color',q.outputs[0]); return ca
VIT11=[75.,46.,17.]
@ripresa
def e11_vetro():
    B=bagno11(C11V); V=vetro_su11(); V0=[o.matrix_world.copy() for o in V]
    ca=m_cartone11(); C=bl('cartone',57.2,119.,.05,.60,-37.,63.,ca,.03); fo=mat('piega11',c=(.30,.20,.11),r=1.)[0]; pg=bl('cartone',87.6,87.9,.60,.615,-37.,63.,fo,0); bpy.context.view_layer.update(); C0,P0=C.matrix_world.copy(),pg.matrix_world.copy()
    ac=mat('vite11',c=(.55,.56,.57),m=1.,r=.28)[0]; bu=mat('buio11b',c=(.02,.02,.02),r=.9)[0]; VI=[]
    for y in VIT11:
        k=vuoto_cm('vite11'); t=torn_s('vite11',[(0,-.4),(.24,-.4),(.24,0),(.72,0),(.70,.12),(.48,.26),(0,.32)],ac,n=36); L=[t]+[scatola('vite11',(0,0,.31*K),(.92*K if a else .14*K,.14*K if a else .92*K,.05*K),bu,0) for a in (0,1)]
        for o in L: o['nome']='vite11'; o.parent=k; o.matrix_parent_inverse=Matrix.Identity(4)
        VI.append((k,L,y))
    VX=GX11+1.6; metti_vite=lambda k,y,su,a: setattr(k,'matrix_world',Matrix.Translation(v3(VX+su,y,-38.9))@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Rotation(math.radians(a),4,'Z'))

    TL,TR=Man10('left',60.),Man10('right',60.); sd=lastra_(GX11,38.); yl,yr=42.,71.; gol,gor=np.array([12.,26.,92.]),np.array([58.,52.,92.]); a_,b_=GX11-.4,GX11+.4; gt_=np.array([-6,5,9,6, 0,4,9,6, 5,6,10,7, 10,9,11,8, 22,24,0,14,14],float)
    gl_,Tl=TL.prendi({'i':((a_,yl+2.9,30.9),(1,0,0)),'m':((a_,yl+.7,30.2),(1,0,0)),'a':((a_,yl-1.5,30.7),(1,0,0)),'p':((a_,yl-3.5,32.0),(1,0,0)),'t':((b_,yl+4.0,34.6),(-1,0,0))},palmo_a(TL,np.array([.04,.05,-1.]),np.array([1.,0,.04]),np.array([a_-.95,yl-.2,41.2])),sd,go=gol,g0=gt_,dice='vetro sinistra',tt=1.4)
    gr_,Tr=TR.prendi({'i':((b_,yr+2.9,30.9),(-1,0,0)),'m':((b_,yr+.7,30.2),(-1,0,0)),'a':((b_,yr-1.5,30.7),(-1,0,0)),'p':((b_,yr-3.5,32.0),(-1,0,0)),'t':((a_,yr+4.0,34.6),(1,0,0))},palmo_a(TR,np.array([-.04,.05,-1.]),np.array([-1.,0,.04]),np.array([b_+.95,yr-.2,41.2])),sd,go=gor,g0=gt_,dice='vetro destra',tt=1.4)
    A_,c=attrezzo('cacciavite_croce'); OC=A_.oggetti('a.cacciavite_croce'); S=Man10('right',110.); dv=np.array([1.,.03,.10]); dv/=np.linalg.norm(dv); vp=np.array([0,.96,.28]); gs,Ts=S.pugno(dv*14.4,(rot(vp,40)[:3,:3]@-dv),vp,1.12,u0=.7); GOS=np.array([42.,-8.,40.]);
    t0=[27.5,39.5,51.5]
    def giro(i,k):
        q=i-t0[k]
        if q<=0: return 0.,-36.,0.
        if q<=3.2: u=cresce(q,0,3.2); return 72*u,-36+72*u,0.
        if q<=5.2: u=cresce(q,3.2,5.2); return 72.,36-72*u,math.sin(math.pi*u)
        u=cresce(q,5.2,8.4); return 72+72*u,-36+72*u,0.
    def dove(i):
        p=[np.array([VX+.42,y,-38.9]) for y in VIT11]; via=np.array([58.,-6.,26.])
        if i<t0[0]-.6: u=1-cresce(i,22.5,t0[0]-.6); return p[0]+via*u
        for k in (0,1):
            a,b=t0[k]+8.8,t0[k+1]-.4
            if i<a: return p[k]+np.array([giro(i,k)[0]*.0056,0,0])
            if i<b: u=cresce(i,a,b); return p[k]*(1-u)+p[k+1]*u+np.array([.8*(1-u)+4.6*math.sin(math.pi*u),0,2.*math.sin(math.pi*u)])
        if i<t0[2]+8.8: return p[2]+np.array([giro(i,2)[0]*.0056,0,0])
        return p[2]+np.array([.8,0,0])+via*cresce(i,t0[2]+8.8,t0[2]+13.)
    ES=np.array([44.,-1.0,5.])
    def anim(f):
        i=DI(f); u=1-cresce(i,.5,14.); M=Matrix.Translation(v3(82*u,2+17*u-2*(1-0*u),16*u))@Matrix.Translation(v3(57.2,.3,0))@Matrix.Rotation(math.radians(-13*math.sin(math.pi*min(1,u*1.0))),4,'Y')@Matrix.Translation(-v3(57.2,.3,0)); C.matrix_world=M@C0; pg.matrix_world=M@P0
        for k,(e,L,y) in enumerate(VI): a=giro(i,k)[0]; metti_vite(e,y,a*.0056,a)
        k=0 if i<t0[0]+9 else 1 if i<t0[1]+9 else 2; a,ma,ap=giro(i,k); p=dove(i); c.matrix_basis=W0@asse10(tuple(p),tuple(dv),1.)@Matrix.Rotation(math.radians(a),4,'Y'); fuori_=i<23. or i>t0[2]+12.6; S.posa(gs+APRE10*.8*ap,tra(*p)@rot(dv,ma)@Ts,p+GOS); [setattr(o,'hide_render',fuori_) for o in OC+S.O]
        s1,s2,s3=cresce(i,63.,68.),cresce(i,67.,79.),cresce(i,78.,83.); of=np.array([ES[0]*s2,3.2*cresce(i,66.,69.)-(3.2-ES[1])*s3+1.5*math.sin(math.pi*s2),ES[2]*s1+7.*math.sin(math.pi*s2)*.6]); G=Matrix.Translation(v3(*of)); [setattr(o,'matrix_world',G@m) for o,m in zip(V,V0)]
        en=1-cresce(i,15.6,21.4); vl=np.array([-6.,-3.,44.])*en; vr=np.array([14.,4.,44.])*en; ap=math.sin(math.pi*min(1.,en*1.5))*(en>0) if en<.67 else 1.; TL.posa(gl_+APRE10*ap,tra(*(of+vl))@Tl,gol+of+vl); TR.posa(gr_+APRE10*ap,tra(*(of+vr))@Tr,gor+of+vr); [setattr(m.mo,'hide_render',en>.99) for m in (TL,TR)]
    FV=[o for _,L,_ in VI for o in L]
    def mob(f): i=DI(f); return tutto11() if f==0 else [C,pg] if i<15.4 else TL.O+TR.O if i<22.4 else OC+S.O+FV if i<62.8 else V+TL.O+TR.O+OC+S.O
    return dict(n=106,anim=anim,camp=8,lastra=80,mobili=mob,mar=.02,ricalco=False,fuori_no=('mano','cacciavite_croce','vetro11','cartone','vite11'))
# ---------- le macerie nel sacco: cemento grigio e pezzi di mattonella, sacco pieno a metà ----------
C11Z=eval(_ev('CAM11Z','((124,100,102),(85,17,11),42,12,(86,26,18))'))
def sacco11(cx,cz):
    m,n=mat('sacco11',c=(.70,.69,.64),r=.58); uv=n('ShaderNodeTexCoord').outputs['UV']; P_=n('ShaderNodeSeparateXYZ',{0:uv}); onda=lambda s_,p: n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:s_,1:2*math.pi/p},operation='MULTIPLY').outputs[0]},operation='SINE').outputs[0]
    tr=n('ShaderNodeMath',{0:onda(P_.outputs[0],.84),1:onda(P_.outputs[1],.84)},operation='MULTIPLY').outputs[0]
    sp=n('ShaderNodeTexNoise',{'Vector':uv,'Scale':.16,'Detail':7.}); al=n('ShaderNodeMapRange',{0:P_.outputs[1],1:16.,2:42.,3:.30,4:-.06}); q=n('ShaderNodeMath',{0:sp.outputs[0],1:al.outputs[0]},operation='ADD'); ra=n('ShaderNodeValToRGB',{0:q.outputs[0]}); e=ra.color_ramp.elements; e[0].position=.46; e[0].color=(.70,.69,.64,1); e[1].position=.86; e[1].color=(.36,.32,.265,1)
    cx_=n('ShaderNodeMix',{0:n('ShaderNodeMapRange',{0:tr,1:-1.,2:1.,3:.34,4:0.}).outputs[0]},data_type='RGBA'); cx_.inputs[6].default_value=(1,1,1,1); n.t.links.new(ra.outputs[0],cx_.inputs[6]); cx_.inputs[7].default_value=(.33,.32,.29,1)
    bl_=n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:P_.outputs[0],1:-10.},operation='ADD').outputs[0]},operation='ABSOLUTE').outputs[0],1:.85},operation='LESS_THAN'); bk=n('ShaderNodeMath',{0:bl_.outputs[0],1:.62},operation='MULTIPLY'); f2=n('ShaderNodeMix',{0:bk.outputs[0]},data_type='RGBA'); n.t.links.new(cx_.outputs[2],f2.inputs[6]); f2.inputs[7].default_value=(.045,.15,.40,1); n.su('Base Color',f2.outputs[2])
    b=n('ShaderNodeBump',{'Height':tr,'Strength':.45,'Distance':.02}); n.su('Normal',b.outputs[0])
    PR=[(0.,.75),(9.,.70),(15.2,.72),(17.4,2.2),(18.6,6.),(19.0,12.),(18.6,18.),(18.0,24.),(17.8,28.4),(18.2,31.0),(18.9,32.0),(19.7,31.6),(20.2,30.0),(20.4,27.),(20.6,23.8),(20.9,21.2)]; P=np.array(PR); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; nu,nk=190,360; u=np.linspace(0,d[-1],nu); A=np.linspace(-.75*math.pi,1.25*math.pi,nk+1); UU,AA=np.meshgrid(u,A,indexing='ij'); R=np.interp(u,d,P[:,0])[:,None]; Y=np.interp(u,d,P[:,1])[:,None]
    I_=lambda x,y: np.interp(UU,x,y); cr=lambda t,p=.75: 1-2*np.abs(np.sin(t/2))**p; Aw=AA+.22*np.sin(2*AA+1.)+.10*np.sin(5*AA+2.3); nr=lambda l,sm_: rumf(19*np.cos(AA)+.31*UU,19*np.sin(AA)+.83*UU,l,sm_)
    q=I_([14,20,30,44,50,60],[0,.60,.42,.62,.75,.95])*cr(9*Aw+.02*UU+.5*nr(9.,311))+I_([14,22,60],[0,.20,.26])*cr(23*AA+.16*UU+1.3*np.sin(3*AA))+I_([14,20,38,46],[0,.55,.50,0])*nr(5.,301)+I_([15,18,26,36],[0,.34,.30,0])*cr(1.15*UU+1.6*np.sin(3*AA+.5)+.8*np.sin(7*AA)+.9*nr(6.,315))+I_([14,24,60],[0,.10,.12])*nr(1.7,303)
    RR=R+q; X_=RR*np.cos(AA); Z_=RR*np.sin(AA)*.90; Y_=Y+I_([38,46],[0,1.])*(.75*np.sin(3*AA+1)+.35*np.sin(8*AA)+.30*cr(9*Aw))+I_([50,60],[0,1.])*(1.1*np.sin(2*AA+.4)+.6*np.sin(5*AA+1))+I_([14,17,24],[0,0,.25])*nr(4.,306)*I_([44,50],[1.,0])
    I=np.arange(nu*(nk+1)).reshape(nu,nk+1); F=np.stack([I[1:-1,:-1],I[1:-1,1:],I[2:,1:],I[2:,:-1]],-1).reshape(-1,4).tolist()+[tuple(I[1][:-1][::-1])]; o=oggetto('sacco',[tuple(v3(cx+x,y,cz+z)) for x,y,z in zip(X_.ravel(),Y_.ravel(),Z_.ravel())],F,m); o['nome']='sacco2'; me=o.data; L=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',L); T=me.uv_layers.new(name='uv'); T.data.foreach_set('uv',np.stack([(AA*19.).ravel()[L],UU.ravel()[L]],-1).astype(np.float32).ravel()); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.006; s_.offset=0; return o
@ripresa
def e11_sacco():
    bagno11(C11Z); vetro_su11(); ca=m_cartone11(); bl('cartone',57.2,119.,.05,.60,-37.,63.,ca,.03); cx,cz=87.,12.; rg=np.random.default_rng(6); sacco11(cx,cz)
    ce=m_spac('massetto_r',(.47,.45,.415),(.58,.56,.52),.96,3.2,.9,.04,((.42,.40,.36),(.68,.66,.62)),7.); sm=smalto_s((.52,.50,.47),'pavim10'); te=mat('biscotto11',c=(.56,.29,.16),r=.92)[0]; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1.); U=np.array([v.co[:] for v in bm.verts]); FU=[tuple(v.index for v in f_.verts) for f_ in bm.faces]; bm.free(); yf=25.6
    def sasso(x,y,z,r): W=U*(1+.16*rg.normal(0,1,len(U)))[:,None]*np.array([1,rg.uniform(.6,1),rg.uniform(.45,.8)])*r; k=oggetto('macerie',(W*K).tolist(),FU,ce,False); k.matrix_world=Matrix.Translation(v3(x,y,z))@Euler(tuple(rg.uniform(0,6,3)),'XYZ').to_matrix().to_4x4(); k['nome']='sacco2'
    fo=torn_s('macerie',[(0,1.4),(14.6,1.4),(15.6,yf-3.2),(9.,yf-1.3),(0,yf-.6)],ce,(cx,0,cz)); fo.matrix_world=Matrix.Translation(v3(cx,0,cz))@Matrix.Diagonal((1,.88,1,1))@Matrix.Translation(-v3(cx,0,cz))@fo.matrix_world
    for i in range(190): a=rg.uniform(0,6.28); r=13.6*math.sqrt(rg.uniform(0,1)); k=rg.uniform(.7,2.9)*(1 if r<11 else .75); sasso(cx+r*math.cos(a),yf-1.6+1.9*(1-(r/14)**2)+rg.uniform(-.5,.9),cz+r*.86*math.sin(a),k)
    for i in range(9):
        a=rg.uniform(0,6.28); r=rg.uniform(1,9.5); k=rg.integers(4,6); an=np.sort(rg.uniform(0,6.28,k)+np.arange(k)*1.2)%6.283; an=np.sort(an); L=rg.uniform(3.2,6.4,k); G=[(l*math.cos(t),l*math.sin(t)) for l,t in zip(L,an)]; V=[(x*K,-z*K,y*K) for y in (0,1.0) for x,z in G]; q=oggetto('macerie',V,[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)],te,False); q.data.materials.append(sm); q.data.polygons[1].material_index=1; bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(q.data); bm.free(); q.matrix_world=Matrix.Translation(v3(cx+r*math.cos(a),yf+1.4+rg.uniform(0,1.6),cz+r*.86*math.sin(a)))@Matrix.Rotation(rg.uniform(-.55,.55),4,'X')@Matrix.Rotation(rg.uniform(-.55,.55),4,'Y')@Matrix.Rotation(rg.uniform(0,6),4,'Z'); q['nome']='sacco2'
    for i in range(46): a=rg.uniform(0,6.28); r=rg.uniform(21,33); x,z=cx+r*math.cos(a),cz+r*math.sin(a); k=rg.uniform(.15,.75); sasso(x,.6+.3*k,z,k) if 58<x<118 and -36<z<62 else None
    return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
# ---------- il piatto torna giù: due persone, la malta fresca, la livella ----------
def alto_piatto(x,z): b=np.minimum(np.minimum(x+45,35-x),np.minimum(z+41.,41.-z)); q=np.clip(b/3.2,0,1); q=q*q*(3-2*q); d=np.hypot(x-XP,z); return 1.5*(1-q)+q*(-.95+.95*np.minimum(1,d/42))
def forma_piatto(P): x,y,z=P[:,0],P[:,1],P[:,2]; return np.maximum.reduce([-3.4-y,(y-alto_piatto(np.clip(x,-45,35),np.clip(z,-41,41)))*.9,np.abs(x+5)-40.,np.abs(z)-41.])
_PP={}
def prese_piatto11(S1,D1,S2,D2):
    if _PP: return _PP
    g0=np.array([0,10,14,8]*4+[6,18,0,16,12],float)
    def fianco(m,l,z,go,nome): az=l*(1 if m.dx else -1); ex=35. if l>0 else -45.; ct={k:(np.array([ex-l*(5.9-dd),-3.42,z+az*dz]),(0,1,0)) for k,dz,dd in (('i',-2.4,.6),('m',-.5,0.),('a',1.4,.2),('p',3.2,1.2))}; zt=z-3.4*az; ct['t']=(np.array([ex-l*2.6,float(alto_piatto(np.array([ex-l*2.6]),np.array([zt]))[0])+.02,zt]),(-l*.35,-1,0)); return m.prendi(ct,palmo_a(m,np.array([-l*1.,.10,0]),np.array([l*.12,1.,0]),np.array([ex+l*.8,-4.3,z])),forma_piatto,go=go,g0=g0,dice=nome)+(go,)
    _PP['D1']=fianco(D1,-1,29.,np.array([-88.,-8.,52.]),'sinistra, vicina'); _PP['S1']=fianco(S1,-1,-3.,np.array([-94.,-6.,4.]),'sinistra, lontana'); _PP['S2']=fianco(S2,1,29.,np.array([80.,-8.,52.]),'destra, vicina'); _PP['D2']=fianco(D2,1,-3.,np.array([86.,-6.,4.]),'destra, lontana'); return _PP
class Letto11:
    def __init__(s):
        xs=np.arange(-43.6,33.7,.42); zs=np.arange(-39.6,39.7,.42); s.X,s.Z=np.meshgrid(xs,zs); X,Z=s.X,s.Z; a=math.radians(24); u=X*math.cos(a)+Z*math.sin(a)+1.1*rumf(X,Z,9.,201); o=np.abs(np.sin(u*math.pi/3.6))**.8; b=np.minimum(np.minimum(X+43.6,33.6-X),np.minimum(Z+39.6,39.6-Z)); r=np.hypot(X-XP,Z); m=np.clip((b+.8*rumf(X,Z,3.,202))/1.6,0,1)*np.clip((r-9.2-.7*rumf(X,Z,2.4,203))/1.3,0,1); m=m*m*(3-2*m); s.H=-3.62+m*(.42+.95*o+.13*rumf(X,Z,2.2,204)+.05*rumf(X,Z,.8,205)); ny,nx=X.shape; I=np.arange(ny*nx).reshape(ny,nx); k=(m[:-1,:-1]>.02)|(m[1:,1:]>.02)|(m[1:,:-1]>.02)|(m[:-1,1:]>.02); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1)[k]
        q,n=mat('malta_l11',c=(.265,.255,.235),r=.46,coat=.18); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':9.,'Detail':7.}); bu=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.55,'Distance':.05}); n.su('Normal',bu.outputs[0]); s.o=oggetto('letto11',np.stack([X*K,-Z*K,s.H*K],-1).reshape(-1,3).tolist(),F.tolist(),q); s.o['nome']='letto11'; s.g=None
    def schiaccia(s,g,dy=0.):
        q=round(g*50+dy*1000)
        if q==s.g: return
        s.g=q; a=math.radians(g); y=-3.43*math.cos(a)+dy+(s.Z+40.6)*math.tan(a); H=np.minimum(s.H,y); s.o.data.vertices.foreach_set('co',(np.stack([s.X,-s.Z,H],-1)*K).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
C11S=eval(_ev('CAM11S','((30,92,168),(-2,14,-14),40,12,(-4,0,10))'))
@ripresa
def e11_posa():
    O=aperto10(C11S); o,X,Z,H,b=O['_M']; I=intero10(O['_M']); n1,n2=rum10(X,Z,6,31),rum10(X,Z,1.6,32); gr=H<b-.12; I=np.where(gr&(np.hypot(X-XP,Z)>7.9),b+.06*n1+.04*n2,I); quota10(o,X,Z,I); via_calcinacci(); O['gomma_giu'].data.materials.clear(); O['gomma_giu'].data.materials.append(O['_D']['go'])
    ny,nx=X.shape; J=np.arange(ny*nx).reshape(ny,nx); k_=(gr[:-1,:-1]&gr[1:,1:])&(np.hypot(X-XP,Z)[:-1,:-1]>8.2); M=oggetto('malta10',np.stack([X*K,-Z*K,(I+.03)*K],-1).reshape(-1,3).tolist(),np.stack([J[:-1,:-1],J[1:,:-1],J[1:,1:],J[:-1,1:]],-1)[k_].tolist(),m_spac('malta_s11',(.36,.35,.33),(.44,.43,.40),.94,3.,.7,.03)); M['nome']='malta10'
    D=O['_D']; P=piatto_intero10(D['pi']); bpy.context.view_layer.update(); P0=P.matrix_world.copy(); LE=Letto11(); S1,D1,S2,D2=Man10('left',60.),Man10('right',60.),Man10('left',60.),Man10('right',90.); G=prese_piatto11(S1,D1,S2,D2); A_,lv=attrezzo('livella'); OL=A_.oggetti('a.livella'); MA=dict(S1=S1,D1=D1,S2=S2,D2=D2); c=(0,0,-40.6)
    piana=np.array([-3,4,8,5, 0,4,8,5, 3,5,9,6, 6,7,10,7, 18,6,0,8,8],float); pre={}
    for k,l,x,go in (('D1',-1,-25.,np.array([-84.,30.,50.])),('S2',1,15.,np.array([76.,30.,50.]))): z=20.; pre[k]=(piana,palmo_a(MA[k],np.array([-l*.94,-.06,-.34]),np.array([0,-1.,0]),np.array([x,float(alto_piatto(np.array([x]),np.array([z]))[0])+.12,z])),go)

    bx=lambda Q: np.max(np.abs(Q-np.array([0,2.5,0]))-np.array([20.3,2.6,1.25]),1); g0=G_MOLLE.copy(); g0[[1,5,9,13]]=[48,52,54,56]; g_,T_=D2.prendi({'i':((3.4,3.4,-1.27),(0,0,1)),'m':((5.4,3.0,-1.27),(0,0,1)),'a':((7.3,3.3,-1.27),(0,0,1)),'t':((4.2,3.2,1.27),(0,0,-1))},palmo_a(D2,np.array([-.18,-.42,-.89]),np.array([0,-.90,.43]),np.array([5.4,7.7,1.0])),bx,go=np.array([14.,30.,60.]),g0=g0,dice='livella',tt=1.2)
    L1=tra(-6.,1.52,40.3); L2=tra(34.3,1.52,2.)@rot((0,1,0),90); GO1,GO2=np.array([20.,31.,100.]),np.array([92.,33.,-10.]); far=dict(S1=1,D2=1)
    def anim(f):
        i=DI(f); a=54.-46.*cresce(i,3.,22.)-3.8*cresce(i,20.,27.5) if i<27.5 else 4.2*(1-cresce(i,27.5,34.5)); PM=rot((1,0,0),-a,c); P.matrix_world=nel(PM)@P0; LE.schiaccia(a); piega_=np.array([0,-9,-13,-7]*4+[-6,-16,0,-14,-10],float)
        for k,m in MA.items():
            g,T,go=G[k]; l=-1 if k in ('S1','D1') else 1; t0=20.4 if k in far else 27.2; es=cresce(i,t0,t0+1.8); w=cresce(i,t0+.6,t0+6.); q=np.array([l*(36.*w),(2.+14.*w)*es,6.*w]); X_=(g+piega_*es,tra(*q)@PM@T,(PM@np.r_[go,1])[:3]*np.array([1,.55,1])+np.array([0,9.+6*(1-a/54.),0])+q); fuori_=w>.985
            if k in pre and i>t0+2.6: e=cresce(i,t0+2.6,36.); pr=pre[k]; bat=.12*math.sin(2*math.pi*(i-36)/4.) if 36<i<44 else 0.; vv=cresce(i,44.,50.); of=np.array([l*46*vv,bat+15*vv,8*vv]); T2=slerpT(X_[1],tra(*of)@pr[1],e); T2[:3,3]+=np.array([0,5.*math.sin(math.pi*e),0]); X_=(X_[0]*(1-e)+(pr[0]+APRE10*.5*math.sin(math.pi*min(1,e)))*e,T2,X_[2]*(1-e)+(pr[2]+of)*e); fuori_=vv>.985
            if k=='D2' and i>40.: e=1-cresce(i,44.5,52.); u=cresce(i,54.,61.); ML=slerpT(L1,L2,u); w_=np.array([30*e+9*math.sin(math.pi*u),12*e+9.*math.sin(math.pi*u),40*e+7*math.sin(math.pi*u)]); ML[:3,3]+=w_; lv.matrix_basis=W0@Matrix(ML); X_=(g_,ML@T_,GO1*(1-u)+GO2*u+w_); fuori_=e>.985
            m.posa(*X_); m.mo.hide_render=fuori_
        if i<=40.: lv.matrix_basis=W0@Matrix(tra(6,15,85)@L1)
        [setattr(q,'hide_render',i<44.6) for q in OL]
    MN=[q for m in MA.values() for q in m.O]
    return dict(n=81,anim=anim,camp=8,lastra=72,mobili=lambda f: tutto11() if f==0 else [P,LE.o]+MN if DI(f)<36.5 else MN+OL,mar=.02,ricalco=False,fuori_no=('mano','livella','piatto'))
# ---------- la mattonella nuova: colla a righe, e poi si preme ----------
C11Q=eval(_ev('CAM11Q','((53,52,62),(49.5,-2,9),50,13,(47,0,12))'))
class Colla11:
    XA,XB=44.75,46.95
    def __init__(s):
        s.X,s.Z=np.meshgrid(np.arange(35.75,55.95,.125),np.arange(.55,20.5,.125)); X,Z=s.X,s.Z; w=np.abs(((X+.10*rumf(X,Z,4.,211))%.92)-.46); r=np.clip((.30-w)/.12,0,1); r=r*r*(3-2*r); s.R=-1.47+(.60+.06*rumf(X,Z,1.3,212))*r+.02*rumf(X,Z,.5,213); s.B=-1.54+.012*rumf(X,Z,.9,214); s.r=r
        q=((X-45.4)/7.6)**2+((Z-4.6)/3.0)**2; s.M=np.clip(1.15*np.exp(-q**1.4)*(1+.30*rumf(X,Z,1.8,215)+.12*rumf(X,Z,.7,216)),0,2.)
        ny,nx=X.shape; I=np.arange(ny*nx).reshape(ny,nx); m,n=mat('colla_n11',c=(.60,.60,.585),r=.62,coat=.06); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeNewGeometry').outputs['Position'],'Scale':22.,'Detail':5.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.45,'Distance':.02}); n.su('Normal',b.outputs[0]); s.o=oggetto('colla',np.zeros((nx*ny,3)).tolist(),np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(),m); s.o['nome']='colla'; s.k=None
    def metti(s,za,zb,muove=0.,sotto=9.):
        k=(round(za,2),round(zb,2),round(muove,2),round(sotto,3))
        if k==s.k: return
        s.k=k; X,Z=s.X,s.Z; H=np.maximum(s.B,s.B+s.M); orlo=.18*rumf(X,Z*0,.5,217)
        for xc,z in ((s.XA,za),(s.XB,zb)):
            if z<=.6: continue
            d=np.abs(X-xc)<9.0; p=d&(Z<z+orlo*.4); H=np.where(p,s.R,H); av=np.exp(-((Z-z-.75)/.62)**2)*(Z>z-.1)*d*muove*(1-.62*(z/20.5)); H=np.maximum(H,s.B+(.95+.22*rumf(X,Z,1.1,218))*av)
        H=np.minimum(H,sotto); s.o.data.vertices.foreach_set('co',(np.stack([X,-Z,H],-1)*K).reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
@ripresa
def e11_piastrella():
    O=stanza_m10(C11Q,intera=False,stucco=False,fondo=-1.55); cam_cm(*C11Q); C=Colla11(); t_=bl('mattonella',XA10,XB10,-1.08,0,ZA10,ZB10,O['ma'],.09); bpy.context.view_layer.update(); t0=t_.matrix_world.copy(); A_,sp=attrezzo('spatola_dentata'); OS=A_.oggetti('a.spatola_dentata'); S,R_=Man10('right'),Man10('right'); ds=np.array([.02,.80,.60]); ds/=np.linalg.norm(ds); gs,Ts=S.pugno(ds*15.6,ds,(.586,.44,-.607),1.42,u0=.6); GOS=np.array([27.,15.5,31.])
    cz=float((ZA10+ZB10)/2); cx=float((XA10+XB10)/2); buca=lambda P: (np.abs(P[:,0]-cx)<10.2)&(np.abs(P[:,2]-cz)<10.2); lastra=lambda P: np.maximum.reduce([np.abs(P[:,0]-cx)-10.2,np.abs(P[:,2]-cz)-10.1,np.abs(P[:,1]+.54)-.54])
    gt0=np.array([-5,4,8,5, 0,3,8,5, 5,5,9,6, 10,8,10,7, 14,20,0,22,20],float); got=np.array([57.,16.,70.]); gt,Tt=R_.prendi({'t':((cx+5.6,.02,17.6),(0,-1,-.15)),'i':((cx+2.6,-1.10,17.4),(0,1,0)),'m':((cx+.6,-1.10,16.9),(0,1,0)),'a':((cx-1.4,-1.10,17.3),(0,1,0))},palmo_a(R_,np.array([-.10,.04,-1.]),np.array([-.10,1.,.04]),np.array([cx+1.6,-2.1,28.9])),lastra,go=got,g0=gt0,dice='mattonella',tt=1.4)
    piana=np.array([-4,3,6,4, 0,3,6,4, 4,4,7,5, 8,6,8,6, 20,4,0,6,6],float); gop=np.array([60.,30.,62.]); Tp=palmo_a(R_,np.array([-.22,-.05,-.97]),np.array([0,-1.,-.05]),np.array([cx+.6,.12,cz+2.4]))
    def lama(i):
        a,b=C.XA,C.XB; z0,z1=1.1,20.2
        if i<8: u=1-cresce(i,2.,8.); return np.array([a+8*u,-1.49+9*u,z0+11*u])
        if i<18: return np.array([a,-1.49,z0+(z1-z0)*cresce(i,8.,18.)])
        if i<21.5: u=cresce(i,18.,21.5); return np.array([a+(b-a)*u,-1.49+5.5*math.sin(math.pi*u),z1+(z0-z1)*u])
        if i<31: return np.array([b,-1.49,z0+(z1-z0)*cresce(i,21.5,31.)])
        u=cresce(i,31.,36.); return np.array([b+24*u,-1.49+20*u,z1+44*u])
    def tegola(i):
        en=1-cresce(i,34.5,45.); g=19.-10.*cresce(i,45.,50.2)-2.8*cresce(i,50.2,52.4) if i<52.4 else 6.2*(1-min(1.,(i-52.4)/1.8)**1.5); y=.46; k=0.
        if i>58: k=sum(cresce(i,q,q+2.6) for q in (58.,63.5,69.))/3.
        y=.46*(1-k); gi=.8*math.sin(2*math.pi*(i-58)/5.4)*(1-k) if 58<i<76 else 0.; return tra(33*en,y+13*en,8*en)@rot((1,0,0),-g,(0,-1.08,ZA10))@rot((0,1,0),gi,(cx,0,cz)),k
    def anim(f):
        i=DI(f); p=lama(i); za,zb=(p[2] if i<18 else 21.) if i>8 else 0.,(p[2] if i<31 else 21.) if i>21.5 else 0.; mu=max(cresce(i,8,9.5)*(1-cresce(i,17,18.6)),cresce(i,21.5,23)*(1-cresce(i,30,31.6))); M,k=tegola(i); C.metti(za,zb,mu,(-1.09+.46*(1-k)) if i>53.6 else 9.); v=i>35.8; os=.06*math.sin(2*math.pi*i/2.6) if 8<i<31 else 0.; sp.matrix_basis=W0@asse10(tuple(p),tuple(ds),1.); S.posa(gs,tra(*p)@Ts,p+GOS); [setattr(o,'hide_render',v) for o in OS+S.O]
        t_.matrix_world=nel(M)@t0; t_.hide_render=i<34.6; pal=cresce(i,54.4,58.); via=np.array([10.,4.,40.])*cresce(i,51.6,55.); mo_=np.array([.9*math.sin(2*math.pi*(i-58)/5.4),0,.7*math.cos(2*math.pi*(i-58)/5.4)-.7])*(58<i<76); vp=cresce(i,77.,84.)
        if i<55.4: a=cresce(i,50.2,52.4); b_=cresce(i,52.2,55.2); mm=tegola(min(i,52.39))[0]; R_.posa(gt+APRE10*.6*b_,tra(6*b_,.2*a+1.5*b_,3.4*a+30*b_)@mm@Tt,(mm@np.r_[got,1])[:3]+np.array([6*b_,2*b_,3.4*a+30*b_])); R_.mo.hide_render=i<34.6
        else: e=1-pal; of=np.array([9.*e+10*vp,8.*e+12*vp,26.*e+38*vp])+mo_; R_.posa(piana+APRE10*.4*e,tra(*(of+np.array([0,M[1,3] if i>58 else .46,0])))@Tp,gop+of); R_.mo.hide_render=vp>.985
    return dict(n=111,anim=anim,camp=8,lastra=60,mobili=OS+S.O+R_.O+[C.o,t_],mar=.02,ricalco=False,fuori_no=('mano','spatola_dentata','mattonella','colla'))
carta18=e11_carta
