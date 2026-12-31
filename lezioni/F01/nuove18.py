



import json as _js18
if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
# ---------- conti sulle posizioni (cm): non usano Blender ----------
W0N18=np.array(W0,float)
def asse18(ax,g):
    a=np.array(ax,float); a/=np.linalg.norm(a); c,s=math.cos(math.radians(g)),math.sin(math.radians(g)); X=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); return np.eye(3)*c+s*X+(1-c)*np.outer(a,a)
def tra18(x,y=0,z=0): M=np.eye(4); M[:3,3]=(x,y,z) if np.isscalar(x) else x; return M
def rot18(ax,g,c=(0,0,0)): M=np.eye(4); M[:3,:3]=asse18(ax,g); return tra18(*c)@M@tra18(*[-q for q in c])
def quat18(R):
    t=np.trace(R); K_=np.array([[R[0,0]-R[1,1]-R[2,2],0,0,0],[R[0,1]+R[1,0],R[1,1]-R[0,0]-R[2,2],0,0],[R[0,2]+R[2,0],R[1,2]+R[2,1],R[2,2]-R[0,0]-R[1,1],0],[R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1],t]])/3; w,V=np.linalg.eigh(K_); q=V[:,np.argmax(w)]; return np.array([q[3],q[0],q[1],q[2]])
def slerp18(A,B,u):
    a,b=quat18(A[:3,:3]),quat18(B[:3,:3]); d=float(a@b); b=-b if d<0 else b; d=min(1.,abs(d)); t=math.acos(d); q=a*(1-u)+b*u if t<1e-4 else (a*math.sin((1-u)*t)+b*math.sin(u*t))/math.sin(t); w,x,y,z=q/np.linalg.norm(q); T=np.eye(4); T[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]; T[:3,3]=A[:3,3]*(1-u)+B[:3,3]*u; return T
arriva18=lambda q,a,b,da=.35: (1-sm(da+(1-da)*min(1.,max(0.,(q-a)/(b-a)))))/(1-sm(da)); parte18=lambda q,a,b,da=.35: sm((1-da)*min(1.,max(0.,(q-a)/(b-a))))/sm(1-da)
cresce18=lambda q,a,b: sm(fra(q,a,b)); AZ18=lambda a,r=1.,y=0.: np.array([r*math.cos(math.radians(a)),y,-r*math.sin(math.radians(a))])
def tronco18(p,d,r,a,b):
    p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d)
    def f(P): q=(P-p)@d; ra=np.linalg.norm((P-p)-np.outer(q,d),axis=1)-r; al=np.maximum(a-q,q-b); return np.where((ra>0)&(al>0),np.hypot(np.maximum(ra,0),np.maximum(al,0)),np.maximum(ra,al))
    return f
def cassa18(x0,x1,y0,y1,z0,z1):
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]); h=np.array([x1-x0,y1-y0,z1-z0])/2
    def f(P): q=np.abs(P-c)-h; return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)
    return f
def unione18(*F): return lambda P: np.min([f(P) for f in F],0)
MURI18=unione18(cassa18(66,104,30,78,15.15,16.05),cassa18(66,104,30,78,-3,.8),cassa18(65.95,66.85,30,78,0,16),cassa18(103.15,104.05,30,78,0,16))
CARICO18=unione18(tronco18((66.7,72,8),(1,0,0),1.75,0,5.7),tronco18((70.5,49.5,8),(0,1,0),1.15,0,22),tronco18((70.5,58.7,8),(0,1,0),2.95,0,6.7),tronco18((74.2,56,8),(0,1,0),.8,0,16.2))
# ---------- la mano: quella di mani.py, con il GUANTO DI GOMMA (c'è il cloro, e l'aceto). Le dita vanno a toccare i posti che si dicono, come in E10/mani10.py ----------
DT18=('index-finger','middle-finger','ring-finger','pinky-finger'); POLP18=dict(t=.86,i=.70,m=.74,a=.74,p=.59)
def gomma_guanto18():
    m,n=mat('guanto_gom18',r=.40,spec=.42,sss=.12); n.su('Subsurface Radius',(.6,.34,.05)); n.su('Subsurface Scale',.05); P=n('ShaderNodeAttribute',attribute_name='riposo18').outputs['Vector']
    w=n('ShaderNodeTexNoise',{'Vector':P,'Scale':7.,'Detail':3.,'Distortion':1.6}).outputs[0]; g=n('ShaderNodeTexNoise',{'Vector':P,'Scale':70.,'Detail':3.}).outputs[0]; c=n('ShaderNodeMix',{0:w},data_type='RGBA'); c.inputs[6].default_value=(.60,.315,.006,1); c.inputs[7].default_value=(.86,.53,.022,1); n.su('Base Color',c.outputs[2])
    b0=n('ShaderNodeBump',{'Height':w,'Strength':.34,'Distance':.05}); U=n('ShaderNodeAttribute',attribute_name='piega_u18').outputs['Fac']; Q=n('ShaderNodeAttribute',attribute_name='piega_m18').outputs['Fac']; z=n('ShaderNodeTexNoise',{'Vector':P,'Scale':9.,'Detail':2.}).outputs[0]; F_=lambda op,*a: n('ShaderNodeMath',{i:x for i,x in enumerate(a)},operation=op).outputs[0]
    h=F_('SINE',F_('ADD',F_('MULTIPLY',U,21.),F_('MULTIPLY',z,15.))); h=F_('MULTIPLY',F_('POWER',F_('ADD',F_('MULTIPLY',h,.5),.5),1.8),Q); b2=n('ShaderNodeBump',{'Height':h,'Strength':.75,'Distance':.014,'Normal':b0.outputs[0]})
    b1=n('ShaderNodeBump',{'Height':g,'Strength':.10,'Distance':.006,'Normal':b2.outputs[0]}); n.su('Normal',b1.outputs[0]); return m
def pelle18():
    m,n=mat('pelle_gom18',r=.55,spec=.33,sss=.16); n.su('Subsurface Radius',(.10,.035,.018)); at=lambda k: n('ShaderNodeAttribute',attribute_name=k); P=at('riposo18').outputs['Vector']; la=at('giro18').outputs['Fac']
    no=lambda sc,de=5.,r=.6,w=0.: n('ShaderNodeTexNoise',{'Vector':P,'Scale':sc,'Detail':de,'Roughness':r,'W':w},noise_dimensions='4D').outputs[0]; ra=lambda v,a,b,A=0.,B=1.,**k: n('ShaderNodeMapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':A,'To Max':B},**k).outputs[0]; op=lambda o,a,b: n('ShaderNodeMath',{0:a,1:b},operation=o).outputs[0]; vm=lambda o,a,b: n('ShaderNodeVectorMath',{0:a,1:b},operation=o).outputs[0]
    def mx(k,a,b):
        x=n('ShaderNodeMix',{0:k},data_type='RGBA')
        for i,c in ((6,a),(7,b)):
            if isinstance(c,tuple): x.inputs[i].default_value=(*c,1)
            else: n.t.links.new(c,x.inputs[i])
        return x.outputs[2]
    f=n('ShaderNodeTexVoronoi',{'Vector':P,'Scale':58.}).outputs[0]; c=mx(ra(no(5.5,6.),.30,.70),(.345,.172,.110),(.480,.268,.182)); c=mx(ra(no(2.2,3.,.5,9.),.42,.75,0.,.55),c,(.40,.158,.108)); c=mx(ra(no(34.,4.,.6,2.),.50,.72,0.,.40),c,(.30,.130,.080)); c=mx(ra(la,.42,.12,0.,.45),c,(.56,.335,.245))
    S_='SMOOTHERSTEP'; gs=vm('ADD',vm('MULTIPLY',P,(1.,.30,1.)),vm('MULTIPLY',n('ShaderNodeTexNoise',{'Vector':P,'Scale':5.5,'Detail':2.}).outputs[1],(.16,.05,.16))); ve=op('MULTIPLY',ra(n('ShaderNodeTexVoronoi',{'Vector':gs,'Scale':4.},feature='DISTANCE_TO_EDGE').outputs[0],.150,.0,interpolation_type=S_),ra(no(3.1,2.,.5,4.),.42,.66,interpolation_type=S_)); c=mx(op('MULTIPLY',ve,.30),c,(.235,.165,.150))
    v=n('ShaderNodeTexVoronoi',{'Vector':P,'Scale':11.}); c=mx(op('MULTIPLY',op('MULTIPLY',ra(v.outputs[0],.085,.055),ra(n('ShaderNodeSeparateColor',{0:v.outputs[1]}).outputs[0],.70,.72)),.62),c,(.16,.070,.042)); n.su('Base Color',c); n.su('Roughness',ra(no(7.,4.,.6,3.),.35,.65,.47,.62))
    h=op('ADD',op('MULTIPLY',op('ADD',op('MULTIPLY',f,.5),op('MULTIPLY',no(26.,5.),.5)),.30),op('MULTIPLY',ve,.44)); b0=n('ShaderNodeBump',{'Height':h,'Strength':.55,'Distance':.0105}); b1=n('ShaderNodeBump',{'Height':no(3.6,4.,.55,3.),'Strength':.10,'Distance':.030,'Normal':b0.outputs[0]}); n.su('Normal',b1.outputs[0]); return m
