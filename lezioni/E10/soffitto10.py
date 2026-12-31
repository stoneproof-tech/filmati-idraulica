
YSOF10=261.75; CMAC10=np.array([4.,262.,46.])
def scala10(x=37.,z=82.,giro=-20.,alta=192.):
    al=mat('allu_s10',c=(.60,.61,.63),m=1.,r=.34)[0]; ne=mat('plast_s10',c=(.035,.036,.04),r=.5)[0]; ro=mat('plast_r10',c=(.55,.06,.03),r=.45,coat=.1)[0]; O=[]; R=lambda p: v3(*(rot((0,1,0),giro)[:3,:3]@np.array(p,float)+np.array([x,0,z])))
    def asta(a,b,w,h,m,n_): a,b=[np.array(v3(*q)) for q in (a,b)]; o=scatola(n_,(0,0,0),(w*K,h*K,float(np.linalg.norm(b-a))),m,.12*K); q=Vector(b-a).to_track_quat('Z','X'); o.matrix_world=Matrix.Translation(v3(x,0,z))@Matrix.Rotation(math.radians(giro),4,'Z')@Matrix.Translation(Vector((a+b)/2))@q.to_matrix().to_4x4(); o['nome']='scala10'; O.append(o); return o
    for s in (-1,1):
        asta((s*17.5,alta-3,0),(s*21.5,60,-34),2.2,5.4,al,'scala10'); asta((s*17.5,alta-3,3),(s*21.5,60,40),2.2,3.4,al,'scala10')
    asta((-20.5,alta,1.5),(20.5,alta,1.5),13.,3.2,ne,'scala10'); asta((-19.,alta+1.8,1.5),(19.,alta+1.8,1.5),9.4,.5,ro,'scala10')
    for k in range(1,6): y=alta-3-24.*k; asta((-19.5,y,-6.3*k+1.),(19.5,y,-6.3*k+1.),9.,2.6,al,'scala10')
    return O
_PSO={}
TM10=(.60,-.62,.50); BM10=(10.,-34.,-3.)
def base_matita10(): y=uni10(TM10); z=orto10((.80,-.05,-.55),y); M=np.eye(4); M[:3,:3]=np.c_[np.cross(y,z),y,z]; return M
def presa_matita10(R_):
    if 'matita' not in _PSO:
        B=base_matita10()[:3,:3]; y=B[:,1]; D=-.66*y+.75*orto10((0,1,.1),y); P=orto10(-.70*y-.714*orto10((0,1,.1),y),D); D,P,s=[B.T@v for v in (uni10(D),P,np.cross(P,uni10(D)))]; pr=lambda v: uni10(np.array([v[0],0,v[2]])); r=.37; q=lambda yy,n: (np.array([0,yy,0])+n*r,-n); g=np.array([0,50,38,12, 2,58,50,20, 4,66,62,32, 5,68,66,36, 34,16,8,24,14],float)
        ct={'i':q(3.3,pr(-P*.9+s*.25)),'t':q(3.7,pr(-s*.8+P*.55)),'m':q(2.6,pr(s*.8+P*.6))}; ma=lambda Q: np.minimum(tronco_((0,1.8,0),(0,1,0),r,0,4.4)(Q),tronco_((0,6.2,0),(0,1,0),.80,0,11.)(Q)); so=lambda Q: -(Q@B[1])+.05
        W=R_.giunti(g)[R_.ix['index-finger-phalanx-proximal']][:3,3]*100-R_.H.A*1.55-R_.H.P*.2; c=np.array([0,9.7,0]); T0=adagia10(R_,ct,g,[(W,c,4),(W+R_.H.P*3,c+P*3,2),(W+R_.H.D*3,c+D*3,2)])
        go=B.T@np.array(BM10); _PSO['matita']=(*R_.prendi(ct,T0,lambda Q: np.minimum(ma(Q),so(Q)),go=go,g0=g,dice='matita',storta=1.2,fermo=.12,prove=3,dita=1.),go)
    return _PSO['matita']
