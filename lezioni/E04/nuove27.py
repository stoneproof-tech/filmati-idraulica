

# ---------- LA VENTOSA ENTRA ED ESCE CON LE MANI: stessa telecamera e stesse mani di e04_mani, così dall'ingresso all'ultimo colpo è una ripresa sola
PRV27=2.877
def sopra27(nome):
    d=SC.S[nome]; M={}
    def mani(B): M['L']=Mano4('left',(-5.8,-2.4,3.3)); M['D']=Mano4('right',(2.3,-3.6,2.2))
    B=cucina_piena(cesti=(False,True),acqua_si=(False,True),extra=(con_ventosa_n,stracci_messi,mani)); luce_cucina_n(); gocce_piano(150,4); camera(C4M[0],C4M[1],C4M[2],5,(C4M[1][0],C4M[1][1],-.6)); B.W=Vera(nome,0,B.am); B.S+=schiuma([0],semi=11,n=120); C_=corrente(nome,[(x,y) for _,c,x,y in B.S if c==0],d['n']+1)
    for m in bpy.data.materials:
        if m.name.startswith(('schiuma','briciola')): m['nebbia']=1
    L,D=M['L'],M['D']; B.st=Straccio4(B); L.duri=[fondo4(L)]; preme4(L,ZP4); B.st.schiaccia(ZP4,H=L); pm=contorno4([B.h],np.eye(4)); B.Mh=Matrix.Identity(4); D.duri=[lambda W: tondo4(D,W,pm,B.Mh)]; B.V[-3.9].posa(LIV); S0,S1=[q for q in B.S if q[1]==0],[q for q in B.S if q[1]!=0]; galleggia(S1,B.V,LIV)
    def posa(i,mano=True):
        P=d['p'](i*PASSO); posa_v(B,P); k=int(min(d['n'],round(i))); B.W.posa(min(d['n']-1,k)); galleggia_v(B.S,B.W,C_[k][0]); [setattr(q[0],'hide_render',True) for q,v_ in zip(S0,C_[k][1]) if v_]
        R3=Matrix.Rotation(P[3],3,'Y'); g=B.h.location.z*1.1; B.Mh=Matrix.Translation(P[:3])@R3.to_4x4()@Matrix.Diagonal((1.1,1.1,1.1,1))@Matrix.Translation(B.h.location); c=Vector(P[:3])+R3@Vector((0,0,PRV27+g))
        if mano: D.g=c+Vector((2.3,-3.6,1.18)); D.stringe(c,R3@Vector((0,0,1)),giro4(34),1.32)
        return c
    return B,L,D,S0,posa
@ripresa
def e04_entra():
    B,L,D,S0,posa=sopra27('entra')
    return dict(n=92,anim=lambda f: posa(f/1.25) and None,camp=8,lastra=36,mobili=[B.c,B.h,B.W.o]+D.O+[q[0] for q in S0],mar=.03,fuori_no=('mano','ventosa','acqua','straccio'))
@ripresa
def e04_via():
    B,L,D,S0,posa=sopra27('via')
    return dict(n=37,anim=lambda f: posa(f/1.25) and None,camp=8,lastra=36,mobili=[B.c,B.h,B.W.o]+D.O+[q[0] for q in S0],mar=.03,fuori_no=('mano','ventosa','acqua','straccio'))
# ---------- LE DITA CHE TOCCANO (lezioni/comuni/dita.py), con i guanti di gomma gialli di questa lezione. Qui le misure sono in cm: x a destra, y in alto, z verso chi guarda
_N27=dict(globals()); _N27['Mano']=lambda lato='right',k=.1,**q: Mano4(lato,(0,-9,0),k=k); exec(compile(open('/home/claude/corso/lezioni/comuni/dita.py').read(),'dita.py','exec'),_N27); _N27['PRESE10']='/home/claude/corso/lezioni/E04/prese27.json'
cm27=lambda x,y,z: np.array([x*10.,z*10.,-y*10.])
bl27=lambda p: Vector((p[0]*.1,-p[2]*.1,p[1]*.1))
def man27(lato): m=_N27['Man10'](lato,0.); m.H.duri=[]; return m
def sincro27(f):
    def g():
        MANI4.clear(); d=f(); L=[(h.mo,h.pe4) for h in MANI4 if h.pe4 is not None]; a0=d['anim']; vivi=[]
        for a,b in L:
            try: a.name,b.name; vivi.append((a,b))
            except ReferenceError: pass
        def anim(t): a0(t); [setattr(b,'hide_render',bool(a.hide_render)) for a,b in vivi]
        if vivi: d['anim']=anim
        return d
    g.__name__=f.__name__; return g
def piega27(i=(0,14,18,10),m=(0,14,18,10),a=(0,16,20,12),p=(0,18,22,14),t=(5,8,0,12,10)): return np.array([*i,*m,*a,*p,*t],float)
def punta27(m,g,D,P,dito,p):
    T=_N27['orienta'](m,D,P); J=m.giunti(g)[m.ix[{'i':'index-finger','m':'middle-finger','t':'thumb'}[dito]+'-tip']][:3,3]*100; T[:3,3]=np.array(p,float)-T[:3,:3]@J; return T
def pugno27(m,c,asse,verso,r,u0=None,stretta=1.,via=0.):
    H=m.H; H.pieghe(r,1.,u0); cy,cv,_=H.cil; R=H.pieghe(r,stretta,u0); g=np.zeros(21); a_=lambda M: -math.degrees(math.atan2(M[2,1],M[2,2])); q=1 if H.dx else -1
    for i,f in enumerate(_N27['DT']): g[4*i+1:4*i+4]=[a_(R[f+x]) for x in ('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal')]
    b=H._pl[(round(r,2),round(cy,2))] if H.dx or r>1.6 else np.array([38.8,40.,66.,74.2,-8.2]); b=b*stretta+(1-stretta)*np.array([b[0]-12,b[1]-14,8,6,b[4]]); g[16:21]=[q*b[0],b[1],q*b[4],b[2],b[3]]
    a=np.array(asse,float); a/=np.linalg.norm(a); v=np.array(verso,float); v=v-a*(v@a); v/=np.linalg.norm(v); eA,eP=-a,-v; eD=np.cross(eA,eP)*q; Q=np.c_[eA,eP,eD]@np.linalg.inv(np.c_[H.A,H.P,H.D]); T=np.eye(4); T[:3,:3]=Q; T[:3,3]=np.array(c,float)-Q@(H.P*cv+np.array([0,cy,0])+H.A*H.zc)+v*via; return g,T
def spost27(T,d): T=np.array(T,float).copy(); T[:3,3]+=np.array(d,float); return T
def piano27(H,z,mg=.012):
    def f(W): su=np.maximum(0,z+mg-W[:,2]); return W if su.max()<=0 else np.c_[W[:,:2],W[:,2]+molle4(H,su)]
    return f
def tondo27(H,R,mg=.012):
    def f(W):
        r=np.hypot(W[:,0],W[:,1])+1e-9; q=R(W[:,2]); su=np.where(q>0,np.maximum(0,q+mg-r),0.)
        if su.max()<=0: return W
        k=1+molle4(H,su)/r; return np.c_[W[:,0]*k,W[:,1]*k,W[:,2]]
    return f
def tappa27(i,*P):
    if i<=P[0][0]: return P[0][1]
    for (a,x),(b,y) in zip(P,P[1:]):
        if i<=b: return x+(y-x)*sm((i-a)/max(1e-6,b-a))
    return P[-1][1]