class ManoG18(Mano):
    LU=(.5,1.7,3.4,5.4,7.8,10.6,13.6,16.6,19.4,21.2,21.9,21.4,24.,28.,35.,46.); GO=(1.03,1.0,1.02,1.08,1.17,1.27,1.36,1.45,1.54,1.62,1.58,1.21,1.24,1.27,1.30,1.33); NU=11
    def __init__(s,lato='right',**k):
        k.setdefault('colore',(.020,.021,.023)); super().__init__(lato,**k); me=s.mo.data; n=len(s.S.V); m=len(s.orlo); me.attributes['manica'].data.foreach_set('value',np.r_[np.zeros(n),np.repeat(np.where(np.arange(s.anelli)<s.NU,.2,1.),m)].astype(np.float32)); me.materials.clear(); me.materials.append(gomma_guanto18()); me.materials.append(pelle18()); me.materials.append(mat('guanto_fodera18',c=(.70,.60,.36),r=.95)[0]); q=np.zeros(len(me.polygons),np.int32); w=len(q)-(s.anelli-s.NU-1)*m; q[w:]=1; q[w-m:w]=2; me.polygons.foreach_set('material_index',q); s.piega_braccio=s.omero=None; s._grinze(me,n,m)
        me.attributes.new('riposo18','FLOAT_VECTOR','POINT').data.foreach_set('vector',s.forma({},np.diag([s.k,s.k,s.k,1.])).astype(np.float32).ravel()); me.attributes.new('giro18','FLOAT','POINT').data.foreach_set('value',np.r_[np.zeros(n),np.tile(np.abs(s.fi18)/math.pi,s.anelli)].astype(np.float32)); s._peli18(m)
    def _grinze(s,me,n,m):
        S=s.S; J={k:x[:3,3]*100 for k,x in zip(S.nomi,S.posa({}))}; V=S.V*100; Q=np.zeros(n); U=np.zeros(n)
        for a,b,f in [(d+x,d+y,g) for d in DT18 for x,y,g in (('-phalanx-proximal','-phalanx-intermediate',.55),('-phalanx-intermediate','-phalanx-distal',1.),('-phalanx-distal','-tip',.8))]+[('thumb-phalanx-proximal','thumb-phalanx-distal',.8),('thumb-phalanx-distal','thumb-tip',.9)]:
            d=J[b]-J[a]; d=d/np.linalg.norm(d); q=V-J[a]; u=q@d; r=np.linalg.norm(q-np.outer(u,d),axis=1); w=f*np.exp(-(u/.62)**2)*np.clip((1.45-r)/.25,0,1); k=w>Q; Q[k]=w[k]; U[k]=u[k]
        w=.6*np.exp(-((V[:,1]-6.8)/1.7)**2); k=w>Q; Q[k]=w[k]; U[k]=V[k,1]; q=np.array(s.LU[:s.anelli]); Q=np.r_[Q,np.repeat(np.where(q<5,.55-.06*q,np.where(q<21.5,.22,0.)),m)]; U=np.r_[U,np.repeat(7.8+q,m)]
        for k,x in (('piega_m18',Q),('piega_u18',U)): me.attributes.new(k,'FLOAT','POINT').data.foreach_set('value',x.astype(np.float32))
    def forma(s,R,T):
        S=s.S; M=s.M=S.posa(R); V=S.pelle(M)*100; F=S.F; N=np.zeros_like(V); a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])*s.seg; [np.add.at(N,F[:,i],a) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; V=V+N*.12; o=V[s.orlo]; c=o.mean(0); ax=np.array([0,1.,0]); d=o-c; d=d-np.outer(d@ax,ax); L=[V]; b_=s.piega_braccio
        inv_=lambda b: (lambda v: v/np.linalg.norm(v))(np.linalg.inv(np.array(T)[:3,:3]/s.k)@np.array(b,float)); q_=inv_(b_) if b_ is not None else None; om=inv_(s.omero) if getattr(s,'omero',None) is not None else None
        p_=c.copy(); u0_=0.
        if not hasattr(s,'fi18'): e=S.V[s.orlo]*100; e=e-e.mean(0); e[:,1]=0; e/=np.linalg.norm(e,axis=1)[:,None]; s.fi18=np.arctan2(e@s.A,e@s.P)
        C_,R_=[],[]
        for r,(q,g) in enumerate(zip(s.LU,s.GO)):
            h=0. if b_ is None else min(1.,max(0.,(q-1.)/9.)); v_=ax*(1-h)+(q_*h if b_ is not None else 0); j=0. if om is None else min(1.,max(0.,(q-22.)/6.)); v_=v_*(1-j)+(om*j if om is not None else 0); v_=v_/np.linalg.norm(v_); p_=p_+v_*(q-u0_); u0_=q; th=np.linspace(0,2*math.pi,len(d),endpoint=False); w=.30 if q>3.5 and r<s.NU else 0.; on=s._braccio18(q) if r>=s.NU else np.ones(len(d))+w*(.055*np.sin(3*th+q*1.9)+.035*np.sin(5*th-q*2.7+1.)+.02*np.sin(8*th+q)); dd=d*g*on[:,None]; dd=dd-np.outer(dd@v_,v_); L.append(p_+dd+np.outer(.22*w*np.sin(2*th+q*1.3),v_))
            if r>=s.NU: C_.append(p_.copy()); R_.append(dd)
        s.cr18=(np.array(C_),np.array(R_),np.array(T,float)); W=np.concatenate(L); return (np.c_[W,np.ones(len(W))]@np.array(T).T)[:,:3]
    def _braccio18(s,q):
        b=lambda a,w: np.exp(-((((np.degrees(s.fi18)-a+180)%360)-180)/w)**2); u=lambda a,l: sm((q-a)/l); return 1+.115*u(9,9)*b(-78,44)+.080*u(10,9)*b(38,42)+.050*u(11,9)*b(165,42)-.045*u(9,9)*b(118,26)+.008*np.sin(5*s.fi18+q)
    def _peli18(s,m):
        g=np.random.default_rng(12 if s.dx else 21); N_=50 if 'RIP' in os.environ else 700; q=g.uniform(22.4,45.,N_*5); i=g.uniform(0,m,N_*5); f=np.interp(i,np.arange(m+1),np.unwrap(np.r_[s.fi18,s.fi18[0]])); a=np.degrees(np.abs((f+math.pi)%(2*math.pi)-math.pi)); ok=np.where(g.random(N_*5)<(.05+.95*np.clip((a-48)/70,0,1)**1.3)*np.clip((45-q)/16,0,1))[0][:N_]; q,i=q[ok],i[ok]; n=len(q)
        s.ph18=dict(q=q,i=i,l=g.uniform(.55,1.55,n),el=np.radians(g.uniform(14,40,n)),lat=g.normal(.35,.30,n),cur=g.normal(0,.28,n),r=g.uniform(.0052,.0088,n)); b=(np.arange(n)*15)[:,None]; F=np.concatenate([np.c_[b+t*3+j,b+t*3+(j+1)%3,b+(t+1)*3+(j+1)%3,b+(t+1)*3+j] for t in range(4) for j in range(3)])
        me=bpy.data.meshes.new('peli18'); me.from_pydata([(0,0,0)]*(n*15),[],F.tolist()); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.materials.append(bpy.data.materials.get('peli18') or mat('peli18',c=(.030,.017,.010),r=.42,spec=.35)[0]); o=bpy.data.objects.new('peli18',me); bpy.context.scene.collection.objects.link(o); o['nome']='mano'; s.pe18=o; s.O.append(o)
    def pettina18(s):
        if getattr(s,'pe18',None) is None: return
        C,D_,Tm=s.cr18; h=s.ph18; Lu=np.array(s.LU[s.NU:]); r=np.clip(np.searchsorted(Lu,h['q'],side='right')-1,0,len(Lu)-2); w=((h['q']-Lu[r])/(Lu[r+1]-Lu[r]))[:,None]; m=D_.shape[1]; i0=np.floor(h['i']).astype(int)%m; i1=(i0+1)%m; v=(h['i']-np.floor(h['i']))[:,None]; X=C[:,None]+D_; P0=(X[r,i0]*(1-v)+X[r,i1]*v)*(1-w)+(X[r+1,i0]*(1-v)+X[r+1,i1]*v)*w; ax=C[r+1]-C[r]; ax/=np.linalg.norm(ax,axis=1)[:,None]; tg=(X[r,i1]-X[r,i0])*(1-w)+(X[r+1,i1]-X[r+1,i0])*w; tg-=ax*(tg*ax).sum(1)[:,None]; tg/=np.linalg.norm(tg,axis=1)[:,None]
        no=np.cross(tg,ax); ce=C[r]*(1-w)+C[r+1]*w; no*=np.sign((no*(P0-ce)).sum(1))[:,None]; ul=tg*np.sign((tg@s.A))[:,None]; a=-ax+ul*h['lat'][:,None]; a/=np.linalg.norm(a,axis=1)[:,None]; bi=np.cross(no,a); t=np.linspace(0,1,5)[None,:,None]; l,el=h['l'][:,None,None],h['el'][:,None,None]; Q=P0[:,None]-no[:,None]*.03+a[:,None]*l*np.cos(el)*t+no[:,None]*l*np.sin(el)*(t-.62*t*t)+bi[:,None]*l*h['cur'][:,None,None]*t*t
        rr=(h['r'][:,None]*np.array([1.,1.,.9,.65,.25])[None])[:,:,None,None]; an=np.arange(3)*2*math.pi/3; U=bi[:,None,None]*np.cos(an)[None,None,:,None]+no[:,None,None]*np.sin(an)[None,None,:,None]; Z=(Q[:,:,None]+U*rr).reshape(-1,3); Z=(np.c_[Z,np.ones(len(Z))]@Tm.T)[:,:3]; s.pe18.data.vertices.foreach_set('co',Z.astype(np.float32).ravel()); s.pe18.data.update()
    def scrivi(s,R,T): s.mo.data.vertices.foreach_set('co',s.forma(R,T).astype(np.float32).ravel()); s.mo.data.update(); s.pettina18(); return s.M
def pieghe18(g):
    R={}
    for i,f in enumerate(DT18): a,b,c,d=g[4*i:4*i+4]; R[f+'-phalanx-proximal']=rot4('y',a)@rot4('x',-b); R[f+'-phalanx-intermediate']=rot4('x',-c); R[f+'-phalanx-distal']=rot4('x',-d)
    y,x,z,c,d=g[16:21]; R['thumb-metacarpal']=rot4('y',y)@rot4('x',-x)@rot4('z',z); R['thumb-phalanx-proximal']=rot4('x',-c); R['thumb-phalanx-distal']=rot4('x',-d); return R
MOLLE18=np.array([0,18,24,14, 0,22,28,16, 0,26,32,18, 0,30,34,20, 5,8,0,12,10],float); GMIN18=np.array([-16,-12,0,0]*4+[-45,-30,-40,-12,-12],float); GMAX18=np.array([16,88,104,68]*4+[50,62,45,62,72],float); APRE18=np.array([0,-13,-14,-6]*4+[-8,-12,0,-6,-6],float)
class Man18:
    def __init__(s,lato,manica=34.):
        s.H=globals().get('FABBRICA18',ManoG18)(lato,k=K); s.S=s.H.S; s.O=getattr(s.H,'O',[]); s.dx=lato=='right'; s.manica=manica; S=s.S; n=S.nomi; s.ix={k:n.index(k) for k in n}; V=S.V*100; w=np.zeros(len(V))
        for q in range(4): w+=S.W[:,q]*np.isin(S.J[:,q],[i for i,x in enumerate(n) if x=='wrist' or ('metacarpal' in x and 'thumb' not in x)])
        p=np.where((w>.85)&(s.H.N0@s.H.P>.5)&(V[:,1]>-3.2)&(V[:,1]<4.6))[0]; s.palmo=V[p[np.linspace(0,len(p)-1,min(len(p),26)).astype(int)]]+s.H.P*.06; d=np.where((w>.85)&(s.H.N0@s.H.P<-.5)&(V[:,1]>-3.2)&(V[:,1]<4.6))[0]; s.dorso=V[d[np.linspace(0,len(d)-1,12).astype(int)]]
    def punti(s,g,T):
        M=s.S.posa(pieghe18(g)); P={}; N_={}; C=[]; r=[]
        for k,f in list(zip('imap',DT18))+[('t','thumb')]:
            t=M[s.ix[f+'-tip']]; p=t[:3,3]*100; P[k]=p-t[:3,1]*POLP18[k]; N_[k]=-t[:3,1]; L=[M[s.ix[f+x]][:3,3]*100 for x in (('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal') if k!='t' else ('-metacarpal','-phalanx-proximal','-phalanx-distal'))]+[p]; H_=DITA.get(f,(1.15,1.05,.92))
            for (a,b),h in zip(zip(L,L[1:]),H_):
                for u in (.35,.7,1.): C.append(a+(b-a)*u); r.append(h-.04)
            C.append(p-t[:3,2]*.62); r.append(.54)
        q=lambda v: T[:3,:3]@v+T[:3,3]; return {k:q(v) for k,v in P.items()},{k:T[:3,:3]@v for k,v in N_.items()},np.array(C)@T[:3,:3].T+T[:3,3],np.array(r)
    def gomito(s,T,go): p=T[:3,:3]@np.array([3.9*(1 if s.dx else -1),5.6,.9])+T[:3,3]; d=np.array(go,float)-p; return d/np.linalg.norm(d)
    def forma(s,g,T,go,om=None):
        b=s.gomito(T,go); s.H.piega_braccio=(b[0],-b[2],b[1]); s.H.omero=None if om is None else (om[0],-om[2],om[1]); V=s.H.forma(pieghe18(np.array(g,float)),W0N18@np.array(T,float)); m=len(s.H.orlo); a,b=V[-2*m:-m].mean(0),V[-m:].mean(0); V[-m:]+=(b-a)/np.linalg.norm(b-a)*s.manica*K; return V
    def posa(s,g,T,go,om=None): me=s.H.mo.data; me.vertices.foreach_set('co',s.forma(g,T,go,om).astype(np.float32).ravel()); me.update(); s.H.pettina18()
    def prendi(s,cont,T0,sdf=None,go=None,g0=None,fermo=.02,storta=.3,seme=1,prove=3,dita=2.,polso=40.,dice=None,nn=.4,tt=2.,ferma=False,pg=None):

        from scipy.optimize import least_squares as ls
        g0=MOLLE18.copy() if g0 is None else np.array(g0,float); T0=np.array(T0,float); rg=np.random.default_rng(seme); best=None
        def T_(x):
            if ferma: return T0
            a=float(np.linalg.norm(x[21:24])); T=np.eye(4); T[:3,:3]=(asse18(x[21:24]/a,math.degrees(a)) if a>1e-9 else np.eye(3))@T0[:3,:3]; T[:3,3]=T0[:3,3]+x[24:27]*10; return T
        def res(x):
            g=x[:21]*50; T=T_(x); P,N_,C,r=s.punti(g,T); e=[]
            for k,c_ in cont.items(): p,d=c_[:2]; d=np.array(d,float); d/=np.linalg.norm(d); v=P[k]-np.array(p,float); a=v@d; e.append(a*5.); e+=list((v-d*a)*(c_[2] if len(c_)>2 else tt)); e+=list((N_[k]-d)*(c_[3] if len(c_)>3 else nn))
            if sdf is not None:
                e+=list(np.minimum(0,sdf(C)-r)*6.); e+=list(np.minimum(0,sdf(np.concatenate([s.palmo,s.dorso])@T[:3,:3].T+T[:3,3]))*6.)
                if go is not None: b=s.gomito(T,go); w=T[:3,:3]@np.array([3.6*(1 if s.dx else -1),5.2,.9])+T[:3,3]; y=T[:3,1]; e+=list(np.minimum(0,sdf(np.array([w-y*1.5,w+y*.6,w+y+b*3,w+y+b*7,w+y+b*12,w+y+b*18]))-np.array([2.0,2.3,2.7,3.4,3.9,4.2]))*4.)
            G=g[:16].reshape(4,4); e+=list((g-g0)*.012*dita*(1. if pg is None else pg)); e+=list((G[:,3]-.6*G[:,2])*.012); e+=list(np.diff(G[:,0])*.01); e+=list(x[21:24]*57.3*.03*storta)+list(x[24:27]*10*fermo)
            if go is not None: b=s.gomito(T,go); c=float(T[:3,1]@b); e.append(max(0,math.degrees(math.acos(max(-1,min(1,c))))-polso)*.06)
            return np.array(e)
        nT=0 if ferma else 6; lo=np.r_[GMIN18/50,-3.2*np.ones(3),-3*np.ones(3)][:21+nT]; hi=np.r_[GMAX18/50,3.2*np.ones(3),3*np.ones(3)][:21+nT]
        for k in range(prove):
            x0=np.r_[np.clip(g0+rg.normal(0,8 if k else 0,21),GMIN18+.1,GMAX18-.1)/50,rg.normal(0,.12 if k else 0,3),rg.normal(0,.05 if k else 0,3)][:21+nT]; o=ls(res,x0,bounds=(lo,hi),max_nfev=90)
            if best is None or o.cost<best[0]: best=(o.cost,o.x)
        g=best[1][:21]*50; T=T_(best[1])
        if dice: P,N_,C,r=s.punti(g,T); print('presa',dice,'costo',round(best[0],3),{k:round(float(np.linalg.norm(P[k]-np.array(cont[k][0]))),2) for k in cont},'entra',round(float((sdf(C)-r).min()),2) if sdf is not None else '','polso',round(math.degrees(math.acos(max(-1,min(1,float(T[:3,1]@s.gomito(T,go))))))) if go is not None else '',flush=True)
        return g,T
    def pugno(s,c,asse,verso,r,u0=None,stretta=1.):
        H=s.H; H.pieghe(r,1.,u0); cy,cv,_=H.cil; R=H.pieghe(r,stretta,u0); g=np.zeros(21); a_=lambda M: -math.degrees(math.atan2(M[2,1],M[2,2]))
        for i,f in enumerate(DT18): g[4*i+1:4*i+4]=[a_(R[f+x]) for x in ('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal')]
        b=H._pl[(round(r,2),round(cy,2))][0]; b=b*stretta+(1-stretta)*np.array([b[0]-12,b[1]-14,8,6,b[4]]); g[16:21]=[b[0],b[1],b[4],b[2],b[3]]
        a=np.array(asse,float); a/=np.linalg.norm(a); v=np.array(verso,float); v=v-a*(v@a); v/=np.linalg.norm(v); eA,eP=-a,-v; eD=np.cross(eA,eP)*(1 if s.dx else -1); Q=np.c_[eA,eP,eD]@np.linalg.inv(np.c_[H.A,H.P,H.D]); T=np.eye(4); T[:3,:3]=Q; T[:3,3]=np.array(c,float)-Q@(H.P*cv+np.array([0,cy,0])+H.A*H.zc); return g,T
def palmo18(m,D,P,c):
    D=np.array(D,float); D/=np.linalg.norm(D); P=np.array(P,float); P=P-D*(P@D); P/=np.linalg.norm(P); A=np.cross(P,D)*(1 if m.dx else -1); T=np.eye(4); T[:3,:3]=np.c_[A,P,D]@np.linalg.inv(np.c_[m.H.A,m.H.P,m.H.D]); T[:3,3]=np.array(c,float)-T[:3,:3]@np.array([1.6*(1 if m.dx else -1),-1.2,1.6]); return T
_FP18='/home/claude/corso/lezioni/F01/prese18.json'
def presa18(nome,fa):
    D=_js18.load(open(_FP18)) if os.path.exists(_FP18) else {}
    if nome not in D or os.environ.get('RIFAI18')==nome:
        g,T=fa(); D[nome]=[np.round(np.array(g,float),3).tolist(),np.round(np.array(T,float),5).tolist()]
        if globals().get('SALVA18'): D0=_js18.load(open(_FP18)) if os.path.exists(_FP18) else {}; D0[nome]=D[nome]; _js18.dump(D0,open(_FP18,'w'))
    return np.array(D[nome][0]),np.array(D[nome][1])
# ---------- LE DUE MANI TOLGONO LA VALVOLA: la sinistra tiene ferma la cassetta, la destra gira di un quarto e poi tira dritto. All'indietro la rimette ----------
CTOG18=eval(_ev1('CAMTOG','((97,168,68),(85.5,74.5,10.5),57,9,(85,72,9))')); AXV18=np.array([85.,0,8.]); GOD18=np.array([134.,106.,34.]); GOS18=np.array([52.,86.,64.])
def prese_togli18(L,R_):
    torre=unione18(tronco18(AXV18,(0,1,0),3.62,44,68.6),tronco18(AXV18,(0,1,0),1.32,60,69.6)); md=155.
    gira=lambda a: (lambda I: lambda P: MURI18(P@I[:3,:3].T+I[:3,3]))(np.linalg.inv(rot18((0,1,0),a,AXV18)))
    def valvola(): q=lambda a,y=65.4: (AXV18+AZ18(a,3.32,y),-AZ18(a)); return R_.prendi({'i':q(md+34),'m':q(md+2),'a':q(md-30),'p':q(md-60,65.9),'t':q(md+168,65.8)},palmo18(R_,AZ18(md)*.85+np.array([0,-.5,0]),(0,-1,0),AXV18+np.array([0,73.9,0])-AZ18(md)),unione18(torre,gira(45),gira(-45),MURI18),go=GOD18,dice='valvola',fermo=.03,polso=55.)
    def bordo_(P): a,b=np.minimum(cassa18(50,120,30,78,15.15,60)(P),CARICO18(P)),cassa18(50,120,30,78,-20,16.05)(P); return np.r_[a[:40],b[40:]] if len(P)==50 else b
    def bordo(): f=lambda x,y: (np.array([x,y,15.15]),(0,0,1.)); return L.prendi({'i':f(77.0,74.3),'m':f(74.6,73.6),'a':f(72.2,73.8),'p':f(69.9,75.0),'t':(np.array([79.0,74.2,16.05]),(0,0,-1.))},palmo18(L,(0,-.55,-.85),(0,-.75,-.3),(73.6,80.4,18.4)),bordo_,go=GOS18,dice='bordo della cassetta',fermo=.03,polso=50.)
    g,T=presa18('valvola',valvola); return dict(valvola=(g,rot18((0,1,0),-45,AXV18)@T),bordo=presa18('bordo',bordo))
GTO18=-22.
def moto_togli18(P,q):
    g=90*cresce18(q,20,32); s=cresce18(q,34,58); M=tra18(0,38*s,1.6*s)@rot18((0,1,0),g,AXV18); e=1-cresce18(q,2,13); c=cresce18(q,13,18); v=np.array([62.*e,30.*(1-cresce18(q,5,16.5)),14.*e]); gv,Tv=P['valvola']; R=(gv+APRE18*.8*(1-c),tra18(v)@M@rot18((0,1,0),GTO18,AXV18)@Tv,GOD18+v+np.array([0,30.,4.])*s)
    e=1-cresce18(q,0,8.5); c=cresce18(q,10,13); v=np.array([-24.,8.,34.])*e+np.array([0,7.,0])*(1-cresce18(q,6,11.5)); gb,Tb=P['bordo']; return dict(R=R,L=(gb+APRE18*.9*(1-c),tra18(v)@Tb,GOS18+v),campana=M,guarn=tra18(0,38*s,1.6*s))
@ripresa
def f01_togli():
    Z,_=bagno_wc(CTOG18,coperchio=False,pulsante=False); senza_acqua(Z); torcia_luce((92,150,46),(82,52,8),30); L,R_=Man18('left'),Man18('right'); P=prese_togli18(L,R_); C0=Matrix(W0).inverted()
    def anim(f): m=moto_togli18(P,f/PASSO); g=m['campana']; Z.muovi('wc.campana',giri=.25*cresce18(f/PASSO,20,32),su=tuple(m['guarn'][:3,3])); Z.metti('wc.guarnizione',Matrix(m['guarn'])@Z.MW['wc.guarnizione']); R_.posa(*m['R']); L.posa(*m['L'])
    return dict(n=76,anim=anim,camp=8,lastra=48,mobili=Z.oggetti('wc.campana','wc.guarnizione')+L.O+R_.O,mar=.03,ricalco=False,fuori_no=('mano','campana','guarnizione_c'))

# ---------- IL RUBINETTO CON LE DUE MANI: la sinistra tiene fermo il rubinetto (se gira tutto, perde nel muro), la destra gira il cacciavite di un quarto. All'indietro riapre ----------
CCHI18=eval(_ev1('CAMCHI','((65,127,63),(58.5,72.6,9.5),54,9,(58,72,6))')); PCA18=5.72; XY18=np.array([58.,72.,0.])
def prese_chiudi18(L,R_):
    muro=cassa18(20,130,0,140,-6,0); tubo_=unione18(tronco18((58,72.7,3.6),(0,1,0),1.06,0,11),tronco18((58,72,0),(0,0,1),1.42,.7,5.9),tronco18((58,72,0),(0,0,1),2.9,0,.8),muro); gs=np.array([20.,74.,30.]); gd=np.array([84.,56.,74.])
    chiuse=MOLLE18.copy(); chiuse[8:16]=[0,62,80,44,0,66,84,46]; pg=np.ones(21); pg[8:16]=3.
    def tiene(): c=lambda a,y: (np.array([58+1.06*math.cos(math.radians(a)),y,3.6+1.06*math.sin(math.radians(a))]),(-math.cos(math.radians(a)),0,-math.sin(math.radians(a)))); return L.prendi({'i':c(-68,77.6),'m':c(-74,75.7),'t':c(104,77.0)},palmo18(L,(.93,.02,-.32),(.32,-.05,.93),(51.5,76.6,5.2)),tubo_,go=gs,g0=chiuse,pg=pg,dice='tiene il rubinetto',fermo=.03,polso=40.)
    def gira():
        c=lambda a,z,r=1.05: (np.array([58+r*math.cos(math.radians(a)),72+r*math.sin(math.radians(a)),z]),(-math.cos(math.radians(a)),-math.sin(math.radians(a)),0)); man=tronco18((58,72,0),(0,0,1),1.05,PCA18+10.8,PCA18+17.7); q0=MOLLE18.copy(); q0[12:16]=[0,44,62,34]
        return R_.prendi({'i':c(-8,PCA18+11.7),'m':c(-22,PCA18+13.6),'a':c(-40,PCA18+15.4),'t':c(158,PCA18+12.2)},palmo18(R_,(-.10,.10,-1),(-1,.05,0),(61.6,71.2,PCA18+20.5)),unione18(man,tronco18((58,72,0),(0,0,1),.45,PCA18,PCA18+10.8)),go=gd,g0=q0,dice='cacciavite',fermo=.03,polso=35.)
    return dict(tiene=presa18('rubinetto',tiene),gira=presa18('cacciavite',gira),gs=gs,gd=gd)
def moto_chiudi18(P,q):
    e=1-cresce18(q,0,9)+cresce18(q,41,50); c=cresce18(q,6,10)*(1-cresce18(q,38,42)); v=np.array([-40.,3.,10.])*e+np.array([0,0,.65*(1-c)]); g,T=P['tiene']; Ls=(g+APRE18*.9*(1-c),tra18(v)@T,P['gs']+v)
    e=1-cresce18(q,4,16.5)+cresce18(q,37,49); a=90*cresce18(q,21,34); w=np.array([30.,-26.,44.])*e; w[2]+=3.*min(1.,e*6); g,T=P['gira']; Rr=(g,tra18(w)@rot18((0,0,1),45-a,XY18)@T,P['gd']+w); return dict(L=Ls,R=Rr,cacciavite=tra18(w)@tra18(58,72,PCA18)@rot18((1,0,0),90)@rot18((0,1,0),a),comando=rot18((0,0,1),-a,XY18))
@ripresa
def f01_chiudi():
    Z,_=bagno_wc(CCHI18,coperchio=False,pulsante=False); A_,c=attrezzo('cacciavite_taglio'); L,R_=Man18('left'),Man18('right'); P=prese_chiudi18(L,R_)
    def anim(f): m=moto_chiudi18(P,f/PASSO); c.matrix_basis=W0@Matrix(m['cacciavite']); Z.muovi('arresto_wc.comando',giri=-.25*cresce18(f/PASSO,21,34)); R_.posa(*m['R']); L.posa(*m['L'])
    return dict(n=63,anim=anim,camp=8,lastra=48,mobili=A_.oggetti('a.cacciavite_taglio')+Z.oggetti('arresto_wc.comando')+L.O+R_.O,mar=.03,ricalco=False,fuori_no=('mano','cacciavite_taglio','comando_wc'))

# ---------- IL PULSANTE CHE RESTA GIÙ, da guardare per primo: il dito preme, il pulsante non torna su; la mano svita l'anello di un quarto, e il pulsante risale ----------
CBLO18=eval(_ev1('CAMBLO','((101,122,74),(86,83.2,8.4),78,11,(85,81,8))')); AXP18=np.array([85.,0,8.]); GOP18=np.array([128.,112.,44.])
gomito18=lambda ax,th,d=50.,su=112.: np.array([ax[0]+d*math.cos(math.radians(th)),su,ax[2]+d*math.sin(math.radians(th))])
def prese_bloccato18(R_):
    lid=cassa18(65.2,104.8,70,80.4,-.5,17.1); tasto=unione18(lid,tronco18(AXP18,(0,1,0),3.70,80,81.0)); md=160.
    pugn=MOLLE18.copy(); pugn[0:4]=[0,26,14,8]; pugn[4:16]=[0,64,76,42,0,70,82,46,0,72,84,48]; pugn[16:21]=[10,24,0,34,30]; pg=np.ones(21); pg[4:]=2.5
    def preme(): p0=AXP18+np.array([.5,81.28,.7]); return R_.prendi({'i':(p0,(-.35,-1,0),3.)},palmo18(R_,(-.74,-.62,-.12),(-.55,-.80,.05),p0+np.array([8.4,7.4,1.6])),lid,go=GOP18,g0=pugn,pg=pg,dice='indice sul pulsante',fermo=.05,polso=35.)
    def anello(): q=lambda a: (AXP18+AZ18(a,3.72,80.78),-AZ18(a)); return R_.prendi({'i':q(md+36),'m':q(md+3),'a':q(md-30),'t':q(md+170)},palmo18(R_,AZ18(md)*.80+np.array([0,-.60,0]),(0,-1,0),AXP18+np.array([0,88.6,0])-AZ18(md)*1.2),tasto,go=GOP18,dice='anello del pulsante',fermo=.03,polso=50.)
    g,T=presa18('anello_pulsante',anello); return dict(preme=presa18('indice_pulsante',preme),anello=(g,rot18((0,1,0),-45,AXP18)@T))
def moto_bloccato18(P,q):
    g1,g2=cresce18(q,31.5,36),cresce18(q,39,43.5); giu=-.8*(cresce18(q,6.3,9)-cresce18(q,40.5,45)); a=45*(g1+g2); su=.2*a/360; dito=-.8*cresce18(q,6.3,9)
    if q<21: v=np.array([30.,20.,8.])*(.66*arriva18(q,0,6.2)+cresce18(q,12,20.5))+np.array([0,dito+.38+1.6*cresce18(q,11,14),0]); g,T=P['preme']; R=(g,tra18(v)@T,GOP18+v)
    else: e=1-cresce18(q,21,29.5)+cresce18(q,47,56); c=cresce18(q,28,31.5)*(1-math.sin(math.pi*min(1.,max(0.,(q-36)/3.))))*(1-cresce18(q,45,48)); h=-11+45*(g1-cresce18(q,36.4,38.7)+g2); v=np.array([32.*e,20.*(1-cresce18(q,23,31)+cresce18(q,46.5,56)),9.*e]); g,T=P['anello']; R=(g+APRE18*.9*(1-c),tra18(v)@rot18((0,1,0),h,AXP18)@T,gomito18(AXP18,40-.3*(h-11),56.)+v)
    return dict(R=R,anello=tra18(0,su,0)@rot18((0,1,0),a,AXP18),tasto=tra18(0,su+giu,0)@rot18((0,1,0),a,AXP18))
# ---------- L'ALTRA MANO TIENE FERMO IL COPERCHIO, con il palmo e le dita distese: quando il pulsante si svita, è lui solo che lo teneva ----------
GFE18=np.array([54.,104.,50.])
def prese_ferma18(L):
    cop=cassa18(65.2,104.8,70,80.4,-.5,17.1); g0=np.array([-4,4,8,4, 0,4,8,4, 3,4,8,4, 8,6,8,4, 26,6,0,8,6],float); y=80.42; giu=(0,-1,0)
    return dict(ferma=presa18('ferma_coperchio',lambda: L.prendi({'i':(np.array([74.9,y,2.6]),giu),'m':(np.array([72.8,y,1.7]),giu),'a':(np.array([70.7,y,2.2]),giu),'t':(np.array([77.8,y,9.6]),giu)},palmo18(L,(.22,-.03,-.97),(.03,-1,0),(71.5,82.1,11.6)),cop,go=GFE18,g0=g0,dice='mano ferma sul coperchio',fermo=.05,polso=40.)))
def moto_ferma18(P,q,a0,a1,b0,b1):
    c=cresce18(q,a1-1.5,a1+1.)*(1-cresce18(q,b0-.8,b0+1.5)); v=np.array([-26.,9.,22.])*(.72*arriva18(q,a0,a1)+cresce18(q,b0,b1))+np.array([0,.15+1.1*(1-c),0]); g,T=P['ferma']; return g+APRE18*.35*(1-c),tra18(v)@T,GFE18+v
PULS18=([(3.09,80.12),(3.60,80.10),(3.68,80.14),(3.70,80.24),(3.70,80.58),(3.68,80.69),(3.62,80.78),(3.48,80.92),(3.34,80.99),(3.20,81.0),(3.13,80.98),(3.09,80.92)],[(r,81.4-.19*(min(r,2.9)/2.9)**2) for r in np.linspace(0,2.9,12)]+[(2.98,81.17),(3.03,81.11),(3.045,81.02),(3.045,80.2),(0,80.2)])
@ripresa
def f01_bloccato():
    Z,_=bagno_wc(CBLO18); O=Z.O['wc.pulsante']; m,nero=(q.material_slots[0].material for q in O[:2])
    for q in O: q.hide_render=True; q['nome']='x_'
    g=torn_s('ghiera_p',PULS18[0],m,(85,0,8),n=128); d=torn_s('piatto_p',PULS18[1],m,(85,0,8),n=128); y_=lambda r: 81.4-.19*(min(r,2.9)/2.9)**2; k=np.linspace(-2.93,2.93,41); b=oggetto('riga_p',[tuple(v3(85+s*.05,y_(abs(z))+.012,8+z)) for z in k for s in (-1,1)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(40)],nero,False); [q.__setitem__('nome','pulsante') for q in (g,d,b)]; R_,L=Man18('right'),Man18('left'); P=prese_bloccato18(R_); P2=prese_ferma18(L); I=np.linalg.inv(W0N18)
    def anim(f): m_=moto_bloccato18(P,f/PASSO); g.matrix_world=Matrix(W0N18@m_['anello']@I); d.matrix_world=b.matrix_world=Matrix(W0N18@m_['tasto']@I); R_.posa(*m_['R']); L.posa(*moto_ferma18(P2,f/PASSO,21.,28.,47.5,56.))
    return dict(n=73,anim=anim,camp=10,lastra=48,mobili=[g,d,b]+R_.O+L.O,mar=.03,ricalco=False,fuori_no=('mano','pulsante'))

# ---------- LA PASTIGLIA DI CLORO: in fondo alla cassetta (tagliata davanti, come nelle altre scene del livello). La mano con il guanto la prende, e la lascia cadere in un sacchetto aperto, sul water chiuso ----------
CPAS18=eval(_ev1('CAMPAS','((121,93,112),(83.5,58.5,12),52,11,(90,52,10))')); PAS18=np.array([96.2,42.32,7.8]); RPA18,HPA18=2.55,1.95; SAC18,HSA18=np.array([75.5,45.8,30.]),9.; GOA18=np.array([101.,112.,14.])
def prese_pastiglia18(R_):
    giu=unione18(cassa18(60,110,30,42.3,-5,20),MURI18,tronco18(PAS18,(0,1,0),RPA18,0,HPA18),tronco18((85,0,8),(0,1,0),3.7,42,70),cassa18(88.7,91.2,42,48.7,7,9)); q=lambda a: (PAS18+AZ18(a,RPA18,1.15),-AZ18(a))
    return dict(pastiglia=presa18('pastiglia',lambda: R_.prendi({'i':q(326),'m':q(14),'t':q(170)},palmo18(R_,(-.10,-1,.02),-AZ18(-10),PAS18+np.array([0,11.4,0])+AZ18(-10)*3.2),giu,go=GOA18,dice='pastiglia',fermo=.03,polso=20.)))
def moto_pastiglia18(P,q):
    g,T=P['pastiglia']; c=cresce18(q,16.5,21)*(1-cresce18(q,44,47)); S=SAC18+np.array([0,HSA18+6.5,0])-PAS18; e=1-cresce18(q,2,16); k=cresce18(q,49,57); v=np.array([-1.3*e,54.*e+1.2*(1-c),0])+np.array([0,43.*cresce18(q,22,31.5),0]) if q<30 else np.array([0,43.*cresce18(q,22,31.5),0])*(1-cresce18(q,33,42))+S*cresce18(q,30,40)*np.array([1,0,1])+S*cresce18(q,33,42)*np.array([0,1,0])+np.array([4.,38.,0])*k
    p=v if 21.5<=q<44.8 else np.zeros(3)
    if q>=44.8: t=(q-44.8)/9.6; p=S+np.array([0,max(-(HSA18+6.2),-490*t*t),0])
    ap=APRE18*np.r_[.35*np.ones(16),1.5*np.ones(5)]; return dict(R=(g+ap*(1-c)*(1. if q<30 else 1.35),tra18(v)@T,GOA18+v),pastiglia=tra18(p))
def pastiglia18():
    m,n=mat('pastiglia_nuova18',c=(.90,.91,.90),r=.72); t=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':26.,'Detail':5.}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.45,'Distance':.02}); n.su('Normal',b.outputs[0]); r,h=RPA18,HPA18; o=torn_s('pastiglia_cl',[(0,0),(r-.35,0),(r-.12,.10),(r,.34),(r,h-.45),(r-.14,h-.16),(r-.42,h),(0,h-.05)],m,tuple(PAS18),n=72); o['nome']='pastiglia'; V=np.array([v.co[:] for v in o.data.vertices]); a=np.arctan2(-(V[:,1]/K+PAS18[2]),V[:,0]/K-PAS18[0]); d=.045*np.sin(3*a+1)+.03*np.sin(7*a+V[:,2]*30); V[:,0]+=d*np.cos(a)*K; V[:,1]+=d*np.sin(a)*K; o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); o.data.update(); return o
def sacchetto_rete18(r=5.6,h=HSA18,nu=300,nv=64,seme=14):
    rg=np.random.default_rng(seme); a=np.linspace(0,2*math.pi,nu,endpoint=False); V=[]; c0=np.sort(rg.uniform(0,2*math.pi,15)); la=rg.uniform(.035,.13,15); pr=rg.uniform(.25,1.15,15); da=rg.uniform(-.25,.45,15); st=rg.uniform(-.35,.35,15); fa=rg.uniform(0,6.28,9); bordo=.55*np.sin(2*a+fa[0])+.38*np.sin(5*a+fa[1])+.22*np.sin(9*a+fa[2])+.12*np.sin(17*a+fa[3])
    for t in np.r_[0,np.linspace(.004,1,nv-1)]:
        q=r*(.84+.20*t+.05*math.sin(3.2*t+.4))*(1+.055*np.cos(2*a+.5+.4*t)+.035*np.cos(3*a+2.1-.7*t)); q=q*math.sqrt(max(0.,1-(1-min(1.,t/.045))**2)*.985+.015)
        for c,l,p,d,s_ in zip(c0,la,pr,da,st): e=(a-c-s_*t+math.pi)%(2*math.pi)-math.pi; q=q-p*np.exp(-np.abs(e/l)**1.35)*sm((t-d)/.7)
        q=q+(.05*np.sin(23*a+fa[4]+5*t)+.04*np.sin(31*a+fa[5]-8*t)+.05*np.sin(13*a+fa[6]+11*t))*(.35+.65*t)*min(1.,t/.08); V.append(np.c_[q*np.cos(a),h*t+bordo*t**3+.10*np.sin(7*t*6+a*3)*t*(1-t),q*np.sin(a)*.94])
    return np.concatenate(V),[(j_*nu+i,j_*nu+(i+1)%nu,(j_+1)*nu+(i+1)%nu,(j_+1)*nu+i) for j_ in range(nv-1) for i in range(nu)]
def sacchetto18():
    m,n=mat('sacchetto_nuovo18',c=(.80,.86,.90),r=.22,spec=.55); g=n('ShaderNodeTexCoord').outputs['Object']; t=n('ShaderNodeTexVoronoi',{'Vector':g,'Scale':5.5}).outputs['Distance']; u=n('ShaderNodeTexNoise',{'Vector':g,'Scale':9.,'Detail':4.,'Distortion':1.2}).outputs[0]; b=n('ShaderNodeBump',{'Height':u,'Strength':.35,'Distance':.035}); b2=n('ShaderNodeBump',{'Height':t,'Strength':.22,'Distance':.05,'Normal':b.outputs[0]}); n.su('Normal',b2.outputs[0]); w=n('ShaderNodeLayerWeight',{0:.35}).outputs['Facing']; k=n('ShaderNodeMapRange',{'Value':w,'From Min':.15,'From Max':.95,'To Min':.40,'To Max':.92}); n.su('Alpha',k.outputs[0])
    V,F=sacchetto_rete18(); o=oggetto('sacchetto18',[tuple(v3(*p)) for p in V],F,m); o.location=v3(*SAC18); o['nome']='sacchetto'; q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.004; return o
@ripresa
def f01_pastiglia():
    Z,_=bagno_wc(CPAS18,taglio='fronte',coperchio=False,pulsante=False); C=Cassa(Z,'fronte'); C.livello(LC); past=pastiglia18(); sacchetto18(); R_=Man18('right'); P=prese_pastiglia18(R_); I=np.linalg.inv(W0N18)
    def anim(f): m=moto_pastiglia18(P,f/PASSO); past.matrix_world=Matrix(W0N18@m['pastiglia']@I); R_.posa(*m['R'])
    return dict(n=76,anim=anim,camp=10,lastra=48,mobili=[past]+R_.O,mar=.03,ricalco=False,fuori_no=('mano','pastiglia'))

# ---------- UN ASCIUGAMANO PIEGATO: per terra sotto il coperchio, e nella fila degli attrezzi ----------
def asciugamano_rete18(w,d,strati=6,t=1.0,seme=3,nz=46):
    rg=np.random.default_rng(seme); C=[]; h=t*.475; L=[(-w/2+rg.uniform(.35,.9),w/2-rg.uniform(.35,.9)) for _ in range(strati)]
    for i,(a,b) in enumerate(L):
        y=(i+.5)*t; q=np.linspace(a,b,34) if i%2==0 else np.linspace(b,a,34); C+=[(x,y) for x in q]
        if i+1<strati: x0=(b if i%2==0 else a); x1=L[i+1][1 if i%2==0 else 0]; s_=1 if i%2==0 else -1; C+=[(x0+(x1-x0)*k+s_*(t/2+.12)*math.sin(math.pi*k),y+t*(1-math.cos(math.pi*k))/2) for k in np.linspace(0,1,12)[1:-1]]
    C=np.array(C); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; m=len(C); u=np.linspace(-1,1,nz); zz=np.sign(u)*(1-(1-np.abs(u))**1.6)*d/2; lay=np.clip(C[:,1]/t-.5,0,strati-1); dz=np.interp(lay,range(strati),rg.uniform(-.45,.45,strati)); fa=rg.uniform(0,6.28,8); V=[]
    for z in zz:
        k=min(1.,(d/2-abs(z))/.62); k=math.sqrt(max(.03,1-(1-k)**2)); H=.05*np.sin(C[:,0]*.33+fa[0]+z*.12)+.07*np.sin(z*.41+fa[1]+C[:,0]*.09)+.03*np.sin(C[:,0]*.9+z*.7+fa[2]); dy=H*np.minimum(1,C[:,1]/t*.6)*(.4+.6*np.minimum(1,np.abs(z)/(d/2))); dx=(.16*np.sin(z*.55+lay*1.7+fa[3])+.10*np.sin(z*1.3+lay*2.9+fa[4]))*np.abs(C[:,0])/(w/2)
        for g in (1,-1): V.append(np.c_[C[:,0]+dx+N[:,0]*h*k*g,C[:,1]+dy+N[:,1]*h*k*g,z+dz*abs(z)/(d/2)+0*dx][::g])
    V=np.concatenate(V); n=2*m; F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(nz-1) for i in range(n)]
    for j in (0,nz-1): F+=[(j*n+i,j*n+i+1,j*n+n-2-i,j*n+n-1-i) for i in range(m-1)]
    V[:,1]=np.maximum(V[:,1],.02); return V,F
