

if 'Man10' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/dita.py').read(),'dita.py','exec'),globals())
if 'presa10' not in globals() or 'adagia10' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/posa_mano.py').read(),'posa_mano.py','exec'),globals())
if 'torn_s' not in globals(): _t=open('/home/claude/corso/lezioni/comuni/spaccato.py').read(); _i=_t.index('def torn_s('); exec(compile(_t[_i:_t.index('\ndef ',_i+9)],'torn_s','exec'),globals())
_P1={}
def filetto1(Z,F):
    p=.1814; P=[(.72,1.25),(1.0,1.25)]
    for k in range(7): y=1.03-k*p; P+=[(1.045,y-.03),(1.045,y-.06),(.95,y-.12),(.95,y-.15)]
    P+=[(.90,-.26),(.72,-.26)]; o=torn_s('filetto1',P,mat('filetto1',c=(.80,.80,.82),m=1.,r=.24)[0]); o['nome']='doccetta'; o.matrix_basis=Matrix((np.array(W0)@np.asarray(F)@np.linalg.inv(np.array(W0))).tolist())
    for q in Z.O['tubo_doccia.cono']:
        if q.type!='MESH' or len(q.data.vertices)>700: continue
        q.data=q.data.copy(); V=np.empty(len(q.data.vertices)*3); q.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); bpy.context.view_layer.update(); M=np.array(q.matrix_world); W_=(np.c_[V,np.ones(len(V))]@M.T)[:,:3]/K; X=np.c_[W_[:,0],W_[:,2],-W_[:,1]]; L_=(np.c_[X,np.ones(len(X))]@np.linalg.inv(F).T)[:,:3]; r=np.hypot(L_[:,0],L_[:,2]); s=(L_[:,1]>.9)&(r<.9)
        if not s.any(): continue
        L_[s,0]*=1.075/r[s]; L_[s,2]*=1.075/r[s]; X=(np.c_[L_,np.ones(len(L_))]@np.asarray(F).T)[:,:3]; Y=np.c_[X[:,0],-X[:,2],X[:,1]]*K; q.data.vertices.foreach_set('co',((np.c_[Y,np.ones(len(Y))]@np.linalg.inv(M).T)[:,:3]).astype(np.float32).ravel()); q.data.update()
    return o
def prese_cono1(L,R_,F):
    if _P1: return _P1
    P=_P1; Fi=np.linalg.inv(F); dx=lambda v: Fi[:3,:3]@np.array(v,float); y=np.array([0,1.,0])

    w=dx((.86,-.10,.34)); w=uni10(w-y*w[1]); g,T=R_.pugno((0,12.9,0),y,np.cross(y,w),1.46,u0=.8); P['tiene']=(g,T,np.array([0,12.9,0])+w*8+dx((26.,-5.,6.)))

    g0=np.array([0,40,34,16, 2,44,38,18, 4,60,62,34, 6,64,66,38, 30,18,0,16,12],float); R1=1.40; q=lambda a,h: (np.array([R1*math.cos(math.radians(a)),h,-R1*math.sin(math.radians(a))]),-np.array([math.cos(math.radians(a)),0,-math.sin(math.radians(a))]))
    sd=lambda Q: np.minimum(tronco_((0,-1.5,0),y,1.36,0.,2.6)(Q),np.minimum(tronco_((0,1.1,0),y,1.2,0.,8.)(Q),tronco_((0,-1.5,0),dx((0.02,-1.,.02)),.80,0.,18.)(Q))); D=uni10((.72,.26,-.64)); Pa=uni10(np.cross(D,y)); go=np.array([-28.,-15.,10.]); AP=28.
    ct=lambda d: {'t':q(186+AP+d,-.05),'i':q(AP+8+d,.55),'m':q(AP-10+d,-.75)}
    g1,T1,go=presa10(L,'dado a cono',ct(0),g0,sd,go,C=-D*7.6-Pa*3.1,P=Pa,D=D,w=(2,2,2),storta=.4,fermo=.02,prove=5); gs=[g1]
    for d in (-30.,30.): gs.append(presa10(L,f'dado a cono {int(d)}',ct(d),g1,sd,go,T=T1)[0])
    P['dado']=(np.array([-30.,0.,30.]),np.array([gs[1],gs[0],gs[2]]),T1,go); return P