gom27=lambda y: np.array([-20.,tappa27(y,(-19.,35.),(-6.,26.),(8.,8.)),tappa27(y,(-19.,24.),(-6.,29.),(8.,34.))])
# ---------- LO STRACCIO NEL TROPPOPIENO: il dito lo spinge dentro tre volte, e resta su da solo. Vista di fianco: così la mano non copre il buco
C27T=eval(os.environ.get('CAM27T','((-1.78,-.95,1.30),(.16,1.72,-.44),42)'))
def rosso27(B,k,H=None,lon=0.):
    posa_rosso(B,k,1-lon/2.3); o=B.rosso; o.location.x-=.055; M=Matrix.LocRotScale(o.location,o.rotation_euler,o.scale); V=np.array([v.co[:] for v in o.data.vertices]); M_=np.array(M); W=V@M_[:3,:3].T+M_[:3,3]; x0,y0,z0=B.tp[1]
    if H is not None:
        T=raggi4(H); lo,hi=H.W.min(0),H.W.max(0)
        for j in np.nonzero((W[:,0]>lo[0])&(W[:,0]<hi[0])&(W[:,2]>lo[2])&(W[:,2]<hi[2]))[0]:
            h=T.ray_cast(Vector((W[j,0],2.6,W[j,2])),Vector((0,-1,0)))
            if h[0] is not None and h[0].y+.045>W[j,1]: W[j,1]=h[0].y+.045
    d=np.maximum(np.abs(W[:,0]-x0)/.40,np.abs(W[:,2]-z0)/.17); W[:,1]=np.where(d<1,np.minimum(W[:,1],y0-.020-.012*np.clip(np.sin(W[:,0]*23)*np.cos(W[:,2]*31),0,1)),W[:,1])
    Mi=np.array(M.inverted()); o.data.vertices.foreach_set('co',(W@Mi[:3,:3].T+Mi[:3,3]).astype(np.float32).ravel()); o.data.update()
@ripresa
def e04_troppo():
    def ex(B): r,P,z0=panno_ogg('#c8452f'); r['nome']='straccio2'; B.rosso=r
    B=cucina_piena(extra=(ex,),cesti=(False,True)); camera(C27T[0],C27T[1],C27T[2],5,(0,1.8,-.45)); m=man27('right'); g=piega27((2,8,12,8),(-1,52,60,36),(-3,60,68,40),(-6,66,72,44),(20,10,-4,20,24)); D_,P_=(-.16,-.20,-.96),(-.42,-.90,.12); x0,y0,z0=B.tp[1]; v=B.V[0]; v.posa(LIV); galleggia(B.S,B.V,LIV)
    def anim(f):
        i=f/1.25; lo=1.15*(1-sm(fra(i,0,9))); e=tappa27(i,(9,-.36),(14,-.110),(17,-.36),(22,-.105),(25,-.36),(30,-.100),(32,-.16)); lx=tappa27(i,(14,.0),(17,-.14),(22,-.14),(25,.13),(30,.13)); fuo=sm(fra(i,31,44)); k=tappa27(i,(9,.40),(14,.62),(17,.60),(22,.82),(25,.80),(30,1.))
        p=cm27(x0+lx,y0+e-lo,z0+.45*lo)+np.array([5.,9.,26.])*fuo*1.5; m.posa(g+_N27['APRE10']*.6*fuo,punta27(m,g,D_,P_,'i',p),p+np.array([17.,19.,46.])); m.mo.hide_render=bool(fuo>.995); rosso27(B,k,m.H if fuo<.5 else None,lo)
    return dict(n=60,anim=anim,camp=8,lastra=36,mobili=[B.rosso]+m.O,mar=.03,fuori_no=('mano','straccio2'))
# ---------- LO STRACCIO NELL'ALTRO SCARICO, CON LE MANI: la sinistra lo spinge dentro tenendolo per il mezzo, poi lo preme aperta; oppure la pentola piena d'acqua, portata con due mani
@ripresa
def e04_scarico():
    M={}
    def mani(B): M['P'],M['O']=pentola4()
    B=lavello4(C4P,False,(mani,)); P_,O=M['P'],M['O']; m=man27('left'); m.H.duri=[]; L=Mano4('left',(-5.8,-2.4,3.3)); L.duri=[fondo4(L)]; A_,B_=man27('left'),man27('right'); v=B.V[-3.9]; X=-3.90; PZ=np.load(QUI+'panno.npz')['P']; zf=B.zf-float(np.load(QUI+'panno.npz')['zf']); cen=29*58+29
    gp=piega27((3,34,36,16),(0,36,38,18),(-3,40,42,22),(-6,46,46,26),(30,30,-12,22,26)); gm=piega27((4,58,66,40),(1,60,68,40),(-3,62,68,42),(-7,64,68,44),(16,20,6,26,24))
    def anim(f):
        i=f/1.25; k=tappa27(i,(0,14.),(6,22.),(20,50.),(24,59.)); a=int(k); q=PZ[a]*(1-(k-a))+PZ[min(59,a+1)]*(k-a); su=1.9*(1-sm(fra(i,0,6))); B.st.V=q.copy(); B.blu.location=(-3.9,0,zf+su); B.st.z=B.blu.location.z
        c=Vector((-3.9+q[cen,0],q[cen,1],zf+su+q[cen,2])); lo=sm(fra(i,23,29)); m.mo.hide_render=bool(i>=26.5); L.mo.hide_render=not 26.5<=i<44.9
        if i<26.5: p=cm27(c.x,c.y,c.z+.05)+np.array([-1.,5.,3.])*lo; m.posa(gp+_N27['APRE10']*.5*lo,punta27(m,gp,(.30,-.90,-.30),(.62,.10,-.78),'m',p+np.array([.3,0,0])),p+gom27(p[1])); forma(B.blu,[q],0)
        else:
            b=sm(fra(i,26.5,34)); z=ZP4+.55*(1-b); g_=sm(fra(i,38,45)); preme4(L,z+2.6*sm(fra(i,38,42))+.6*g_,-3.9-3.7*g_,-.06-2.0*g_,(-5.8-3.4*g_,-2.4-1.4*g_,3.3+.6*g_)) if i<46.5 else None; w=1-sm(fra(i,38,42)); zz=ZP4+.10*(1-w) if i<58 else 9.
            zp=-1.60+4.6*(1-sm(fra(i,46,64))); B.st.schiaccia(min(zz,zp-.005) if i>56 else zz,1.02 if i>56 else .60,.25 if i>56 else .45,L if i<40 else None)
        zp=-1.60+4.6*(1-sm(fra(i,46,64))); P_.location=(X,0,zp); [setattr(q_,'hide_render',bool(i<46)) for q_ in O]; im=max(0.,min(1.,(LIV-zp)/.65)) if i>=46 else 0.; via=sm(fra(i,66,77))
        for h,s_ in ((A_,-1),(B_,1)):
            cc=cm27(X+s_*1.33,0,zp+1.78); vv=np.array([s_*.42,.90,.05]); go=cc+np.array([s_*21.,24.,33.]); g,T=pugno27(h,cc,(0,0,1.),vv,.95,stretta=1-.6*via,via=1.2*via); d=np.array([s_*9.,20.,12.])*via; h.posa(g,spost27(T,d),go+d); h.mo.hide_render=bool(i<46 or via>.995)
        F=[]
        if 3<i<22: F=[(math.sin(f)*.2,math.cos(f*.7)*.2,.5,8*math.sin(f*.9))]
        if 26<i<32 or 38<i<44: F=[(-.1,-.4,.5,6*math.sin(f*1.1))]
        if 54<i<66: F=[(.0,.0,1.1,5*math.sin(f*.9))]
        v.passo(1/FPS,F); v.posa(LIV+.12*im); B.V[0].posa(LIV); galleggia([q_ for q_ in B.S if q_[1]!=0],B.V,LIV+.12*im); galleggia([q_ for q_ in B.S if q_[1]==0],B.V,LIV)
        for q_ in B.S:
            if q_[1]!=0 and i>54: q_[0].hide_render=math.hypot(q_[0].location.x-X,q_[0].location.y)<1.08
    return dict(n=97,anim=anim,camp=8,lastra=36,mobili=lambda f:[B.blu,v.o]+m.O+L.O+A_.O+B_.O+O+[q[0] for q in B.S if q[1]!=0],mar=.03,fuori_no=('mano','pentola','acqua','straccio'))
