


import hashlib,json as _jt
PRT5=os.environ.get('PRESET5','/home/claude/corso/lezioni/M05/prese_tavolo.json')
def memoT5(nome,dati,fa):
    ch=nome+'_'+hashlib.md5(repr([np.round(np.array(d,float),3).tolist() for d in dati]).encode()).hexdigest()[:8]; leggi=lambda: _jt.load(open(PRT5)) if os.path.exists(PRT5) else {}; J=leggi()
    if ch not in J:
        g,T=fa(); J=leggi(); J[ch]=[np.round(g,3).tolist(),np.round(T,5).tolist()]; q=PRT5+f'.{os.getpid()}'
        with open(q,'w') as h: _jt.dump(J,h)
        os.replace(q,PRT5)
    return np.array(J[ch][0]),np.array(J[ch][1])
def uni5(v): v=np.array(v,float); return v/np.linalg.norm(v)
def adagia5(m,ct,g,altri=()):
    A_,N_,_,_=m.punti(g,np.eye(4)); X=[]; Y=[]
    for k,(p,d) in ct.items(): d=uni5(d); p=np.array(p,float); X+=[A_[k],A_[k]+2.*N_[k]]; Y+=[p,p+2.*d]
    for a,b,w in altri: X+=[np.array(a,float)]*w; Y+=[np.array(b,float)]*w
    X,Y=np.array(X),np.array(Y); mx,my=X.mean(0),Y.mean(0); U,_,Vt=np.linalg.svd((X-mx).T@(Y-my)); R=Vt.T@np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))])@U.T; T=np.eye(4); T[:3,:3]=R; T[:3,3]=my-R@mx; return T
def palmo_l5(m): c=np.array([1.6*(1 if m.dx else -1),-1.2,1.6]); return c,c+m.H.P*3.,c+m.H.D*3.
def presaT5(m,nome,ct,g,sdf,go,altri=(),T=None,**k):
    T0=adagia5(m,ct,g,altri) if T is None else T; ct={q:(np.array(a,float),uni5(b)) for q,(a,b) in ct.items()}; k={**({'ferma':True,'prove':1,'dita':.8} if T is not None else {}),**k}
    return memoT5(nome,[*[x for q in sorted(ct) for x in ct[q]],g,go,T0,[v for v in k.values() if isinstance(v,(int,float))]],lambda: m.prendi(ct,T0,sdf,go=np.array(go,float),g0=g,dice=nome,**k))
def dopo5(M,p): return (np.array(M)@np.r_[np.array(p,float),1.])[:3]
def arriva5(X,e,off,apre=.9): off=np.array(off,float)*e; T=np.array(X[1]).copy(); T[:3,3]+=off; return X[0]+APRE5*apre*min(1.,e*5),T,np.array(X[2],float)+off*1.1
# ---------------------------------------------------------------- la mano destra sulla pinza: un manico nel palmo, le quattro dita intorno all'altro, il pollice verso le punte
YM5=[6.5,7.,8.,9.,10.,11.,12.,13.,14.,15.,16.,17.,18.]; XM5=[.55,.725,1.09,1.445,1.675,1.80,1.795,1.71,1.60,1.47,1.35,1.25,1.25]
def ang_pinza5(mz): return math.degrees(math.asin((mz-.12)/6.2))
def prese_pinza5(m):
    c0,cP,cD=palmo_l5(m); C=np.array([-2.37,13.2,0.]); go=C+np.array([.5,0,1.5])+26*uni5((-.25,.72,.64)); g0=np.array([0,40,66,26, 0,44,70,28, 0,46,72,28, 0,48,72,30, 24,14,0,18,12],float); xc=lambda y: float(np.interp(y,YM5,XM5)); R={}
    def cose(mz):
        B=ruota5((0,0,1),2*ang_pinza5(mz),(0,6.2,0)); Bi=np.linalg.inv(B)
        def manico(Q,s): y=Q[:,1]; ra=np.hypot(Q[:,0]-s*np.interp(y,YM5,XM5),Q[:,2])-.57; al=np.maximum(6.6-y,y-18.); return np.where(al>0,np.hypot(np.maximum(ra,0),al),ra)
        sdf=lambda Q: np.minimum(np.minimum(manico(Q,-1),manico(Q@B[:3,:3].T+B[:3,3],1)),np.minimum(scatola5((0,6.1,0),(.95,1.1,.5))(Q),scatola5((0,2.8,0),(.55,2.8,.3))(Q)))
        ct={}
        for k,y,a in (('i',10.2,-14),('m',12.1,-8),('a',14.0,-8),('p',15.7,-12)): q=math.radians(a); n=np.array([math.cos(q),0,math.sin(q)]); ct[k]=(dopo5(Bi,np.array([xc(y),y,0])+n*.57),-(Bi[:3,:3]@n))
        q=math.radians(72); n=np.array([-math.cos(q),0,math.sin(q)]); ct['t']=(np.array([-xc(8.2),8.2,0])+n*.57,-n); return ct,sdf
    ct,sdf=cose(.30); al=[(c0,C+[-1.5,.3,0],4),(cP,C+[1.5,.3,0],3),(cD,C+3*np.array([0,-.34,-.94])+[-1.5,.3,0],2)]; g,T=presaT5(m,'pinza',ct,g0,sdf,go,al,storta=.5,fermo=.03,polso=50.,prove=4); R[.30]=g
    for mz in (.10,.55,.90): c_,s_=cose(mz); R[mz]=presaT5(m,f'pinza{int(mz*100)}',c_,g,s_,go,T=T)[0]
    M_=sorted(R); return M_,np.array([R[q] for q in M_]),T,go
