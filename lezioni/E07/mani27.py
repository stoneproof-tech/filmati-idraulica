

_N27=dict(globals()); exec(compile(open('/home/claude/corso/lezioni/comuni/dita.py').read(),'dita.py','exec'),_N27); _N27['PRESE10']='/home/claude/corso/lezioni/E07/prese27.json'; Man10,palmo_a27,tronco27,unione27=[_N27[k] for k in ('Man10','palmo_a','tronco_','unione_')]
_S18=open('/home/claude/corso/lezioni/O04/nuove18.py').read(); exec(compile(_S18[_S18.index('def _dati18'):_S18.index('def rovere18')]+_S18[_S18.index('def scarpone18'):_S18.index('def zerbino18')],'scarpone18','exec'),globals())
va27=lambda i,a,b: max(0.,min(1.,(i-a)/(b-a))); in_b=lambda P: np.c_[P[:,0],-P[:,2],P[:,1]]*K
def scrivi27(o,P): o.data.vertices.foreach_set('co',in_b(np.asarray(P,float).reshape(-1,3)).astype(np.float32).ravel()); o.data.update()
def dolce27(P,passo=.5):
    from scipy.interpolate import CubicSpline; P=np.array([list(p) for p in P],float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,t[-1],900); X=CubicSpline(t,P)(q); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; s=np.r_[np.arange(0,l[-1],passo),l[-1]]; return np.stack([np.interp(s,l,X[:,k]) for k in range(3)],1)
def taglia27(P,L):
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L=min(L,u[-1]-1e-6); k=int(np.searchsorted(u,L)); a=(L-u[k-1])/(u[k]-u[k-1]); return np.vstack([P[:k],P[k-1]+(P[k]-P[k-1])*a])
lung27=lambda P: float(np.linalg.norm(np.diff(P,axis=0),axis=1).sum())
def posto27(P,L):
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L=min(max(L,.6),u[-1]-.6); g=lambda x: Vector([np.interp(x,u,P[:,k]) for k in range(3)]); return g(L),(g(L+.6)-g(L-.6)).normalized()
# ---------- i guanti di gomma ----------
GON27=(1.02,1.01,1.03,1.07,1.08,1.11,1.17,1.22,1.29,1.38,1.20,1.30,1.33,1.40,1.46,1.55); GON0=(1.03,1.0,1.02,1.10,1.36,1.44,1.38,1.49,1.42,1.54,1.47,1.60,1.55,1.68,1.72,1.84)
def gomma27():
    m=bpy.data.materials.get('guanto_g27')
    if m: return m
    m,n=mat('guanto_g27',r=.40,coat=.12,sss=.05); at=lambda k_: n('ShaderNodeAttribute',attribute_name=k_); p=at('riposo27').outputs['Vector']; t=n('ShaderNodeTexNoise',{'Vector':p,'Scale':1.3,'Detail':5.}); f=n('ShaderNodeTexNoise',{'Vector':p,'Scale':16.,'Detail':3.}); s=n('ShaderNodeTexNoise',{'Vector':p,'Scale':.55,'Detail':8.,'Roughness':.7})
    c=n('ShaderNodeMix',{0:t.outputs[0]},data_type='RGBA'); c.inputs[6].default_value=(.66,.36,.012,1); c.inputs[7].default_value=(.86,.56,.05,1); w=n('ShaderNodeMix',{0:f.outputs[0]},data_type='RGBA'); w.inputs[6].default_value=(.030,.052,.10,1); w.inputs[7].default_value=(.050,.085,.16,1)
    fs=n('ShaderNodeMapRange',{'Value':s.outputs[0],'From Min':.50,'From Max':.72,'To Min':0.,'To Max':.55}); sp=n('ShaderNodeMix',{0:fs.outputs[0]},data_type='RGBA'); n.t.links.new(c.outputs[2],sp.inputs[6]); sp.inputs[7].default_value=(.20,.125,.035,1)
    q=n('ShaderNodeMapRange',{'Value':at('manica27').outputs['Fac'],'From Min':.50,'From Max':.52}); x=n('ShaderNodeMix',{0:q.outputs[0]},data_type='RGBA'); n.t.links.new(sp.outputs[2],x.inputs[6]); n.t.links.new(w.outputs[2],x.inputs[7]); n.su('Base Color',x.outputs[2]); r=n('ShaderNodeMix',{0:q.outputs[0],2:.40,3:.90},data_type='FLOAT'); n.su('Roughness',r.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.30,'Distance':.05}); b2=n('ShaderNodeBump',{'Height':f.outputs[0],'Strength':.12,'Distance':.012,'Normal':b.outputs[0]}); n.su('Normal',b2.outputs[0]); return m