# ---------- L'ANELLO DEL TUBO, CON LE MANI: il tubo dell'altra vasca è uscito dal suo anello. La sinistra lo infila dritto fino in fondo, la destra stringe l'anello. Filetto vero: 3,2 millimetri per giro
C27A=eval(os.environ.get('CAM27A','((-1.30,-5.5,-2.62),(-1.08,0,-3.20),46)'))
XB27,ZT27=.55,-3.045
def giunto27(S):
    cen=lambda o: sum((o.matrix_world@Vector(q) for q in o.bound_box),Vector())/8; bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o.type=='MESH']:
        c=cen(o)
        if (o.get('nome')=='ghiera' and -.60<c.x<-.45) or (o.get('nome')=='unione' and (abs(c.x+1.81)<.03 or abs(c.x+.33)<.03)) or (o.get('nome')=='ghiera' and abs(c.x)<.05 and -2.70<c.z<-2.60 and o.name.endswith('7')): bpy.data.objects.remove(o)
    p=S.pp; go=mat('gom27',c=(.022,.022,.024),r=.55)[0]; J=Matrix.Translation((0,0,ZT27)); c=XB27*10
    a=attacco_40(1.6,p,96,2.86,c); scava_m(a,[buco_40(.4,p,c)]); solchi4(a,p,2.45*K,2.62*K,(c-1.36)*K,(c-.02)*K); a.matrix_world=J@SX(0,0)@a.matrix_world; a['nome']='unione'
    g=ghiera_40('ghiera',p,c); g['nome']='anello27'; M0=SX(0,0)@g.matrix_world.copy(); r=gomma_40('cono',go); r['nome']='guarnizione'; R0=SX(-c,0)@r.matrix_world.copy()
    V,F=tornio([(.182,0),(.200,0),(.200,2.93),(.182,2.93)],72,True); t=oggetto('tubo27',V,F,p); t['nome']='tubo27'; T0=Matrix.Rotation(-math.pi/2,4,'Y')
    S.att,S.gh,S.go,S.tu=a,g,r,t
    def posa(giri,fuori,cala=0.):
        x=-(XB27-.16)-.33*fuori; ang=math.atan2(.150*cala,2.93); t.matrix_world=Matrix.Translation((-3.32-.33*fuori,0,ZT27))@Matrix.Rotation(ang,4,'Y')@Matrix.Translation((2.93,0,0))@T0; sx=-.032*giri; g.matrix_world=Matrix.Translation((sx,0,ZT27))@Matrix.Rotation(2*math.pi*giri,4,'X')@M0; r.matrix_world=Matrix.Translation((sx*.6,0,ZT27))@R0
        return Vector((x,0,ZT27-.150*cala))
    S.giunto=posa; return S
GS27=[(95,170,5,3)]*4+[(84,174,8,0)]
@ripresa
def e04_anello():
    S=giunto27(sotto_v4(bac=BAC)); anta(S); camera(C27A[0],C27A[1],C27A[2],6,(-.8,-.2,-3.05)); bpy.context.view_layer.update(); L,D=Mano4('left',(-2.9,-3.6,-5.0)),Mano4('right',(.35,-3.3,-5.2)); D.rp=3.42; px=contorno4([S.gh],SX(0,0).inverted()@S.gh.matrix_world); pt=contorno4([S.tu],np.eye(4)); MX=Matrix.Rotation(-math.pi/2,4,'Y'); D.MG=L.MT=np.eye(4)
    q=colpi4(GS27,28.); vs=lambda g: Vector((0,-math.cos(math.radians(g)),-math.sin(math.radians(g)))); T1=390/360.
    gm,_=mat('goccia27',c=(.62,.72,.74),r=.05,tr=.7,ior=1.33,spec=.8); me=bpy.data.meshes.new('g27'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=12,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(gm); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); GC=[bpy.data.objects.new('goccia',me) for _ in range(7)]; [(bpy.context.scene.collection.objects.link(o),o.__setitem__('nome','goccia')) for o in GC]
    def anim(f):
        i=f/1.25; ar=1-sm(fra(i,0,8)); via=sm(fra(i,68,79)); lo=max(ar,via); fuo=1-sm(fra(i,16,26)); ca=1-sm(fra(i,14,19)); G,ang,ap=q(i) if i>=28 else (0,95,0.)
        if i<28: al=sm(fra(i,8,13)); ang=tappa27(i,(8,170),(13,95)); gi=T1-75/360.*(1-al); ap=ar
        else: gi=T1-G/360.; ap=max(ap,via)
        e=S.giunto(gi,fuo,ca); D.stringe(Vector((-.81-.032*gi,0,ZT27))+Vector((.7,-1.7,-1.9))*lo,(1,0,0),vs(ang),3.36,1-.45*ap,1.0*ap)
        tc=Vector((-2.05-.33*fuo,0,ZT27-.150*ca*.45)); L.stringe(tc+Vector((-.7,-1.9,-1.7))*lo,(-1,0,0),vs(80),2.05,1-.45*lo,1.0*lo); [setattr(h.mo,'hide_render',bool(lo>.995)) for h in (L,D)]
        for k,o in enumerate(GC):
            u=(i*.11+k/7.)%1.; r=.020+.012*(k%3)/2; o.location=(e.x-.02-.05*(k%2),-.05+.05*(k%3),e.z-.215-1.55*u*u); o.scale=(r,r,r*(1.25+.8*u)); o.hide_render=bool(fuo<.6)
    return dict(n=99,anim=anim,camp=8,lastra=36,mobili=[S.gh,S.go,S.tu]+list(S.gh.children)+GC+L.O+D.O,mar=.03,fuori_no=('mano','anello27','tubo27','guarnizione'))
# ---------- LA CARTA, CON LE MANI: asciuga il sifone, poi la mano spinge sotto un foglio asciutto. Stessa telecamera di n_carta, e l'ultimo fotogramma è uguale al suo ultimo
@ripresa
def e04_asciuga():
    d=R['n_carta'](); fo=next(o for o in bpy.data.objects if o.get('nome')=='carta'); anta_=[o for o in bpy.data.objects if o.name.startswith('anta')]; H=man27('right'); nu,nv=60,44; U_,V_=[a.ravel() for a in np.meshgrid(np.linspace(-1,1,nu),np.linspace(-1,1,nv))]; cr=np.array([1-abs(rum(u*2.3+4,v*1.9,.7,4)) for u,v in zip(U_,V_)]); w=oggetto('tampone',[(0,0,0)]*(nu*nv),[(b*nu+a,b*nu+a+1,(b+1)*nu+a+1,(b+1)*nu+a) for b in range(nv-1) for a in range(nu-1)],fo.data.materials[0]); w['nome']='carta'; q_=w.modifiers.new('s','SOLIDIFY'); q_.thickness=.016; q_.offset=1; W=man27('right'); H.H.duri=[tondo27(H.H,lambda z: np.where((z>-5.6)&(z<-4.2),.480-.085*np.clip((-4.46-z)/.12,0,1)-.10*np.clip((-4.92-z)/.30,0,1),0.))]; W.H.duri=[piano27(W.H,-7.228)]
    ga=piega27((6,34,40,24),(1,36,42,24),(-4,38,42,24),(-9,40,42,26),(24,26,-6,22,26)); gp=piega27((5,8,10,6),(1,6,10,6),(-4,8,12,7),(-9,12,14,8),(26,4,-8,8,8)); zc=[-4.35,-4.62,-4.95]
    def anim(f):
        i=f/1.25; ar=1-sm(fra(i,0,7)); v1=sm(fra(i,27,33.8)); lo=max(ar,v1); a=math.radians(tappa27(i,(7,-62),(12,-128),(17,-58),(22,-122),(27,-75))); z=tappa27(i,(7,-4.33),(17,-4.68),(27,-5.02)); n=np.array([math.cos(a),math.sin(a),0.]); lon=np.array([.9,-3.4,-1.9])*lo; c=np.array([0,0,z])+n*.50+lon
        th=a+U_*(1.12+.10*np.sin(V_*3+i*.3)); zz=z+V_*.80+.05*np.sin(U_*4+i*.4); rp=.452-.085*np.clip((-4.46-zz)/.12,0,1)-.10*np.clip((-4.92-zz)/.30,0,1)+.022+.050*np.maximum(0,cr)**3+.16*np.clip(np.abs(U_)-.62,0,1)**1.3+.06*lo; w.data.vertices.foreach_set('co',(np.c_[rp*np.cos(th),rp*np.sin(th),zz]+lon).astype(np.float32).ravel()); w.data.update(); w.hide_render=bool(lo>.995)
        pc=cm27(*c); P_=np.array([-n[0],0,n[1]]); H.posa(ga,_N27['palmo_a'](H,(-.25+.35*n[1],.88,-.10),P_,pc+np.array([n[0],0,-n[1]])*1.55),pc+np.array([14.,-20.,34.])); H.mo.hide_render=bool(lo>.995)
        t=sm(fra(i,35,50)); fo.location=(mix(.7,0,t),mix(-4.6,.15,t),-7.255+.06*math.sin(math.pi*t)*(1-t)); fo.hide_render=bool(i<34.5); v2=sm(fra(i,51,61)); q=cm27(fo.location.x+.10,fo.location.y-.80,fo.location.z+.10)+np.array([16.,9.,22.])*v2; W.posa(gp,_N27['palmo_a'](W,(-.80,-.10,-.58),(-.04,-1.,.06),q+np.array([5.5,2.1,1.5])),q+np.array([29.,13.,27.])); W.mo.hide_render=bool(i<34.5 or v2>.995)
    return dict(n=78,anim=anim,camp=8,lastra=36,mobili=[w,fo]+H.O+W.O,mar=.03,fuori_no=('mano','carta'))
