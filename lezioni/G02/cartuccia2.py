


for _q,_n in (('comuni/spaccato.py','torn_s'),('comuni/viti.py','vite_s'),('comuni/parete.py','Linea'),('comuni/dita.py','Man10')):
    if _n not in globals(): exec(compile(open('/home/claude/corso/lezioni/'+_q).read(),_q,'exec'),globals())
_evg=__import__('os').environ.get
PASSO_C,DYG,YSH,LAS,LSI=.50,2.2,6.35,33.,6.2
def mat4(X,Y,Z,p=(0,0,0)): M=np.eye(4); M[:3,0],M[:3,1],M[:3,2],M[:3,3]=X,Y,Z,p; return M
def cort(v): v=np.array(v,float); return v/np.linalg.norm(v)
def testo_curvo(t,h,r,x,ang,m,nome):
    k=bpy.data.curves.new('t','FONT'); k.body=t; k.size=h*1.38; k.align_x='CENTER'; k.align_y='CENTER'
    try: k.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True)
    except Exception: pass
    o=bpy.data.objects.new('t',k); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces[:])
    for _ in range(3): L=[e for e in bm.edges if e.calc_length()>.22]; bmesh.ops.subdivide_edges(bm,edges=L,cuts=1) if L else None; bmesh.ops.triangulate(bm,faces=bm.faces[:])
    a0=math.radians(ang)
    for v in bm.verts: u,w=v.co.x,v.co.y; a=a0-w/r; v.co=v3(x-u,r*math.cos(a),-r*math.sin(a))
    bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(m); q=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(q); q['nome']=nome; return q