def orto10(v,a): v=np.array(v,float); a=uni10(a); return uni10(v-a*(v@a))
def spenta10(): L=[o for o in bpy.context.scene.objects if o.get('nome')=='so.lampada']; spenta18(type('Z',(),{'oggetti':staticmethod(lambda i: L)}))
@ripresa
def e10_matita():
    d=_matita_prima18(); spenta10(); scala10(); R_=Man10('right',60.); X_=presa_matita10(R_); prima=d['anim']; S=[o for o in bpy.context.scene.objects if o.get('nome')=='segno']; n_=120; T=np.linspace(0,2*math.pi,n_); rr=1+.05*np.sin(T*3+1)+.035*np.sin(T*5+2)+.02*np.sin(T*9); X=4+31*rr*np.cos(T-.6); Zz=46+26*rr*np.sin(T-.6); A_=[o for o in bpy.context.scene.objects if o.get('nome')=='matita']; c=A_[0]
    while c.parent: c=c.parent
    M0=base_matita10()
    def anim(f):
        i=f/1.25; t=fra1(i,6.4,52.8); t=.12*t+.88*sm(t); k_=t*(n_-1); j=min(n_-2,int(k_)); u=k_-j; [setattr(o,'hide_render',bool(k>=j or t<=0)) for k,o in enumerate(S)]; q=1-cresce(i,.6,6.2)+cresce(i,53.6,61.); a=2*math.pi*t; p=np.array([X[j]*(1-u)+X[j+1]*u,YSOF10-.04,Zz[j]*(1-u)+Zz[j+1]*u])+np.array([44.,-34.,16.])*q; M=tra(*p)@rot((0,1,0),12*math.sin(a-.6))@M0; c.matrix_basis=W0@Matrix(M.tolist()); fu=q>.985; [setattr(o,'hide_render',fu) for o in A_]; R_.posa(X_[0],M@X_[1],p+np.array([10.-.12*p[0],-34.,-3.])); fu and R_.via()
    return dict(d,anim=anim,mobili=A_+S+R_.O,fuori_no=('segno','matita','mano','scala10','so.macchia'),mar=.03,ricalco=False)
# ---------- la pellicola: un quadrato trasparente dentro il segno, chiuso con il nastro sui quattro lati ----------
C10PEL=((26.,168.,146.),(7.,255.,49.),42,11,(4,262,46))
def presa_film10(L,R_):
    if 'film' not in _PSO:
        g=np.array([-2,12,12,7, 0,14,12,7, 3,16,14,8, 8,30,34,18, 20,12,0,14,10],float); sof=lambda Q: -Q[:,1]+.02
        for m,k,s in ((R_,'film',1.),(L,'film_s',-1.)):
            D=uni10((-.46*s,.74,-.49)); P=orto10((.40*s,.70,.55),D); f=np.cross(P,D)*s; f=uni10([f[0],0,f[2]]); su=uni10((.10*s,.92,.38)); ct={'i':(-f*1.95-D*np.array([1,0,1])*.2,su),'m':(-f*.0+D*np.array([1,0,1])*.4,su),'a':(f*1.9,su)}; _PSO[k]=presa10(m,'dita sul soffitto '+k,ct,g,sof,(21.*s,-37.,7.),C=-D*8.2-P*2.4,P=P,D=D,w=(2,2,3),storta=.4,fermo=.02,prove=4)
    return _PSO['film'],_PSO['film_s']
