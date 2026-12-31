
if 'mazza_sc' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/parete.py').read(),'parete.py','exec'),globals())
_ev=__import__('os').environ.get
def palline(C,R,m,nome,u=10,w=7):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=w,radius=1.); bm.verts.ensure_lookup_table(); U=np.array([v.co[:] for v in bm.verts]); F=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); C=np.array(C); R=np.array(R); V=(C[:,None]+R[:,None,None]*U[None]).reshape(-1,3); k=len(U); me=bpy.data.meshes.new(nome); me.from_pydata(V.tolist(),[],[tuple(j+i*k for j in f) for i in range(len(C)) for f in F]); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
def quota10(o,X,Z,H): o.data.vertices.foreach_set('co',(np.stack([X,-Z,H],-1)*K).astype(np.float32).ravel()); o.data.update()
def intero10(M):
    o,X,Z,H,b=M; rr=np.hypot(X-XP,Z); I=np.maximum(H,b); I=np.where(rr<7.9,np.minimum(I,-4.0+.12*np.sin(X*2.1+Z)),I); return np.where(rr<5.6,H,I)
def via_calcinacci(): [setattr(q,'hide_render',True) for q in bpy.context.scene.objects if q.get('nome')=='calcinacci']
C10W=eval(_ev('CAM10W','((30,92,168),(-2,14,-14),40,12,(-4,0,10))'))
C10R=eval(_ev('CAM10R','((22,66,80),(8,-6,2),44,12,(6,-6,0))'))
@ripresa
def e10_tappa():
    S=casa10(C10C,doccia=False,sotto=False); T=torn_s('tappo10',[(0,-.35),(5.0,-.35),(5.6,.15),(5.4,.55),(1.1,.75),(0,.75)],mat('tappo10',c=(.03,.03,.032),r=.5)[0],(XP,0,0),da=0.,a=math.pi); mt=T.matrix_world.copy(); XX=np.linspace(-43.3,33.3,120)
    def alto(x,z): b=min(x+45,35-x,z+41.); q=np.clip(b/3.2,0,1); q=q*q*(3-2*q); d=math.hypot(x-XP,z); return 1.5*(1-q)+q*(-.95+.95*min(1,d/42))
    nz=44; zs=np.linspace(-39.4,-.04,nz); AL=np.array([[alto(x,z) for x in XX] for z in zs]); n=len(XX); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i)[::-1] for j in range(nz-1) for i in range(n-1)]; F+=[((nz-1)*n+i,(nz-1)*n+i+1,nz*n+i+1,nz*n+i)[::-1] for i in range(n-1)]; w=oggetto('acqua',[(0,0,0)]*((nz+1)*n),F,S.D['aq'],False); w['nome']='acqua'; S.P['griglia'].hide_render=True; g,cade=getto10(S.D,16,-20,46.,-.4,.95); g=[g]; bpy.context.view_layer.update()
    def liv(y):
        Y=np.where(AL<y,y,AL-.05); V=np.zeros(((nz+1)*n,3)); V[:nz*n,0]=np.tile(XX,nz); V[:nz*n,1]=Y.ravel(); V[:nz*n,2]=np.repeat(zs,n); V[nz*n:,0]=XX; V[nz*n:,1]=np.minimum(AL[-1]+.02,Y[-1]); V[nz*n:,2]=-.03; w.data.vertices.foreach_set('co',(np.stack([V[:,0],-V[:,2],V[:,1]],-1)*K).astype(np.float32).ravel()); w.data.update(); w.hide_render=y<-.93
    def anim(f):
        q=1-sm(fra(f,4,20)); T.matrix_world=Matrix.Translation(v3(-6*q*q,15*q,0))@mt; k=fra1(f,28,86); liv(-.95+1.57*k**.55 if k>0 else -1.); cade(f); [setattr(o,'hide_render',not 24<f<88) for o in g]
    return dict(n=98,anim=anim,camp=10,lastra=96,mobili=[T,w]+list(g),mar=.02)