class Cart10:
    def __init__(s):
        G=lambda x=0.: Matrix.Translation(v3(x,0,0))@Matrix.Rotation(math.radians(90),4,'Y'); bi=mat('cart_b10',c=(.80,.80,.78),r=.34,coat=.15)[0]; bl_=mat('cart_blu10',c=(.012,.085,.23),r=.36,coat=.2)[0]; sc=mat('cart_s10',c=(.90,.90,.88),r=.5)[0]; bc=mat('becc10',c=(.74,.76,.76),r=.30,coat=.2)[0]; si=mat('sil_f10',c=(.93,.93,.91),r=.16,coat=.7)[0]; ve=mat('velo_c10',c=(.40,.50,.56),r=.30,coat=.3)[0]; s.si=si
        def t(nome,P,m,x=0.,n=72): o=torn_s(nome,P,m,(0,0,0),n=n); o.matrix_world=G(x); return o
        s.corpo=[t('cartuccia10',[(0,-20.6),(2.28,-20.6),(2.28,-21.45),(2.45,-21.45),(2.45,-1.3),(2.38,-1.1),(1.1,-.3),(.95,0),(0,0)],bi),t('cartuccia10',[(2.40,-20.2),(2.468,-20.2),(2.468,-3.6),(2.40,-3.6)],bl_),testo_curvo('SILICONE',1.65,2.480,-12.6,50,sc,'cartuccia10'),testo_curvo('SANITARIO',.95,2.480,-12.6,92,sc,'cartuccia10')]
        g=vite_s('filetto10',[(.46,-.05),(.64,-.05),(.64,.20)]+fila(.24,1.24,.78,PASSO_C)+[(.64,1.30),(.64,1.50),(.46,1.50)],bi,dict(passo=PASSO_C,alto=.14),72); g.matrix_world=G(); s.filetto=g
        s.punta=t('punta10',[(.46,1.50),(.64,1.50),(.64,1.64),(.50,2.00),(.40,2.50),(.30,2.68),(0,2.74),(0,2.40),(.28,2.34),(.36,1.95),(.46,1.72)],bi); s.dentro=t('silicone',[(0,1.20),(.46,1.16),(.46,.80),(0,.80)],si); s.velo=t('velo10',[(0,1.33),(.46,1.33),(.46,1.30),(0,1.30)],ve)
        n=60; rg=np.random.default_rng(3); an=np.arange(n)*2*math.pi/n; ri=.27+.07*np.sin(3*an+1)+.05*np.sin(7*an)+rg.uniform(-.02,.02,n); V=[tuple(v3(1.33-.10*(k==1)*(1+.6*math.sin(5*a)),r*math.cos(a),r*math.sin(a))) for k in (0,1) for a,r in zip(an,([.46]*n,ri)[k])]; s.rotto=oggetto('velo10',V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],ve); s.rotto['nome']='velo10'
        s.bolla=t('silicone',[(.32*math.cos(q),.36*math.sin(q)) for q in np.linspace(0,math.pi/2,9)]+[(0,-.2),(.32,-.2)],si); s.bolla0=s.bolla.matrix_world.copy()
        P=[(.82,0),(1.10,0),(1.10,1.5),(.95,1.72),(.80,1.95),(.37,7.5),(.26,9.0),(.10,9.0),(.20,7.5),(.52,1.95),(.60,1.45),(.82,1.40)]; nn=cort((1,-.42,.55)); XT=7.55
        def meta(segno,nome): o=torn_s(nome,P,bc,n=72); o.matrix_world=G(); q=scatola('t',(0,0,0),(4.,4.,4.),bc,0.); u=cort(np.cross(nn,(0,1,0))); q.matrix_world=nel(mat4(nn,u,np.cross(nn,u),np.array([XT,0,0])+nn*segno*20.)); return scava_m(o,[q])
        s.nn,s.XT=cort((1,.42,-.55)),XT;
        s.bec=meta(1,'beccuccio10'); s.pb=meta(-1,'beccuccio10'); al=[]
        for k in range(4): b=scatola('beccuccio10',v3(.95,1.22,0),(1.7*K,.17*K,.44*K),bc,.03*K); b.matrix_world=Matrix(W0N@rot((1,0,0),45+90*k)@np.linalg.inv(W0N))@b.matrix_world; al.append(b)
        unisci(s.bec,*al); s.O=s.corpo+[s.filetto,s.punta,s.dentro,s.velo,s.rotto,s.bolla,s.bec,s.pb]; bpy.context.view_layer.update(); s.M0={o.name:o.matrix_world.copy() for o in s.O}; s.fermi=s.corpo+[s.filetto,s.dentro,s.velo,s.rotto]
    def metti(s,G,bx=None,bg=0.,bolla=0.):
        for o in s.fermi: o.matrix_world=nel(G)@s.M0[o.name]
        s.bolla.matrix_world=nel(G@tra(1.10+.30*bolla,0,0))@s.M0[s.bolla.name]@Matrix.Diagonal((1,1,max(.05,bolla),1))
        if bx is not None: s.bec.matrix_world=nel(G@tra(bx,0,0)@rot((1,0,0),bg))@s.M0[s.bec.name]