def sulla_pinza5(P,M,mz): M_,G_,T,go=P; M=np.array(M); return np.array([np.interp(mz,M_,q) for q in G_.T]),M@ruota5((0,0,1),ang_pinza5(mz),(0,6.2,0))@T,dopo5(M,go)
# ---------------------------------------------------------------- la valvola si smonta
def smonta5t(nuovo=False):
    tavolo5(eval(_evm('CAM5E2','((1.0,31,36),(1.0,.6,-1.0),62,18,(1,1.5,2))'))); D=mats5(); P=pezzi5v(D,LB5,punta=PT5,film=True,presa=PRESA5); via5(P,'parete','dado_tubo','gomma_tubo','tubo','acqua','disco'); P['disco']=disco5(not nuovo,'guarn9'); ps=math.radians(32.); X0,Z0=-5.5,1.5
    gi=lambda t: Matrix.Translation((X0,1.95*math.cos(t)-.05*math.sin(t)+.004,Z0))@Matrix.Rotation(ps,4,'Y')@Matrix.Rotation(t,4,'Z'); g0=posa_t5()[1]; g1=.0730; G=gi(g0); a_=G.to_3x3()@Vector((1,0,0)); av=Vector((a_.x,0,a_.z)).normalized(); b_=(G.to_3x3()@Vector((0,0,1))).normalized(); y_=(G.to_3x3()@Vector((0,1,0))).normalized(); Gn=np.array(G); an,yn,bn=[np.array(q) for q in (a_,y_,b_)]; su=np.array([0,1.,0])
    piano=lambda x,h,z,x0,gira: asse5((x,h,z),(0,1,0),x0,gira); mette5(P['dado'],piano(-4.3,.394,6.2,-1.72,12)); mette5(P['rondella'],piano(-.5,.094,6.3,-1.24,0))

    Z=Pinza5(); Cg=Gambe5(P['copiglia']); e=math.radians(16.5); Yp=b_*math.cos(e)+y_*math.sin(e); A1=base5(G@Vector((PX5,PY5-.70,1.77-.22)),-a_,Yp); A2=base5(G@Vector((PX5,PY5+.64,1.77-.12)),-a_,Yp); rel=G.inverted()@A2; oc=Vector((PX5,PY5+.64,1.77)); op=A2.inverted()@(G@oc)
    be,al=math.radians(25),math.radians(60); Y3=np.array([math.cos(al)*math.cos(be),math.sin(be),math.sin(al)*math.cos(be)]); ch,sh=float(rel.to_3x3().col[1].y),float(rel.to_3x3().col[2].y); ly=-.25; th=al+math.acos((-ch-ly*Y3[1])/(math.cos(be)*math.sqrt(1-ly*ly))); lg=np.array([math.cos(th)*math.sqrt(1-ly*ly),ly,math.sin(th)*math.sqrt(1-ly*ly)]); Z3=uni5(-(lg+ch*Y3)/sh); X3=np.cross(Y3,Z3)
    C1=Vector((3.7,.46,5.6)); M3=Matrix(np.c_[X3,Y3,Z3].tolist()).to_4x4(); M3=Matrix.Translation(C1-(M3@op))@M3; po=M3@rel.inverted(); Rp=po.to_3x3(); d_=Rp@Vector((0,1,0)); ey=Vector((d_.x,0,d_.z)).normalized(); sg=1. if (Rp@Vector((0,0,1))).y>0 else -1.; zz=Vector((0,sg,0)); Pi=Matrix.Translation(Vector((C1.x,.085,C1.z)))@Matrix((ey.cross(zz),ey,zz)).transposed().to_4x4()@Matrix.Translation(-oc)

    dp=Vector((-.42,0,.91)).normalized(); tp=.072; zp=(dp*math.cos(tp)-Vector((0,1,0))*math.sin(tp)).normalized(); xp=Vector((0,1,0)).cross(zp).normalized(); Pp=Matrix.Translation((6.0,.56+.004,5.2))@Matrix((xp,zp.cross(xp),zp)).transposed().to_4x4()@Matrix.Translation((-PX5,-PY5,1.57)); Pp=Matrix.Translation(-dp*1.8)@Pp
    t2=math.asin((5.2-.565)/LB5); Ba=Matrix.Translation((5.6,.565,-8.6))@Matrix.Rotation(math.radians(13),4,'Y')@Matrix.Rotation(t2,4,'Z')@Matrix.Translation((-PX5,-PY5,0))

    H=Dita5('right'); G1=gi(g1); fp=Vector((-.40,0,.917)).normalized(); xf=Vector((0,1,0)); pf=Matrix.Translation((9.6,1.194,3.4))@Matrix((-fp,xf,(-fp).cross(xf))).transposed().to_4x4()@Matrix.Translation((-SE5-1.6,0,0)); hp=.50; rp_=math.sqrt(1.19**2-hp**2)

    L=Man5('left'); R=Man5('right'); Gi=np.linalg.inv(Gn); alto=lambda Q: Q@Gn[1,:3]+Gn[1,3]; cil=lambda r,a,b: tronco5((0,0,0),(1,0,0),r,a,b); cx=lambda x,t,r: (np.array([x,0,0])+sn5(t)*r,-sn5(t))
    valv=unione5(cil(1.06,PT5,-.2),cil(1.97,-.26,.42),cil(1.45,.4,XE5)); sl=lambda Q: np.minimum(valv(Q),alto(Q)); c0,cP,cD=palmo_l5(L); DL=uni5((.80,-.56,-.20)); PL=uni5(np.array([0,-1.,0])+DL*DL[1]); cl=np.array([-1.8,1.0,-.3])-DL*8.6-PL*2.4; gl=np.array([-2,24,26,10, 0,28,30,12, 2,34,34,14, 5,40,44,22, 34,14,6,12,6],float); goL=dopo5(Gi,dopo5(Gn,(-8.,4.,0))+np.array([-21.,15.,12.]))
    zl,TL=presaT5(L,'corpo',dict(i=cx(-1.75,84,1.05),m=cx(-1.45,140,1.05),a=cx(-2.1,192,1.05),t=cx(-3.1,-14,1.05)),gl,sl,goL,[(c0,cl,1),(cD,cl+DL*3,2),(cP,cl+PL*3,1)],storta=.4,fermo=.02,polso=40.,prove=4); pl_=dopo5(TL,(-3.9,5.6,.9)); GOL=dopo5(Gn,pl_+26*uni5(TL[:3,1]*.75+uni5(goL-pl_)*.5))

    PZ=prese_pinza5(R)

    c0,cP,cD=palmo_l5(R); pt=np.array([PX5,PY5,2.13]); be_=math.radians(20); F=np.array([0,-math.sin(be_),-math.cos(be_)]); N=np.array([0,-math.cos(be_),math.sin(be_)]); ro=math.radians(38); Nr=uni5(N*math.cos(ro)-np.cross(F,N)*math.sin(ro)); pp=pt-F*1.12+Nr*.70; DI=uni5((-.10,.02,-1.)); PI_=uni5(Nr-DI*(Nr@DI)); AI=np.cross(PI_,DI); ci=pp-DI*9.6-PI_*2.6+AI*2.2
    orec=lambda Q: np.minimum(np.minimum(cil(1.45,.4,XE5)(Q),tronco5((PX5,PY5,0),(0,0,1),.66,-1.46,1.47)(Q)),np.minimum(tronco5((PX5,PY5,0),(1,0,0),.42,0,30)(Q),alto(Q))); goI=dopo5(Gi,dopo5(Gn,pt)+np.array([17.,14.,24.])); gi_=np.array([0,16,14,8, 0,64,78,40, 0,68,80,42, 0,70,80,42, 18,18,0,22,20],float)
    zi,TI=presaT5(R,'indice',dict(i=(pp,Nr)),gi_,orec,goI,[(c0,ci,2),(cP,ci+PI_*3,2),(cD,ci+DI*3,2)],storta=.5,fermo=.03,nn=1.5,polso=45.,prove=3,dita=1.5); GOI=dopo5(Gn,goI)

    ZT=-1.57-.67; th_=math.radians(34); hc=np.array([PX5,PY5,ZT]); r1=lambda s: np.array([s*math.cos(th_),math.sin(th_),0]); DH=uni5((.10,-.97,.16)); PH=uni5(np.array([-1.,0,0])-DH*(-DH[0])); ch_=hc+[0,.3,0]-DH*8.2-PH*3.4; ga=np.array([-4,36,34,10, 0,58,64,30, 3,62,72,38, 5,64,76,40, 38,20,10,14,6],float); goH=dopo5(Gi,dopo5(Gn,hc)+np.array([20.,17.,13.])); sh_=lambda Q: np.minimum(np.minimum(orec(Q),tronco5((PX5,PY5,0),(0,0,1),.57,ZT-.09,ZT+.09)(Q)),tronco5((PX5,PY5,0),(0,0,1),.35,ZT,1.5)(Q))
    zh,TH=presaT5(R,'testa',dict(i=(hc+r1(1)*.56,-r1(1)),t=(hc+r1(-1)*.56,-r1(-1))),ga,sh_,goH,[(c0,ch_,2),(cP,ch_+PH*3,1),(cD,ch_+DH*3,2)],storta=.4,fermo=.02,polso=45.,prove=4); GOH=dopo5(Gn,goH)

    xb=PX5+9.6; ca=lambda x,t: (np.array([xb+x,PY5,0])+sn5(t)*.40,-sn5(t)); asta=lambda Q: np.minimum(tronco5((PX5,PY5,0),(1,0,0),.40,0,24)(Q),alto(Q)); DB=uni5((-.22,-.50,-.84)); PB=uni5(np.array([0,-1.,0])+DB*DB[1]); cb=np.array([xb,PY5+.2,0])-DB*6.6-PB*3.4; gb=np.array([-2,40,40,16, 0,44,42,16, 2,46,44,18, 5,48,48,22, 36,20,10,12,6],float); goB=dopo5(Gi,dopo5(Gn,(xb,PY5,0))+np.array([13.,13.,21.]))
    zb,TB=presaT5(R,'asta',dict(i=ca(-1.3,176),m=ca(.6,180),a=ca(2.4,184),t=ca(-.4,4)),gb,asta,goB,[(c0,cb,2),(cP,cb+PB*3,1),(cD,cb+DB*3,1)],storta=.4,fermo=.02,polso=40.,prove=4); GOB=dopo5(Gn,goB)
    def anim(f):
        i=f/1.25; s=cresce5(i,12,18.4); h=mix(.86,Cg.X[-1],s); k=Cg.stretta(h); Cg.posa(k); su_=.10*k; O_=1-cresce5(i,3.0,11.8); v=cresce5(i,20.6,27.); ap=cresce5(i,19.4,21.4); st=cresce5(i,27.4,30.2); ti_=cresce5(i,31.2,39.6); cr=cresce5(i,39.8,52.4); la=cresce5(i,53.2,55.4); ex=cresce5(i,55.6,64.4)

        Mc=Matrix.Translation(y_*(su_+(1.65-.10)*ti_))@G
        c2=cresce5(i,39.8,49.6); e2=cresce5(i,67.8,72.8)
        if nuovo and c2>0: Mc=Matrix.Translation(Vector((3.5,1.25,3.))*c2+Vector((0,.8*math.sin(math.pi*c2),0))+Vector((14.,5.,10.))*e2)@Matrix.Translation(y_*1.65)@G
        elif cr>0: Mc=fra5(Matrix.Translation(y_*1.65)@G,po,cr,(0,1.6,.4))
        Mz=Matrix.Translation(Yp*(15*O_)+Vector((3.*O_,3.5*O_,0)))@A1 if v<=0 else fra5(A1,Matrix.Translation(y_*.10)@A2,v,tuple(Yp*1.3)) if st<=0 else Mc@rel; mz=h if ap<=0 else mix(h,.55,ap) if st<=0 else mix(.55,.30,st)
        if la>0 and not nuovo: Mz=Matrix.Translation(Vector(Y3)*(17*ex)+Vector((1.5*ex,2.5*ex,0)))@po@rel; mz=mix(.30,.55,la)
        Z.posa(Mz,mz); pin=2.6<i<(72.6 if nuovo else 64.6); [setattr(o,'hide_render',not pin) for o in Z.O]; P['copiglia'].hide_render=nuovo and not i<72.6
        if la>0 and not nuovo: Mc=fra5(po,Pi,la*la,(0,.22,0))
        mette5(P['copiglia'],sc5(Mc))

        di=4.42*cresce5(i,78.4,84.4) if nuovo else .67*cresce5(i,72.,75.2)+3.75*cresce5(i,79.9,84.4); p2=cresce5(i,84.2,95.4); Mp=Matrix.Translation(-b_*di)@G; Mp=Mp if p2<=0 else fra5(Mp,Pp,p2,(0,5.0,0)); mette5(P['perno'],sc5(Mp))

        q1=cresce5(i,104.,112.4); q2=cresce5(i,111.4,123.2); Mb_=Matrix.Translation(av*(2.6*q1))@G; Mb_=Mb_ if q2<=0 else fra5(Mb_,Ba,q2,(0,.9,0)); [mette5(P[x],sc5(Mb_)) for x in ('braccio','palla')]
        Gt=gi(mix(g0,g1,cresce5(i,111.2,116.8))); [mette5(P[x],sc5(Gt)) for x in ('corpo','guarnizione')]
        r1_=sm(fra(f,176,189)); r2=sm(fra(f,189,204)); Mq=Gt@Matrix.Translation((4.6*r1_,0,0)); Mq=Mq if r2<=0 else fra5(Mq,pf,r2,(0,1.2,0)); [mette5(P[x],sc5(Mq)) for x in ('pistone','disco')]
        w=1-sm(fra(f,166,174))+sm(fra(f,206,215)); ap2=max(1-sm(fra(f,172,176)),sm(fra(f,204,207))); [setattr(o,'hide_render',not(165<f<216)) for o in H.O]
        if 165<f<216: S_=sc5(Mq); H.prende(S_@Vector(v3(XP5-.42,hp,0)),S_.to_3x3()@Vector(v3(0,0,-1)),S_.to_3x3()@Vector(v3(-.80,-.60,0)),rp_,v3(1.,.42,.50),via=(13*w,6*w,3*w),apre=ap2)

        el=1-cresce5(i,.6,8.4)+cresce5(i,152.6,160.8); [setattr(o,'hide_render',el>.985) for o in L.O]
        if el<=.985: L.posa(*arriva5((zl,np.array(Gt)@TL,GOL),el,(-15.,5.,6.)))

        X=None; Xi=lambda: (zi,sposta5(*(-bn*min(di,.67)))@Gn@TI,GOI); Xh=lambda: (zh,np.array(Mp)@sposta5(0,0,.67-(.50*(1-min(1.,di/.67)) if nuovo else 0.))@TH,GOH*(1-p2)+(dopo5(Pp,(PX5,PY5,-1.57))+np.array([17.,17.,19.]))*p2)
        if pin: X=sulla_pinza5(PZ,Mz,mz)
        elif nuovo and i<=78.4: X=arriva5(Xh(),1-cresce5(i,74.,78.2),(13.,8.,9.),.9) if i>74. else None
        elif 67.4<i<=75.6: X=arriva5(Xi(),1-cresce5(i,67.4,71.4),(13.,9.,13.),.4)
        elif 75.6<i<=79.4: X=passa5((i-75.6)/3.8,Xi(),Xh(),(1.5,6.,1.),.7)
        elif 79.4<i<=95.8: X=Xh()
        elif 95.8<i<=102.6: X=passa5((i-95.8)/6.8,Xh(),(zb,np.array(Mb_)@TB,GOB),(1.,5.5,2.),.9)
        elif 102.6<i<=128.4: go=GOB*(1-q2)+(dopo5(Mb_,(xb,PY5,0))+np.array([13.,13.,21.]))*q2; X=(zb,np.array(Mb_)@TB,go); X=X if i<=123.6 else arriva5(X,cresce5(i,123.6,128.6),(13.,8.,10.),1.)
        [setattr(o,'hide_render',X is None) for o in R.O]; X is None or R.posa(*X)
    return dict(n=219,anim=anim,camp=10,lastra=60,mobili=[q for k_ in ('copiglia','perno','braccio','palla','corpo','guarnizione','pistone','disco') for q in tutti5(P[k_])]+Z.O+H.O+L.O+R.O,fuori_no=('copiglia5','perno5','braccio9','palla_gall9','pistone9','guarn9','valvola_gall9','guarnizione_parete','dado_carico','rondella5','mano'),mar=.03)
