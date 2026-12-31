


import json as _js19
SALVA19=True
if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
# ---------- conti sulle posizioni (cm): non usano Blender ----------
W0N19=np.array(W0,float)
def asse19(ax,g):
    a=np.array(ax,float); a/=np.linalg.norm(a); c,s=math.cos(math.radians(g)),math.sin(math.radians(g)); X=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); return np.eye(3)*c+s*X+(1-c)*np.outer(a,a)
def tra19(x,y=0,z=0): M=np.eye(4); M[:3,3]=(x,y,z) if np.isscalar(x) else x; return M
def rot19(ax,g,c=(0,0,0)): M=np.eye(4); M[:3,:3]=asse19(ax,g); return tra19(*c)@M@tra19(*[-q for q in c])
def quat19(R):
    t=np.trace(R); K_=np.array([[R[0,0]-R[1,1]-R[2,2],0,0,0],[R[0,1]+R[1,0],R[1,1]-R[0,0]-R[2,2],0,0],[R[0,2]+R[2,0],R[1,2]+R[2,1],R[2,2]-R[0,0]-R[1,1],0],[R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1],t]])/3; w,V=np.linalg.eigh(K_); q=V[:,np.argmax(w)]; return np.array([q[3],q[0],q[1],q[2]])
def slerp19(A,B,u):
    a,b=quat19(A[:3,:3]),quat19(B[:3,:3]); d=float(a@b); b=-b if d<0 else b; d=min(1.,abs(d)); t=math.acos(d); q=a*(1-u)+b*u if t<1e-4 else (a*math.sin((1-u)*t)+b*math.sin(u*t))/math.sin(t); w,x,y,z=q/np.linalg.norm(q); T=np.eye(4); T[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]; T[:3,3]=A[:3,3]*(1-u)+B[:3,3]*u; return T
cresce19=lambda q,a,b: sm(fra(q,a,b)); AZ19=lambda a,r=1.,y=0.: np.array([r*math.cos(math.radians(a)),y,-r*math.sin(math.radians(a))])
def tronco19(p,d,r,a,b):
    p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d)
    def f(P): q=(P-p)@d; ra=np.linalg.norm((P-p)-np.outer(q,d),axis=1)-r; al=np.maximum(a-q,q-b); return np.where((ra>0)&(al>0),np.hypot(np.maximum(ra,0),np.maximum(al,0)),np.maximum(ra,al))
    return f
def cassa19(x0,x1,y0,y1,z0,z1):
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]); h=np.array([x1-x0,y1-y0,z1-z0])/2
    def f(P): q=np.abs(P-c)-h; return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)
    return f
def unione19(*F): return lambda P: np.min([f(P) for f in F],0)
# ---------- la mano: quella di mani.py, con il GUANTO DI GOMMA (c'è il cloro, e l'aceto). Le dita vanno a toccare i posti che si dicono, come in E10/mani10.py ----------
DT19=('index-finger','middle-finger','ring-finger','pinky-finger'); POLP19=dict(t=.86,i=.70,m=.74,a=.74,p=.59)
def gomma_guanto19():
    m,n=mat('guanto_gom19',r=.40,spec=.42,sss=.12); n.su('Subsurface Radius',(.6,.34,.05)); n.su('Subsurface Scale',.05); P=n('ShaderNodeAttribute',attribute_name='riposo19').outputs['Vector']; s=n('ShaderNodeAttribute',attribute_name='manica').outputs['Fac']
    w=n('ShaderNodeTexNoise',{'Vector':P,'Scale':7.,'Detail':3.,'Distortion':1.6}).outputs[0]; g=n('ShaderNodeTexNoise',{'Vector':P,'Scale':70.,'Detail':3.}).outputs[0]; t=n('ShaderNodeTexNoise',{'Vector':P,'Scale':110.,'Detail':3.}).outputs[0]; c=n('ShaderNodeMix',{0:w},data_type='RGBA'); c.inputs[6].default_value=(.60,.315,.006,1); c.inputs[7].default_value=(.86,.53,.022,1); st=n('ShaderNodeMix',{0:t},data_type='RGBA'); st.inputs[6].default_value=(.030,.054,.105,1); st.inputs[7].default_value=(.048,.086,.168,1)
    k=n('ShaderNodeMapRange',{'Value':s,'From Min':.50,'From Max':.505}).outputs[0]; x=n('ShaderNodeMix',{0:k},data_type='RGBA'); n.t.links.new(c.outputs[2],x.inputs[6]); n.t.links.new(st.outputs[2],x.inputs[7]); n.su('Base Color',x.outputs[2]); r=n('ShaderNodeMix',{0:k,2:.40,3:.90},data_type='FLOAT'); n.su('Roughness',r.outputs[0]); b0=n('ShaderNodeBump',{'Height':w,'Strength':.34,'Distance':.05}); b1=n('ShaderNodeBump',{'Height':g,'Strength':.10,'Distance':.006,'Normal':b0.outputs[0]}); n.su('Normal',b1.outputs[0]); return m