def spugna_cotone18(d):
    m,n=mat('bagnato_panno18',c=(.10,.26,.31),r=.95); g=n('ShaderNodeTexCoord').outputs['Object']; s=n('ShaderNodeSeparateXYZ',{0:g}); a=n('ShaderNodeMath',{0:s.outputs[1]},operation='ABSOLUTE').outputs[0]; f=n('ShaderNodeMath',{0:n('ShaderNodeMath',{0:a,1:(d/2-4.6)*K},operation='SUBTRACT').outputs[0]},operation='ABSOLUTE').outputs[0]; r=n('ShaderNodeMapRange',{'Value':f,'From Min':.095,'From Max':.12,'To Min':1.,'To Max':0.}).outputs[0]
    t=n('ShaderNodeTexNoise',{'Vector':g,'Scale':34.,'Detail':3.,'Roughness':.7}).outputs[0]; l=n('ShaderNodeTexNoise',{'Vector':g,'Scale':1.6,'Detail':4.}).outputs[0]; c=n('ShaderNodeValToRGB',{0:l}); e=c.color_ramp.elements; e[0].position=.32; e[0].color=(.070,.195,.240,1); e[1].position=.70; e[1].color=(.130,.320,.375,1); x=n('ShaderNodeMix',{0:r},data_type='RGBA'); n.t.links.new(c.outputs[0],x.inputs[6]); x.inputs[7].default_value=(.40,.54,.55,1); n.su('Base Color',x.outputs[2]); k=n('ShaderNodeMapRange',{'Value':r,'To Min':.85,'To Max':.12}).outputs[0]; b=n('ShaderNodeBump',{'Height':t,'Distance':.05}); n.t.links.new(k,b.inputs['Strength']); n.su('Normal',b.outputs[0]); return m