class Pist10:
    def __init__(s):
        s.A,s.c=attrezzo('pistola_silicone'); L=[o for o in s.A.oggetti('a.pistola_silicone') if o.type=='MESH']; s.L=[]; bpy.context.view_layer.update(); I=s.c.matrix_world.inverted()
        for k,o in enumerate(L):
            if k in (1,5,6,8,9,10): o.hide_render=True; o['nome']='x_'; continue
            o.data=o.data.copy(); M=I@o.matrix_world; V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); A=np.array(M); P=V@A[:3,:3].T+A[:3,3]; P[:,1]+=DYG if k else np.where(P[:,1]>15,DYG,0.); B=np.array(M.inverted()); o.data.vertices.foreach_set('co',(P@B[:3,:3].T+B[:3,3]).astype(np.float32).ravel()); o.data.update(); o['nome']='grilletto10' if k in (4,7) else 'pistola_silicone'; o.parent=None; s.L.append((o,M.copy(),k==4))
            if k==4: s.Vg=P
            if k==3: s.Vm=P
            if k==2: sm=o.material_slots[0].material
        ac=mat('acc_g10',c=(.62,.63,.65),m=1.,r=.28)[0]; ro=mat('levetta_r10',c=(.55,.035,.022),r=.42,coat=.2)[0]
        s.asta=torn_s('asta10',[(0,0),(2.12,0),(2.18,.05),(2.18,.30),(.70,.42),(.45,.75),(.30,.80),(.30,1.0),(0,1.0)],ac); unisci(s.asta,tubo_s([(0,.9,0),(0,LAS-.3,0),(0,LAS,-1.0),(0,LAS,-4.4)],.30,.1,ac,'asta10',.55,20,cavo=False)); Y=33.02+DYG
        s.lev=scava_m(scatola('levetta10',v3(0,Y,-1.5),(1.7*K,5.0*K,.22*K),ro,.06*K),[scatola('t',v3(0,Y,0.),(.86*K,.86*K,1.2*K),ro,0.)]); s.YL=Y
        s.piastra=scava_m(torn_s('pistola_silicone',[(0,5.95),(2.72,5.95),(2.72,6.25),(0,6.25)],sm),[scatola('t',v3(0,6.1,-1.7),(2.36*K,5.8*K,2.*K),sm,0.)]); bpy.context.view_layer.update(); s.p0,s.a0,s.l0=[o.matrix_world.copy() for o in (s.piastra,s.asta,s.lev)]; s.O=[q[0] for q in s.L]+[s.asta,s.lev,s.piastra]; s.perno=np.array([0,28.2+DYG,1.7])
        yf=lambda z: float(s.Vg[np.abs(s.Vg[:,2]-z)<.45][:,1].min()); s.yf=yf
    def metti(s,G,asta,leva=0.,gr=0.):
        s.asta.matrix_world=nel(G@tra(0,asta,0))@s.a0; s.lev.matrix_world=nel(G@rot((1,0,0),-14*leva,(0,s.YL-.1,.85)))@s.l0; s.piastra.matrix_world=nel(G)@s.p0
        for o,m,g in s.L: o.matrix_world=W0@Matrix(G@rot((1,0,0),-13*gr,s.perno) if g else G)@m