# ---------- IL CESTELLO: premuto chiude, alzato di uno scatto lascia passare l'acqua
C27C=eval(os.environ.get('CAM27C','((-1.25,-2.95,1.75),(.10,.02,-1.60),48)'))
@ripresa
def e04_cestello():
    B=cucina_piena(cesti=(True,True),bolle=False,liv=-1.62); luce_cucina_n(); camera(C27C[0],C27C[1],C27C[2],5,(0,0,-1.75)); c=nomina(B.cesti[0],'cestello'); nomina(B.cesti[1],'cestello'); v=B.V[0]; B.V[-3.9].posa(-1.97); B.V[-3.9].o.hide_render=True; H=man27('right'); g=piega27((-3,34,40,18),(-7,58,62,34),(-6,64,66,38),(-8,68,68,40),(30,26,-18,24,30)); p0=cm27(0,0,B.zf+.165); go=np.array([17.,33.,14.]); T0=punta27(H,g,(-.34,-.91,-.24),(-.66,.02,-.75),'i',p0+np.array([-.2,0,-.9])); H.H.duri=[fondo4(H.H,-1.5,1.5,-1.7,1.5,.05,.015)]; n1,n2=np.array([.42,0,.90]),np.array([-.30,.10,-.95]); gK,TK=H.prendi({'t':(p0+n1*.86,-n1),'i':(p0+n2*.86,-n2)},T0,_N27['tronco_'](p0,(0,1,0),.84,-14.,.35),p0+go,g0=g,dice='pomello')
    def anim(f):
        i=f/1.25; giu=sm(fra(i,6,11)); su=sm(fra(i,18,23)); h=.085*(1-giu)+.095*su; c.location=(0,0,B.zf+h); a=1-sm(fra(i,0,6)); via=sm(fra(i,28,39)); t=min(1.,max(0.,fra(i,24,52))); liv=-1.62-.33*t**.9; v.passo(1/FPS,[(0,0,.40,5*math.cos(f*1.1))] if 6<i<12 or 18<i<24 else []); v.posa(liv,v.mulinello(.30*sm(fra(i,24,34))*(1-.6*t),.22,f*.75,.05*sm(fra(i,24,32)))); v.o.hide_render=bool(liv<-1.935)
        p=cm27(0,0,B.zf+h+.165); d=np.array([15.,17.,9.])*max(a,via); H.posa(gK+_N27['APRE10']*.45*max(a,via),spost27(TK,p-p0+d),p0+go+(p-p0)+d); H.mo.hide_render=bool(max(a,via)>.995)
    return dict(n=67,anim=anim,camp=8,lastra=36,mobili=[c]+list(c.children)+[v.o]+H.O,mar=.03,fuori_no=('mano','cestello','acqua'))
# ---------- LA CORRENTE: a sinistra il quadro, con una leva sola che dice CUCINA; a destra, sotto il lavello, una lampada attaccata alla presa. La mano abbassa la leva, e la lampada si spegne
_LEVA27=dict(g=[5.4,24.4,32.3,13.7,.7,74.,82.8,45.9,0.,77.5,85.,47.6,0.,80.,84.5,47.6,22.,34.,6.,34.,34.],T=[[.0779,.2912,.9535,9.8936],[.2684,-.9272,.2612,143.6259],[.9602,.2356,-.1504,12.7727],[0.,0.,0.,1.]],go=[31.,118.,40.])
def quadro27(D,largo,centro,nomi):
    d={a:b for a,b in globals().items()}; d['testo12']=testo4; exec(compile(open('/home/claude/corso/lezioni/comuni/quadro.py').read(),'quadro.py','exec'),d); bpy.context.view_layer.update(); c=bpy.context.scene.camera; w=36./c.data.lens; s=.494*w*D/largo; G=c.matrix_world@Matrix.Translation((-.253*w*D*K,0,-D*K))@Matrix.Scale(s,4)@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Translation(-v3(*centro))
    m,n=mat('muro_m27',c=(.66,.62,.55),r=.9); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':16.,'Detail':6.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.14,'Distance':.02}); n.su('Normal',b.outputs[0]); prima=set(bpy.data.objects); Q_=d['Quadro'](nomi=nomi); mu=scatola('muro',v3(centro[0],centro[1],-1.),(largo*.1012,.05,largo*.118),m,.0); mu['nome']='muro_q27'; H=man27('right')
    g=bpy.data.objects.new('meta27',None); bpy.context.scene.collection.objects.link(g); bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o not in prima and o is not g and o.parent is None]: o.parent=g; o.matrix_parent_inverse=Matrix.Identity(4)
    g.matrix_world=G; mu.visible_shadow=False; bi,q=mat('riga27',c=(.9,.9,.9),r=.8); q.su('Emission Color',(1,1,1,1)); q.su('Emission Strength',.55); d_=(D-9.*s)*K; r=scatola('riga27',(0,0,0),(.0125*w*d_,w*d_,.004),bi,.0); r.matrix_world=c.matrix_world@Matrix.Translation((0,0,-d_)); r.visible_shadow=False; r['nome']='muro_q27'
    area('meta_l27',g.matrix_world@v3(-30,195,85),g.matrix_world@v3(*centro),(3.,3.),24.,(1,.985,.95)); return Q_,H
def presa27(x,y,z):
    b,_=mat('presa_b27',c=(.80,.80,.77),r=.30,coat=.2); d,_=mat('presa_d27',c=(.70,.70,.67),r=.35); n_,_=mat('presa_n27',c=(.010,.010,.010),r=.8); O=[scatola('presa',v3(x,y,z+.35),(1.22,.07,.82),b,.030),scatola('presa',v3(x,y,z+.62),(.735,.05,.52),d,.012)]
    for k in (-1,0,1):
        O.append(scatola('presa',v3(x+k*2.36,y,z+.80),(.226,.06,.49),b,.012))
        for j in (-1.3,0,1.3): V,F=tornio([(.001,0),(.026,0)],20); q=oggetto('presa',V,F,n_); q.matrix_world=Matrix.Translation(v3(x+k*2.36,y+j,z+1.12))@Matrix.Rotation(math.pi/2,4,'X'); O.append(q)
    [o.__setitem__('nome','presa') for o in O]; return O