def asciugamano18(x=0.,z=0.,w=36.,d=25.,strati=6,t=1.0,nome='asciugamano'):
    V,F=asciugamano_rete18(w,d,strati,t); o=oggetto(nome+'18',[tuple(v3(*p)) for p in V],F,spugna_cotone18(d)); o.location=v3(x,0,z); o['nome']=nome; return o
# ---------- IL COPERCHIO PER TERRA, IN PIANO, SOPRA L'ASCIUGAMANO PIEGATO: due mani lo tengono per i lati corti, che sporgono: così le dita escono da sotto ----------
CTER18=eval(_ev1('CAMTER','((131,134,108),(133.5,4,40),50,11,(137,6,42))')); COP18=np.array([85.,78.,8.3]); TER18=np.array([139.,6.05,39.]); ASC18=(30.,25.)
def prese_terra18(L,R_):
    x,y,z=TER18; ogg=unione18(cassa18(x-19.8,x+19.8,y,y+2.4,z-8.8,z+8.8),cassa18(x-ASC18[0]/2-.3,x+ASC18[0]/2+.3,0,y,z-ASC18[1]/2,z+ASC18[1]/2),cassa18(0,300,-20,0,-100,300))
    def lato(m,g):
        s=lambda a,b: (np.array([x+g*a,y,z+b]),(0,1.,0)); D=np.array([-g*.35,.05,-.93]); return m.prendi({'i':s(16.9,-2.2),'m':s(16.6,.2),'a':s(16.9,2.4),'t':(np.array([x+g*16.2,y+2.4,z-2.4]),(0,-1.,0))},palmo18(m,D,(-g*.28,.96,0),(x+g*22.6,y+.3,z+2.0)),ogg,go=np.array([x+g*24.6,38.,z+56.]),dice='coperchio '+('destra' if g>0 else 'sinistra'),fermo=.03,polso=35.)
    return dict(R=presa18('coperchio_dx',lambda: lato(R_,1)),L=presa18('coperchio_sx',lambda: lato(L,-1)))