@ripresa
def m05_esploso(): return smonta5t()
@ripresa
def m05_rimonta(): return smonta5t(True)
# ---------------------------------------------------------------- da vicino: il disco di gomma. La sinistra tiene il pistone da dietro e non lo lascia mai; la destra fa leva con il cacciavite piccolo, porta il disco nuovo, e lo spinge con il pollice
def piccolo5(A_,u,tipo='cacciavite_taglio',s=.62,asta=3.9,man=.66):
    u.matrix_basis=W0@Matrix.Identity(4); bpy.context.view_layer.update(); O=[o for o in A_.oggetti('a.'+tipo) if o.type=='MESH']
    for o in O:
        o.data=o.data.copy(); M=cm5b(o); n=len(o.data.vertices); V=np.empty(n*3); o.data.vertices.foreach_get('co',V); P=(np.c_[V.reshape(-1,3),np.ones(n)]@M.T)[:,:3]; y=P[:,1].copy(); P[:,1]=np.interp(y,[-5.,0.,.9,10.8,17.7,30.],[-3.1,0.,.9*s,asta,asta+6.9*man,asta+19.2*man]); P[:,[0,2]]*=s; o.data.vertices.foreach_set('co',((np.c_[P,np.ones(n)]@np.linalg.inv(M).T)[:,:3]).astype(np.float32).ravel()); o.data.update()
    return O