def veste27(H,liv=None):
    H.scrivi({},np.diag([K,K,K,1.])); me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); n=len(H.S.V); H.n27=n; H.m27=(len(V)//3-n)//H.anelli; at=me.attributes.new('riposo27','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',(V/K).astype(np.float32)); a=np.r_[np.zeros(n),np.repeat(np.where(np.arange(H.anelli)<10,0.,1.),H.m27)]; w=me.attributes.new('manica27','FLOAT','POINT'); w.data.foreach_set('value',a.astype(np.float32)); me.materials.clear(); me.materials.append(gomma27())
    if liv is not None: [setattr(m,k,liv) for m in H.mo.modifiers if m.type=='SUBSURF' for k in ('levels','render_levels')]
    prima=H.scrivi
    def scrivi(R,T): H.uR,H.uT=R,np.array(T,float); return prima(R,T)
    H.scrivi=scrivi; H.ul=40.; return H
def dati27(H): return {k:np.array(v,float) for k,v in H.uR.items()},H.uT.copy(),Vector(H.piega_braccio),H.ul
def fra27(H,A,B,e,arco=(0,0,0)):
    e=min(1.,max(0.,e)); q=lambda M: Matrix(M[:3,:3].tolist()).to_quaternion(); I=np.eye(4); R={}
    for k in set(A[0])|set(B[0]): X=np.eye(4); X[:3,:3]=np.array(q(A[0].get(k,I)).slerp(q(B[0].get(k,I)),e).to_matrix()); R[k]=X
    k_=np.linalg.norm(A[1][:3,0]); T=np.eye(4); T[:3,:3]=np.array(q(A[1]/k_).slerp(q(B[1]/k_),e).to_matrix())*k_; T[:3,3]=A[1][:3,3]*(1-e)+B[1][:3,3]*e+np.array(d9(Vector(arco)))*K*math.sin(math.pi*e); H.piega_braccio=tuple(A[2].lerp(B[2],e).normalized()); H.scrivi(R,T); polsino27(H,A[3]*(1-e)+B[3]*e)
def polsino27(H,lungo=40.):
    H.ul=lungo; me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); n,m=H.n27,H.m27
    for j in range(H.anelli): R=V[n+j*m:n+(j+1)*m]; o=R.mean(0); V[n+j*m:n+(j+1)*m]=o+(R-o)*GON27[j]/GON0[j]
    a,b=V[-2*m:-m].mean(0),V[-m:].mean(0); d=(b-a)/np.linalg.norm(b-a); V[-m:]+=d*lungo*K; me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.update()
def Mano27(lato,liv=None): return veste27(Mano9(lato),liv)
def vede27(H,si): [setattr(o,'hide_render',not si) for o in H.O]
def lon27(p,off,s,S=1.1):
    if s<=1e-4: return 0.
    c=bpy.context.scene.camera; M=(c.matrix_world if c.matrix_world.translation.length>1e-6 else c.matrix_basis).inverted(); k=c.data.lens/36.; off=Vector(off); PP=[Vector(q) for q in (p if isinstance(p,list) else [p])]
    def pr(p,v): q=M@v3(*(p+off*v)); return None if q[2]>-.05 else Vector((q[0]/-q[2]*k,q[1]/-q[2]*k,0))
    A=[pr(p,0.) for p in PP]; lo,hi=0.,6.
    for _ in range(26): m=(lo+hi)/2; Q=[pr(p,m) for p in PP]; lo,hi=(m,hi) if all(q is not None and a is not None and (q-a).length<s*S for q,a in zip(Q,A)) else (lo,m)
    return lo