def moto_terra18(P,q):
    e=1-cresce18(q,-6,16); v=np.array([-7.*e,30.*e,5.*e]); c=1-cresce18(q,16.5,19.5); u=cresce18(q,18.,29.5); r=dict(coperchio=tra18(*(TER18-COP18+v)))
    for k,g in (('R',1),('L',-1)): a,T=P[k]; w=v+np.array([(14. if g>0 else -6.5)*sm(min(1.,u*1.9)),12.*u*u,48.*u*u]); r[k]=(a+APRE18*np.r_[.55*np.ones(16),1.3*np.ones(5)]*(1-c),tra18(w)@T,np.array([TER18[0]+g*24.6,38.,TER18[2]+56.])+w)
    return r
@ripresa
def f01_terra():
    Z,_=bagno_wc(CTER18,pulsante=False); asciugamano18(TER18[0],TER18[2],*ASC18); L,R_=Man18('left'),Man18('right'); P=prese_terra18(L,R_)
    def anim(f): m=moto_terra18(P,f/PASSO); Z.metti('wc.coperchio',Matrix(m['coperchio'])@Z.MW['wc.coperchio']); R_.posa(*m['R']); L.posa(*m['L'])
    return dict(n=38,anim=anim,camp=10,lastra=48,mobili=Z.oggetti('wc.coperchio')+L.O+R_.O,mar=.03,ricalco=False,fuori_no=('mano','coperchio'))