class ManoG19(Mano):
    LU=(.5,1.6,3.0,4.6,6.4,8.4,10.4,12.0,12.55,12.7,14.,17.,21.,27.,35.,46.); GO=(1.03,1.0,1.02,1.07,1.15,1.25,1.34,1.44,1.40,1.14,1.18,1.25,1.33,1.43,1.54,1.66)
    def __init__(s,lato='right',**k):
        super().__init__(lato,**k); me=s.mo.data; n=len(s.S.V); m=len(s.orlo); me.attributes['manica'].data.foreach_set('value',np.r_[np.zeros(n),np.repeat(np.where(np.arange(s.anelli)<9,.2,1.),m)].astype(np.float32)); me.materials.clear(); me.materials.append(gomma_guanto19()); s.piega_braccio=s.omero=None; me.attributes.new('riposo19','FLOAT_VECTOR','POINT').data.foreach_set('vector',s.forma({},np.diag([s.k,s.k,s.k,1.])).astype(np.float32).ravel())
    def forma(s,R,T):
        S=s.S; M=s.M=S.posa(R); V=S.pelle(M)*100; F=S.F; N=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*s.seg; [np.add.at(N,F[:,i],a) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; V=V+N*.12; o=V[s.orlo]; c=o.mean(0); ax=np.array([0,1.,0]); d=o-c; d=d-np.outer(d@ax,ax); L=[V]; b_=s.piega_braccio
        inv_=lambda b: (lambda v: v/np.linalg.norm(v))(np.linalg.inv(np.array(T)[:3,:3]/s.k)@np.array(b,float)); q_=inv_(b_) if b_ is not None else None; om=inv_(s.omero) if getattr(s,'omero',None) is not None else None
        p_=c.copy(); u0_=0.
        for q,g in zip(s.LU,s.GO):
            h=0. if b_ is None else min(1.,max(0.,(q-1.)/9.)); v_=ax*(1-h)+(q_*h if b_ is not None else 0); j=0. if om is None else min(1.,max(0.,(q-22.)/6.)); v_=v_*(1-j)+(om*j if om is not None else 0); v_=v_/np.linalg.norm(v_); p_=p_+v_*(q-u0_); u0_=q; th=np.linspace(0,2*math.pi,len(d),endpoint=False); w=(0. if q<18.3 else 1.) if s.LU[11]>18 else 0. if q<3.5 else .30 if q<12.6 else 1.; on=np.ones(len(d))+w*(.055*np.sin(3*th+q*1.9)+.035*np.sin(5*th-q*2.7+1.)+.02*np.sin(8*th+q)); dd=d*g*on[:,None]; dd=dd-np.outer(dd@v_,v_); L.append(p_+dd+np.outer(.22*w*np.sin(2*th+q*1.3),v_))
        W=np.concatenate(L); return (np.c_[W,np.ones(len(W))]@np.array(T).T)[:,:3]
    def scrivi(s,R,T): s.mo.data.vertices.foreach_set('co',s.forma(R,T).astype(np.float32).ravel()); s.mo.data.update(); return s.M
# ---------- la mano nuda: chi apre e chiude l'acqua, e chi si sciacqua. La pelle e le unghie vengono da O04/mani18.py ----------
def pelle19(H,manica=(.040,.070,.135)):
    S=H.S; me=H.mo.data; n=len(S.V); N_=H.N0; V=S.V*100; u=np.zeros(len(me.vertices)); M=S.posa({})
    for f in list(DITA)+['thumb']: a,b=M[S.nomi.index(f+'-phalanx-distal')],M[S.nomi.index(f+'-tip')]; p,q=a[:3,3]*100,b[:3,3]*100; d=q-p; l=np.linalg.norm(d); d=d/l; su=b[:3,1]/np.linalg.norm(b[:3,1]); t=((V-p)@d)/l; la=np.cross(d,su); k=np.clip((t-.42)/.14,0,1)*np.clip((1.30-t)/.10,0,1)*np.clip(((N_@su)-.55)/.25,0,1)*(np.abs((V-q)@la)<.75)*(np.linalg.norm(V-q,axis=1)<2.2); u[:n]=np.maximum(u[:n],k)
    a_=me.attributes.new('unghia','FLOAT','POINT'); a_.data.foreach_set('value',u.astype(np.float32)); m,n_=mat('pelle19',r=.5,sss=.10,spec=.4); at=lambda k_: n_('ShaderNodeAttribute',attribute_name=k_).outputs['Fac']; g=n_('ShaderNodeAttribute',attribute_name='riposo19').outputs['Vector']
    def mx(k_,a,b):
        x=n_('ShaderNodeMix',{0:k_},data_type='RGBA')
        for i,c in ((6,a),(7,b)):
            if isinstance(c,tuple): x.inputs[i].default_value=(*c,1)
            else: n_.t.links.new(c,x.inputs[i])
        return x.outputs[2]
    t=n_('ShaderNodeTexNoise',{'Vector':g,'Scale':5.,'Detail':6.,'Roughness':.6}).outputs[0]; f=n_('ShaderNodeTexVoronoi',{'Vector':g,'Scale':52.}).outputs[0]; w=n_('ShaderNodeTexNoise',{'Vector':g,'Scale':30.,'Detail':4.}).outputs[0]
    c=mx(t,(.50,.265,.175),(.66,.395,.285)); c=mx(n_('ShaderNodeMath',{0:at('palmo'),1:.55},operation='MULTIPLY').outputs[0],c,(.68,.345,.265)); c=mx(at('unghia'),c,(.74,.50,.42)); st=mx(w,tuple(x*.75 for x in manica),tuple(min(1,x*1.25) for x in manica)); q=n_('ShaderNodeMapRange',{'Value':at('manica'),'From Min':.50,'From Max':.505}).outputs[0]; n_.su('Base Color',mx(q,c,st))
    r=n_('ShaderNodeMix',{0:q,2:.48,3:.92},data_type='FLOAT').outputs[0]; r2=n_('ShaderNodeMix',{0:at('unghia'),3:.24},data_type='FLOAT'); n_.t.links.new(r,r2.inputs[2]); n_.su('Roughness',r2.outputs[0]); h=n_('ShaderNodeMix',{0:q},data_type='FLOAT'); n_.t.links.new(f,h.inputs[2]); n_.t.links.new(w,h.inputs[3]); b=n_('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.22,'Distance':.006}); n_.su('Normal',b.outputs[0]); sw=n_('ShaderNodeMix',{0:q,2:.10,3:0.},data_type='FLOAT'); n_.su('Subsurface Weight',sw.outputs[0]); me.materials.clear(); me.materials.append(m)
class ManoN19(ManoG19):
    LU=(.5,1.6,3.0,4.6,6.4,8.4,10.4,12.4,14.4,16.4,18.,18.6,21.,27.,35.,46.); GO=(1.0,.99,.99,1.0,1.03,1.07,1.12,1.17,1.21,1.25,1.27,1.52,1.55,1.60,1.68,1.78)
    def __init__(s,lato='right',**k): super().__init__(lato,**k); me=s.mo.data; n=len(s.S.V); m=len(s.orlo); me.attributes['manica'].data.foreach_set('value',np.r_[np.zeros(n),np.repeat(np.where(np.arange(s.anelli)<11,.2,1.),m)].astype(np.float32)); pelle19(s)
def pieghe19(g):
    R={}
    for i,f in enumerate(DT19): a,b,c,d=g[4*i:4*i+4]; R[f+'-phalanx-proximal']=rot4('y',a)@rot4('x',-b); R[f+'-phalanx-intermediate']=rot4('x',-c); R[f+'-phalanx-distal']=rot4('x',-d)
    y,x,z,c,d=g[16:21]; R['thumb-metacarpal']=rot4('y',y)@rot4('x',-x)@rot4('z',z); R['thumb-phalanx-proximal']=rot4('x',-c); R['thumb-phalanx-distal']=rot4('x',-d); return R
MOLLE19=np.array([0,18,24,14, 0,22,28,16, 0,26,32,18, 0,30,34,20, 5,8,0,12,10],float); GMIN19=np.array([-16,-12,0,0]*4+[-45,-30,-40,-12,-12],float); GMAX19=np.array([16,88,104,68]*4+[50,62,45,62,72],float); APRE19=np.array([0,-13,-14,-6]*4+[-8,-12,0,-6,-6],float)
class Man19:
    def __init__(s,lato,manica=34.,nuda=False):
        s.H=(ManoN19 if nuda else ManoG19)(lato,k=K); s.S=s.H.S; s.O=getattr(s.H,'O',[]); s.dx=lato=='right'; s.manica=manica; S=s.S; n=S.nomi; s.ix={k:n.index(k) for k in n}; V=S.V*100; w=np.zeros(len(V))
        for q in range(4): w+=S.W[:,q]*np.isin(S.J[:,q],[i for i,x in enumerate(n) if x=='wrist' or ('metacarpal' in x and 'thumb' not in x)])
        p=np.where((w>.85)&(s.H.N0@s.H.P>.5)&(V[:,1]>-3.2)&(V[:,1]<4.6))[0]; s.palmo=V[p[np.linspace(0,len(p)-1,min(len(p),26)).astype(int)]]+s.H.P*.06; d=np.where((w>.85)&(s.H.N0@s.H.P<-.5)&(V[:,1]>-3.2)&(V[:,1]<4.6))[0]; s.dorso=V[d[np.linspace(0,len(d)-1,12).astype(int)]]
    def punti(s,g,T):
        M=s.S.posa(pieghe19(g)); P={}; N_={}; C=[]; r=[]
        for k,f in list(zip('imap',DT19))+[('t','thumb')]:
            t=M[s.ix[f+'-tip']]; p=t[:3,3]*100; P[k]=p-t[:3,1]*POLP19[k]; N_[k]=-t[:3,1]; L=[M[s.ix[f+x]][:3,3]*100 for x in (('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal') if k!='t' else ('-metacarpal','-phalanx-proximal','-phalanx-distal'))]+[p]; H_=DITA.get(f,(1.15,1.05,.92))
            for (a,b),h in zip(zip(L,L[1:]),H_):
                for u in (.35,.7,1.): C.append(a+(b-a)*u); r.append(h-.04)
            C.append(p-t[:3,2]*.62); r.append(.54)
        q=lambda v: T[:3,:3]@v+T[:3,3]; return {k:q(v) for k,v in P.items()},{k:T[:3,:3]@v for k,v in N_.items()},np.array(C)@T[:3,:3].T+T[:3,3],np.array(r)
    def gomito(s,T,go): p=T[:3,:3]@np.array([3.9*(1 if s.dx else -1),5.6,.9])+T[:3,3]; d=np.array(go,float)-p; return d/np.linalg.norm(d)
    def forma(s,g,T,go,om=None):
        b=s.gomito(T,go); s.H.piega_braccio=(b[0],-b[2],b[1]); s.H.omero=None if om is None else (om[0],-om[2],om[1]); V=s.H.forma(pieghe19(np.array(g,float)),W0N19@np.array(T,float)); m=len(s.H.orlo); a,b=V[-2*m:-m].mean(0),V[-m:].mean(0); V[-m:]+=(b-a)/np.linalg.norm(b-a)*s.manica*K; return V
    def posa(s,g,T,go,om=None): me=s.H.mo.data; me.vertices.foreach_set('co',s.forma(g,T,go,om).astype(np.float32).ravel()); me.update()
    def prendi(s,cont,T0,sdf=None,go=None,g0=None,fermo=.02,storta=.3,seme=1,prove=3,dita=2.,polso=40.,dice=None,nn=.4,tt=2.,ferma=False,pg=None):

        from scipy.optimize import least_squares as ls
        g0=MOLLE19.copy() if g0 is None else np.array(g0,float); T0=np.array(T0,float); rg=np.random.default_rng(seme); best=None
        def T_(x):
            if ferma: return T0
            a=float(np.linalg.norm(x[21:24])); T=np.eye(4); T[:3,:3]=(asse19(x[21:24]/a,math.degrees(a)) if a>1e-9 else np.eye(3))@T0[:3,:3]; T[:3,3]=T0[:3,3]+x[24:27]*10; return T
        def res(x):
            g=x[:21]*50; T=T_(x); P,N_,C,r=s.punti(g,T); e=[]
            for k,c_ in cont.items(): p,d=c_[:2]; d=np.array(d,float); d/=np.linalg.norm(d); v=P[k]-np.array(p,float); a=v@d; e.append(a*5.); e+=list((v-d*a)*(c_[2] if len(c_)>2 else tt)); e+=list((N_[k]-d)*(c_[3] if len(c_)>3 else nn))
            if sdf is not None:
                e+=list(np.minimum(0,sdf(C)-r)*6.); e+=list(np.minimum(0,sdf(np.concatenate([s.palmo,s.dorso])@T[:3,:3].T+T[:3,3]))*6.)
                if go is not None: b=s.gomito(T,go); w=T[:3,:3]@np.array([3.6*(1 if s.dx else -1),5.2,.9])+T[:3,3]; y=T[:3,1]; e+=list(np.minimum(0,sdf(np.array([w-y*1.5,w+y*.6,w+y+b*3,w+y+b*7,w+y+b*12,w+y+b*18]))-np.array([2.0,2.3,2.7,3.4,3.9,4.2]))*4.)
            G=g[:16].reshape(4,4); e+=list((g-g0)*.012*dita*(1. if pg is None else pg)); e+=list((G[:,3]-.6*G[:,2])*.012); e+=list(np.diff(G[:,0])*.01); e+=list(x[21:24]*57.3*.03*storta)+list(x[24:27]*10*fermo)
            if go is not None: b=s.gomito(T,go); c=float(T[:3,1]@b); e.append(max(0,math.degrees(math.acos(max(-1,min(1,c))))-polso)*.06)
            return np.array(e)
        nT=0 if ferma else 6; lo=np.r_[GMIN19/50,-3.2*np.ones(3),-3*np.ones(3)][:21+nT]; hi=np.r_[GMAX19/50,3.2*np.ones(3),3*np.ones(3)][:21+nT]
        for k in range(prove):
            x0=np.r_[np.clip(g0+rg.normal(0,8 if k else 0,21),GMIN19+.1,GMAX19-.1)/50,rg.normal(0,.12 if k else 0,3),rg.normal(0,.05 if k else 0,3)][:21+nT]; o=ls(res,x0,bounds=(lo,hi),max_nfev=90)
            if best is None or o.cost<best[0]: best=(o.cost,o.x)
        g=best[1][:21]*50; T=T_(best[1])
        if dice: P,N_,C,r=s.punti(g,T); print('presa',dice,'costo',round(best[0],3),{k:round(float(np.linalg.norm(P[k]-np.array(cont[k][0]))),2) for k in cont},'entra',round(float((sdf(C)-r).min()),2) if sdf is not None else '','polso',round(math.degrees(math.acos(max(-1,min(1,float(T[:3,1]@s.gomito(T,go))))))) if go is not None else '',flush=True)
        return g,T
    def pugno(s,c,asse,verso,r,u0=None,stretta=1.):
        H=s.H; H.pieghe(r,1.,u0); cy,cv,_=H.cil; R=H.pieghe(r,stretta,u0); g=np.zeros(21); a_=lambda M: -math.degrees(math.atan2(M[2,1],M[2,2]))
        for i,f in enumerate(DT19): g[4*i+1:4*i+4]=[a_(R[f+x]) for x in ('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal')]
        b=H._pl[(round(r,2),round(cy,2))][0]; b=b*stretta+(1-stretta)*np.array([b[0]-12,b[1]-14,8,6,b[4]]); g[16:21]=[b[0],b[1],b[4],b[2],b[3]]
        a=np.array(asse,float); a/=np.linalg.norm(a); v=np.array(verso,float); v=v-a*(v@a); v/=np.linalg.norm(v); eA,eP=-a,-v; eD=np.cross(eA,eP)*(1 if s.dx else -1); Q=np.c_[eA,eP,eD]@np.linalg.inv(np.c_[H.A,H.P,H.D]); T=np.eye(4); T[:3,:3]=Q; T[:3,3]=np.array(c,float)-Q@(H.P*cv+np.array([0,cy,0])+H.A*H.zc); return g,T
def palmo19(m,D,P,c):
    D=np.array(D,float); D/=np.linalg.norm(D); P=np.array(P,float); P=P-D*(P@D); P/=np.linalg.norm(P); A=np.cross(P,D)*(1 if m.dx else -1); T=np.eye(4); T[:3,:3]=np.c_[A,P,D]@np.linalg.inv(np.c_[m.H.A,m.H.P,m.H.D]); T[:3,3]=np.array(c,float)-T[:3,:3]@np.array([1.6*(1 if m.dx else -1),-1.2,1.6]); return T
_FP19='/home/claude/corso/lezioni/F04/prese19.json'
def presa19(nome,fa):
    D=_js19.load(open(_FP19)) if os.path.exists(_FP19) else {}
    if nome not in D or os.environ.get('RIFAI19')==nome:
        g,T=fa(); D[nome]=[np.round(np.array(g,float),3).tolist(),np.round(np.array(T,float),5).tolist()]
        if globals().get('SALVA19'): D0=_js19.load(open(_FP19)) if os.path.exists(_FP19) else {}; D0[nome]=D[nome]; _js19.dump(D0,open(_FP19,'w'))
    return np.array(D[nome][0]),np.array(D[nome][1])