def tira27(H,c,asse,verso,r,st,el,lungo=40.,mx=48.,**k):
    asse=Vector(asse).normalized(); verso=palmo7(asse,el,H.dx) if verso is None else Vector(verso); H.piega_braccio=None; T=H.presa(v3(*c),d9(asse),d9(verso),r,st,**k); n=Vector(T[:3,:3]@np.array([0,1.,0])).normalized(); b=Vector(d9(Vector(el).normalized())).normalized(); a=n.angle(b); b=b if a<=math.radians(mx) else Matrix.Rotation(math.radians(mx),3,n.cross(b).normalized())@n
    H.piega_braccio=tuple(b); T=H.presa(v3(*c),d9(asse),d9(verso),r,st,**k); polsino27(H,lungo); return T
class Dita27:
    def __init__(s,lato,liv=None): s.m=Man10(lato,manica=0.); veste27(s.m.H,liv); s.O=s.m.O; s.H=s.m.H; s.lungo=40.
    def cerca(s,ct,D,P,c,go,sdf=None,**k): go=np.array(go,float); s.q=(*s.m.prendi(ct,palmo_a27(s.m,D,P,c),sdf,go=go,**k),go); return s
    def posa(s,M=None,apre=0.,go=None,q=None):
        g,T,g0=q or s.q; M=np.eye(4) if M is None else np.array(M,float); s.m.posa(g+_N27['APRE10']*apre,M@T,(M@np.r_[g0,1.])[:3] if go is None else np.array(go,float)); polsino27(s.H,s.lungo)