@ripresa
def e10_via_piatto():
    O=aperto10(C10W); o,X,Z,H,b=O['_M']; quota10(o,X,Z,intero10(O['_M'])); via_calcinacci(); D=O['_D']; P=piatto_intero10(D['pi']); P0=P.matrix_world.copy(); c=Vector(v3(0,0,-40.6))
    def anim(f):
        a=72*sm(fra(f,6,40)); v=sm(fra(f,48,66)); P.matrix_world=Matrix.Translation(v3(-105*v*v,18*v,4*v))@Matrix.Translation(c)@Matrix.Rotation(math.radians(-a),4,'X')@Matrix.Translation(-c)@P0; P.hide_render=v>.985
    return dict(n=74,anim=anim,camp=10,lastra=64,mobili=[P],mar=.02)
PT10=[(-9.,6.5),(-8.,-7.5),(2.,9.),(3.,-9.),(12.,7.),(15.,-6.5),(24.,6.5),(28.,-6.5),(38.,6.),(42.,-6.)]
@ripresa
def e10_rompe():
    O=aperto10(C10R); o,X,Z,H,b=O['_M']; H0=intero10(O['_M']); via_calcinacci(); rg=np.random.default_rng(4); n1=rum10(X,Z,3.,21); T_=np.full_like(X,99.); TT=[18+10*k for k in range(len(PT10))]
    for k,(x,z) in enumerate(PT10): dd=np.hypot((X-XP-x)*.80,Z-z); T_=np.where(dd<11.5+n1,np.minimum(T_,k+np.clip(dd-4,0,99)/14.+.10*n1),T_)
    T_=np.clip(T_,0,len(PT10)-.55); A_,c,alza,Om=mazza_sc(); S=[]
    for k,(x,z) in enumerate(PT10): S.append(Schegge(16,(lambda x,z: lambda t:(XP+x,-3.2,z))(x,z),TT[k],TT[k]+3,(.12,.95),30+k,-3.3,((.50,.48,.44),(.60,.58,.54),(.42,.40,.37)),'calcinacci',(-34,34)))
    for s in S:
        for i,(q,t,p,v,w) in enumerate(s.L): x,z=p[0],p[2]; fuori=abs(z)<10; s.L[i]=(q,t,p,(v[0]*.8,abs(v[1])+34,(1 if z>0 else -1)*(20+abs(v[2])*.8)),w)
    def anim(f):
        k=sum(1 for t in TT if f>=t); j=min(len(PT10)-1,k); i0=max(0,j-1); u=sm(fra(f,TT[i0]+2,TT[i0]+9)) if 0<k<len(TT) else 1.; x=PT10[i0][0]+(PT10[j][0]-PT10[i0][0])*u; z=PT10[i0][1]+(PT10[j][1]-PT10[i0][1])*u; v=1-sm(fra(f,2,13))+sm(fra(f,TT[-1]+6,TT[-1]+19)); r=math.sin(math.pi*u) if 0<k<len(TT) else 0.; giu=.9*min(1,max(0,f-TT[j])/2.) if j<len(TT) and k>j else 0.
        s=1 if z>0 else -1; c.matrix_basis=W0@asse_y((XP+x+6*v,-3.2-giu+17*v+3.5*r,z+8*v),(.34,.86,.30),35); alza(max(colpi(f,TT,24,7),30*v))
        n_=k-1+min(1,max(0,(f-TT[k-1])/4.)) if k else -1.; a=np.clip((n_+.5-T_)/.35,0,1); quota10(o,X,Z,H0*(1-a)+H*a); [q.metti(f) for q in S]
    return dict(n=TT[-1]+26,anim=anim,camp=8,lastra=56,mobili=Om+[o]+[q for s in S for q in s.oggetti],mar=.02)