@ripresa
def g01_cono():
    Z=docciaG(((50,172,60),(21.2,179.2,11),38,9,(22,177,10))); Z.libera('tubo_doccia.cono'); u=np.array([0,.9135,.4067]); C0=np.array(Z.MW['tubo_doccia.cono'].to_translation()); v=np.array([52.,170.,58.])-C0; z=uni10(v-u*(v@u)); F=np.eye(4); F[:3,:3]=np.c_[np.cross(u,z),u,z]; F[:3,3]=C0+u*(-.2); L,R_=Man10('left',60.),Man10('right',60.); P=prese_cono1(L,R_,F); A_,G_,Td,god=P['dado']; F0=F.copy(); F0[:3,3]=C0; filetto1(Z,F0)
    TU=[]
    for o in Z.O['tubo_doccia']+Z.oggetti('tubo_doccia.dado')*0:
        if o.type!='MESH': continue
        o.data=o.data.copy(); n=len(o.data.vertices); V=np.empty(n*3); o.data.vertices.foreach_get('co',V); bpy.context.view_layer.update(); M=np.array(o.matrix_world); W_=(np.c_[V.reshape(-1,3),np.ones(n)]@M.T)[:,:3]/K; X=np.c_[W_[:,0],W_[:,2],-W_[:,1]]; w=np.clip((X[:,1]-126.)/44.,0,1); w=w*w*(3-2*w); TU.append((o,X,w,np.linalg.inv(M)))
    LV,RV=P['tiene'],None; N,t0,tw=5,6.2,6.2
    def anim(f):
        i=f/1.25; k=min(N-1,int(max(0.,i-t0)//tw)); q=i-t0-k*tw; a=cresce(q,0,tw*.62) if i>=t0 else 0.; r=cresce(q,tw*.66,tw) if k<N-1 and i>=t0 else 0.; gi=min(N,k+a)*112.; di=-1+2*a-2*r; ap=math.sin(math.pi*r); t=gi/(N*112.); s=cresce(i,38.,42.6); s2=cresce(i,40.6,49.4); d=-u*(1.3*t+2.4*s)+np.array([-1.2,-4.6,4.6])*s2; inc=24*s2
        Mc=tra(*d)@tra(*C0)@rot((1,0,0),-inc)@rot(tuple(u),-gi)@tra(*-C0); Z.metti('tubo_doccia.cono',Matrix(Mc.tolist())@Z.MW['tubo_doccia.cono'])
        for o,X,w,Mi in TU:
            Q=X+np.outer(w,d); c=C0+d; h=np.clip((X[:,1]-(C0[1]-9.))/9.,0,1)[:,None]; Q=Q*(1-h)+((Q-c)@rot((1,0,0),-inc)[:3,:3].T+c)*h; Y=np.c_[Q[:,0],-Q[:,2],Q[:,1]]*K; o.data.vertices.foreach_set('co',((np.c_[Y,np.ones(len(Y))]@Mi.T)[:,:3]).astype(np.float32).ravel()); o.data.update()
        R_.posa(LV[0],F@LV[1],dopo10(F,LV[2])); e=1-cresce(i,2.8,6.0); via=np.array([-17.,-15.,13.])*e
        if e>.985: L.via()
        else:
            g=np.array([np.interp(-30.*di,A_,x) for x in G_.T])+APRE10*(.45*ap+.7*min(1.,e*5)); W_=tra(*d)@tra(*C0)@rot((1,0,0),-inc)@tra(*-C0); T=W_@F@rot((0,1,0),-26.*di)@Td; T[:3,3]+=via-T[:3,:3]@L.H.P*.5*ap; L.posa(g,T,dopo10(F,god)+d+via)
    return dict(n=70,anim=anim,camp=8,lastra=60,mobili=Z.oggetti('tubo_doccia')+L.O+R_.O,fuori_no=('tubo_doccia.cono','tubo_doccia','doccetta','mano'),mar=.03,ricalco=False)