# ---------- la molla, che scorre e gira davvero, con la punta a ricciolo (come nella foto vera) ----------
class Molla27:
    def __init__(s,massima=170.,r=.80,filo=.17,passo=.42,giri=12,k=6,punta=True):
        s.r,s.f,s.p,s.m,s.k=r,filo,passo,massima,k; s.n=int(massima/passo*giri); m=cromo_sonda(); s.o=oggetto('molla27',[(0,0,0)]*(s.n*k),[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(s.n-1) for j in range(k)],m,True); s.o['nome']='sonda'; s.O=[s.o]; s.c=None
        if punta: q=r/.5; a=np.linspace(0,1,90); R_=np.interp(a,(0,.10,.24,.90,1.),(r,r*.45,.95*q,.95*q,.80*q)); z=np.interp(a,(0,.10,.24,1.),(0,.28*q,.62*q,2.6*q)); fi=np.interp(a,(0,.10,.24,1.),(0,.35,.80,2.9))*2*math.pi; s.c=tubo([v3(x*math.cos(f),h,-x*math.sin(f)) for x,f,h in zip(R_,fi,z)],filo*1.25*K,10,m,'ricciolo27'); s.c['nome']='sonda'; s.O.append(s.c)
    def posa(s,P,giro=0.):
        P=np.asarray(P,float); u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L=u[-1]; T=np.gradient(P,u,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; U=np.zeros_like(T); x=np.cross(T[0],(.13,.35,.93)); x/=np.linalg.norm(x)
        for i in range(len(T)): x=x-T[i]*(x@T[i]); x/=np.linalg.norm(x); U[i]=x
        W=np.cross(T,U); q=np.linspace(L-s.m,L,s.n); a=(q-L)/s.p*2*math.pi+math.radians(giro); q=np.maximum(q,0.); g=lambda A: np.stack([np.interp(q,u,A[:,j]) for j in range(3)],1); O=np.cos(a)[:,None]*g(U)+np.sin(a)[:,None]*g(W); E=g(P)+s.r*O; t=g(T); th=np.arange(s.k)*2*math.pi/s.k; scrivi27(s.o,E[:,None]+s.f*(np.cos(th)[None,:,None]*O[:,None]+np.sin(th)[None,:,None]*t[:,None]))
        if s.c: c,s_=math.cos(math.radians(giro)),math.sin(math.radians(giro)); X=U[-1]*c+W[-1]*s_; Y=T[-1]; Z_=np.cross(X,Y); M=np.eye(4); M[:3,:3]=np.c_[X,Y,Z_]; M[:3,3]=P[-1]; s.c.matrix_world=W0@Matrix(M.tolist())@W9i
        s.L=L; return s
def matassa27(cx,cz,r=16.,giri=4.4,da=0.,y0=1.1):
    A=np.arange(0,giri*2*math.pi,.10); return np.stack([cx+(r+.8*np.sin(A*.37))*np.cos(A+da),y0+1.7*np.minimum(A/(2*math.pi),2.6)+.3*np.sin(A*1.3),cz+(r+.8*np.sin(A*.37))*np.sin(A+da)],1)
# ---------- il cortile vissuto: il coperchio sta a filo dentro il suo telaio, la ghisa ha la ruggine, il muro ha gli schizzi, per terra qualche foglia ----------
def sporca27(nome,c,scala=.6,a=.48,b=.68,forza=.8,alto=None,suo=False,seme=0.):
    m=bpy.data.materials.get(nome)
    if not m or m.get('sporco27',0)>=2 or not m.use_nodes: return
    m['sporco27']=m.get('sporco27',0)+1; k=N(m); L=k.t.links; col=k.b.inputs['Base Color']; g=k('ShaderNodeTexCoord').outputs['Object'] if suo else k('ShaderNodeNewGeometry').outputs['Position']; p=k('ShaderNodeVectorMath',{0:g,1:(seme,seme*.7,0.)},operation='ADD').outputs[0]; t=k('ShaderNodeTexNoise',{'Vector':p,'Scale':scala,'Detail':9.,'Roughness':.66}); f=k('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':a,'From Max':b,'To Min':0.,'To Max':forza}).outputs[0]
    if alto: z=k('ShaderNodeSeparateXYZ',{0:k('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]; f=k('ShaderNodeMath',{0:f,1:k('ShaderNodeMapRange',{'Value':z,'From Min':alto[0]*K,'From Max':alto[1]*K,'To Min':1.,'To Max':0.}).outputs[0]},operation='MULTIPLY').outputs[0]
    x=k('ShaderNodeMix',{0:f},data_type='RGBA'); x.inputs[7].default_value=(*c,1); (L.new(col.links[0].from_socket,x.inputs[6]) if col.is_linked else setattr(x.inputs[6],'default_value',tuple(col.default_value))); L.new(x.outputs[2],col)
SC27=Matrix.Translation((0,0,78.5))@Matrix.Diagonal((.985,1,.985,1))@Matrix.Translation((0,0,-78)); GIU27=-2.85
def copri27(Z,x=0.,y=GIU27,R=None): Z.metti('f.chiusino',Matrix.Translation((x,y,0))@(R or Matrix.Identity(4))@SC27@Z.MW['f.chiusino'])
def apri7(Z): copri27(Z,72.,0.)
def telaio27():
    fe=mat('telaio27',c=(.060,.054,.050),m=.45,r=.62)[0]; O=[bl9('f.pozzetto',*q,fe,.06) for q in ((-27.9,27.9,-.4,.35,49.6,51.9),(-27.9,27.9,-.4,.35,105.1,107.4),(-27.9,-25.5,-.4,.35,51.9,105.1),(25.5,27.9,-.4,.35,51.9,105.1),(-25.5,25.5,-3.1,.1,51.9,52.2),(-25.5,25.5,-3.1,.1,104.8,105.1),(-25.5,-25.2,-3.1,.1,52.2,104.8),(25.2,25.5,-3.1,.1,52.2,104.8))]; [o.__setitem__('nome','f.pozzetto') for o in O]; sporca27('telaio27',(.20,.085,.030),1.6,.46,.62,.85); return O
def foglie27(n=34,seme=11):
    rg=np.random.default_rng(seme); V=[]; F=[[],[]]; dove=[]
    while len(dove)<n:
        x,z=rg.uniform(-74,100),rg.uniform(4,196)
        if (-34<x<104 and 44<z<114): continue
        dove.append((x,z))
    for q,(x,z) in enumerate(dove):
        a=rg.uniform(0,6.28); l,w=rg.uniform(2.2,4.6),rg.uniform(.8,1.5); cu=rg.uniform(.2,.9); c=len(V)
        for u in np.linspace(-1,1,7):
            for v in (-1,0,1): r=w*math.sqrt(max(0,1-u*u))*v; h=.12+cu*u*u+.35*abs(v)*(1-u*u); V.append((x+l*u*math.cos(a)-r*math.sin(a),h,z+l*u*math.sin(a)+r*math.cos(a)))
        F[q%2]+=[(c+3*i+j,c+3*i+j+1,c+3*i+j+4,c+3*i+j+3) for i in range(6) for j in range(2)]
    for f,(nm_,c) in zip(F,(('foglia_a',(.20,.095,.030)),('foglia_b',(.27,.19,.055)))): o=oggetto('foglie27',[(0,0,0)]*len(V),f,mat(nm_,c=c,r=.7)[0],True); scrivi27(o,V); o['nome']='cortile'
def cortile27(cam,aperto=False,acqua_a=None,recinto=True):
    Z=cortile(cam); telaio27(); foglie27(); copri27(Z) if not aperto else apri7(Z); Z.mostra('f.tappo',False)
    if acqua_a is None: Z.mostra('f.liquido',False)
    else: Z.metti('f.liquido',Matrix.Translation((0,acqua_a+62.,0))@Z.MW['f.liquido'])
    sporca27('ghisa',(.21,.085,.028),1.1,.44,.66,.75,suo=True); sporca27('ghisa',(.055,.045,.034),3.2,.52,.60,.8,suo=True,seme=4.); sporca27('gres',(.085,.070,.050),.30,.50,.74,.60); sporca27('intonaco',(.24,.19,.13),.55,.36,.66,.75,alto=(0.,34.)); sporca27('pvc_arancio',(.30,.20,.12),.8,.50,.72,.55); sporca27('cemento',(.10,.085,.06),.7,.42,.66,.85)
    gr,it=[next((o.material_slots[0].material for o in Z.oggetti(i) if o.type=='MESH' and o.material_slots),None) for i in ('cortile','muro')]
    for a,b in ((-420,-176),(176,420)): bl9('cortile',a,b,-6,0,-8,292,gr,0)['nome']='cortile'
    for a,b in ((-420,-210),(210,420)): bl9('muro',a,b,0,280,-16,0,it,0)['nome']='muro'
    if recinto: transenna()
    return Z
# ---------- chi lavora: scarponi, calzoni che si piegano, giacca. Testa e spalle restano fuori dal quadro ----------
class Gamba27:
    def __init__(s,lato):
        O=scarpone18(_dati18('scarpe18.npz'),lato,'persona7'); s.sc=O[:-1]; te=O[-1].material_slots[0].material; bpy.data.objects.remove(O[-1]); s.lato=lato; s.nu,s.nr=60,64; nu,nr=s.nu,s.nr; s.o=oggetto('calzone27',[(0,0,0)]*(nu*nr),[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nr-1) for i in range(nu)],te,True); s.o['nome']='persona7'; s.O=s.sc+[s.o]; s.a=2*math.pi*np.arange(nu)/nu; s.t=np.linspace(0,1,nr)
        s.rug=np.array([[.55*rum(math.cos(a)*1.6+3*lato,math.sin(a)*1.6,t*5.,3)+.30*rum(math.cos(a)*3.1,math.sin(a)*3.1+lato,t*13.,3) for a in s.a] for t in s.t])
    def posa(s,p,d,anca,alza=0.,punta=0.):
        d3=np.array([d[0],0,d[1]],float); d3/=np.linalg.norm(d3); up=np.array([0,1.,0]); S_=np.cross(d3,up); M=np.eye(4); M[:3,:3]=np.c_[d3,up,S_]; M[:3,3]=np.array([p[0],alza,p[1]])+d3*8.1; R=Matrix.Rotation(math.radians(-punta),4,'Z'); [setattr(o,'matrix_world',W0@Matrix(M.tolist())@Matrix.Translation((9,0,0))@R@Matrix.Translation((-9,0,0))) for o in s.sc]
        A_=np.array([p[0],10.+alza+.29*punta,p[1]],float); H=np.array(anca,float); D=H-A_; L=min(81.,np.linalg.norm(D)); D/=np.linalg.norm(D); a=(L*L+41.**2-42.**2)/(2*L); h=math.sqrt(max(0.,41.**2-a*a)); n=d3+S_*.22*s.lato; n=n-D*(n@D); n/=np.linalg.norm(n); G=A_+D*a+n*h; H=A_+D*L; s.gin=Vector(G)
        P=dolce27([A_+up*1.5,A_*.55+G*.45+up*.0,G*.86+A_*.14,G,G*.86+H*.14,G*.45+H*.55,H],.8); u=np.linspace(0,1,len(P)); C=np.stack([np.interp(s.t,u,P[:,k]) for k in range(3)],1); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; B=np.cross(T,S_); B/=np.linalg.norm(B,axis=1)[:,None]; r=np.interp(s.t,(0,.08,.20,.34,.50,.62,.80,1.),(8.9,8.0,7.5,7.7,7.9,8.6,9.9,11.3)); pie=np.exp(-s.t/.07)[:,None]*.75*np.sin(s.t[:,None]*95+2.*np.sin(s.a+.6)); gin=np.exp(-((s.t-.5)/.09)**2)[:,None]*.65*np.sin(s.t[:,None]*120+1.6*np.cos(s.a))*np.clip(-np.sin(s.a),0,1); q=r[:,None]+s.rug+pie+gin; V=C[:,None]+q[...,None]*(np.cos(s.a)[None,:,None]*S_[None,None]+np.sin(s.a)[None,:,None]*B[:,None]*1.03); scrivi27(s.o,V)
class Persona27:
    def __init__(s,liv=1):
        s.G=[Gamba27(1),Gamba27(-1)]; te=s.G[0].o.material_slots[0].material; gi=mat('giacca27',c=(.040,.066,.125),r=.92)[0]; k=N(gi); g=k('ShaderNodeTexCoord').outputs['Object']; w=k('ShaderNodeTexNoise',{'Vector':g,'Scale':2.2,'Detail':6.}); b=k('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.4,'Distance':.06}); k.su('Normal',b.outputs[0]); s.a=2*math.pi*np.arange(72)/72; s.B=[]
        for nome,m,L in (('bacino27',te,((-15,7.5,7.),(-11,14.,11.),(-5,17.3,13.),(1,17.6,13.2),(6,16.6,12.4))),('giacca27',gi,((1.0,18.9,14.6),(1.6,19.5,15.2),(4,19.2,14.8),(11,17.6,13.2),(22,18.2,13.4),(36,20.2,14.),(48,20.8,13.2),(58,17.,10.),(63,9.,8.)))):
            q=np.array(L,float); h=np.linspace(q[0,0],q[-1,0],46); r1,r2=np.interp(h,q[:,0],q[:,1]),np.interp(h,q[:,0],q[:,2]); ru=np.array([[.8*rum(math.cos(a)*1.4+5,math.sin(a)*1.4,y*.07,4)+.35*rum(math.cos(a)*3.,math.sin(a)*3.,y*.2,4) for a in s.a] for y in h]); o=oggetto(nome,[(0,0,0)]*(46*72),[(j*72+i,j*72+(i+1)%72,(j+1)*72+(i+1)%72,(j+1)*72+i) for j in range(45) for i in range(72)],m,True); o['nome']='persona7'; s.B.append((o,h,r1,r2,ru))
        s.O=s.G[0].O+s.G[1].O+[b[0] for b in s.B]
    def posa(s,piedi,anca,d,pende=25.,largo=9.5):
        d3=np.array([d[0],0,d[1]],float); d3/=np.linalg.norm(d3); up=np.array([0,1.,0]); S_=np.cross(d3,up); c=np.array(anca,float); a=math.radians(pende); sp=d3*math.sin(a)+up*math.cos(a); fr=d3*math.cos(a)-up*math.sin(a)
        for g,q,l in zip(s.G,piedi,(1,-1)): g.posa(q[:2],d if len(q)<5 else q[4],c+S_*largo*l-up*2.,q[2] if len(q)>2 else 0.,q[3] if len(q)>3 else 0.)
        s.sp=[Vector(c+sp*47.+S_*17.5*l) for l in (1,-1)]
        for o,h,r1,r2,ru in s.B: V=c[None,None]+h[:,None,None]*sp+((r1[:,None]+ru)*np.cos(s.a))[...,None]*S_+((r2[:,None]+ru)*np.sin(s.a))[...,None]*fr; scrivi27(o,V)
    def braccio(s,H,c,asse,verso,r,st,l,mx=70.,**k):
        v=s.sp[l]-Vector(c); return tira27(H,c,asse,verso,r,st,v,max(-8.,v.length-51.),mx,**k)
    def vede(s,si): [setattr(o,'hide_render',not si) for o in s.O]
for _q in 'abcde': exec(compile(open(f'/home/claude/corso/lezioni/E07/mani27{_q}.py').read(),f'mani27{_q}.py','exec'),globals())