class Lampada27:
    def __init__(s,p,presa):
        x,y,z=p; ot,_=mat('ott27',c=(.45,.33,.16),m=1.,r=.34); fi,_=mat('filo27',c=(.80,.79,.75),r=.5); V,F=tornio([(.001,0),(.52,0),(.55,.03),(.52,.09),(.16,.14),(.055,.22),(.050,.95),(.001,.95)],64); a=oggetto('lampada',V,F,ot); V,F=tornio([(.62,.86),(.40,1.72),(.385,1.72),(.605,.86)],72,True); b=oggetto('paralume',V,F,None); s.b=b; a.location=b.location=p
        s.m=[]
        for k in (0,1): m,n=mat('para27_%d'%k,c=((.62,.56,.45),(.80,.62,.38))[k],r=.9); n.su('Emission Color',(1.,.70,.36,1)); n.su('Emission Strength',(0.,1.9)[k]); s.m.append(m)
        b.data.materials.append(s.m[1]); px,py,pz=presa; sp=scatola('spina',(px,py-.16,pz),(.10,.24,.10),fi,.03); c=tubo(curva([(px,py-.26,pz),(px,py-.50,pz-.10),(px-.25,py-.55,z+.10),(x+.62,y+.25,z+.05),(x+.45,y,z+.05)],.05,.35),.030,14,fi,'filo'); l=bpy.data.lights.new('luce27','POINT'); l.color=(1.,.72,.42); l.shadow_soft_size=.18; s.l=bpy.data.objects.new('luce27',l); s.l.location=(x,y,z+1.30); bpy.context.scene.collection.objects.link(s.l); s.O=[a,b,sp,c]; [o.__setitem__('nome','lampada27') for o in s.O]; s.sp,s.c=sp,c; s.V=np.array([q.co[:] for q in c.data.vertices]); s.pr=np.array(presa,float); q=np.linspace(1,0,len(s.V)//14); s.w=np.repeat(np.clip(q*1.7-.35,0,1)**1.3,14)[:len(s.V)]; s.w=np.r_[s.w,np.zeros(len(s.V)-len(s.w))]
    def spina(s,d): d=np.array(d,float); s.sp.location=s.sp.location*0+Vector(s.pr+np.array([0,-.16,0])+d); s.c.data.vertices.foreach_set('co',(s.V+s.w[:,None]*d).astype(np.float32).ravel()); s.c.data.update()
    def accendi(s,k): s.b.material_slots[0].material=s.m[1 if k else 0]; s.l.data.energy=46. if k else 0.; s.l.hide_render=not k
C27L=eval(os.environ.get('CAM27L','((-3.55,-8.6,-3.6),(-3.62,0,-5.15),36)'))
@ripresa
def e04_corrente():
    S=sotto_v4(); anta(S); camera(C27L[0],C27L[1],C27L[2],32,(-1.3,1.,-5.5)); pr=(-1.56,2.58,-4.65); presa27(-15.6,-46.5,-26.9); P=Lampada27((-2.35,.75,-7.255),pr); D=man27('right'); Q_,H=quadro27(58.,29.5,(-.9,149.7,0.),('GENERALE','LUCI','CAMERE','CUCINA','BOILER')); g0,T0,go=np.array(_LEVA27['g']),np.array(_LEVA27['T']),np.array(_LEVA27['go'])
    gs=piega27((0,34,40,16),(-3,38,42,18),(-4,56,60,34),(-6,62,64,36),(30,28,-18,24,30)); pc=cm27(pr[0],pr[1]-.22,pr[2])
    def punta(k): a=math.radians(76*k-38); return np.array([0,1.24*math.sin(a)+.10*math.cos(a),1.24*math.cos(a)-.10*math.sin(a)])
    def anim(f):
        i=f/1.25; e=1-sm(fra(i,1,8.5)); d=np.array([.10,-.62,-.10])*e; P.spina(d); w=sm(fra(i,10,19)); q=pc+np.array([d[0]*10,d[2]*10,-d[1]*10])+np.array([16.,-14.,34.])*w; D.posa(gs+_N27['APRE10']*.5*w,punta27(D,gs,(-.42,.18,-.89),(-.80,-.52,.28),'i',q+np.array([.85,.35,-.2])),q+np.array([23.,-13.,33.])); D.mo.hide_render=bool(w>.985)
        f2=f-25; k=1-sm(fra(f2,8,20)); Q_.leva(3,k); P.accendi(i>8.5 and k>.30); v=1-sm(fra(f2,.6,7.6))+sm(fra(f2,20.5,32.5)); d=punta(k)-punta(.5)+np.array([8.5,-17.,7.])*v; g=g0.copy(); g[1:4]-=np.array([10,8,4])*min(1.,v*4); H.posa(g,spost27(T0,d),go+d*.8); H.mo.hide_render=bool(v>.985)
    return dict(n=60,anim=anim,camp=10,lastra=72,mobili=lambda f:([P.sp,P.c]+D.O+(P.O if f>9 else []) if f<25 else [Q_.L[3][3]]+H.O+(P.O if 38<f<44 else [])),mar=.05,fuori_no=('mano','inter_cucina','lampada27'))
# ---------- GUANTI E OCCHIALI: la destra tira su il guanto della sinistra, in due volte; poi due mani prendono gli occhiali e li portano davanti agli occhi (la macchina da presa)
C27G=((0,64,43),(0,9,-4),38)
@ripresa
def e04_guanti():
    tavolo_vero((C27G[0],C27G[1],C27G[2],11,(0,8,-2)),tazza=False); prima=set(bpy.data.objects); _dpi_fila('occhiali_dpi')(); bpy.context.view_layer.update(); OC=[o for o in bpy.data.objects if o not in prima and o.type=='MESH']; [o.__setitem__('nome','occhiali') for o in OC]; MO=[o.matrix_world.copy() for o in OC]
    L=man27('left')
    D=man27('right'); nel,tra,rot,pas=_N27['nel'],_N27['tra'],_N27['rot'],_N27['passa10']; gL=piega27((4,14,18,10),(1,14,18,10),(-3,16,20,12),(-7,18,22,14),(14,6,-4,10,10)); TL=_N27['palmo_a'](L,(.60,.12,-.79),(.10,-1.,.02),(-5.,15.,-3.)); goL=np.array([-30.,9.,27.]); gP=piega27((0,36,42,18),(-4,42,46,20),(-4,58,62,34),(-6,64,66,38),(28,26,-16,22,28))
    Cc,Tc=np.array(C27G[0],float),np.array(C27G[1],float); dv=(Tc-Cc)/np.linalg.norm(Tc-Cc); xv=np.cross(dv,[0,1.,0]); xv/=np.linalg.norm(xv); uv=np.cross(xv,dv); Y180=rot((0,1,0),180); M0=tra(15.,0.,-9.5)@rot((0,1,0),180+12); R1=np.eye(4); R1[:3,:3]=np.c_[xv,uv,-dv]; M1=R1@Y180; M1[:3,3]+=Cc+dv*15.2-uv*.2-(M1[:3,:3]@np.array([0,3.1,3.7]))
    H0={}
    for h,s_,g_ in ((L,1,None),(D,-1,None)):
        q=(M0@np.array([s_*6.9,4.9,-4.5,1.]))[:3]; e=1 if h is D else -1; g=piega27((0,22,30,12),(-3,40,44,20),(-4,58,60,32),(-6,62,64,36),(26*e,24,-12*e,20,24)); T=punta27(h,g,(-.30*e,-.35,-.88),(-.85*e,-.50,.05),'i',q+np.array([.9*e,.2,-.8])); H0[h]=(g,np.linalg.inv(M0)@T,q+np.array([24.*e,6.,34.]))
    def anim(f):
        i=f/1.25; L.H.cuff=tappa27(i,(2,4.6),(7,9.4),(9,9.4),(15,13.6)); u=sm(fra(i,25,41)); M=_N27['slerpT'](M0,M1,u); M[:3,3]+=np.array([0,7.,5.])*math.sin(math.pi*u); X=nel(M); [setattr(o,'matrix_world',X@m) for o,m in zip(OC,MO)]
        gl,Tl,el=H0[L]; tL=(gl,M@Tl,el+(M[:3,3]-M0[:3,3])*np.array([.6,.35,.5])); A=(gL,TL,goL); kL=fra(i,16,25); g,T,e=A if kL<=0 else tL if kL>=1 else pas(kL,A,(gl,M0@Tl,el),arco=(0,5.,2.)); L.posa(g,T,e)
        b,v=L.H.bordo; b=np.array([b[0]*10,b[2]*10,-b[1]*10]); v=np.array([v[0],v[2],-v[1]]); v/=np.linalg.norm(v); n=np.array([.62,.78,.10]); n-=v*(n@v); n/=np.linalg.norm(n); gd,Td,ed=H0[D]
        if i<=15.01: P=b+n*3.9+v*.3; D.posa(gP,punta27(D,gP,(-.66,-.42,-.62),(-.30,-.90,.32),'i',P),P+np.array([24.,2.,33.])); H0['fine']=(gP.copy(),D.T.copy(),P+np.array([24.,2.,33.]))
        else:
            if 'fine' not in H0: anim(15*1.25); L.posa(g,T,e)
            kD=fra(i,15,25); D.posa(*((gd,M@Td,ed+(M[:3,3]-M0[:3,3])*np.array([.6,.35,.5])) if kD>=1 else pas(kD,H0['fine'],(gd,M0@Td,ed),arco=(2.,6.,3.))))
    return dict(n=58,anim=anim,camp=9,lastra=48,mobili=lambda f:L.O+D.O+(OC if f>24*1.25 else []),mar=.03,fuori_no=('mano','occhiali'))
# ---------- UN ALTRO QUARTO DI GIRO, dopo la prova: la bacinella non c'è più, e la carta sotto è bagnata
@ripresa
def e04_quarto():
    S=sotto_v4(); anta(S); cam_bac(); ci=Matrix.Rotation(-.12,3,'Z')@Vector((0,-.15,0)); foglio(carta_mat(S,(ci.x,ci.y,.09))); S.R.outputs[0].default_value=.54; L,D=mani_sifone4(S)
    def anim(f): t=min(1.,max(0.,fra(f/1.25,3,14))); t=.3*t+.7*sm(t); tazza4(S,D,-t/4.,(0,0,0),0.,-8+90*t,0.)
    return dict(n=21,anim=anim,camp=8,lastra=36,mobili=[S.bic]+list(S.bic.children)+D.O,mar=.035,fuori_no=('mano','bicchiere'))
# ---------- SUL TAVOLO, CON LE MANI: la spatola, la carta, la guarnizione. Le stesse riprese di prima (riprese.py), con le mani che fanno il lavoro
if '_ORIG27' not in globals(): _ORIG27={k:R[k] for k in ('e04_carta','e04_guarn')}
W0i27=np.linalg.inv(W0N27:=np.array(W0))
def con27(MB,MB0): return W0i27@np.array(MB)@np.linalg.inv(np.array(MB0))@W0N27
def tiene27(alto=3.4,verso=(-.90,.05,-.44),gomito=(-40.,9.,24.)):
    bpy.context.view_layer.update(); b=next(o for o in bpy.data.objects if o.get('nome')=='bicchiere' and o.parent is None); pb=contorno4([b],np.eye(4)); L=man27('left'); L.H.duri=[lambda W: tondo4(L.H,W,pb,b.matrix_world)]; g,T=pugno27(L,np.array(FO4)+np.array(AX4)*alto,tuple(AX4),verso,3.85); L.posa(g,T,np.array(gomito)); return L
_q27=open('/home/claude/corso/lezioni/E04/riprese.py').read(); _i27=_q27.index('def e04_grasso():'); _q27=_q27[_i27:_q27.index('\ndef ',_i27+20)]
for _a27,_b27 in (('dp=Vector((-.58,.70,-.42)).normalized()','dp=Vector((.46,.70,.54)).normalized()'),('K0=posa4(BO4+AX4*15+Vector((3,3,0)),pd(n1),n1)','K0=posa4(BO4+AX4*15+Vector((3,3,0)),pd(n1),n1) if j==0 else posa4(Vector((16.8,11.,4.6)),dp,np_)'),('K8=posa4(Vector((X+3.6,11,Z+1.)),dp,np_)','K8=posa4(Vector((X+3.6,11,Z+1.)) if j==0 else Vector((X+17,27,Z+24.)),dp,np_)'),('bool(j==1 and v>60)','bool(j==1 and v>65.9)'),('def e04_grasso():','def _grasso27():')):
    assert _q27.count(_a27)==1,_a27; _q27=_q27.replace(_a27,_b27)
exec(compile(_q27,'grasso27.py','exec'),globals())
@ripresa
def e04_grasso():
    d=_grasso27(); an,mo=d['anim'],d['mobili']; pa=next(o for o in bpy.data.objects if o.name.startswith('p.a.spatola')); L=tiene27(); D=man27('right'); an(20.); bpy.context.view_layer.update(); P0=pa.matrix_world.copy(); M=W0i27@np.array(P0); p0=(M@np.array([0,17.6,0,1.]))[:3]; ax=M[:3,1]/np.linalg.norm(M[:3,1]); g,T=pugno27(D,p0,-ax,(.62,.10,.72),1.0,u0=.5)
    def anim(f):
        an(f); bpy.context.view_layer.update(); X=con27(pa.matrix_world,P0); q=(X@np.r_[p0,1])[:3]; D.posa(g,X@T,q*np.array([.55,.4,.45])+np.array([30.,16.,42.])); nas=[o for o in bpy.data.objects if o.get('nome')=='spatola']; D.mo.hide_render=bool(nas and nas[0].hide_render)
    d.update(anim=anim,mobili=lambda f: mo(f)+D.O,fuori_no=('mano','spatola')); return d
C27K=eval(os.environ.get('CAM27K','((-31,33,34),(-4.6,8.4,1.4),58,11,(-5.5,9,1))'))
@ripresa
def e04_carta():
    d=_ORIG27['e04_carta'](); an=d['anim']; c=bpy.context.scene.camera; bpy.data.objects.remove(c); cam_cm(*C27K); L=tiene27(3.0); D=man27('right'); B_=np.array(Matrix.Translation(FO4)@Vector((0,1,0)).rotation_difference(AX4).to_matrix().to_4x4()); g=piega27((4,12,14,8),(-1,12,14,8),(-4,84,92,54),(-8,86,92,56),(20,22,0,34,36))
    def anim(f):
        an(f); e=sm(fra(f,2,16)); u=min(1,max(0,fra(f,66,82)))**1.6; h=sm(fra(f,40,50)); a=max(0,f-15)*.40; r=1.0 if f<40 else mix(1.0,1.6,h); y=mix(17,2.3,e)+(mix(0,5.4,h) if f>=40 else .9*math.sin(max(0,f-15)*.21)**2)+u*15; t=(B_@np.array([r*math.cos(a)*.75,y+1.0,r*math.sin(a)*.75,1.]))[:3]; q=lambda v: B_[:3,:3]@np.array(v,float); lr=.10*math.cos(a); t=t+q((-.82,.05,.54))*1.1; D.posa(g,punta27(D,g,q((-.10-lr,-.985,-.05)),q((-.55,.0,-.83)),'m',t),t+np.array([20.,30.,20.]))
    d.update(anim=anim,mobili=list(d['mobili'])+D.O,fuori_no=('mano','carta')); return d
@ripresa
def e04_guarn():
    d=_ORIG27['e04_guarn'](); an=d['anim']; ga=d['mobili'][0]; L=tiene27(3.0); D=man27('right'); an(0.); bpy.context.view_layer.update(); P0=ga.matrix_world.copy(); B_=np.array(Matrix.Translation(FO4)@Vector((0,1,0)).rotation_difference(AX4).to_matrix().to_4x4()); q=lambda v: B_[:3,:3]@np.array(v,float)
    g1=piega27((0,14,76,14),(-4,46,88,44),(-5,72,92,54),(-8,78,92,56),(8,-6,10,6,6)); g2=g1.copy(); g2[16:21]=[26,30,-10,26,34]; t=(B_@np.array([2.30,7.15,.70,1.]))[:3]; T=punta27(D,g1,q((-.96,-.16,-.22)),q((-.10,-.98,.12)),'i',t)
    def anim(f): an(f); X=con27(ga.matrix_world,P0); k=sm(fra(f,12,18))*(1-sm(fra(f,60,66))); w=sm(fra(f,75,83)); d_=np.array([14.,12.,14.])*w; t_=(X@np.r_[t,1])[:3]; D.posa(g1*(1-k)+g2*k,spost27(X@T,d_),t_+d_+np.array([27.,13.,26.])); D.mo.hide_render=bool(w>.98)
    d.update(anim=anim,mobili=list(d['mobili'])+D.O,fuori_no=('mano','guarnizione')); return d
# ---------- LE RIPRESE DI PRIMA, CON LE MANI: bacinella, cestelli, brocca. Il movimento e la telecamera sono gli stessi; la mano è attaccata al pezzo e va con lui
def in27(o): return W0i27@np.array(o.matrix_world)@W0N27
def specchio27(g,T): g=np.array(g,float).copy(); g[[0,4,8,12,16,18]]*=-1; X=np.diag([-1.,1,1,1]); return g,X@T@X
class Attacca27:
    def __init__(s,lato,o,g,T,p,go,d,segue=(1.,1.,1.)): s.m=man27(lato); s.o,s.g,s.T,s.p,s.go,s.d,s.q=o,np.array(g,float),np.array(T,float),np.array(p,float),np.array(go,float),np.array(d,float),np.array(segue,float); s.p0=None; s.gir=None; s.gof=None
    def posa(s,via=0.):
        bpy.context.view_layer.update(); F=in27(s.o); q=(F@np.r_[s.p,1])[:3]; s.p0=q if s.p0 is None else s.p0; v=sm(via); s.m.posa(s.g+_N27['APRE10']*.6*min(1.,via*3),spost27(F@(s.T if s.gir is None else _N27['rot']((1,0,0),s.gir(q[1]),s.p)@s.T),s.d*v),s.p0+(q-s.p0)*s.q+(s.go if s.gof is None else np.array(s.gof(q[1]),float))+s.d*v); s.m.mo.hide_render=bool(via>.995)
def pomello27(m):
    p=np.array([0,1.65,0]); go=np.array([17.,33.,14.]); g0=piega27((-3,34,40,18),(-7,58,62,34),(-6,64,66,38),(-8,68,68,40),(30,26,-18,24,30)); T0=punta27(m,g0,(-.34,-.91,-.24),(-.66,.02,-.75),'i',p+np.array([-.2,0,-.9])); n1,n2=np.array([.42,0,.90]),np.array([-.30,.10,-.95]); g,T=m.prendi({'t':(p+n1*.86,-n1),'i':(p+n2*.86,-n2)},T0,_N27['tronco_'](p,(0,1,0),.84,-14.,.35),p+go,g0=g0); return g,T,p,go
def mani_cesti27(B):
    q=man27('right'); g,T,p,go=pomello27(q); [bpy.data.objects.remove(o_) for o_ in q.O]; gs,Ts=specchio27(g,T); M=[Attacca27('right',B.cesti[0],g,T,p,go,(5.,12.,30.)),Attacca27('left',B.cesti[1],gs,Ts,p,go*np.array([-1,1,1]),(-5.,12.,30.))]
    for h,v in zip(M,(1,-1)): h.gir=lambda y: tappa27(y,(-15.,0.),(-6.,16.),(3.,30.)); h.gof=lambda y,v=v: (tappa27(y,(-17.,11.),(-6.,7.),(9.,5.))*v,tappa27(y,(-17.,35.),(-8.,22.),(0.,15.),(9.,9.)),tappa27(y,(-17.,24.),(-8.,33.),(0.,38.),(9.,41.)))
    return M
@ripresa
def e04_cesti():
    B=cucina_piena(); cam('A'); [nomina(c,'cestello') for c in B.cesti]; M=mani_cesti27(B)
    def anim(f):
        for k,(cx,v) in enumerate(B.V.items()): z=porta_cesto(B,B.cesti[k],cx,f,6,50); v.passo(1/FPS,[(0,0,.42,9*math.cos(f*.9+k))] if 6<f<28 and B.zf<z<LIV+.35 else []); v.posa(LIV)
        galleggia(B.S,B.V,LIV); [h.posa(max(1-fra(f,0,5),fra(f,50,60))) if max(1-fra(f,0,5),fra(f,50,60))>0 else h.posa(0.) for h in M]
    return dict(n=62,anim=anim,camp=8,lastra=36,mobili=[q for c in B.cesti for q in [c]+list(c.children)]+[v.o for v in B.V.values()]+[q[0] for q in B.S]+[o for h in M for o in h.m.O],mar=.03,fuori_no=('mano','cestello','acqua'))
@ripresa
def e04_alza():
    B=cucina_piena(); cam('A'); [nomina(c,'cestello') for c in B.cesti]; M=mani_cesti27(B)
    def anim(f):
        for k,(cx,v) in enumerate(B.V.items()): z=porta_cesto(B,B.cesti[k],cx,f,4,50); v.passo(1/FPS,[(0,0,.42,9*math.cos(f*.9+k))] if 4<f<28 and B.zf<z<LIV+.35 else []); scola(B,cx,v,f,12,104+k*3,k*2)
        via=max(0.,fra(f,50,60)); [h.posa(min(1.,via)) for h in M]
    return dict(n=115,anim=anim,camp=8,lastra=36,mobili=lambda f:[q for c in B.cesti for q in [c]+list(c.children)]+[v.o for v in B.V.values()]+[q[0] for q in B.S]+([o for h in M for o in h.m.O] if f<63 else []),mar=.03,fuori_no=('mano','cestello','acqua'))
def bordo27(m):
    p=np.array([17.75,10.6,4.5]); go=np.array([15.,20.,36.]); g0=piega27((0,16,20,10),(0,16,20,10),(0,18,22,12),(0,20,24,14),(20,20,-8,14,14)); T0=punta27(m,g0,(-.10,-.52,-.85),(-1.,-.10,.0),'m',(19.6,6.2,-1.5))
    def sdf(P): dx=np.abs(P[:,0]-17.75)-.90; dy=P[:,1]-11.5; return np.where(dy>0,np.hypot(np.maximum(dx,0),dy),np.maximum(dx,dy))
    g,T=m.prendi({'t':((16.7,9.0,5.2),(1.,0,0)),'i':((18.7,6.8,-1.2),(-1.,0,0)),'m':((18.7,6.0,1.0),(-1.,0,0)),'a':((18.7,6.2,3.2),(-1.,0,0))},T0,sdf,p+go,g0=g0); return g,T,p,go
def mani_bac27(o):
    q=man27('right'); g,T,p,go=bordo27(q); [bpy.data.objects.remove(o_) for o_ in q.O]; gs,Ts=specchio27(g,T); s=np.array([-1.,1,1]); M=[Attacca27('right',o,g,T,p,(5.,9.,40.),(12.,16.,26.),(1,1,.55)),Attacca27('left',o,gs,Ts,p*s,go*s,(-12.,16.,26.),(1,1,.55))]; H=M[0].m.H; H.duri=[lambda W: fianco4(H,W)]; return M
@ripresa
def e04_bacinella():
    d=R['n_bacinella'](); an=d['anim']; o=next(q for q in bpy.data.objects if q.get('nome')=='bacinella'); M=mani_bac27(o)
    def anim(f): an(f); [h.posa(min(1.,max(0.,fra(f,46.5,55)))) for h in M]
    d.update(anim=anim,bordo=None,mobili=[o]+[x for h in M for x in h.m.O],mar=.03,camp=8,lastra=36,fuori_no=('mano','bacinella')); return d
@ripresa
def e04_togli():
    d=R['n_via'](); an=d['anim']; o=next(q for q in bpy.data.objects if q.get('nome')=='bacinella'); M=mani_bac27(o); W_=[q for q in bpy.data.objects if q.get('nome') in ('acqua','acqua_bacinella') and q.type=='MESH']
    def anim(f): an(f); [h.posa(min(1.,max(0.,1-fra(f,0,4.5)))) for h in M]
    d.update(n=35,anim=anim,bordo=None,mobili=[o]+W_+[x for h in M for x in h.m.O],mar=.03,camp=8,lastra=36,fuori_no=('mano','bacinella','acqua','acqua_bacinella')); return d
C27B=eval(os.environ.get('CAM27B','((5.4,-7.9,10.2),(1.9,0,1.72),36)'))
def con_brocca27(nome):
    d=R[nome](); an=d['anim']; o=next(q for q in bpy.data.objects if q.get('nome')=='brocca' and q.name.startswith('brocca')); bpy.data.objects.remove(bpy.context.scene.camera); camera(C27B[0],C27B[1],C27B[2],7,(1.8,-.2,.6)); m=man27('left'); p=np.array([-9.9,8.8,0.]); g,T0=pugno27(m,p,(0,1,0),(-.90,0,-.44),.74,u0=.4); _,T1=pugno27(m,p,(0,1,0),(-1.,0,0),.74,u0=.4)
    def anim(f): an(f); bpy.context.view_layer.update(); F=in27(o); q=(F@np.r_[p,1])[:3]; w=sm(fra(math.degrees(math.atan2(F[0,1],F[1,1])),35,95))*sm(fra(q[1],18,34)); m.posa(g,F@_N27['slerpT'](T0,T1,w),q+np.array([-26.,tappa27(q[1],(2.,15.),(26.,4.)),20.])*(1-w)+np.array([-19.,9.,28.])*w)
    d.update(anim=anim,bordo=None,camp=8,lastra=36,mobili=lambda f: [q for q in bpy.data.objects if q.type=='MESH' and q.get('nome') in ('brocca','acqua','getto','secchio','acqua_secchio')]+m.O,mar=.03,fuori_no=('mano','brocca','acqua','secchio')); return d
@ripresa
def e04_brocca(): return con_brocca27('brocca')
@ripresa
def e04_brocche(): return con_brocca27('brocche')
@ripresa
def e04_libera():
    B=cucina_piena(cesti=(False,False),extra=(stracci_messi,)); cam('A'); Z_=np.load(QUI+'panno.npz'); P=Z_['P']; z0=B.zf-float(Z_['zf']); v0,v=B.V[0],B.V[-3.9]; cen=29*58+29; D,L=man27('right'),man27('left')
    gd=piega27((0,34,40,16),(-3,38,42,18),(-4,56,60,34),(-6,62,64,36),(30,28,-18,24,30)); gp=piega27((3,34,36,16),(0,36,38,18),(-3,40,42,22),(-6,46,46,26),(30,30,-12,22,26))
    H_=((B.rosso,D,gd,(-.16,-.25,-.95),(-.45,-.88,.15),'i',(17.,19.,46.),(8.,14.,30.),0,7,39),(B.blu,L,gp,(.30,-.90,-.30),(.62,.10,-.78),'m',gom27,(-10.,24.,18.),2,14,61))
    def anim(f):
        e=sm(fra(f,7,22)); posa_rosso(B,1-e,1-.55*e); B.rosso.location.z+=6.4*sm(fra(f,17,38)); B.rosso.hide_render=bool(f>39); forma(B.blu,P,59*(1-sm(fra(f,14,44)))); B.blu.location=(-3.9,0,z0+7.4*sm(fra(f,34,60))); B.blu.hide_render=bool(f>61); bpy.context.view_layer.update()
        v0.posa(-1.95); v.passo(1/FPS,[(math.sin(f)*.3,math.cos(f*.7)*.3,.45,7*math.sin(f*.8))] if 14<f<46 else []); scola(B,-3.9,v,f,35,102); [setattr(q[0],'hide_render',True) for q in B.S if q[1]==0]
        for o,m,g,d_,p_,dito,go,via,a,b,fine in H_:
            c=o.matrix_world@o.data.vertices[cen].co; lo=1-sm(fra(f,a,b)); q=cm27(c.x,c.y,c.z)+np.array(via)*lo; m.posa(g+_N27['APRE10']*.5*lo,punta27(m,g,d_,p_,dito,q),q+np.array(go(q[1]) if callable(go) else go)); m.mo.hide_render=bool(f>fine or lo>.995)
    return dict(n=106,anim=anim,camp=8,lastra=36,mobili=[B.rosso,B.blu,v.o]+D.O+L.O+[q[0] for q in B.S if q[1]!=0],mar=.03,fuori_no=('mano','acqua','straccio','straccio2'))
C27R=eval(os.environ.get('CAM27R','((4.6,-5.6,4.2),(-1.0,1.3,1.32),50)'))
@ripresa
def e04_apre():
    B=cucina_piena(cesti=(True,True),bolle=False,extra=(getto,)); luce_cucina_n(); camera(C27R[0],C27R[1],C27R[2],5,(-1.4,2.,1.8)); getto_posa.da=11
    for c in B.cesti: nomina(c,'cestello'); c.location=(c.location.x,0,B.zf+.095)
    for v in B.V.values(): v.o.hide_render=True
    le=next(o for o in bpy.data.objects if o.name.split('.')[0]=='leva'); L0=le.matrix_world.copy(); C_=Matrix.Translation((-1.57,2.28,1.33)); D=man27('right'); p0=np.array([-14.2,21.,-22.4]); ax=np.array([.137,.989,.041]); P_=np.array([-.42,-.05,.90]); P_=P_-ax*(P_@ax); P_/=np.linalg.norm(P_); go=np.array([38.,1.,17.])
    g0=piega27((0,34,40,16),(-3,38,42,18),(-4,56,60,34),(-6,62,64,36),(30,28,-18,24,30)); T0=punta27(D,g0,(-.90,.08,-.42),P_,'i',p0-P_*1.2); g,T=D.prendi({'t':(p0+P_*.52,-P_),'i':(p0-P_*.52,P_)},T0,_N27['tronco_'](p0,ax,.52,-7.5,2.6),p0+go,g0=g0,dice='leva')
    def anim(f):
        i=f/1.25; k=sm(fra(i,6,13)); le.matrix_world=C_@Matrix.Rotation(math.radians(21)*k,4,'Y')@C_.inverted()@L0; bpy.context.view_layer.update(); X=con27(le.matrix_world,L0); w=max(1-sm(fra(i,0,6)),sm(fra(i,13.6,20.5))); d=np.array([17.,3.,13.])*w; q=(X@np.r_[p0,1])[:3]
        D.posa(g+_N27['APRE10']*.6*min(1.,w*3),spost27(X@T,d),q+go+d); D.mo.hide_render=bool(w>.995); getto_posa(B,sm(fra(f,11,17)),-1.84,f)
    return dict(n=32,anim=anim,camp=8,lastra=36,mobili=[le,B.g]+list(B.sp)+D.O,mar=.03,fuori_no=('mano','rubinetto','acqua'))
for _n27 in [k for k in R if k.startswith('e04_') or k in ('n_svita','n_avvita')]: R[_n27]=sincro27(R[_n27])