# ---------- LA GUARNIZIONE CON LE MANI: la destra tiene la valvola sdraiata sul banco, la sinistra prende la gomma per l'orlo (indice sopra, pollice sotto), la sfila e la posa. All'indietro mette quella nuova ----------
CGU18=((17,27,70),(0,3.6,7),58,8,(0,5,12)); MCB18=tra18(0,3.9198,0)@rot18((1,0,0),-91.5)@tra18(-85,-56,-8); AXG18=MCB18[:3,:3]@np.array([0,-1.,0]); C0G18=(MCB18@np.array([85,43.05,8,1.]))[:3]; C2G18=np.array([C0G18[0]-10.5,.27,C0G18[2]+3.0]); GOL18=np.array([-36.,32.,42.]); GOR18=np.array([40.,24.,22.])
def prese_guarn18(L,R_):
    asse=lambda z: np.array([0,3.9198-AXG18[1]/AXG18[2]*-z,z]); banco=cassa18(-60,60,-20,0,-60,60); corpo=unione18(tronco18(asse(0),AXG18,3.32,-10.7,11.5),tronco18(asse(0),AXG18,3.62,-12.7,-10.5),banco); gomma=unione18(cassa18(-60,60,-40,60,-60,12.70),tronco18(C0G18,AXG18,3.5,-.25,.25),cassa18(-60,60,-20,.35,-60,60))
    def tiene(): b=lambda a,z: (lambda e: (asse(z)+3.32*e,-e))(np.array([math.cos(math.radians(a)),math.sin(math.radians(a)),0])); return R_.prendi({'i':b(165,-.8),'m':b(168,-2.8),'a':b(165,-4.8),'p':b(157,-6.7),'t':b(0,-1.4)},palmo18(R_,(-.80,-.45,-.25),(-.38,-.92,0),(3.2,8.3,-4.)),corpo,go=GOR18,dice='tiene la valvola',fermo=.03,polso=40.)
    def orlo():
        b=lambda a: (C0G18+np.array([3.5*math.cos(math.radians(a)),3.5*math.sin(math.radians(a)),.12]),(-math.cos(math.radians(a)),-math.sin(math.radians(a)),-.35)); g0=MOLLE18.copy(); g0[:4]=[0,30,26,14]; g0[4:16]=[0,58,74,40,0,64,80,44,0,66,82,46]; g0[16:21]=[12,-6,0,4,12]; pg=np.ones(21); pg[:4]=.4; pg[16:]=.4; pg[4:16]=1.6
        return L.prendi({'i':b(92),'t':b(240)},palmo18(L,(.76,-.22,-.60),(.42,-.6,-.66),(-5.8,9.6,18.6)),gomma,go=GOL18,g0=g0,pg=pg,dice='orlo della gomma',fermo=.015,storta=.15,polso=40.,prove=2)
    return dict(tiene=presa18('tiene_valvola',tiene),orlo=presa18('orlo_gomma',orlo))
