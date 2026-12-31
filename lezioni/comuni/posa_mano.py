
# ---------- 27/12: la mano in una posa naturale, portata dove i polpastrelli toccano, e poi aggiustata dito per dito (la usano E10 e G02: apri, lega2, grasso, mani2) ----------
def uni10(v): v=np.array(v,float); return v/np.linalg.norm(v)
def dopo10(M,p): return (np.array(M)@np.r_[np.array(p,float),1.])[:3]
def adagia10(m,ct,g,altri=()):
    A_,N_,_,_=m.punti(g,np.eye(4)); X=[]; Y=[]
    for k,c in ct.items(): d=uni10(c[1]); p=np.array(c[0],float); X+=[A_[k],A_[k]+2.*N_[k]]; Y+=[p,p+2.*d]
    for a,b,w in altri: X+=[np.array(a,float)]*w; Y+=[np.array(b,float)]*w
    X,Y=np.array(X),np.array(Y); mx,my=X.mean(0),Y.mean(0); U,_,Vt=np.linalg.svd((X-mx).T@(Y-my)); R=Vt.T@np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))])@U.T; T=np.eye(4); T[:3,:3]=R; T[:3,3]=my-R@mx; return T
def palmo_l10(m): c=np.array([1.6*(1 if m.dx else -1),-1.2,1.6]); return c,c+m.H.P*3.,c+m.H.D*3.
def presa10(m,nome,ct,g,sdf,go,C=None,P=None,D=None,w=(4,2,2),T=None,**k):
    c0,cP,cD=palmo_l10(m); al=[]
    if C is not None: C=np.array(C,float); al.append((c0,C,w[0])); P is not None and al.append((cP,C+3*uni10(P),w[1])); D is not None and al.append((cD,C+3*uni10(D),w[2]))
    T0=adagia10(m,ct,g,al) if T is None else T; k={**({'ferma':True,'prove':1,'dita':.8} if T is not None else {}),**k}; ct={q:(np.array(c[0],float),uni10(c[1]),*c[2:]) for q,c in ct.items()}; go=np.array(go,float); return m.prendi(ct,T0,sdf,go=go,g0=np.array(g,float),dice=nome,**k)+(go,)
def con10(M,X): return X[0],np.array(M)@X[1],dopo10(M,X[2])
def arriva10(X,e,off,apre=.9): off=np.array(off,float)*e; T=np.array(X[1]).copy(); T[:3,3]+=off; return X[0]+APRE10*apre*min(1.,e*5),T,np.array(X[2],float)+off*1.05
def altop10_(x,z,nomi=('piatto',)):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); y=-99.
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or o.get('nome') not in nomi: continue
        mi=o.matrix_world.inverted(); ok,p,_,_=o.ray_cast(mi@v3(x,20,z),(mi.to_3x3()@Vector((0,0,-1))).normalized(),depsgraph=dg)
        if ok: y=max(y,(o.matrix_world@p).z/K)
    return y