GC_=mat4((0,-1,0),(0,0,-1),(1,0,0),(0,YSH,0))
RA_=mat4((-1,0,0),(0,1,0),(0,0,-1),(0,2.47,0))
def scat_(P,c,h,g=0.): return np.max(np.abs(P-np.array(c))-np.array(h),1)-g
_PC={}
def prese_cart10(L,R_,pi):
    if _PC: return _PC
    P=_PC; banco=lambda Q: Q[:,1]+2.47; cil=cil_((0,0,0),(1,0,0),2.47); q=lambda x,a,r=2.47: np.array([x,r*math.cos(math.radians(a)),-r*math.sin(math.radians(a))]); n=lambda a: -np.array([0,math.cos(math.radians(a)),-math.sin(math.radians(a))]); solo=lambda Q: np.where(Q[:,0]<.2,np.minimum(cil(Q),banco(Q)),banco(Q))

    go=np.array([-22.,15.,27.]); P['tiene']=L.prendi({'i':(q(-7.4,98),n(98)),'m':(q(-9.4,104),n(104)),'a':(q(-11.4,102),n(102)),'p':(q(-13.2,92),n(92)),'t':(q(-6.6,-78),n(-78))},palmo_a(L,(.10,-.30,-.95),(0,-1.,.25),np.array([-10.2,5.0,.6])),solo,go=go,dice='tiene la cartuccia',prove=4)+(go,)

    th=math.radians(48); Xs=cort((-.55,0,.883)); v=np.cross(Xs,(0,1,0)); P['cutter']=R_.pugno((0,9.4,0),-np.array([0,math.cos(th),0])+Xs*math.sin(th),v,1.02,u0=.7)

    go3=np.array([18.,20.,26.]); rb=lambda x: np.interp(x,[-.2,1.5,1.95,7.5,9.],[1.32,1.32,.84,.42,.30])
    def be(Q): x=Q[:,0]; ra=np.hypot(Q[:,1],Q[:,2])-rb(x); al=np.maximum(-x,x-9.); return np.where((ra>0)&(al>0),np.hypot(np.maximum(ra,0),np.maximum(al,0)),np.maximum(ra,al))
    te_=unione_(tronco_((0,0,0),(1,0,0),2.47,-24,-1.3),tronco_((0,0,0),(1,0,0),1.5,-1.3,-.4)); sb=lambda Q: np.minimum(np.minimum(be(Q),te_(Q)),banco(Q)); sc_=lambda w: np.array([0,math.sin(math.radians(w)),math.cos(math.radians(w))])
    gp=np.array([-3,34,30,12, 0,40,32,12, 3,42,34,12, 5,38,44,22, 40,24,20,10,5],float)
    def tocchi(d,W): return {k:(np.array([x,0,0])+sc_(w+d)*rb(x),-sc_(w+d)) for k,x,w in (('i',.80,W+84),('m',2.7,W+88),('a',4.5,W+92),('t',1.9,W-92))}
    def appoggia(W):
        ct=tocchi(0,W); A_,N_,_,_=R_.punti(gp,np.eye(4)); X=np.array([v for k in ct for v in (A_[k],A_[k]+2.*N_[k])]); Y=np.array([v for k in ct for v in (ct[k][0],ct[k][0]+2.*ct[k][1])]); mx,my=X.mean(0),Y.mean(0); U,_,Vt=np.linalg.svd((X-mx).T@(Y-my)); R3=Vt.T@np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))])@U.T; T=np.eye(4); T[:3,:3]=R3; T[:3,3]=my-R3@mx; return T
    pw=lambda T: (lambda v: math.degrees(math.atan2(v[1],v[2])))((T@np.array([3.9,5.6,.9,1.]))[:3])
    WB=52.+36.-pw(appoggia(52.)); T0=appoggia(WB)
    def tre(d,T=None,g0=None): return R_.prendi(tocchi(d,WB),T0 if T is None else T,sb,go=go3,dice=f'beccuccio {d}',**(dict(ferma=True,g0=g0,prove=1,dita=.8) if T is not None else dict(prove=5,g0=gp,storta=.6,polso=50.)))
    g,T=tre(0); G_={0:g}
    for d in (-20,-41,20,41): G_[d]=tre(d,T,G_[d-20*np.sign(d)] if abs(d)>20 and d-20*np.sign(d) in G_ else G_[20*np.sign(d)] if abs(d)>20 else g)[0]
    P['bec']=(g,T,go3); P['bec_d']=(np.array([-41,-20,0,20,41.]),np.array([G_[d] for d in (-41,-20,0,20,41)]))

    zz=np.linspace(1.6,11.8,24); yy=np.array([pi.yf(z) for z in zz]); go4=np.array([9.,62.,13.]); lev=lambda Q: scat_(Q,(0,pi.YL,-1.5),(.85,.12,2.5))
    LP=rot((1,0,0),-14,(0,pi.YL-.1,.85)); LI=np.linalg.inv(LP)
    def pist(nome,t,gr,T=None,g0=None,leva=1,dz=0.):
        A=rot((1,0,0),-13*gr,pi.perno); Ai=np.linalg.inv(A); w=A[:3,:3]@cort((.22,.975,0)); f=lambda z: (A@np.array([-.80,pi.yf(z)-.04,z,1.]))[:3]
        def gri(Q): q=Q@Ai[:3,:3].T+Ai[:3,3]; y=np.interp(q[:,2],zz,yy); return np.max(np.c_[np.abs(q[:,0])-.40,np.abs(q[:,1]-y-.42)-.42,np.abs(q[:,2]-6.8)-5.2],1)
        ma=lambda Q: np.maximum((np.hypot(Q[:,0]/1.02,(Q[:,1]-31.75-.155*Q[:,2])/1.19)-1)*1.05,np.maximum(2.2-Q[:,2],Q[:,2]-13.7)); fl=tronco_((0,0,0),(0,1,0),2.74,28.5,29.5); as_=tronco_((0,0,0),(0,1,0),.32,33.,66.)
        co=lambda Q: np.min([ma(Q),gri(Q),fl(Q),as_(Q),scat_(Q,(0,31.2,0),(1.35,1.9,1.9)),scat_(Q,(0,17.,0),(2.9,11.4,2.9))]+([lev(Q)] if leva==1 else [lev(Q@LI[:3,:3].T+LI[:3,3])]),0)
        ct={'i':(f(4.5+dz),w),'m':(f(6.6+dz),w),'a':(f(8.7+dz),w),'p':(f(10.6+dz),w),'t':t}; k=dict(ferma=True,g0=g0,prove=2,polso=60.) if T is not None else dict(prove=5,storta=1.,fermo=.06,polso=45.,dita=1.2,g0=np.array([0,4,58,42]*4+[20,14,0,20,16],float))
        return R_.prendi(ct,R_.pugno((0,32.85,7.),(0,-.155,-1.),(.985,.17,0),1.12)[1] if T is None else T,co,go=go4,dice=nome,**k)
    fia=((-1.37,31.0,.9),(1,0,0)); g,T=pist('pistola',fia,0.); P['gr0']=(g,T,go4); P['gr1']=pist('grilletto tirato',fia,1.,T,g)[0];

    TL=np.array([[.9332,-.1104,-.3419,.115],[.0621,.9869,-.149,35.795],[.3538,.1178,.9279,6.2888],[0,0,0,1.]]); TL=tra(.15,.1,0)@rot((1,0,0),-5.,(0,34.,4.5))@TL; gl=np.array([-11,18,12,24,-14,10,32,48,-9,-3,37,38,-7,0,38,0,19,-29,13,24,0],float); lp=(LP@np.array([.05,pi.YL+.13,-1.9,1.]))[:3],LP[:3,:3]@np.array([0,-1.,0])
    P['TL']=TL; P['lev0']=pist('pollice sulla levetta',((.05,pi.YL+.13,-1.9),(0,-1,0)),0.,TL,gl,1,.6)[0]; P['lev1']=pist('levetta premuta',lp,0.,TL,P['lev0'],2,.6)[0]; P['pronto']=P['lev0'].copy(); P['pronto'][16:21]=[19,-29,12,-11,-6]

    go5=np.array([-19.,LAS+21.,-3.]); h=LAS; P['gancio']=L.prendi({'i':((.05,h-.30,-3.8),(0,1,0)),'m':((.05,h-.30,-2.2),(0,1,0)),'t':((.05,h+.30,-3.1),(0,-1,0))},palmo_a(L,(.30,-.94,.12),(.94,.30,0),np.array([-2.9,h+3.4,-2.5])),lambda Q: np.minimum(tronco_((0,0,0),(0,1,0),.30,0,LAS+.1)(Q),tronco_((0,h,0),(0,0,-1),.30,0,4.4)(Q)),go=go5,dice='gancio',prove=4)+(go5,)

    go6=np.array([-42.,25.,-14.]); fi=lambda Q: np.minimum(cil(Q),Q[:,1]-.15); T6=palmo_a(L,(.70,-.40,.59),(0,-1.,-.10),np.array([-11.8,5.2,-1.6])); g6=np.array([0,34,40,24]*4+[8,14,0,18,16],float); ct={}
    for k,v in L.punti(g6,T6)[0].items(): an=math.degrees(math.atan2(-v[2],v[1])); an=max(-80.,min(78.,an)); ct[k]=(q(v[0],an),n(an))
    P['infila']=L.prendi(ct,T6,fi,go=go6,g0=g6,dice='infila la cartuccia',prove=4,tt=.8,storta=.6)+(go6,); return P