@ripresa
def e10_malta():
    O=aperto10(C10R); o,X,Z,H,b=O['_M']; via_calcinacci(); n1,n2=rum10(X,Z,6,31),rum10(X,Z,1.6,32); H1=b+.10*n1+.05*n2+.05*np.sin(X*1.1+Z*.35); gr=H<b-.12; L=[(-9,-7),(-9,7),(-2,8),(-2,-9),(6,-8),(6,8),(15,6),(15,-6),(24,-6),(24,6),(33,5),(33,-5),(43,-5),(43,6),(50,5)]; P=np.array(L,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=np.linspace(0,d[-1],150); C=np.c_[np.interp(q,d,P[:,0]),np.interp(q,d,P[:,1])]; T_=np.full_like(X,9.)
    for i,(x,z) in enumerate(C): m_=np.hypot(X-XP-x,(Z-z)*.9)<7.2+.5*n1; T_=np.where(m_,np.minimum(T_,i/149),T_)
    T_=np.where(T_>1.5,1.,T_); m,_=mat('malta_f10',c=(.235,.225,.205),r=.42,coat=.25); F=[]; ny,nx=X.shape; I=np.arange(ny*nx).reshape(ny,nx); k_=gr[:-1,:-1]|gr[1:,1:]|gr[1:,:-1]|gr[:-1,1:]; F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1)[k_]; M=oggetto('malta10',np.stack([X*K,-Z*K,(H-.5)*K],-1).reshape(-1,3).tolist(),F.tolist(),m); M['nome']='malta10'; A_,c=attrezzo('cazzuola'); g=grumo(.42,3,'malta10') if 'grumo' in globals() else None; O['griglia_t']=None; t_=torn_s('tappo10',[(0,-.35),(5.0,-.35),(5.6,.15),(5.4,.55),(1.1,.75),(0,.75)],mat('tappo10',c=(.03,.03,.032),r=.5)[0],(XP,-2.6,0))
    def anim(f):
        t=fra(min(128,max(14,f)),14,128); x,z=float(np.interp(t*d[-1],d,P[:,0]))+XP,float(np.interp(t*d[-1],d,P[:,1])); v=1-sm(fra(f,2,14))+sm(fra(f,130,144)); k=np.clip(((t if f>14 else -.3)-T_)/.10,0,1); k=k*k*(3-2*k); go=.7*np.exp(-(((t if f>14 else -.3)-T_-.05)/.05)**2); quota10(M,X,Z,np.where(k<=0,H-.6,H*(1-k)+H1*k+go*(k>0)))
        c.matrix_basis=W0@Matrix.Translation((x+3*v,-3.25+13*v,z-4.6+10*v))@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Rotation(math.radians(180+14*math.sin(f*.21)),4,'Z')@Matrix.Rotation(math.radians(9),4,'X')
    return dict(n=148,anim=anim,camp=8,lastra=56,mobili=A_.oggetti('a.cazzuola')+[M],mar=.02)
@ripresa
def e10_pulisce():
    O=bagno_sopra(C10S,'nuova'); [setattr(q,'hide_render',True) for k in ('griglia','bicchiere','ghiera','gomma_su') for q in (O[k],*O[k].children)]; A_,p=attrezzo('panno'); rg=np.random.default_rng(6); m=[mat('resto10%d'%i,c=c,r=.7)[0] for i,c in enumerate(((.16,.13,.09),(.36,.31,.22),(.07,.06,.05)))]; R_=[]
    for i in range(90):
        a=rg.uniform(0,2*math.pi); r=5.15+abs(rg.normal(0,.75)); n=rg.integers(3,7); L=[(XP+(r+rg.normal(0,.16))*math.cos(a+rg.normal(0,.035)),-.93+.95*min(1,r/42.)+.02,(r+rg.normal(0,.16))*math.sin(a+rg.normal(0,.035))) for _ in range(n)]; o=palline([tuple(v3(*q)) for q in L],[rg.uniform(.05,.17)*K for _ in L],m[i%3],'sporco10',8,6); R_.append((a,o))
    def anim(f):
        t=fra(min(74,max(12,f)),12,74); g=t*2*math.pi*1.55; a=1.2+g; v=1-sm(fra(f,1,12))+sm(fra(f,76,88)); p.matrix_basis=W0@Matrix.Translation((XP+6.1*math.cos(a)+10*v,.15+13*v,6.1*math.sin(a)+7*v))@Matrix.Rotation(-a,4,'Y')@Matrix.Rotation(math.radians(8*math.sin(f*.7)),4,'X')@Matrix.Scale(.42,4)
        for b,o in R_: d=(b-1.2-.30)%(2*math.pi); o.hide_render=g>d and f>12
    return dict(n=92,anim=anim,camp=8,lastra=60,mobili=A_.oggetti('a.panno')+[o for _,o in R_],mar=.03)