def metti_q5(c,n,t,cw,nw,tw):
    def base(n,t): n=uni5(n); t=np.array(t,float); t=uni5(t-n*(t@n)); return np.c_[n,t,np.cross(n,t)]
    Q=base(nw,tw)@base(n,t).T; T=np.eye(4); T[:3,:3]=Q*K; T[:3,3]=np.array(cw,float)-Q@np.array(c)*K; return T
_SQ={}
def stringe_q5(s,r,p,asse,dito):
    if id(s) not in _SQ:
        def cerca():
            g=s.pizzico(1.); L_=[(1.,g)]
            for q in (.86,.72,.58,.45,.33,.24,.16): g=s.pizzico(q,g); L_.append((q,g))
            g=L_[0][1]
            for q in (1.25,1.5): g=s.pizzico(q,g); L_.append((q,g))
            L_.sort(key=lambda t:t[0]); return np.array([t[0] for t in L_]),np.array([t[1] for t in L_])
        _SQ[id(s)]=memoT5('stringe',[[.16,1.5]],cerca)
    Q_,G_=_SQ[id(s)]; R,c,u,t=s.due(np.array([np.interp(r,Q_,x) for x in G_.T]))[:4]; return R,metti_q5(c,u,t,p,asse,dito)
def preme_q5(s,p,verso,dito): R=s.pugno((62,78,45),(0,0,0,8,0)); c,t,v=s.polpastrello(R,'thumb'); return R,metti_q5(c,v,t,p,verso,dito)
def mista5(s,A,B,k,via,braccio):
    RA,TA=A; RB,TB=B; R={}
    for q in set(RA)|set(RB): a,b=[Matrix(np.array(X.get(q,np.eye(4))).tolist()).to_quaternion() for X in (RA,RB)]; a.dot(b)<0 and b.negate(); R[q]=np.array(a.slerp(b,k).to_matrix().to_4x4())
    a,b=[Matrix((X[:3,:3]/K).tolist()).to_quaternion() for X in (TA,TB)]; a.dot(b)<0 and b.negate(); T=np.eye(4); T[:3,:3]=np.array(a.slerp(b,k).to_matrix())*K; T[:3,3]=TA[:3,3]*(1-k)+TB[:3,3]*k+np.array(v3(*via)); s.H.piega_braccio=braccio; s.H.scrivi(R,T)