C2N18=np.array([-13.2,.31,C0G18[2]-13.5])
def moto_guarn18(P,q,C2=None):
    q=q*60/46
    a=cresce18(q,17,28); u=cresce18(q,26,42.5); giro=0. if C2 is None else math.sin(math.pi*u); C2=C2G18 if C2 is None else C2; p=(C0G18+AXG18*3.4*a)*(1-u)+C2*u+np.array([-4.5*giro,2.2*math.sin(math.pi*u)*(1-u)+1.2*giro,5.*giro]); an=90-math.degrees(math.atan2(AXG18[1],AXG18[2])); G=tra18(*p)@rot18((1,0,0),-an*u)@tra18(*-C0G18)
    e=1-cresce18(q,2,10)+cresce18(q,46,57); c=cresce18(q,8,11.5)*(1-cresce18(q,43.5,47)); v=np.array([26.,20.,4.])*e+np.array([0,1.2*(1-c),0]); g,T=P['tiene']; R=(g+APRE18*.9*(1-c),tra18(v)@T,GOR18+v)
    e=1-cresce18(q,4,13)+cresce18(q,44,55); c=cresce18(q,12,16)*(1-cresce18(q,42,45)); v=np.array([-24.,9.+6*(q>30),12.])*e+(np.array([0,1.6,0]) if q>30 else np.array([0,.6,3.4]))*(1-c); g,T=P['orlo']; ap=APRE18*np.r_[.9*np.ones(4),.3*np.ones(12),(.9 if q>30 else .1)*np.ones(5)]; return dict(gomma=G,R=R,L=(g+ap*(1-c),tra18(v)@G@T,GOL18+v+np.array([-7.,7.,8.])*u+(C2-C2G18)*.5*u))