@ripresa
def e10_pellicola():
    Z=salotto(C10PEL); spenta10(); Z.mostra('so.lampada',False); macchia10(Z,.80); segno18(); L,R_=Man10('left',60.),Man10('right',60.); LA=30.; C_=np.array([4.,YSOF10-.05,46.]); m,n=mat('pellicola10',c=(.93,.96,.98),r=.05,spec=.8); n.su('Transmission Weight',.92); nx=40; u=np.linspace(-.5,.5,nx)*LA; U,V=np.meshgrid(u,u); I=np.arange(nx*nx).reshape(nx,nx); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4).tolist(); o=oggetto('pellicola10',np.zeros((nx*nx,3)).tolist(),F,m); o['nome']='pellicola10'; rg=np.random.default_rng(3); pi_=sum(a*np.sin(U*k1+V*k2+p) for a,k1,k2,p in ((.05,.5,.2,1.),(.04,-.3,.7,2.),(.03,.9,-.6,.5),(.02,1.5,1.1,3.)))
    bl_=mat('nas_c',c=(.05,.30,.62),r=.75)[0]; h=LA/2; NA=[]
    for k,(a,b) in enumerate((((-h-1.5,h),(h+1.5,h)),((h,h+1.5),(h,-h-1.5)),((h+1.5,-h),(-h-1.5,-h)),((-h,-h-1.5),(-h,h+1.5)))): q=scatola('nastro_carta',(0,0,0),(1.,.26,.010),bl_,0.); q['nome']='nastro_carta'; NA.append((q,np.array(a),np.array(b)))
    XR,XL=presa_film10(L,R_); T0,DT_=10.6,7.8
    def anim(f):
        i=f/1.25; s=cresce(i,1.2,7.4); e=1-s; tilt=26*e; M=tra(C_[0],C_[1]-15.*e,C_[2]+7*e)@rot((1,0,0),tilt); Yf=pi_*(.18+1.6*e)-1.6*e*(1-(2*np.abs(U)/LA)**2)*.6-.03; iv=int(np.argmin(np.abs(u-h+4.))); il=int(np.argmin(np.abs(u-h+10.))); iu=int(np.argmin(np.abs(u+h-5.))); ys=float(Yf[il-3:il+4,iu-3:iu+4].min())-.05; yd=float(Yf[iv-3:iv+4,nx-1-iu-3:nx-1-iu+4].min())-.05; P=np.c_[U.ravel(),Yf.ravel(),V.ravel()]@M[:3,:3].T+M[:3,3]; o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); o.data.update(); mano=None
        for k,(q,a,b) in enumerate(NA):
            t0=T0+k*DT_; t=.15*fra1(i,t0,t0+5.6)+.85*cresce(i,t0,t0+5.6); q.hide_render=t<=.01; l=np.linalg.norm(b-a); d=(b-a)/l; c=a+d*l*t/2; q.matrix_world=Matrix.Translation(v3(C_[0]+c[0],YSOF10-.10,C_[2]+c[1]))@Matrix.Rotation(-math.atan2(d[1],d[0]),4,'Z')@Matrix.Diagonal((max(.001,l*t*K),1,1,1))
            if t0-2.2<=i<t0+5.6+(0 if k<3 else 0): mano=(k,a+(b-a)*t,t0)

        ang=dopo10(M,(-h+5.,ys,h-10.)); v=cresce(i,1.*0+T0+DT_*2-1.5,T0+DT_*2+3.); off=np.array([-26.,-40.,16.])*v; L.posa(XL[0]+APRE10*.3*min(1.,v*4),tra(*(ang+off))@rot((1,0,0),tilt)@XL[1],ang+off+XL[2]*np.array([1.,1.,1.])); v>.98 and L.via()
        def su_(p,off=0.): p=np.array([C_[0]+p[0],YSOF10-.16-off,C_[2]+p[1]]); return p
        g0=dopo10(M,(h-5.,yd,h-4.))
        if i<8.4: p=g0; r=tilt
        else:
            k=min(3,max(0,int((i-T0+2.2)//DT_))); t0=T0+k*DT_; q,a,b=NA[k]; t=.15*fra1(i,t0,t0+5.6)+.85*cresce(i,t0,t0+5.6); prec=g0 if k==0 else su_(NA[k-1][2]); w=cresce(i,t0-2.2,t0); A_=su_(a+(b-a)*t); p=prec*(1-w)+A_*w-np.array([0,5.0,-2.])*math.sin(math.pi*w); r=0.
        f_=cresce(i,T0+3*DT_+5.8,44.4); off=np.array([26.,-42.,16.])*f_; R_.posa(XR[0]+APRE10*.3*min(1.,f_*4),tra(*(p+off))@rot((1,0,0),r)@XR[1],p+off+XR[2]); f_>.98 and R_.via()
    return dict(n=57,anim=anim,camp=10,lastra=44,mobili=[o]+[q for q,*_ in NA]+L.O+R_.O,fuori_no=('pellicola10','nastro_carta','mano','segno','scala10','so.macchia'),mar=.03,ricalco=False)
# ---------- la pittura: il rullo copre la macchia, tre passate ----------
def rullo10():
    la=mat('lana_r10',c=(.86,.86,.84),r=.98,sss=.05)[0]; fe=mat('ferro_r10',c=(.62,.63,.65),m=1.,r=.28)[0]; mn=mat('manico_r10',c=(.02,.09,.24),r=.42,coat=.15)[0]; ne=mat('tappo_r10',c=(.04,.04,.045),r=.5)[0]
    G=Matrix.Rotation(math.radians(90),4,'Y'); ma=torn_s('rullo10',[(0,-11.),(2.2,-11.),(2.45,-10.75),(2.45,10.75),(2.2,11.),(0,11.)],la,(0,0,0),n=72); ma.matrix_world=G; ta=torn_s('rullo10',[(0,-11.25),(1.7,-11.25),(1.7,-11.),(0,-11.)],ne,(0,0,0)); ta.matrix_world=G
    f_=tubo_s([(11.,0,0),(13.2,0,0),(13.8,.4,0),(13.9,1.2,0),(13.9,7.5,0),(13.3,9.0,0),(11.,10.6,0),(1.4,13.4,0),(.3,14.4,0),(0,15.8,0),(0,19.,0)],.33,.1,fe,'rullo10',.9,16,cavo=False); m_=torn_s('rullo10',[(0,18.),(1.0,18.),(1.35,18.6),(1.25,21.),(1.55,24.),(1.35,28.),(1.6,31.),(1.2,32.4),(0,32.6)],mn,(0,0,0)); bpy.context.view_layer.update(); return [ma,ta,f_,m_]
DM10=(.42,-.66,.62)
def base_rullo10(): y=uni10(DM10); x=orto10((1,0,0),y); M=np.eye(4); M[:3,:3]=np.c_[x,y,np.cross(x,y)]; return M
def presa_rullo10(R_):
    if 'rullo' not in _PSO: M=base_rullo10()[:3,:3]; w=orto10((.62,-.74,-.05),M[:,1]); g,T=R_.pugno((0,25.4,0),(0,-1,0),M.T@np.cross(-M[:,1],w),1.42); _PSO['rullo']=(g,T,np.array([0,25.4,0])+M.T@(w*24.+np.array([4.,-8.,6.])))
    return _PSO['rullo']
@ripresa
def e10_pittura():
    Z=salotto(C10PEL); spenta10(); macchia10(Z,.80); segno18(); R_=Man10('right',60.); O=rullo10(); M0=[o.matrix_world.copy() for o in O]; so=[o for o in bpy.context.scene.objects if o.get('nome')=='soffitto' and o.type=='MESH']; [setattr(o,'matrix_world',Matrix.Translation((0,0,YSOF10*K))@Matrix.Diagonal((1.,1.,.10,1.))@Matrix.Translation((0,0,-YSOF10*K))@o.matrix_world) for o in list(bpy.context.scene.objects) if o.get('nome')=='segno']; ms=so[0].material_slots[0].material if so else mat('bianco10',c=(.84,.84,.82),r=.9)[0]
    g,T,goR=presa_rullo10(R_); PA=[(-34.,42.,26.4),(42.,-34.,46.),(-34.,42.,65.6)]; W2=10.8; ST=[]; n=80
    for k,(a,b,z) in enumerate(PA):
        rg=np.random.default_rng(k+2); X=np.linspace(a,b,n); e1,e2=[W2+.35*np.sin(X*.21+p)+.2*np.sin(X*.7+q) for p,q in rg.uniform(0,6,(2,2))]; o=oggetto('vernice10',[(0,0,0)]*(2*n),[(j,j+1,j+1+n,j+n) for j in range(n-1)],ms); o['nome']='vernice10'; ST.append((o,X,z-e1,z+e2))
    TT=[(4.,16.),(18.,30.),(32.,44.)]
    def anim(f):
        i=f/1.25; ks=0
        for k,((o,X,z1,z2),(t0,t1)) in enumerate(zip(ST,TT)):
            t=.2*fra1(i,t0,t1)+.8*cresce(i,t0,t1); a,b=X[0],X[-1]; xr=a+(b-a)*t; Xq=np.minimum(X,xr) if b>a else np.maximum(X,xr); y=YSOF10-.14-.01*k; V=np.concatenate([np.c_[Xq,-z1,np.full(n,y)],np.c_[Xq,-z2,np.full(n,y)]])*K; o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); o.data.update(); o.hide_render=t<=.004
            if i>=t0-1.99: ks=k
        a,b,z=PA[ks]; t0,t1=TT[ks]; t=.2*fra1(i,t0,t1)+.8*cresce(i,t0,t1); x=a+(b-a)*t; zz=z
        if ks>0 and i<t0: w=cresce(i,t0-2.,t0); zz=PA[ks-1][2]*(1-w)+z*w
        elif ks<2 and i>t1: pass
        e=.26*(1-cresce(i,.6,3.8))+cresce(i,44.4,49.6); p=np.array([x,YSOF10-2.55,zz])+np.array([10.*e,-44.*e,18.*e]); M=base_rullo10(); M[:3,3]=p
        for o,m0 in zip(O,M0): o.matrix_world=nel(M)@m0
        R_.posa(g,M@T,dopo10(M,goR)); fu=e>.985; [setattr(o,'hide_render',fu) for o in O]; fu and R_.via()
    return dict(n=63,anim=anim,camp=10,lastra=44,mobili=O+[s[0] for s in ST]+R_.O,fuori_no=('rullo10','vernice10','mano','scala10','so.macchia','segno'),mar=.03,ricalco=False)