@ripresa
def m05_disco():
    tavolo5(eval(_evm('CAM5C','((-5.6,8.6,13.2),(-.9,.9,.1),56,16,(-.6,1,.4))'))); area('davanti5',(-2.4,-5.6,3.4),(.04,.03,.12),(2.2,2.2),float(_evm('LUCE5','150')),(1,.985,.96)); D=mats5(); dx=Vector((.50,0,-.866)); c=Vector((.4,1.19,-.3)); P=pezzi5v(D,LB5,film=True); via5(P,*[k for k in P if k!='pistone']); M0=asse5(tuple(c),tuple(dx),SE5); mette5(P['pistone'],M0); ve,nu=disco5(True),disco5(False,'guarn9n')
    A_,u=attrezzo('cacciavite_taglio'); OC=A_.oggetti('a.cacciavite_taglio'); _freddo5(OC); piccolo5(A_,u); su=Vector((0,1,0)); zv=Vector((.866,0,.5)); r_=(su*math.sin(math.radians(26))+zv*math.cos(math.radians(26))).normalized(); tg=dx.cross(r_).normalized(); I3=M0.to_3x3().inverted(); q=I3@Vector(v3(*r_)); am=Ammacca5(ve,math.atan2(q.z,q.y),.13); de=.062
    G=asse5((-3.3,.02+.62,1.0),(0,-1,0),SE5,20); N0=asse5((-1.0,.02+.62,2.3),(0,-1,0),SE5,20); CN=Matrix.Translation(v3(SE5+.285,0,0)); T=Dita5('right'); Mc=cm5(M0); Mi=np.linalg.inv(Mc); L=Man5('left'); R=Man5('right')
    def lama(a,en):
        a=math.radians(a); dd=(-dx*math.cos(a)+r_*math.sin(a)).normalized(); zz=(r_-dd*r_.dot(dd)).normalized(); xx=dd.cross(zz); fu=c+r_*(1.0-de*.55)-dx*.02; return fu-dd*(.50*en-.05*(1-en)),dd,Matrix((xx,dd,zz)).transposed().to_4x4()

    tav=lambda Q: Q[:,1]+1.19; pis=tronco5((0,0,0),(1,0,0),1.20,SE5,XP5); sl=lambda Q: np.minimum(pis(Q),tav(Q)); cx=lambda x,t,r: (np.array([x,0,0])+sn5(t)*r,-sn5(t)); c0,cP,cD=palmo_l5(L); DL=uni5((.34,-.50,.80)); PL=uni5(np.array([0,-1.,0])+DL*DL[1]); cl=np.array([5.1,.3,0])-DL*6.8-PL*4.0; gl=np.array([-3,38,42,16, 0,44,50,22, 2,48,54,26, 5,50,56,30, 38,18,12,14,8],float); goL=dopo5(Mi,np.array([1.5,1.19,-2.2])+np.array([-22.,11.,3.]))
    zl,TL=presaT5(L,'dietro',dict(i=cx(5.05,12,1.19),t=cx(4.95,170,1.19)),gl,sl,goL,[(c0,cl,1),(cD,cl+DL*3,2),(cP,cl+PL*3,1)],storta=.4,fermo=.02,polso=40.,prove=4); GOL=dopo5(Mc,goL); XL=(zl,Mc@TL,GOL)

    c0,cP,cD=palmo_l5(R); ce=lambda y,f_: (lambda n: (np.array([0,y,0])+n*.60,-n))(np.array([math.cos(math.radians(f_)),0,math.sin(math.radians(f_))])); DR=uni5((-.12,-.70,-.70)); PR=uni5((-.55,.0,-.60)-DR*(np.array([-.55,0,-.60])@DR)); cr=np.array([0,4.8,0])-DR*7.6-PR*3.4; gr=np.array([0,46,34,10, 3,54,44,16, 4,60,56,30, 5,60,60,34, 36,14,10,20,14],float); mat3=np.array(lama(47,0)[2])[:3,:3]
    Sc=np.eye(4); Sc[:3,:3]=mat3; Sc[:3,3]=np.array(lama(47,1)[0]); Si=np.linalg.inv(Sc); goR=dopo5(Si,Sc[:3,3]+mat3[:,1]*5+np.array([22.,5.,14.])); ma=lambda Q: np.minimum(np.minimum(tronco5((0,3.9,0),(0,1,0),.64,0,4.6)(Q),tronco5((0,0,0),(0,1,0),.15,0,4)(Q)),Q@Sc[1,:3]+Sc[1,3])
    zc,TC=presaT5(R,'cacciavite',dict(i=ce(4.7,20),t=ce(5.1,262),m=ce(4.5,140)),gr,ma,goR,[(c0,cr,1),(cD,cr+DR*3,2)],storta=.4,fermo=.02,polso=45.,prove=5); GOR=dopo5(Sc,goR)
    def anim(f):
        i=f/1.25; v=1-cresce5(i,1.6,8.)+cresce5(i,22.4,30.4); en=cresce5(i,8.,12.8); l=cresce5(i,13.6,21.6); p,dd,B=lama(mix(47,84,l),en); S_=Matrix.Translation(p+dd*(5*v)+Vector((9*v,2.6*v,3.4*v)))@B; u.matrix_basis=W0@S_; via=i>31.; [setattr(o,'hide_render',via) for o in OC]
        o_=cresce5(i,14.4,23.2); am.posa(en*(1-cresce5(i,16.,20.8))); M=Matrix.Translation(v3(*(-dx*1.25*o_)))@M0@Matrix.Translation(v3(SE5,0,0))@Matrix.Rotation(math.radians(20*math.sin(math.pi*min(1.,o_))),4,Vector(I3@Vector(v3(*tg))))@Matrix.Translation(-v3(SE5,0,0)); g=fra1(i,23.2,29.6); sa=math.sin(math.pi*fra1(i,29.6,32.6))
        ve.matrix_world=(Matrix.Translation(v3(0,.16*sa,0))@verso5(M,G,g*(1.6-.6*g),1.3)@Matrix.Rotation(math.radians(7*sa),4,'Y')) if g>0 else M

        kc=cresce5(i,39.6,47.2); kr=cresce5(i,40.8,46.2); k_=cresce5(i,47.6,50.8); b=cresce5(i,51.,60.); st_=22*(1-cresce5(i,50.6,56.)); via2=cresce5(i,61.2,67.); s_=.62-.62*b
        Mm=Matrix.Translation(v3(*(-dx*s_)))@M0@Matrix.Translation(v3(SE5,0,0))@Matrix.Rotation(math.radians(-st_),4,'Z')@Matrix.Translation(-v3(SE5,0,0)); X0_,X1_=N0@CN,Mm@CN; q0_,q1_=X0_.to_quaternion(),X1_.to_quaternion(); q0_.dot(q1_)<0 and q1_.negate(); po_=X0_.translation*(1-kc)**2+v3(1.7,5.2,4.2)*2*kc*(1-kc)+X1_.translation*kc*kc; nu.matrix_world=Matrix.Translation(po_)@q0_.slerp(q1_,kr).to_matrix().to_4x4()@CN.inverted()
        L.posa(*XL); X=None
        if not via: X=(zc,np.array(S_)@TC,GOR+np.array([9.*v,2.6*v,3.4*v])+np.array(dd*(5*v)))
        [setattr(o,'hide_render',X is None) for o in R.O]; X is None or R.posa(*X)
        vis=35.<=i<66.8; [setattr(o,'hide_render',not vis) for o in T.O]
        if vis:
            N_=nu.matrix_world; nn=(N_.to_3x3()@v3(1,0,0)).normalized(); du=(v3(-.48,-.85,-.22)*(1-kr)+v3(-.80,-.40,-.46)*kr).normalized(); alza=v3(0,.42*(1-cresce5(i,39.8,43.)),0); aa=(v3(.268,0,-.963)*(1-kr)+nn*kr).normalized(); w=abs(nn.dot(aa)); rg=min(1.,math.sqrt(max(0.,1-w*w))+.33*w); rg+=.5*(1-cresce5(i,38.2,39.5)); q_=1-b; e_=1-cresce5(i,35.,38.6)
            A=stringe_q5(T,rg,N_@v3(SE5+.285,.05*kr,.52*kr)+alza,aa,du); B=preme_q5(T,N_@v3(SE5-.004,.05*q_,.40*q_),nn,v3(-.80,-.40,-.46)) if k_>0 else A; mista5(T,A,B,k_,np.array([13.,5.,6.])*via2+np.array([11.,5.,4.])*e_,tuple(v3(1.,.35,.40)))
    return dict(n=88,anim=anim,camp=10,lastra=60,mobili=[ve,nu]+OC+T.O+L.O+R.O,fuori_no=('guarn9','guarn9n','mano'),mar=.03)