def pulita18(Z):
    for o in Z.oggetti('wc.guarnizione'):
        for s in o.material_slots:
            if s.material and 'nuov' not in s.material.name: s.material.name='gomma_nuova18'
def _mani_guarn18(nuova):
    Z=banco_wc(CGU18); campana_banco(Z); L,R_=Man18('left'),Man18('right'); P=prese_guarn18(L,R_)
    if not nuova: g=gomma_vecchia(); [setattr(s,'material',g) for o in Z.oggetti('wc.guarnizione') for s in o.material_slots]
    else: pulita18(Z)
    def anim(f): q=f/PASSO; m=moto_guarn18(P,46-q,C2N18) if nuova else moto_guarn18(P,q); Z.metti('wc.guarnizione',Matrix(m['gomma']@MCB18)@Z.MW['wc.guarnizione']); R_.posa(*m['R']); L.posa(*m['L'])
    return anim,Z.oggetti('wc.guarnizione')+L.O+R_.O
@ripresa
def f01_guarn():
    A_,M_=_mani_guarn18(False)
    return dict(n=58,anim=A_,camp=10,lastra=48,mobili=M_,mar=.03,ricalco=False,fuori_no=('mano','guarnizione_c','campana'))
@ripresa
def f01_metti():
    A_,M_=_mani_guarn18(True)
    return dict(n=58,anim=A_,camp=10,lastra=48,mobili=M_,mar=.03,ricalco=False,fuori_no=('mano','guarnizione_c','campana'))

# ---------- GLI ATTREZZI IN FILA (fila.py): 12 fotogrammi ciascuno, nell'ordine in cui li dice la voce ----------
if 'fila_attrezzi' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/fila.py').read(),'fila.py','exec'),globals())
def guanti_gom18():
    for x,g,s_ in ((-7.9,7.,1),(7.9,-7.,-1)): _,c=attrezzo('guanto9'); c.matrix_basis=W0@Matrix.Translation((x,0,0))@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Diagonal((s_,1,1,1))
def etichetta18(nome,r,y0,y1,a0,a1,disegna,h=640):
    from PIL import Image,ImageDraw
    w=int(h*r*math.radians(a1-a0)/(y1-y0)); I=Image.new('RGB',(w,h),(246,244,236)); disegna(ImageDraw.Draw(I),w,h); A=np.ones((h,w,4),np.float32); A[...,:3]=np.asarray(I,np.float32)[::-1]/255.; im=bpy.data.images.new(nome,w,h); im.colorspace_settings.name='sRGB'; im.pixels.foreach_set(A.ravel()); im.update()
    m,n=mat(nome,c=(.9,.9,.86),r=.5); t=n('ShaderNodeTexImage',{'Vector':n('ShaderNodeTexCoord').outputs['UV']}); t.image=im; n.su('Base Color',t.outputs[0]); q=41; V=[]; U=[]
    for y,v in ((y0,0.),(y1,1.)):
        for i in range(q): a=math.radians(a0+(a1-a0)*i/(q-1)); V.append(tuple(v3(r*math.cos(a),y,-r*math.sin(a)))); U.append((i/(q-1),v))
    o=oggetto(nome,V,[(i,i+1,q+i+1,q+i) for i in range(q-1)],m); uv=o.data.uv_layers.new(name='UVMap'); J=np.empty(len(o.data.loops),np.int32); o.data.loops.foreach_get('vertex_index',J); uv.data.foreach_set('uv',np.array(U,np.float32)[J].ravel()); o['nome']='aceto'; return o
def aceto18():
    ve,n=mat('aceto_v18',c=(.86,.87,.74),r=.10,spec=.6); n.su('Transmission Weight',.45); ta=mat('aceto_t18',c=(.05,.26,.12),r=.40)[0]
    torn_s('aceto',[(0,0),(2.75,0),(3.05,.12),(3.20,.45),(3.20,12.4),(3.05,13.6),(2.55,15.1),(1.85,16.7),(1.45,18.0),(1.32,19.2),(1.32,20.2),(0,20.2)],ve); torn_s('aceto',[(0,20.0),(1.50,20.0),(1.55,20.15),(1.55,21.75),(1.42,21.95),(0,21.95)],ta)
    def scrivi(d,w,h):
        from PIL import ImageFont
        f=lambda k: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',int(h*k)); d.rectangle((0,0,w,h*.13),fill=(24,92,48)); d.rectangle((0,h*.87,w,h),fill=(24,92,48))
        for t,k,y,c in (('ACETO',.24,.37,(24,92,48)),('BIANCO',.18,.65,(40,44,42))): F=f(k); d.text((w/2,h*y),t,font=F,fill=c,anchor='mm')
    etichetta18('aceto_e18',3.225,3.0,10.6,182,326,scrivi)
def guarnizione_sola18(): Z2=importa('F01',solo=('wc.guarnizione',)); Z2.libera('wc.guarnizione')
fila_attrezzi('f01_attrezzi',[('guanti',guanti_gom18,dict(dritto=True,gira=0)),'occhiali',('asciugamano',lambda: asciugamano18(0,0,23.,16.5,4,1.1),dict(dritto=True,gira=0)),'telefono','cacciavite_taglio',('colorante',lambda: boccetta() and None,dict(lato='-y',dritto=True)),'carta',('aceto',aceto18,dict(dritto=True,gira=0)),'spugna','straccio',('guarnizione_nuova',guarnizione_sola18,dict(dritto=True,gira=0,tilt=24))])