CGA=eval(_evg('CAMGA','((-21.5,16.6,15.6),(-2.6,2.6,-.1),50,11,(-1.8,2.6,0))')); CGB=eval(_evg('CAMGB','((55,36,59),(17,16.6,0),35,11,(12,15,0))')); CGC=eval(_evg('CAMGC','((-28,20,50),(8.5,13.6,-1),29,11,(-4,6,1))'))
@ripresa
def g02_cartuccia():
    banco_panno(CGA); S=bpy.context.scene; C1=S.camera; cam_cm(*CGB); C2=S.camera; cam_cm(*CGC); C3=S.camera; S.camera=C1; C=Cart10(); pi=Pist10(); A_,cu=attrezzo('cutter'); OC=[o for o in A_.oggetti('a.cutter') if o.type=='MESH']; L,R_=Man10('left'),Man10('right'); P=prese_cart10(L,R_,pi)
    ca=mat('kraft10',c=(.50,.36,.21),r=.92)[0]; fo=bl('carta',-26,2.5,.02,.06,-9.5,11.,ca,.01); sil=Linea([(-14.9+LSI*u,.30+.05*math.sin(9*u),2.0+.12*math.sin(6*u)) for u in np.linspace(0,1,20)],.026,C.si,'silicone',.3) if 'Linea' in globals() else None
    bpy.context.view_layer.update(); I_=cu.matrix_world.inverted(); LV=[I_@OC[3].matrix_world@v.co for v in OC[3].data.vertices]; j_=min(LV,key=lambda q: q.y); yc,zc=j_.y,j_.z

    def lama(t,e): Y=cort(t); Z=-cort(np.array(e,float)-Y*(np.array(e,float)@Y)); return mat4(np.cross(Y,Z),Y,Z)
    M1=lama((0,.42,.91),(0,-1,0)); M2=lama((.80,.42,.43),(0,-1,.1)); nn=C.nn; t3=cort((.47,.47,.75)); t3=cort(t3-nn*(t3@nn)); M3=lama(t3,(0,-1,-.2)); e1,e3=-M1[:3,2],-M3[:3,2]; GOC=np.array([10.,16.,21.])
    def taglia(M,q,s,sega): return tra(*(np.array(q)+(-M[:3,2])*s-M[:3,1]*(1.7+sega)+M[:3,2]*.89))@M
    bx0,TR=1.40,.5*1.5; Ga=RA_
    def cutter(G):
        cu.matrix_basis=W0@Matrix(Ga@G); T=Ga@G@P['cutter'][1]; m=(Ga@G@np.r_[(0,12.5,0),1])[:3]; R_.posa(P['cutter'][0],T,m+Ga[:3,:3]@GOC)
    fuori=lambda v,d: tra(*(np.array(d,float)*v))
    def parte1(i):
        C.metti(Ga,bx=bx0,bolla=0.); L.posa(P['tiene'][0],Ga@P['tiene'][1],(Ga@np.r_[P['tiene'][2],1])[:3]); [setattr(o,'hide_render',False) for o in C.fermi]; ta=i<24

        u=max(0.,(i-9.2)/2.6); q=min(1.,u); Gp=Ga@tra(1.5*q+.9*min(1.,max(0,(u-1)*1.2)),-(2.47-.52)*q*q,.7*q)@rot((0,0,1),-70*q,(2.,0,0)); C.punta.matrix_world=nel(Gp)@C.M0[C.punta.name]; bu=cresce(i,16.2,17.); C.velo.hide_render=bu>.5; C.rotto.hide_render=bu<=.5; b=cresce(i,16.8,20.); C.bolla.hide_render=b<=0 or i>=24; C.metti(Ga,bx=bx0,bolla=b); C.velo.hide_render=bu>.5; C.dentro.hide_render=False
        mano=True; [setattr(o,'hide_render',True) for o in (C.bec,C.pb)]
        if ta:
            [setattr(o,'hide_render',False) for o in OC]
            if i<13.2: s=-2.3+3.6*cresce(i,3.2,10.); v=cresce(i,10.6,13.4); cutter(fuori(v,(1.2,2.6,3.4))@taglia(M1,(1.50,0,0),s,.55*math.sin(2*math.pi*i/2.6)*(3.<i<10.)))
            else:
                e=cresce(i,12.6,15.4); dentro=cresce(i,15.2,16.6)-cresce(i,17.6,18.6); v=cresce(i,18.4,22.); tp=np.array([1.55,.05,.0])+np.array([2.4,1.0,1.4])*(1-e)-np.array([.52,.10,0])*dentro; G2=tra(*tp)@M2@tra(0,-yc,-zc)
                X=slerpT(fuori(1.,(1.2,2.6,3.4))@taglia(M1,(1.50,0,0),1.3,0),G2,e) if e<1 else G2; cutter(fuori(v,(20.,17.,24.))@X)
            fu=i>21.6; R_.mo.hide_render=fu; [setattr(o,'hide_render',fu) for o in OC]; return

        [setattr(o,'hide_render',True) for o in OC]; [setattr(o,'hide_render',False) for o in (C.bec,)]; t0,tw,N=26.,2.9,4; gi=0.; ma=26.; di=-1.; ap=0.; k=min(N-1,int(max(0,i-t0)//tw)); w=i-t0-k*tw
        if i>=t0: a=cresce(w,0,tw*.64); r=cresce(w,tw*.64,tw); gi=135*(k+a); ma=26-52*a+(52*r if k<N-1 else 0.); di=-1+2*a-(2*r if k<N-1 else 0.); ap=math.sin(math.pi*r) if k<N-1 else 0.
        gi=min(gi,540.); app=1-cresce(i,24.,26.); bx=bx0-TR*gi/540.+2.1*app; tg=i>=45.2; C.bolla.hide_render=True; C.metti(Ga,bx=bx,bg=-gi); C.bec.hide_render=False; C.pb.hide_render=False
        Gb=Ga@tra(bx,0,0)@rot((1,0,0),-gi); u=max(0.,(i-45.2)/2.2); q=min(1.,u); cad=tra(-1.0*q,-(2.47-.30)*q*q,1.5*q)@rot((0,0,1),-38*q,(bx+8.2,0,0)); C.pb.matrix_world=nel(Ga@cad@np.linalg.inv(Ga)@Gb)@C.M0[C.pb.name]
        te=t0+N*tw
        if i<te+3.: v=cresce(i,te,te+3.); h=1. if i<t0 else 0.; g=np.array([np.interp(41*di,P['bec_d'][0],q_) for q_ in P['bec_d'][1].T])+APRE10*(.55*ap+1.3*min(1.,v*7)); T=Ga@tra(bx+12.*v*v,20.*v,30.*v*v)@rot((1,0,0),ma)@P['bec'][1]; T[:3,3]-=(T[:3,:3]@R_.H.D)*1.0*ap; go=(Ga@np.r_[P['bec'][2]+np.array([bx+12*v*v,20*v+.05*ma,30*v*v]),1])[:3]; R_.posa(g,T,go); return
        [setattr(o,'hide_render',False) for o in OC]; s=-1.7+2.9*cresce(i,42.8,46.); v=1-cresce(i,te+3.,42.8)+cresce(i,46.6,50.); q3=(np.array([C.XT+bx,0,0])); cutter(fuori(v,(17.,17.,24.))@taglia(M3,q3,s,.5*math.sin(2*math.pi*i/2.4)*(42.8<i<46))); fu=i>49.3; R_.mo.hide_render=fu; [setattr(o,'hide_render',fu) for o in OC]

    def pist(o,g): c,s_=math.cos(math.radians(g)),math.sin(math.radians(g)); return mat4((0,0,-1),(c,s_,0),(s_,-c,0),o)
    GB=pist((-14.5,15.2,0),4.); AV,IN=7.6,28.15
    def con_pist(G,asta,leva,gr,g,go=(9.,62.,13.),T_=None): pi.metti(G,asta,leva,gr); T=G@(P['gr0'][1] if T_ is None else T_); R_.posa(g,T,(G@np.r_[go,1])[:3]); R_.mo.hide_render=False
    def cart_in(Gc,bx): C.metti(Gc,bx=bx,bg=-360.); [setattr(o,'hide_render',True) for o in (C.punta,C.pb,C.bolla,C.velo,C.rotto,C.dentro)]; C.bec.hide_render=False
    bf=bx0-TR
    def parte2(i):
        [setattr(o,'hide_render',True) for o in OC+[fo]]; va=cresce(i,52.6,54.4)*(1-cresce(i,69.6,71.6)); le=cresce(i,54.6,56.8)*(1-cresce(i,68.4,69.8)); asta=AV+(IN-AV)*cresce(i,59.8,67.8); g=(P['lev0']*(1-le)+P['lev1']*le)*va+P['pronto']*(1-va); con_pist(GB,asta,le,0.,g,T_=P['TL'])

        Tg=GB@tra(0,asta,0)@P['gancio'][1]; gg=(GB@tra(0,asta,0)@np.r_[P['gancio'][2],1])[:3]; X=(P['gancio'][0],Tg,gg); e=cresce(i,68.9,71.6); p=GB@GC_; pr=cresce(i,72.6,75.4); giu=cresce(i,75.2,77.6); u=cresce(i,68.9,72.8)
        al=27*(1-giu); Gc=p@tra(max(0.,4.65*math.sin(math.radians(al))-.2),0,0)@rot((0,0,1),al,(-21.3,-2.2,0))@tra(-1.2*(1-pr)*0,7.5*(1-pr),0); Gc=tra(*(np.array([4.,27.,12.])*(1-u)))@Gc
        if i<59.6: v=1-cresce(i,56.,59.4); X=(P['gancio'][0]+APRE10*.9*min(1.,v*2),tra(*(np.array([20.,6.,22.])*v))@Tg,gg+np.array([20.,6.,22.])*v)
        elif i>68. and i<71.: v=cresce(i,68.,71.); X=(P['gancio'][0]+APRE10*.9*min(1.,v*3),tra(*(np.array([18.,10.,26.])*v))@Tg,gg+np.array([18.,10.,26.])*v)
        elif i>=71.: v=cresce(i,77.4,80.); T=Gc@P['infila'][1]; X=(P['infila'][0]+APRE10*.8*min(1.,v*3),tra(*(np.array([9.,22.,2.])*v+np.array([0,1.5,0])*math.sin(math.pi*min(1,v*1.4))*(v<.7)))@T,(p@np.r_[P['infila'][2],1])[:3]+np.array([4.,27.,12.])*(1-u)*.6+np.array([9.,20.,2.])*v)
        L.posa(*X); cart_in(Gc,bf); [setattr(o,'hide_render',i<69.) for o in C.corpo+[C.filetto,C.bec]]; L.mo.hide_render=i<56. or i>79.7
    def parte3(i):
        [setattr(o,'hide_render',True) for o in OC]; fo.hide_render=False; k=0.; gr=0.; av=0.
        for t,q_ in ((93.4,.08),(98.4,.40),(103.4,.52)): k+=q_*cresce(i,t+.3,t+2.6); av+=.14*cresce(i,t,t+2.6); gr=max(gr,cresce(i,t,t+2.6)*(1-cresce(i,t+3.,t+4.8)))
        lu=YSH-(bf+C.XT); GP=pist((-15.+LSI*k,.42,2.),30.); GP=GP@tra(0,-lu,0); asta=IN-(IN-YSH-20.6)*cresce(i,86.5,91.)-av; g=P['gr0'][0]*(1-gr)+P['gr1']*gr; con_pist(GP,asta,0.,gr,g,(4.,62.,13.)); cart_in(GP@GC_,bf); [setattr(o,'hide_render',False) for o in C.corpo+[C.filetto,C.bec]]
        v=1-cresce(i,82.6,86.4)+cresce(i,91.2,95.); Tg=GP@tra(0,asta,0)@P['gancio'][1]; gg=(GP@tra(0,asta,0)@np.r_[P['gancio'][2],1])[:3]; L.posa(P['gancio'][0]+APRE10*.9*min(1.,v*2),tra(*(np.array([20.,8.,20.])*v))@Tg,gg+np.array([20.,8.,20.])*v); L.mo.hide_render=v>.985
        if sil: sil.metti(k)
    tutti=[o for o in S.objects if o.type=='MESH']
    def anim(f):
        i=f/1.25; q=0 if i<50.5 else 1 if i<80.5 else 2; S.camera=(C1,C2,C3)[q]; R_.manica=(34.,75.,170.)[q]; L.manica=34. if q==0 else 60.; [setattr(o,'hide_render',q==0) for o in pi.O]; sil and setattr(sil.o,'hide_render',q<2 or i<93.4); fo.hide_render=q<2
        if q: [setattr(o,'hide_render',True) for o in (C.punta,C.pb,C.bolla)]
        (parte1,parte2,parte3)[q](i)
        if q==0: C.punta.hide_render=False
    def mob(f):
        i=f/1.25
        if i<.5 or 50.5<i<52.5 or 80.5<i<82.5: return tutti
        return OC+R_.O+[C.punta,C.velo,C.rotto,C.bolla,C.bec,C.pb] if i<50.5 else [pi.asta,pi.lev]+R_.O+L.O+C.corpo+[C.filetto,C.bec] if i<80.5 else pi.O+R_.O+L.O+C.corpo+[C.filetto,C.bec]+([sil.o] if sil else [])
    return dict(n=138,anim=anim,camp=10,lastra=60,mobili=mob,mar=.02,ricalco=False,fuori_no=('mano','cutter','pistola_silicone','asta10','carta','panno','cartuccia10','silicone'))