# ---------------------------------------------------------------- le due gomme: quella larga sulla vite, e quella piccola dentro il dado del tubo. Via la vecchia, poi la nuova: una sola per posto
def anello5(nome,P,m,n=96): return cor5(torn_s(nome,P,m,n=n))
CYA=eval(_evm('CAM5YA','((.2,14.4,21.6),(-.1,1.45,.5),41,13,(-1.,2.5,.8))')); CYB=eval(_evm('CAM5YB','((-2.,11.2,15.6),(.75,1.25,1.),50,14,(.8,2.4,.4))'))
@ripresa
def m05_gomme():
    tavolo5(CYA); area('davanti5',(-1.2,-6.,3.6),(.05,-.02,.2),(2.2,2.2),float(_evm('LUCE5','95')),(1,.985,.96)); S=bpy.context.scene; CA=S.camera; cam_cm(*CYB); CB=S.camera; S.camera=CA; D=mats5(); P=pezzi5v(D,LB5,punta=PT5,film=True,presa=PRESA5); via5(P,'parete','dado_tubo','gomma_tubo','tubo','acqua','guarnizione','dado','rondella'); ve_=gomma_vecchia5(); nu_=bpy.data.materials.get('gomma_v9') or mat('gomma_v9',c=(.035,.033,.032),r=.55)[0]; dopo=lambda M,p: dopo5(np.array(M),p)

    hf=2.9; tv=math.asin((5.2-hf-PY5)/(PX5+LB5)); Gv=Matrix.Translation((-3.6,hf,-2.2))@Matrix.Rotation(math.radians(120),4,'Y')@Matrix.Rotation(tv,4,'Z'); [mette5(o,sc5(Gv)) for o in P.values()]; VAL=[q for o in P.values() for q in tutti5(o)]; Gn=np.array(Gv); Gi=np.linalg.inv(Gn); an=uni5(Gn[:3,0]); sn_=uni5(Gn[:3,2]*[1,0,1])
    Lv=anello5('guarnizione_parete',[(1.07,-.15),(1.12,-.15),(1.16,-.095),(1.27,-.085),(1.31,-.15),(1.85,-.16),(1.93,-.12),(1.95,-.06),(1.91,0),(1.07,0)],ve_); Ln=anello5('guarnizione_parete_n',[(1.07,-.25),(1.86,-.25),(1.90,-.21),(1.90,-.04),(1.86,0),(1.07,0)],nu_)
    PV,PN=np.array([-3.5,.09,4.35]),np.array([3.1,.135,4.0]); su=np.array([0,1.,0])
    def anello_in(c,n_,x0):
        n_=uni5(n_); z=sn_-n_*(sn_@n_); z=uni5(z); y=np.cross(z,n_); M=np.eye(4); M[:3,:3]=np.c_[n_,y,z]; M[:3,3]=c; return Matrix(M.tolist())@Matrix.Translation((-x0,0,0))
    piega=lambda th: an*math.cos(math.radians(th))+np.cross(sn_,an)*math.sin(math.radians(th))
    if (np.cross(sn_,an))[1]>0: piega=lambda th: an*math.cos(math.radians(th))-np.cross(sn_,an)*math.sin(math.radians(th))
    inc_=piega; su_=np.array([0,math.copysign(1.,inc_(90)[1]),0]); piega=lambda th: uni5(inc_(th)*(1-max(0.,(th-55)/35.))+su_*max(0.,(th-55)/35.))
    L=Man5('left'); R=Man5('right'); T=Dita5('right'); cx=lambda x,t,r: (np.array([x,0,0])+sn5(t)*r,-sn5(t)); cil=lambda r,a,b: tronco5((0,0,0),(1,0,0),r,a,b); c0,cP,cD=palmo_l5(L)
    corp=lambda Q: np.minimum(np.minimum(unione5(cil(1.06,PT5,-.2),cil(1.97,-.26,.42),cil(1.44,.4,XE5))(Q),tronco5((3.05,0,0),(0,-1,0),.72,0,2.1)(Q)),Q@Gn[1,:3]+Gn[1,3]); DL=uni5((.10,-.48,.87)); PL=uni5(np.array([0,-1.,0])+DL*DL[1]); cl=np.array([4.1,.9,.6])-DL*6.6-PL*3.4; gl=np.array([-3,38,42,16, 0,40,44,18, 2,46,50,24, 5,50,56,30, 38,18,12,14,8],float); goL=dopo5(Gi,dopo5(Gn,(3.2,0,0))+np.array([-22.,10.,7.]))
    zl,TL=presaT5(L,'gomme valvola',dict(i=cx(2.95,38,1.43),m=cx(4.8,36,1.43),t=cx(3.7,186,1.43)),gl,corp,goL,[(c0,cl,1),(cD,cl+DL*3,2),(cP,cl+PL*3,1)],storta=.4,fermo=.02,polso=40.,prove=4); XLA=(zl,Gn@TL,dopo5(Gn,goL))

    c0,cP,cD=palmo_l5(R); DR=uni5((-.10,-.95,-.28)); PR=uni5(-sn_-DR*(-sn_@DR)); of=su*.88; ga=np.array([-4,34,32,10, 3,70,86,46, 5,76,92,50, 7,78,94,52, 38,16,8,12,5],float); chiu=np.ones(21); chiu[4:16]=5.; cr=of-DR*7.4-PR*3.6; goR=np.array([14.,24.,12.]); vit=tronco5((0,0,0),an,1.07,-7,0.); an_=tronco5((0,0,0),an,1.92,-.13,.13)
    za,TA=presaT5(R,'anello largo',dict(i=(of+sn_*1.93,-sn_),t=(of-sn_*1.93,sn_)),ga,lambda Q: np.minimum(vit(Q),an_(Q)),goR,[(c0,cr,1),(cD,cr+DR*3,3),(cP,cr+PR*3,1)],storta=.4,fermo=.02,polso=45.,prove=4,pg=chiu)

    pd=np.array([.7,2.35,.2]); dd_=uni5((.42,.40,.815)); capo=Capo6(D); Mc_=verso_x5(tuple(pd),tuple(dd_)); capo.posa(Mc_); capo.go.hide_render=True; bpy.data.objects.remove(capo.go); capo.O=[capo.da,capo.co,capo.bu]
    q0,q3=pd-dd_*2.1,np.array([19.,.75,-15.]); u_=np.linspace(0,1,64)[:,None]; q1,q2=q0-dd_*3.2,np.array([2.5,.74,-12.]); X_=q0*(1-u_)**3+3*q1*u_*(1-u_)**2+3*q2*u_*u_*(1-u_)+q3*u_**3; X_[:,1]=np.maximum(X_[:,1],.74); tu=flessibile_t([(0,0,0),(1,0,0),(2,0,0)],.71,'flessibile5',q=150); tu.posa(X_)
    pv=[(.47,-.18),(.90,-.18),(.955,-.14),(.955,-.05),(.925,-.015),(.905,-.075),(.725,-.075),(.695,-.005),(.50,0),(.47,-.03)]; pn=[(.46,-.20),(.90,-.20),(.93,-.17),(.93,-.03),(.90,0),(.46,0)]; Sv=anello5('guarn_flex5',pv,ve_,72); Sv2=anello5('guarn_flex5v',pv,ve_,72); Sn=anello5('guarn_flex5n',pn,nu_,72); Sn2=anello5('guarn_flex5',pn,nu_,72)
    F=telaio5(pd,dd_); Fi=np.linalg.inv(F); QV,QN=np.array([-2.6,.10,2.5]),np.array([3.5,.105,2.6]); c0,cP,cD=palmo_l5(L); DB=uni5((.72,-.42,-.55)); PB=uni5(np.array([0,-1.,0])+DB*DB[1]); cb=np.array([-.5,.5,0.])-DB*7.0-PB*3.3; dad=lambda Q: np.minimum(unione5(cil(1.40,-.64,.40),cil(.95,-2.5,-.6),cil(.74,-9,-2.4))(Q),Q@F[1,:3]+F[1,3]); goB=dopo5(Fi,pd+np.array([-25.,11.,-15.]))
    zb,TB=presaT5(L,'gomme dado',dict(i=cx(-.30,157,1.40),m=cx(-1.75,176,.95),t=cx(-.45,12,1.40)),gl,dad,goB,[(c0,cb,1),(cD,cb+DB*3,2),(cP,cb+PB*3,1)],storta=.4,fermo=.02,polso=40.,prove=4); XLB=(zb,F@TB,dopo5(F,goB))

    A_,uc=attrezzo('cacciavite_taglio'); OC=A_.oggetti('a.cacciavite_taglio'); _freddo5(OC); piccolo5(A_,uc); rf=uni5(F[:3,:3]@sn5(148.)); dv,rv=Vector(dd_),Vector(rf)
    def lama(a,en): a=math.radians(a); d=(dv*math.cos(a)+rv*math.sin(a)).normalized(); zz=(rv-d*rv.dot(d)).normalized(); fu=Vector(pd)+dv*.40+rv*1.02; return fu-d*(.56*en-.06*(1-en)),d,Matrix((d.cross(zz),d,zz)).transposed().to_4x4()
    c0,cP,cD=palmo_l5(R); ce=lambda y,f_: (lambda n: (np.array([0,y,0])+n*.60,-n))(np.array([math.cos(math.radians(f_)),0,math.sin(math.radians(f_))])); DR=uni5((-.12,-.70,-.70)); PR=uni5((-.55,.0,-.60)-DR*(np.array([-.55,0,-.60])@DR)); cr=np.array([0,4.8,0])-DR*7.6-PR*3.4; gr=np.array([0,46,34,10, 3,54,44,16, 4,60,56,30, 5,60,60,34, 36,14,10,20,14],float); Sc=np.eye(4); Sc[:3,:3]=np.array(lama(24,1)[2])[:3,:3]; Sc[:3,3]=np.array(lama(24,1)[0]); Si=np.linalg.inv(Sc)
    goC=dopo5(Si,Sc[:3,3]+Sc[:3,1]*5+np.array([22.,6.,11.])); ma=lambda Q: np.minimum(np.minimum(tronco5((0,3.9,0),(0,1,0),.64,0,4.6)(Q),tronco5((0,0,0),(0,1,0),.15,0,4)(Q)),Q@Sc[1,:3]+Sc[1,3]); zc,TC=presaT5(R,'gomme cacciavite',dict(i=ce(4.7,20),t=ce(5.1,262),m=ce(4.5,140)),gr,ma,goC,[(c0,cr,1),(cD,cr+DR*3,2)],storta=.4,fermo=.02,polso=45.,prove=5); GOC=dopo5(Sc,goC)
    CN=Matrix.Translation(v3(-.10,0,0)); piatto=lambda c,g_=0.: asse5((c[0],c[1]+.10,c[2]),(0,1,0),0.,g_)
    tutti=[]
    def largo(o,x0,c,n_): mette5(o,sc5(anello_in(c,n_,x0)))
    fu_=lambda x: dopo5(Gn,(x,0,0))
    def parteA(i):
        XR=None; a1=1-cresce5(i,2.,8.); ch=cresce5(i,7.2,8.8); s1=cresce5(i,9.6,19.6); t1=cresce5(i,19.4,27.2); g1=cresce5(i,27.2,29.8); lt=cresce5(i,27.4,33.4); t2=cresce5(i,34.6,43.); s2=cresce5(i,42.8,53.); v=cresce5(i,54.6,60.)

        E_=fu_(-6.3); Rl=PV+su*1.05; cv=fu_(-.075-6.225*s1) if t1<=0 else E_*(1-t1)+Rl*t1+su*1.6*math.sin(math.pi*t1) if g1<=0 else Rl*(1-g1)+PV*g1; th=58*t1+32*g1**.7; largo(Lv,-.075,cv,piega(th))

        cn=PN if t2<=0 else PN*(1-t2)+fu_(-6.3)*t2+su*2.6*math.sin(math.pi*t2) if s2<=0 else fu_(-.125-6.175*(1-s2)); largo(Ln,-.125,cn,piega(90*(1-cresce5(i,35.6,42.))))
        tv_=lambda c: su*max(0.,.52-c[1]) if c[1]<.52 else su*0.
        if i<=28.: ap=1-ch+cresce5(i,27.,28.); c_=cv if g1<=0 else Rl; c_=c_+tv_(c_); X=(za+APRE5*.55*ap,sposta5(*(c_+np.array([12.,7.,8.])*a1))@TA,c_+np.array([12.,7.,8.])*a1+goR)
        elif i<=33.6: k=(i-28.)/5.6; e=k*k*(3-2*k); c_=Rl*(1-e)+(PN)*e+su*2.2*math.sin(math.pi*e); c_=c_+tv_(c_); X=(za+APRE5*.55*(1-cresce5(i,33.,34.4)),sposta5(*c_)@TA,c_+goR)
        else: ap=1-cresce5(i,33.,34.4)+cresce5(i,54.,55.2); c_=cn+tv_(cn)+np.array([11.,9.,8.])*v; X=(za+APRE5*.55*min(1.,ap),sposta5(*c_)@TA,c_+goR)
        return X if 1.9<i<59.9 else None
    def parteB(i):
        e=1-cresce5(i,64.6,70.2)+cresce5(i,82.,89.); en=cresce5(i,70.4,74.); l=cresce5(i,74.4,80.6); p,d,B=lama(mix(6,50,l),en); S_=Matrix.Translation(p+d*(4.5*e)+Vector((8.5*e,2.*e,4.*e)))@B; uc.matrix_basis=W0@S_; via=i>89.2 or i<64.4; [setattr(o,'hide_render',via) for o in OC]

        o_=cresce5(i,75.2,80.6); g=fra1(i,80.6,86.4); sa=math.sin(math.pi*fra1(i,86.4,89.)); I3=np.linalg.inv(np.array(Mc_)[:3,:3]); as_=Vector(I3@np.array(v3(*np.cross(dd_,rf)))).normalized(); pv_=Vector(I3@np.array(v3(*(-rf*.93)))); Mo=Mc_@Matrix.Translation(v3(.55*o_,0,0))@Matrix.Translation(pv_)@Matrix.Rotation(math.radians(-34*o_),4,as_)@Matrix.Translation(-pv_); Ms=Mo if g<=0 else Matrix.Translation(v3(1.1*math.sin(math.pi*g),.14*sa,1.9*math.sin(math.pi*g)))@verso5(Mo,piatto(QV,25),g*(1.6-.6*g),1.2)@Matrix.Rotation(math.radians(6*sa),4,'Y')
        ins=i>=111.5; Sv.matrix_world=Ms; Sv2.matrix_world=Ms; Sv.hide_render=ins; Sv2.hide_render=not ins

        kc=cresce5(i,94.,101.4); kr=cresce5(i,95.,100.6); k_=cresce5(i,101.6,104.4); b=cresce5(i,104.6,111.); st_=24*(1-cresce5(i,104.6,109.5)); via2=cresce5(i,113.,119.4); s_=.52*(1-b)
        Mm=Mc_@Matrix.Translation(v3(s_,0,0))@Matrix.Rotation(math.radians(-st_),4,as_); X0_,X1_=piatto(QN)@CN,Mm@CN; q0_,q1_=X0_.to_quaternion(),X1_.to_quaternion(); q0_.dot(q1_)<0 and q1_.negate(); po_=X0_.translation*(1-kc)**2+v3(4.6,5.0,3.6)*2*kc*(1-kc)+X1_.translation*kc*kc; Mn=Matrix.Translation(po_)@q0_.slerp(q1_,kr).to_matrix().to_4x4()@CN.inverted(); Sn.matrix_world=Mn; Sn2.matrix_world=Mn; Sn.hide_render=ins; Sn2.hide_render=not ins
        XR=None if via else (zc,np.array(S_)@TC,GOC+np.array([8.5,2.,4.])*e+np.array(d)*4.5*e); vis=89.4<=i<119.; [setattr(o,'hide_render',not vis) for o in T.O]
        if vis:
            nn=(Mn.to_3x3()@v3(-1,0,0)).normalized(); w1=v3(-.80,-.30,.30).normalized(); du=(v3(-.48,-.85,-.22)*(1-kr)+w1*kr).normalized(); alza=v3(0,.55*(1-cresce5(i,94.2,97.6)),0); aa=(v3(.268,0,-.963)*(1-kr)+nn*kr).normalized(); w=abs(nn.dot(aa)); rg=max(.15,.93*math.sqrt(max(0.,1-w*w))+.11*w)+.45*(1-cresce5(i,92.8,94.)); q_=1-b; e_=1-cresce5(i,89.4,93.2); dx_=Vector(v3(*rf)); l_=(Mn.to_3x3().inverted()@dx_).normalized()
            A=stringe_q5(T,rg,Mn@(v3(-.10,0,0)+l_*(.055*kr))+alza,aa,du); B=preme_q5(T,Mn@(v3(.004,0,0)+l_*(.045*q_)),nn,w1) if k_>0 else A; mista5(T,A,B,k_,np.array([12.,5.,5.])*via2+np.array([10.,5.,4.])*e_,tuple(v3(1.,.30,.35)))
        return XR
    def anim(f):
        i=f/1.25; q=i>=61.5; S.camera=CB if q else CA; [setattr(o,'hide_render',q) for o in VAL+[Lv,Ln]]; [setattr(o,'hide_render',not q) for o in capo.O+[tu.o,Sv,Sv2,Sn,Sn2]]
        if not q: [setattr(o,'hide_render',True) for o in OC+T.O]
        X=parteB(i) if q else parteA(i); L.posa(*(XLB if q else XLA)); [setattr(o,'hide_render',False) for o in L.O]; [setattr(o,'hide_render',X is None) for o in R.O]; X is None or R.posa(*X)
    tutti=[o for o in S.objects if o.type=='MESH']
    return dict(n=151,anim=anim,camp=10,lastra=60,mobili=lambda f: [Lv,Ln]+R.O if f/1.25<61. else tutti if f/1.25<63.8 else [Sv,Sv2,Sn,Sn2]+OC+R.O+T.O,ricalco=False,fuori_no=('guarnizione_parete','guarnizione_parete_n','guarn_flex5','guarn_flex5n','guarn_flex5v','flessibile5','dado_flex5','valvola_gall9','mano','cacciavite_taglio'),mar=.03)
