

import numpy as np
class Piano:
    def __init__(s,o=(0,0,0),u=(0,0,1),v=(0,1,0),d=(-1,0,0)): s.o,s.u,s.v,s.d=[np.array(q,float) for q in (o,u,v,d)]
    def __call__(s,u,v,d=0.): return v3(*(s.o+s.u*u+s.v*v+s.d*d))
    def molti(s,U,V,D):
        U,V,D=np.broadcast_arrays(np.asarray(U,float),np.asarray(V,float),np.asarray(D,float))
        if getattr(s,'mosso',False) and D.size>2: D=D.copy(); q=D.reshape(-1); q[1::2]+=min(.002,.8e-3*max(np.ptp(U),np.ptp(V))); D=q.reshape(D.shape)
        Q=s.o+U.ravel()[:,None]*s.u+V.ravel()[:,None]*s.v+D.ravel()[:,None]*s.d; return np.c_[Q[:,0],-Q[:,2],Q[:,1]]*K
    def dentro(s,B): Q=np.c_[B[:,0],B[:,2],-B[:,1]]/K-s.o; return Q@s.u,Q@s.v,Q@s.d
    def asse(s,q): q=np.array(q,float); return Vector((q[0],-q[2],q[1]))
    def posa(s,u,v,gradi=0.,d=0.):
        ex,ey,ez=s.asse(s.u),s.asse(s.d),s.asse(s.v); a=math.radians(gradi); X=ex*math.cos(a)+ez*math.sin(a); Z=ez*math.cos(a)-ex*math.sin(a); M=Matrix((X,ey,Z)).transposed().to_4x4(); M.translation=s(u,v,d); return M
def linea(S,n):
    from scipy.interpolate import Akima1DInterpolator,PchipInterpolator; S=np.array(S,float); t=np.r_[0,np.cumsum(np.hypot(*np.diff(S[:,:2],axis=0).T))]; q=np.linspace(0,t[-1],n)
    C=S[0,:2]+(S[-1,:2]-S[0,:2])*(q/t[-1])[:,None] if len(S)==2 else (Akima1DInterpolator if len(S)>4 else PchipInterpolator)(t,S[:,:2])(q); g=lambda k: np.interp(q,t,S[:,k]) if len(S)==2 else PchipInterpolator(t,S[:,k])(q); return C,g(2),g(3),q
class Canale:
    def __init__(s,P,S,n=140,ang=None):
        P.mosso=True; s.P=P; s.C,s.b,s.a,s.q=linea(S,n); s.n=n; T=np.gradient(s.C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
        if ang: X=np.array(ang,float); al=np.unwrap(np.arctan2(T[:,1],T[:,0])); k=np.interp(s.q/s.q[-1],X[:,0],X[:,1]); f=np.interp(s.q/s.q[-1],X[:,0],X[:,2]); al=al*(1-f)+np.radians(k)*f; T=np.c_[np.cos(al),np.sin(al)]
        s.T=T; s.N=np.c_[-T[:,1],T[:,0]]
    def k(s,x): return int(round(x*(s.n-1)))
    def dove(s,u,v): return float(np.argmin(np.hypot(s.C[:,0]-u,s.C[:,1]-v)))/(s.n-1)
    def in_(s,x,q=0.,d=0.):
        i=np.clip(x,0,1)*(s.n-1); g=lambda A: np.array([np.interp(i,np.arange(s.n),A[:,k]) for k in(0,1)]); c,n,t=g(s.C),g(s.N),g(s.T); return s.P(c[0]+q*n[0],c[1]+q*n[1],d),t
    def anello(s,i,th,f=0.): return s.C[i,0]+(s.b[i]+f)*np.cos(th)*s.N[i,0],s.C[i,1]+(s.b[i]+f)*np.cos(th)*s.N[i,1],(s.a[i]+f)*np.sin(th)
    def pezzo(s,m,mt,t=.3,da=0.,a=1.,nome='tubo',lati=(1,1),pelle_=True,d=0.,lato=24,fuori_m=None,intero=False):
        tt=np.full(s.n,float(t)) if not hasattr(t,'__len__') else np.interp(np.linspace(0,1,s.n),[q[0] for q in t],[q[1] for q in t]); i0,i1=s.k(da),s.k(a); lato=lato*2 if intero else lato; lati=(0,0) if intero else lati; th=np.linspace(0,2*math.pi if intero else math.pi,lato+1); V=[]; F=[]; M=[]; I=range(i0,i1+1); w=lato+1
        if pelle_:
            for i in I: u,v,z=s.anello(i,th); V.append(s.P.molti(u,v,z+d))
            for r in range(len(I)-1):
                for j in range(lato): F.append((r*w+j,r*w+j+1,(r+1)*w+j+1,(r+1)*w+j)); M.append(0)
        if fuori_m is not None:
            b0=sum(len(x) for x in V)
            for i in I: u,v,z=s.anello(i,th,tt[i]); V.append(s.P.molti(u,v,z+d))
            for r in range(len(I)-1):
                for j in range(lato): F.append((b0+r*w+j,b0+(r+1)*w+j,b0+(r+1)*w+j+1,b0+r*w+j+1)); M.append(2)
        if fuori_m is not None and intero:
            for r in (0,len(I)-1):
                for j in range(lato): q_=(r*w+j,r*w+j+1,b0+r*w+j+1,b0+r*w+j); F.append(q_ if r else q_[::-1]); M.append(2)
        for q,(si,on) in enumerate(((1,lati[0]),(-1,lati[1]))):
            if not on: continue
            b0=sum(len(x) for x in V); U=[]; 
            for i in I: U+=[s.C[i]+si*s.b[i]*s.N[i],s.C[i]+si*(s.b[i]+tt[i])*s.N[i]]
            U=np.array(U); V.append(s.P.molti(U[:,0],U[:,1],np.full(len(U),d)))
            for r in range(len(I)-1): F.append((b0+2*r,b0+2*r+1,b0+2*r+3,b0+2*r+2)); M.append(1)
        me=bpy.data.meshes.new(nome); me.from_pydata(np.vstack(V).tolist(),[],F); [me.materials.append(x) for x in (m,mt)+((fuori_m,) if fuori_m is not None else ())]; me.polygons.foreach_set('material_index',M); me.polygons.foreach_set('use_smooth',[x!=1 for x in M]); me.update(); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
    def quadri(s,da=0.,a=1.,f=0.): i0,i1=s.k(da),s.k(a); A=s.C+(s.b+f)[:,None]*s.N; B=s.C-(s.b+f)[:,None]*s.N; return [np.array([A[i],A[i+1],B[i+1],B[i]]) for i in range(i0,i1)]
    def campo(s,U,V,D,da=0.,a=1.):
        i0,i1=s.k(da),s.k(a); h=np.gradient(s.q)*1.7; o=np.full(len(U),-.8,np.float32)
        for i in range(i0,i1+1):
            x=U-s.C[i,0]; y=V-s.C[i,1]; l=np.abs(x*s.T[i,0]+y*s.T[i,1])<h[i]
            if not l.any(): continue
            q=x[l]*s.N[i,0]+y[l]*s.N[i,1]; z=D[l]; r=np.sqrt((q/s.b[i])**2+(z/s.a[i])**2)+1e-6; g=np.sqrt((q/s.b[i]**2)**2+(z/s.a[i]**2)**2)/r+1e-6; e=np.minimum((1-r)/g,min(s.a[i],s.b[i])); o[l]=np.maximum(o[l],e)
        return o
    def pelo(s,liv,m,da=0.,a=1.,nome='acqua',vecchio=None):
        i0,i1=s.k(da),s.k(a); th=np.linspace(0,math.pi,25); bm=bmesh.new(); R=[]
        for i in range(i0,i1+1): u,v,z=s.anello(i,th,-.02); R.append([bm.verts.new(p) for p in s.P.molti(u,v,z)])
        for A_,B_ in zip(R,R[1:]):
            for j in range(24): bm.faces.new((A_[j],A_[j+1],B_[j+1],B_[j]))
            bm.faces.new((A_[24],A_[0],B_[0],B_[24]))
        bm.faces.new(R[0]); bm.faces.new(R[-1][::-1]); no=s.P.asse(s.P.v); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=s.P(0,liv),plane_no=no,clear_outer=True); ed=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]; vecchie=set(bm.faces); bmesh.ops.holes_fill(bm,edges=ed,sides=0); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f in vecchie],context='FACES')
        for f in bm.faces:
            if f.normal.dot(no)<0: f.normal_flip()
        me=bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.append(m)
        if vecchio: v=vecchio.data; vecchio.data=me; bpy.data.meshes.remove(v); vecchio.hide_render=len(me.polygons)==0; return vecchio
        o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; o.hide_render=len(me.polygons)==0; return o
FACCE={}
class Faccia:
    def __init__(s,P,u0,u1,v0,v1,r=.05,m=None,d=-.02,nome='acqua'):
        s.P=P; s.u0,s.v0,s.r=u0,v0,r; s.w=int((u1-u0)/r); s.h=int((v1-v0)/r); s.dom=np.zeros((s.h,s.w),np.uint8); m=m or acqua_tagliata_l('acqua_faccia',1.0); m=m.copy(); n=N(m); L=n.t.links; vec=n.o.inputs[0].links[0].from_socket; s.im=n('ShaderNodeTexImage'); s.im.extension='CLIP'; tr=n('ShaderNodeBsdfTransparent'); x=n('ShaderNodeMixShader',{0:s.im.outputs[0]}); L.new(tr.outputs[0],x.inputs[1]); L.new(vec,x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0]); s.m=m
        s.o=oggetto('acqua_t',[tuple(P(*q)) for q in ((u0,v0,d),(u0+s.w*r,v0,d),(u0+s.w*r,v0+s.h*r,d),(u0,v0+s.h*r,d))],[(0,1,2,3)],m,False); s.o['nome']=nome; FACCE[s.o.name]=s; uv=s.o.data.uv_layers.new(name='UV'); [setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; s.M=np.zeros((s.h,s.w),np.float32)
    def px(s,Q): Q=np.asarray(Q,float); return np.round(np.c_[(Q[:,0]-s.u0)/s.r,(Q[:,1]-s.v0)/s.r]*16).astype(np.int32)
    def zona(s,quadri): m=np.zeros((s.h,s.w),np.uint8); [cv2.fillPoly(m,[s.px(q).reshape(-1,1,2)],255,cv2.LINE_AA,4) for q in quadri]; return m
    def livello(s,m,liv,onda=None):
        v=s.v0+(np.arange(s.h)+.5)*s.r; L=liv+(np.interp(np.arange(s.w),np.linspace(0,s.w,len(onda)),onda) if onda is not None else np.zeros(s.w)); return (m/255.*np.clip((L[None,:]-v[:,None])/s.r+.5,0,1)).astype(np.float32)
    def mostra(s,*M):
        m=np.max(M,0) if len(M)>1 else M[0]; A=np.ones((s.h,s.w,4),np.float32); A[...,:3]=m[...,None]; im=bpy.data.images.new('taglio',s.w,s.h); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(A.ravel()); im.update(); v=s.im.image; s.im.image=im; s.M=m
        if v: bpy.data.images.remove(v)
def solido_taglio(P,f,uv=None):
    def g(B): u,v,d=P.dentro(B); return np.minimum(f(u.astype(np.float32),v.astype(np.float32),d.astype(np.float32)),d)*K
    return g
def pelli_taglio(nome,F,zona,ogni=2,liscia=22,spes=1.25,da=0):
    sol=FX.Solidi(nome); q=FX.D+nome+'/'; n=(sol.passi-1)//ogni+1; t=time.time(); dom=(zona>127).astype(np.float32); si=1.15*sol.dx/K/F.r; pes=cv2.GaussianBlur(dom,(0,0),si)+1e-3; vol=(sol.dx/K)**3/8; pieno=F.r*F.r*spes*sol.dx/K/vol
    for f in range(da,n):
        B=np.fromfile(q+f'{f*ogni:04d}.bin',np.float32).reshape(-1,3); V,T=FX.pelle(B,sol,f*ogni,liscia); u,v,d=F.P.dentro(B); l=d<spes*sol.dx/K; i=((u[l]-F.u0)/F.r).astype(int); j=((v[l]-F.v0)/F.r).astype(int); ok=(i>=0)&(j>=0)&(i<F.w)&(j<F.h); c=np.zeros((F.h,F.w),np.float32); np.add.at(c,(j[ok],i[ok]),1.); m=np.clip((cv2.GaussianBlur(c,(0,0),si)/pes/pieno-.40)/.12,0,1)*(zona/255.); np.savez_compressed(q+f'p{f:04d}.npz',V=V,F=T,M=(m*255).astype(np.uint8))
    print(nome,'pelli e taglio',n-da,'in',round(time.time()-t),'s',flush=True); [os.remove(q+f) for f in os.listdir(q) if f.endswith('.bin')]
class AcquaT:
    def __init__(s,nome,F,m=None): s.n=nome; s.F=F; s.w=FX.AcquaF(nome,m or acqua_tagliata_l('acqua_dietro',.8)); s.o=[s.w.o,F.o]
    def posa(s,k,extra=()): q=FX.D+f'{s.n}/p{int(k):04d}.npz'; s.w.posa(k); s.F.mostra(np.load(q)['M'].astype(np.float32)/255.,*extra)
OBLIQUE=json.load(open('/home/claude/corso/lezioni/comuni/oblique.json')) if 'json' in globals() and os.path.exists('/home/claude/corso/lezioni/comuni/oblique.json') else __import__('json').load(open('/home/claude/corso/lezioni/comuni/oblique.json')) if __import__('os').path.exists('/home/claude/corso/lezioni/comuni/oblique.json') else {}
def obl_ora():
    e=__import__('os').environ
    if e.get('OBL'): return eval(e['OBL'])
    q=OBLIQUE.get(e.get('RIPRESA_ORA','')); return tuple(q) if q else None
def tinta_taglio(nome,c,luce=.62):
    m=bpy.data.materials.get(nome)
    if m: return m
    if obl_ora():
        r_,g_,b_=c; c=(.075,.075,.08) if r_>.4 and g_<.22 and b_<.2 else (.66,.60,.51) if abs(r_-.36)<.03 and abs(g_-.50)<.03 and abs(b_-.66)<.03 else c
        go_=c==(.075,.075,.08); m,n=mat(nome,c=(.022,.022,.024) if go_ else c,r=.8 if go_ else .72); n.su('Emission Color',(*c,1)); n.b.inputs['Emission Strength'].default_value=(.10 if go_ else .20)*luce/.62; return m
    m=bpy.data.materials.new(nome); n=N(m); n.n.remove(n.b); e=n('ShaderNodeEmission',{'Color':(*c,1),'Strength':luce}); n.t.links.new(e.outputs[0],n.o.inputs[0]); return m
def polig(P,Q,m,d=0.,nome='taglio',buchi=()):
    from mathutils.geometry import tessellate_polygon; L=[list(map(tuple,q)) for q in [Q]+list(buchi)]; V=[p for q in L for p in q]; T=tessellate_polygon([[Vector((a,b,0)) for a,b in q] for q in L]); A=np.array(V); o=oggetto(nome,P.molti(A[:,0],A[:,1],np.full(len(A),d)).tolist(),[tuple(t) for t in T],m,False); o['nome']=nome; return o
def striscia(P,A,B,m,d=0.,nome='taglio'):
    A,B=np.array(A,float),np.array(B,float); n=len(A); V=np.r_[A,B]; o=oggetto(nome,P.molti(V[:,0],V[:,1],np.full(2*n,d)).tolist(),[(i,i+1,n+i+1,n+i) for i in range(n-1)],m,False); o['nome']=nome; return o
# ---------- il vaso (WC a terra della scena F04) tagliato a metà: si vede la curva dentro la ceramica ----------
VASO=[(41.5,39.4,20.3,14.2),(41.3,38.6,19.4,13.6),(40.6,36.5,17.6,12.7),(39.2,32.5,14.6,11.2),(37.2,28.5,10.6,9.0),(35.0,24.6,6.9,6.6),(32.6,20.8,4.8,5.0),(29.6,17.6,4.3,4.7),(25.8,17.2,4.3,4.7),(22.2,20.4,4.3,4.7),(19.6,24.8,4.2,4.8),(16.4,27.3,4.1,4.8),(13.0,25.6,4.2,4.8),(11.2,21.6,4.4,4.8),(8.8,18.7,4.4,4.6),(5.6,18.0,4.3,4.4),(2.4,18.0,4.3,4.4)]
def guscio_meta(Z,ident,m,y0=.3,y1=40.2,x0=0.,verso=-1,passo=.8,na=44,intero=False):
    from mathutils.bvhtree import BVHTree; bpy.context.view_layer.update(); V=[];F=[]
    for o in (ident if isinstance(ident,list) else Z.oggetti(ident)):
        if o.hide_render or o.type!='MESH' or len(o.data.vertices)<400: continue
        b=len(V); M=np.array(o.matrix_world); q=np.array([v.co[:] for v in o.data.vertices])@M[:3,:3].T+M[:3,3]; V+=[tuple(p) for p in q]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    T=BVHTree.FromPolygons(V,F); Y=np.r_[np.arange(y0,y1-1.6,passo),np.linspace(y1-1.6,y1,7)]; R=[]; ZF=[];ZB=[]; na=na*2 if intero else na; giro=2*math.pi if intero else math.pi
    def tiro(p,v): h=T.ray_cast(v3(*p),(v3(*(Vector(p)+Vector(v)))-v3(*p)).normalized(),40); return h[0]
    for y in Y:
        a=tiro((x0+verso*.05,y,200),(0,0,-1)); b=tiro((x0+verso*.05,y,-200),(0,0,1)); a=-a.y/K if a else (ZF[-1] if ZF else 60); b=-b.y/K if b else (ZB[-1] if ZB else 5); ZF.append(a); ZB.append(b); c=(a+b)/2; r=[]
        for j in range(na+1):
            th=giro*j/na; dx,dz=verso*math.sin(th),math.cos(th); far=120; h=tiro((x0+dx*far,y,c+dz*far),(-dx,0,-dz)); r.append((h.x/K,y,-h.y/K) if h else (x0,y,a if math.cos(th)>0 else b))
        if not intero: r[0]=(x0,y,a); r[-1]=(x0,y,b)
        R.append(r)
    P=[v3(*p) for r in R for p in r]; w=na+1; Q=[(i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j) for i in range(len(R)-1) for j in range(na)]; o=oggetto('guscio',P,Q,m); o['nome']='t.vaso' if isinstance(ident,list) else ident; return o,Y,np.array(ZF),np.array(ZB),R
def _vaso_comune(Z,intero,x0=0.,ogg=None,via=('t.vaso','t.acqua','t.sedile'),linea_=None,y0=.3,nome='t.vaso'):
    from types import SimpleNamespace; S=SimpleNamespace(); S.P=P=Piano((x0,0,0),(0,0,1),(0,1,0),(-1,0,0)); S.ce,_=mat('ceramica_int',c=(.86,.86,.85),r=.10,coat=.5); S.ct=tinta_taglio('ceramica_taglio',(.36,.50,.66)); ogg=ogg or Z.oggetti('t.vaso'); ext=max(ogg,key=lambda o:len(o.data.vertices)).material_slots[0].material; S.guscio,Y,A,B,R=guscio_meta(Z,ogg,ext,y0=y0,x0=x0,intero=intero); S.guscio['nome']=nome; [Z.mostra(i,False) for i in via]; [setattr(o,'hide_render',True) for o in ogg]
    S.c=c=Canale(P,linea_ or VASO,150,ang=[(0,-90,1),(.10,-90,1),(.22,-90,.6),(.34,-90,0),(1,0,0)]); S.dentro=c.pezzo(S.ce,S.ct,[(0,1.15),(.86,1.15),(.93,.78),(1,.78)],0,1,nome,intero=intero)
    top=R[-1]; w=len(top); th=np.linspace(0,2*math.pi if intero else math.pi,w); u,v,d=c.anello(0,th); n_=5; G=[[(1-k/n_)*np.array(p)+k/n_*np.array((x0-d[i],v[i],u[i])) for i,p in enumerate(top)] for k in range(n_+1)]
    for k,g in enumerate(G):
        for q in g: q[1]+=.28*math.sin(math.pi*k/n_)
    o=oggetto('orlo',[v3(*q) for g in G for q in g],[(k*w+i,k*w+i+1,(k+1)*w+i+1,(k+1)*w+i) for k in range(n_) for i in range(w-1)],S.ce); o['nome']=nome; S.orlo=o; return S,Y,A,B
def vaso_taglio(Z,tubo_=True):
    S,Y,A,B=_vaso_comune(Z,False); P,c,ct=S.P,S.c,S.ct; [Z.mostra(i,False) for i in ('t.guarn','t.scarico','t.canotto','t.vite_sx','t.vite_dx','t.tassello_sx','t.tassello_dx','t.foro_sx','t.foro_dx') if i in Z.P]; b0=c.C[0]+c.b[0]*c.N[0]; f0=c.C[0]-c.b[0]*c.N[0]; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.get('nome')=='fisso']
    l=Y>1.5; striscia(P,np.c_[A[l],Y[l]],np.c_[A[l]-1.15,Y[l]],ct,0.,'t.vaso'); yb,bb=Y[l],B[l]
    for k in (yb<12.6,(yb>23.6)&(yb<31.4),yb>36.4): striscia(P,np.c_[bb[k],yb[k]],np.c_[bb[k]+1.15,yb[k]],ct,0.,'t.vaso')
    polig(P,[(A[-1],Y[-1]+.1),(b0[0],b0[1]+.1),(b0[0],b0[1]-1.4),(A[-1],Y[-1]-1.4)],ct,0.,'t.vaso'); polig(P,[(B[-1],Y[-1]+.1),(f0[0],f0[1]+.1),(f0[0],f0[1]-1.4),(B[-1],Y[-1]-1.4)],ct,0.,'t.vaso')
    ip=Canale(P,[(3.0,34,2.45,2.45),(12,34,2.3,2.3),(18.2,34.6,2.0,2.2),(22.6,35.8,1.6,2.2)],40); ip.pezzo(S.ce,ct,.9,nome='t.vaso')
    if tubo_:
        go,_=mat('gomma_man',c=(.03,.03,.032),r=.5); gt=tinta_taglio('gomma_man_t',(.055,.055,.06)); pv,_=mat('pvc_ar',c=(.72,.26,.07),r=.38); pt=tinta_taglio('pvc_ar_t',(.92,.40,.12)); bi,_=mat('pp_b',c=(.84,.84,.83),r=.35); bt=tinta_taglio('pp_bt',(.62,.64,.66)); S.man=Canale(P,[(7.4,18,5.10,5.10),(1.6,18,5.10,5.10)],20); S.man.pezzo(go,gt,.42,nome='t.guarn'); S.tub=Canale(P,[(5.6,18.0,5.56,5.56),(-.6,17.95,5.56,5.56),(-2.0,17.93,5.15,5.15),(-9,17.86,5.12,5.12),(-15.9,17.78,5.12,5.12)],60); S.tub.pezzo(pv,pt,.34,nome='t.scarico'); Canale(P,[(6.0,34,1.95,1.95),(-15.9,34,1.95,1.95)],20).pezzo(bi,bt,.28,nome='t.canotto')
        for i,cc in (('muro',(.30,.20,.13)),('pavimento',(.27,.26,.245))):
            if i in Z.P: taglia_a_meta(Z.oggetti(i),v3(0,0,0),(1,0,0),cc)
    return S
def vaso_intero(Z): S,*_=_vaso_comune(Z,True); return S
def _bordi(S,Y,A,B,salta,y0=1.5,fondo=False):
    P,c,ct=S.P,S.c,S.ct; b0=c.C[0]+c.b[0]*c.N[0]; f0=c.C[0]-c.b[0]*c.N[0]; l=Y>y0; fondo and polig(P,[(A[l][0],Y[l][0]),(B[l][0],Y[l][0]),(B[l][0]+.6,Y[l][0]+1.15),(A[l][0]-.6,Y[l][0]+1.15)],ct,0.,'t.vaso'); striscia(P,np.c_[A[l],Y[l]],np.c_[A[l]-1.15,Y[l]],ct,0.,'t.vaso'); yb,bb=Y[l],B[l]; g=np.zeros(len(yb),int); q=0
    for i,y in enumerate(yb): q+=1 if i and any(a<=y<=b for a,b in salta)!=any(a<=yb[i-1]<=b for a,b in salta) else 0; g[i]=-1 if any(a<=y<=b for a,b in salta) else q
    for k in set(g)-{-1}: m=g==k; m.sum()>1 and striscia(P,np.c_[bb[m],yb[m]],np.c_[bb[m]+1.15,yb[m]],ct,0.,'t.vaso')
    polig(P,[(A[-1],Y[-1]+.1),(b0[0],b0[1]+.1),(b0[0],b0[1]-1.4),(A[-1],Y[-1]-1.4)],ct,0.,'t.vaso'); polig(P,[(B[-1],Y[-1]+.1),(f0[0],f0[1]+.1),(f0[0],f0[1]-1.4),(B[-1],Y[-1]-1.4)],ct,0.,'t.vaso')
def _scarico_110(S,Z,muri=('muro','pavimento')):
    P=S.P; go,_=mat('gomma_man',c=(.03,.03,.032),r=.5); gt=tinta_taglio('gomma_man_t',(.055,.055,.06)); pv,_=mat('pvc_ar',c=(.72,.26,.07),r=.38); pt=tinta_taglio('pvc_ar_t',(.92,.40,.12)); S.man=Canale(P,[(7.4,18,5.10,5.10),(1.6,18,5.10,5.10)],20); S.man.pezzo(go,gt,.42,nome='t.guarn'); S.tub=Canale(P,[(5.6,18.0,5.56,5.56),(-.6,17.95,5.56,5.56),(-2.0,17.93,5.15,5.15),(-9,17.86,5.12,5.12),(-15.9,17.78,5.12,5.12)],60); S.tub.pezzo(pv,pt,.34,nome='t.scarico')
    for i,cc in zip(muri,((.30,.20,.13),(.27,.26,.245))):
        if i in Z.P: taglia_a_meta(Z.oggetti(i),v3(P.o[0],0,0),(1,0,0),cc)
def wc_taglio(Z,x0=85.,cassetta=True):
    og=[o for o in Z.O['wc'] if o.type=='MESH' and not o.hide_render]; S,Y,A,B=_vaso_comune(Z,False,x0,og,('wc.acqua','wc.sedile','wc.coperchio_sedile','wc.manicotto')); [Z.mostra(i,False) for i in ('scarico_wc',)]; _bordi(S,Y,A,B,[(12.6,23.6)]); P=S.P
    S.pas=Canale(P,[(8.0,42.6,2.9,2.9),(8.0,39.4,2.7,2.8),(9.6,36.4,2.4,2.7),(13.6,34.9,2.1,2.6),(18.0,34.9,1.8,2.5),(22.6,35.9,1.5,2.4)],60,ang=[(0,-90,1),(.12,-90,.6),(.3,-90,0),(1,0,0)]); S.pas.pezzo(S.ce,S.ct,.9,nome='t.vaso'); _scarico_110(S,Z)
    if cassetta: taglia_a_meta(Z.oggetti('wc.cassetta')+Z.oggetti('wc.coperchio'),v3(x0,0,0),(1,0,0),(.36,.50,.66)); Z.mostra('wc.acqua_cassetta',False)
    return S
def acqua_vaso(S,liv=23.2,fino=.70):
    S.F=Faccia(S.P,-16,64,8,42,.05); S.zona=S.F.zona(S.c.quadri(0,fino)); S.fino=fino; S.mp=acqua_tagliata_l('acqua_pelo',.8); S.pelo=None; acqua_vaso_posa(S,liv); return S
def acqua_vaso_posa(S,liv,liv2=None,onda=None):
    m=S.zona; F=S.F
    if liv2 is None: F.mostra(F.livello(m,liv,onda))
    else: u=F.u0+(np.arange(F.w)+.5)*F.r; sx=(u>26.9)[None,:]; F.mostra(np.where(sx,F.livello(m,liv,onda),F.livello(m,liv2)))
    S.pelo=S.c.pelo(liv,S.mp,0,.47,vecchio=S.pelo)
# ---------- cose che si usano spesso ----------
def pelo_dentro(Z,ident,c,m,n=120,nome='acqua',vecchio=None,fuori=.08):
    from mathutils.bvhtree import BVHTree; ogg=ident if isinstance(ident,list) else None; ident='lista' if ogg else ident; T=getattr(Z,'_bvh_'+ident,None)
    if T is None:
        bpy.context.view_layer.update(); V=[];F=[]
        for o in (ogg or Z.oggetti(ident)):
            if o.hide_render or o.type!='MESH': continue
            b=len(V); M=np.array(o.matrix_world); q=np.array([v.co[:] for v in o.data.vertices])@M[:3,:3].T+M[:3,3]; V+=[tuple(p) for p in q]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
        T=BVHTree.FromPolygons(V,F); setattr(Z,'_bvh_'+ident,T)
    p=v3(*c); B=[]
    for i in range(n): a=2*math.pi*i/n; v=Vector((math.cos(a),math.sin(a),0)); h=T.ray_cast(p,v,20)[0]; B.append((h+v*fuori*K) if h else p+v*.5)
    V=[p]+[p.lerp(q,k) for k in (.35,.7,.92,1.) for q in B]; F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+r*n+i,1+(r+1)*n+i,1+(r+1)*n+(i+1)%n,1+r*n+(i+1)%n) for r in range(3) for i in range(n)]; me=bpy.data.meshes.new(nome); me.from_pydata([tuple(q) for q in V],[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F))
    if vecchio: v=vecchio.data; vecchio.data=me; bpy.data.meshes.remove(v); return vecchio
    o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
def carta_bagnata(r,seme,nome='carta_wc'):
    m=bpy.data.materials.get('carta_bg')
    if not m: m,n=mat('carta_bg',c=(.72,.69,.60),r=.55,sss=.25); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':3.2,'Detail':8.0,'Roughness':.6}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.7,'Distance':.10}); n.su('Normal',b.outputs[0]); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.35; e[0].color=(.42,.37,.27,1); e[1].position=.62; e[1].color=(.80,.78,.71,1); n.su('Base Color',c.outputs[0])
    from mathutils import noise; noise.seed_set(int(seme)+101); n=54; q=Vector((seme*3.1,seme*1.7,seme*.9)); V=[]
    for j in range(n):
        for i in range(n): a=Vector((i/(n-1)*2-1,j/(n-1)*2-1,0)); p=noise.noise_vector(a*1.15+q)*1.05+noise.noise_vector(a*2.6+q*2)*.42+noise.noise_vector(a*6.5+q)*.13+Vector((a.x,a.y,0))*.42; V.append((p.x,p.y,p.z*.75))
    me=bpy.data.meshes.new('carta_b'); me.from_pydata(V,[],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('carta_b',me); o.scale=(r*1.15,r*1.05,r*.95); o['nome']=nome; bpy.context.scene.collection.objects.link(o); sp=o.modifiers.new('s','SOLIDIFY'); sp.thickness=.05; return o
class Molla:
    def __init__(s,L,r=.045,filo=.012,passo=.032,nome='sonda',m=None):
        m=m or cromo_sonda(); L=np.array([tuple(p) for p in L]); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; s.lung=t[-1]; g=int(s.lung/passo); n=g*12; q=np.linspace(0,t[-1],n); C=np.stack([np.interp(q,t,L[:,k]) for k in range(3)],1); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; U=np.zeros_like(T); u=np.cross(T[0],(0,.37,.93)); u/=np.linalg.norm(u)
        for i in range(n): u=u-T[i]*u.dot(T[i]); u/=np.linalg.norm(u); U[i]=u
        W=np.cross(T,U); a=q/passo*2*math.pi; s.C=C; s.q=q; s.E=C+r*(np.cos(a)[:,None]*U+np.sin(a)[:,None]*W); s.n=n; k=6; s.k=k; O=np.cos(a)[:,None]*U+np.sin(a)[:,None]*W; th=np.linspace(0,2*math.pi,k,endpoint=False); s.V=(s.E[:,None,:]+filo*(np.cos(th)[None,:,None]*O[:,None,:]+np.sin(th)[None,:,None]*T[:,None,:])); F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]; s.o=oggetto('molla',s.V.reshape(-1,3).tolist(),F,m); s.o['nome']=nome
    def punta(s,x,giro=0.):
        j=min(s.n-1,max(1,int(x*s.n))); V=s.V.copy(); V[j:]=s.C[j]; s.o.data.vertices.foreach_set('co',V.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=bool(x<.01); return Vector(s.C[j])
def cromo_sonda():
    m=bpy.data.materials.get('acciaio_molla')
    if not m: m,_=mat('acciaio_molla',c=(.55,.55,.56),m=1.0,r=.30)
    return m

VWC_E=[(.32,-.52),(.335,-.50),(.34,-.40),(.36,-.18),(.42,-.06),(.60,.0),(.70,.03),(.72,.08),(.70,.16),(.665,.30),(.60,.44),(.50,.55),(.37,.625),(.25,.665),(.205,.71),(.195,.82),(.19,.98),(.165,1.02),(.125,1.03)]; VWC_I=[(.125,.98),(.13,.75),(.12,.63),(.30,.57),(.44,.47),(.53,.34),(.58,.20),(.50,.08),(.36,.0),(.30,-.16),(.29,-.40),(.29,-.51)]
class VentosaTaglio:
    def __init__(s,P): s.P=P; s.o=None; s.h=None; s.go,_=mat('gomma_vwc',c=(.12,.12,.125),r=.42); s.gt=tinta_taglio('gomma_vwc_t',(.085,.085,.09)); s.le=legno('manico_vwc','#b98a55')
    def prof(s,L,g):
        O=[]
        for r,z in L: t=min(1,max(0,z/.66)); b=math.sin(t*math.pi) if z<.66 else 0; O.append((r*(1+.16*b*max(0,g)),z*(1-.42*g*t**.6) if z>0 else z)) if z<.66 else O.append((r,z-.66*.42*g))
        return O
    def posa(s,u,v,gradi,g=0.,dentro=True):
        for o in (s.o,s.h):
            if o: m=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(m)
        E,I=s.prof(VWC_E,g),s.prof(VWC_I,g); M=s.P.posa(u,v,gradi); s.o=mezzo_tornio('ventosa_wc',E+I,s.go,s.gt,48); s.o['nome']='ventosa_wc'; s.o.matrix_world=M; dz=-.66*.42*g; H=[(.001,.70+dz),(.11,.70+dz),(.112,.9+dz),(.112,4.62+dz),(.108,4.72+dz),(.085,4.79+dz),(.045,4.82+dz),(.001,4.825+dz)]; V,F=tornio(H,40); s.h=oggetto('manico_wc',V,F,s.le); s.h['nome']='ventosa_wc'; s.h.matrix_world=M
        a=math.radians(gradi); q=lambda L: np.array([(u+10*(x*math.cos(a)-z*math.sin(a)),v+10*(x*math.sin(a)+z*math.cos(a))) for x,z in L]); s.fuori=q(E+[(-x,z) for x,z in E[::-1]]); s.cavo=q([(x,z) for x,z in I[2:]]+[(-x,z) for x,z in I[2:][::-1]]); s.asta=q([(.11,.6),(.11,4.8),(-.11,4.8),(-.11,.6)]); return s
    def maschera(s,F,liv,cavo=1.):
        t=np.maximum(F.zona([s.fuori]),F.zona([s.asta]))/255.; return 1-t,F.livello(F.zona([s.cavo]),liv)*cavo
# ---------- acqua che cambia colore, macchie che spariscono, rivoli sulle pareti ----------
class AcquaColore:
    def __init__(s,nome,p,tinta=(.015,.10,.40),sporca0=.05,sporca1=.62,tinta0=(.40,.40,.36)):
        m=acqua(sporca=.37,nome=nome,tinta=tinta0); s.m=m; n=N(m); L=n.t.links; mx=[x for x in n.t.nodes if x.type=='MIX_SHADER' and abs(x.inputs[0].default_value-.37)<1e-4][0]; g=n('ShaderNodeNewGeometry'); no=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':1.6,'Detail':4.0}); d=n('ShaderNodeVectorMath',{0:g.outputs['Position'],1:tuple(v3(*p))},operation='DISTANCE'); a=n('ShaderNodeMath',{0:no.outputs[0],1:1.1},operation='MULTIPLY'); e=n('ShaderNodeMath',{0:d.outputs['Value'],1:a.outputs[0]},operation='ADD'); s.r=n('ShaderNodeValue'); q=n('ShaderNodeMath',{0:s.r.outputs[0],1:e.outputs[0]},operation='SUBTRACT'); f=n('ShaderNodeMapRange',{'Value':q.outputs[0],'From Min':0.,'From Max':1.2},interpolation_type='SMOOTHSTEP'); s.k=n('ShaderNodeValue'); s.k.outputs[0].default_value=1; h=n('ShaderNodeMath',{0:f.outputs[0],1:s.k.outputs[0]},operation='MULTIPLY')
        z=n('ShaderNodeMapRange',{'Value':h.outputs[0],'To Min':sporca0,'To Max':sporca1}); L.new(z.outputs[0],mx.inputs[0]); c=n('ShaderNodeMix',{0:h.outputs[0]},data_type='RGBA'); c.inputs[6].default_value=(*tinta0,1); c.inputs[7].default_value=(*tinta,1); [L.new(c.outputs[2],x.inputs[0]) for x in n.t.nodes if x.type in('BSDF_DIFFUSE','BSDF_TRANSLUCENT')]
    def metti(s,raggio,forza=1.): s.r.outputs[0].default_value=raggio*K; s.k.outputs[0].default_value=forza
class Svanisce:
    def __init__(s,O):
        s.v=[]; s.O=O; fatti={}
        for o in O:
            for sl in o.material_slots:
                m=sl.material
                if m is None: continue
                if m.name not in fatti: q=m.copy(); fatti[m.name]=q; n=N(q); L=n.t.links; v=n.o.inputs[0].links[0].from_socket; k=n('ShaderNodeValue'); k.outputs[0].default_value=1; t=n('ShaderNodeBsdfTransparent'); x=n('ShaderNodeMixShader',{0:k.outputs[0]}); L.new(t.outputs[0],x.inputs[1]); L.new(v,x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0]); s.v.append(k)
                sl.link='OBJECT'; sl.material=fatti[m.name]
    def metti(s,k): [setattr(v.outputs[0],'default_value',k) for v in s.v]; [setattr(o,'hide_render',k<.02) for o in s.O]
def bvh_di(O):
    from mathutils.bvhtree import BVHTree; bpy.context.view_layer.update(); V=[];F=[]
    for o in O:
        if o.hide_render or o.type!='MESH': continue
        b=len(V); M=np.array(o.matrix_world); q=np.array([v.co[:] for v in o.data.vertices])@M[:3,:3].T+M[:3,3]; V+=[tuple(p) for p in q]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(V,F)
class Rivolo:
    def __init__(s,L,T,larg=.35,alto=.14,m=None,seme=0,nome='rivolo',verso=None,norm=None,onde=1.):
        P=[Vector(v3(*p)) for p in L]; C=[P[0]]
        for a,b in zip(P,P[1:]): n=max(1,int((b-a).length/.03)); C+=[a.lerp(b,(i+1)/n) for i in range(n)]
        s.C=[];s.Nn=[]
        for c in C:
            if T: q,nn,_,_=T.find_nearest(c); d=(v3(*verso)-q) if verso else c-q; nn=nn if d.length<1e-5 or nn.dot(d)>=0 else -nn; s.C.append(q); s.Nn.append(nn)
            else: s.C.append(c); s.Nn.append((v3(*norm)-v3(0,0,0)).normalized() if norm is not None else Vector((0,-1,0)))
        s.larg=larg*K; s.alto=alto*K; s.seme=seme; s.onde=onde; s.n=len(s.C); m=m or acqua(sporca=.05,nome='acqua_v'); F=[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(s.n-1) for j in range(8)]; s.o=oggetto('rivolo',[(0,0,0)]*(s.n*9),F,m); s.o['nome']=nome; s.posa(0)
    def posa(s,f,testa=1.,forza=1.):
        V=[]; j=max(2,int(testa*s.n))
        for i in range(s.n):
            k=min(i,j-1); c,nn=s.C[k],s.Nn[k]; t=(s.C[min(s.n-1,k+1)]-s.C[max(0,k-1)]).normalized(); b=t.cross(nn).normalized(); w=s.larg*(1+s.onde*(.28*math.sin(k*.23-f*.55+s.seme)+.16*math.sin(k*.61-f*.9+s.seme*2)))*(.55+.45*min(1,(j-k)/6))*forza; h=s.alto*(1+s.onde*.35*math.sin(k*.31-f*.6+s.seme*3))*forza*(1.6 if j-k<5 and testa<1 else 1); x=s.onde*.05*s.larg/.035*math.sin(k*.12+f*.10+s.seme)
            if i>=j: w=h=0
            for a in range(9): th=math.pi*a/8; V.append(c+b*(w*math.cos(th)+x*.3)+nn*(h*math.sin(th)+.0012))
        s.o.data.vertices.foreach_set('co',np.array([tuple(v) for v in V],np.float32).ravel()); s.o.data.update(); s.o.hide_render=testa<.02 or forza<.03
class Croste:
    def __init__(s,punti,r=(.08,.30),seme=2,nome='calcare',piatte=.55,colore=(.88,.86,.80)):
        m=bpy.data.materials.get('crosta_m')
        if not m: m,n=mat('crosta_m',c=colore,r=.85,sss=.12); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':2.4,'Detail':6.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.5,'Distance':.004}); n.su('Normal',b.outputs[0]); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.34; e[0].color=(.62,.56,.43,1); e[1].position=.52; e[1].color=(*colore,1); n.su('Base Color',c.outputs[0])
        rg=np.random.default_rng(seme); ME=[]
        for k in range(5):
            bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
            for v in bm.verts: v.co*=1+.30*math.sin(v.co.x*3.1+k*2)*math.cos(v.co.y*3.7+k)+.16*math.sin(v.co.z*7+k*3)*math.cos(v.co.x*8)
            me=bpy.data.meshes.new('crosta'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); ME.append(me)
        s.O=[]
        for p in punti: o=bpy.data.objects.new('crosta',ME[rg.integers(5)]); q=rg.uniform(*r)*K*(1.0 if rg.uniform()<.8 else 1.5); o.scale=(q*rg.uniform(.8,1.5),q*rg.uniform(.8,1.5),q*piatte); o.rotation_euler=(0,0,rg.uniform(0,6.3)); o.location=v3(*p); o['nome']=nome; bpy.context.scene.collection.objects.link(o); s.O.append((o,rg.uniform(.02,.98)))
        s.oggetti=[o for o,_ in s.O]
    def metti(s,k): [setattr(o,'hide_render',bool(t>k)) for o,t in s.O]
def giro_punti(c,r0,r1,n,seme=1,asse='y'):
    rg=np.random.default_rng(seme); L=[]
    for _ in range(n): a=rg.uniform(0,2*math.pi); r=rg.uniform(r0,r1); u,v=r*math.cos(a),r*math.sin(a); L.append((c[0]+u,c[1],c[2]+v) if asse=='y' else (c[0]+u,c[1]+v,c[2]) if asse=='z' else (c[0],c[1]+u,c[2]+v))
    return L

class Pozza:
    def __init__(s,c,seme=1,m=None,forma=(1.,1.,0.),alto=.34,nome='pozza',n=140,evita=None):
        s.c=c; s.rg=np.random.default_rng(seme); s.n=n; s.forma=forma; s.alto=alto; th=np.linspace(0,2*np.pi,n,endpoint=False); s.th=th; s.w=sum(s.rg.uniform(.02,.13)/(k**.55)*np.cos(k*th+s.rg.uniform(0,6.28)) for k in range(2,11)); m=m or acqua(sporca=.36,nome='acqua_pozza',tinta=(.36,.43,.46)); R=[0,.35,.65,.84,.93,.98,1.0]; H=[1,1,1,.92,.70,.38,0]; s.R,s.H=np.array(R),np.array(H); F=[(0,1+(i+1)%n,1+i) for i in range(n)]+[(1+r*n+i,1+r*n+(i+1)%n,1+(r+1)*n+(i+1)%n,1+(r+1)*n+i) for r in range(len(R)-2) for i in range(n)]; s.o=oggetto('pozza',[(0,0,0)]*(1+n*(len(R)-1)),F,m); s.o['nome']=nome; s.posa(0)
    def posa(s,r):
        a,b,g=s.forma; q=1+s.w*min(1.,.35+r/18.); x=r*a*q*np.cos(s.th); z=r*b*q*np.sin(s.th); X=x*math.cos(g)-z*math.sin(g); Z_=x*math.sin(g)+z*math.cos(g); V=[(s.c[0],s.c[1]+s.alto,s.c[2])]
        for k in range(1,len(s.R)): V+=list(zip(s.c[0]+X*s.R[k],np.full(s.n,s.c[1]+s.alto*s.H[k]+.004),s.c[2]+Z_*s.R[k]))
        A=np.array(V,float); s.o.data.vertices.foreach_set('co',np.c_[A[:,0],-A[:,2],A[:,1]].astype(np.float32).ravel()*np.float32(K)); s.o.data.update(); s.o.hide_render=r<.2
PozzaT=Pozza
class CartaBagna:
    def __init__(s,p,c=(.92,.92,.90),nome='carta_bagna'):
        m,n=mat(nome,c=c,r=.9); s.m=m; g=n('ShaderNodeNewGeometry'); v=n('ShaderNodeTexVoronoi',{'Vector':g.outputs['Position'],'Scale':8.0}); bu=n('ShaderNodeBump',{'Height':v.outputs[0],'Strength':.35,'Distance':.03}); n.su('Normal',bu.outputs[0]); d=n('ShaderNodeVectorMath',{0:g.outputs['Position'],1:tuple(v3(*p))},operation='DISTANCE'); no=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':3.0,'Detail':4.0}); k=n('ShaderNodeMath',{0:no.outputs[0],1:.5},operation='MULTIPLY'); a=n('ShaderNodeMath',{0:d.outputs['Value'],1:k.outputs[0]},operation='ADD'); s.R=n('ShaderNodeValue'); s.R.outputs[0].default_value=-1; q=n('ShaderNodeMath',{0:s.R.outputs[0],1:a.outputs[0]},operation='SUBTRACT'); w=n('ShaderNodeMapRange',{'Value':q.outputs[0],'From Min':-.02,'From Max':.06}); mx=n('ShaderNodeMix',{0:w.outputs[0]},data_type='RGBA'); mx.inputs[6].default_value=(*c,1); mx.inputs[7].default_value=(.40,.38,.32,1); n.su('Base Color',mx.outputs[2]); ro=n('ShaderNodeMapRange',{'Value':w.outputs[0],'To Min':.9,'To Max':.25}); n.su('Roughness',ro.outputs[0])
    def metti(s,r): s.R.outputs[0].default_value=(r+2.5)*K if r>0 else -1.
def foglio_a_terra(c,w,h,giro,m,seme=1,nome='carta',y=.46):
    nx,ny=26,20; rg=np.random.default_rng(seme); a,b=rg.uniform(0,6,2); V=[]
    for j in range(ny):
        for i in range(nx): u,v=(i/(nx-1)-.5)*w,(j/(ny-1)-.5)*h; V.append(v3(u,y+.22*math.sin(u*.55+a)*math.cos(v*.45+b)+.12*math.sin(v*1.1+u*.4+a),v))
    o=oggetto('foglio_t',V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],m); o.location=v3(*c); o.rotation_euler=(0,0,math.radians(giro)); o['nome']=nome; return o
def contorno(T,y,c=(0,34),da=-180,a=180,n=60,fuori=60.):
    L=[]
    for g in np.linspace(da,a,n):
        t=math.radians(g); d=(math.sin(t),math.cos(t)); h=T.ray_cast(v3(c[0]+d[0]*fuori,y,c[1]+d[1]*fuori),(v3(-d[0],0,-d[1])-v3(0,0,0)).normalized(),12)[0]
        if h: L.append((h.x/K,y,-h.y/K,g))
    return L

VASO_S=[(31.0,39.4,20.3,14.2),(30.8,38.6,19.4,13.6),(30.1,36.8,17.4,12.7),(28.6,33.6,14.2,11.2),(26.6,30.6,10.4,9.0),(24.4,27.6,6.9,6.6),(22.0,24.6,4.8,5.0),(19.2,21.9,4.3,4.7),(15.6,21.4,4.2,4.7),(12.4,24.0,4.1,4.7),(10.2,26.6,3.7,4.7),(8.0,27.4,3.5,4.6),(6.4,26.0,3.7,4.5),(5.4,24.0,4.1,4.5),(4.0,22.3,4.35,4.5),(1.0,22.0,4.35,4.5)]
def _ritaglio(oggetti,cond):
    fatti={}
    for o in oggetti:
        for sl in o.material_slots:
            m=sl.material
            if m is None: continue
            if m.name not in fatti: q=m.copy(); fatti[m.name]=q; k=N(q); L=k.t.links; v=k.o.inputs[0].links[0].from_socket; g=k('ShaderNodeNewGeometry'); s=k('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); c=cond(k,s); t=k('ShaderNodeBsdfTransparent'); x=k('ShaderNodeMixShader',{0:c}); L.new(v,x.inputs[1]); L.new(t.outputs[0],x.inputs[2]); L.new(x.outputs[0],k.o.inputs[0])
            sl.link='OBJECT'; sl.material=fatti[m.name]
def incavo_lato(O,cy,cz,r,xf,m,nome='vaso',padre=None):
    T=bvh_di(O); n=48; R_=[]; soglia=[99.]
    def cond(k,s):
        a=k('ShaderNodeMath',{0:s.outputs[2],1:cy*K},operation='SUBTRACT'); b=k('ShaderNodeMath',{0:s.outputs[1],1:-cz*K},operation='SUBTRACT'); a2=k('ShaderNodeMath',{0:a.outputs[0],1:a.outputs[0]},operation='MULTIPLY'); b2=k('ShaderNodeMath',{0:b.outputs[0],1:b.outputs[0]},operation='MULTIPLY'); d=k('ShaderNodeMath',{0:a2.outputs[0],1:b2.outputs[0]},operation='ADD'); i=k('ShaderNodeMath',{0:d.outputs[0],1:(r*K)**2},operation='LESS_THAN'); ax=k('ShaderNodeMath',{0:s.outputs[0]},operation='ABSOLUTE'); j=k('ShaderNodeMath',{0:ax.outputs[0],1:soglia[0]*K},operation='GREATER_THAN'); return k('ShaderNodeMath',{0:i.outputs[0],1:j.outputs[0]},operation='MULTIPLY').outputs[0]
    for lato in (1,-1):
        A=[];B=[]; V0=[]
        for i in range(n):
            a=2*math.pi*i/n; y,z=cy+r*math.cos(a),cz+r*math.sin(a); h=T.ray_cast(v3(lato*60,y,z),Vector((-lato,0,0)),20)[0]; xo=abs(h.x/K) if h else xf+.5; V0.append((lato*max(xf+.05,xo),y,z))
        soglia[0]=min(soglia[0],min(abs(p[0]) for p in V0)-1.0); G=[V0,[(lato*(xf+.6+(abs(p[0])-xf-.6)*.25),cy+(p[1]-cy)*.90,cz+(p[2]-cz)*.90) for p in V0],[(lato*(xf+.15),cy+(p[1]-cy)*.74,cz+(p[2]-cz)*.74) for p in V0],[(lato*xf,cy+(p[1]-cy)*.60,cz+(p[2]-cz)*.60) for p in V0]]; V=[tuple(v3(*p)) for g in G for p in g]+[tuple(v3(lato*xf,cy,cz))]; F=[(q*n+i,q*n+(i+1)%n,(q+1)*n+(i+1)%n,(q+1)*n+i) for q in range(3) for i in range(n)]+[(3*n+i,3*n+(i+1)%n,4*n) for i in range(n)]; o=oggetto('nicchia',V,F,m); o['nome']=nome; o.parent=padre; R_.append(o)
    _ritaglio(O,cond); return R_
def buca(oggetti,fori):
    L=[]
    for x,y,r in fori: bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=64,radius1=r*K,radius2=r*K,depth=12); me=bpy.data.meshes.new('foro_b'); bm.to_mesh(me); bm.free(); c=bpy.data.objects.new('foro_b',me); bpy.context.scene.collection.objects.link(c); c.rotation_euler=(math.pi/2,0,0); c.location=v3(x,y,0); c.hide_render=True; L.append(c)
    for o in oggetti:
        if o.type!='MESH': continue
        for c in L: m=o.modifiers.new('buco','BOOLEAN'); m.operation='DIFFERENCE'; m.solver='EXACT'; m.object=c
def giro(P,prof,u,v,gradi,m,mt,nome,n=48):
    o=mezzo_tornio(nome,[(max(.0001,r*K),z*K) for r,z in prof],m,mt,n); o['nome']=nome; o.matrix_world=P.posa(u,v,gradi); return o
ODORI_=[]
class Odore:
    def __init__(s,P,L,n=46,r=(.22,.42),seme=3,largo=.5,colore=(.50,.62,.10),nome='odore',forte=.34):
        m=bpy.data.materials.get('m_'+nome)
        if not m: m=bpy.data.materials.new('m_'+nome); k=N(m); k.n.remove(k.b); e=k('ShaderNodeEmission',{'Color':(*colore,1),'Strength':.85}); t=k('ShaderNodeBsdfTransparent'); lw=k('ShaderNodeLayerWeight',{'Blend':.35}); a=k('ShaderNodeMapRange',{'Value':lw.outputs[1],'From Min':0.,'From Max':1.,'To Min':forte,'To Max':.0}); x=k('ShaderNodeMixShader',{0:a.outputs[0]}); k.t.links.new(t.outputs[0],x.inputs[1]); k.t.links.new(e.outputs[0],x.inputs[2]); k.t.links.new(x.outputs[0],k.o.inputs[0])
        me=bpy.data.meshes.new('sbuffo'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); rg=np.random.default_rng(seme); s.P=P; L=np.array(L,float); s.L=L; s.t=np.r_[0,np.cumsum(np.hypot(*np.diff(L[:,:2],axis=0).T))]; s.O=[]
        for i in range(n): o=bpy.data.objects.new('sbuffo',me); q=rg.uniform(*r); s.O.append((o,q,rg.uniform(0,1),rg.uniform(-1,1),rg.uniform(0,6.28),rg.uniform(.7,1.3))); o['nome']=nome; o.visible_shadow=False; bpy.context.scene.collection.objects.link(o)
        s.largo=largo; s.palline=bool(os.environ.get('PALLINE')); s.tipo=nome if nome in('odore','aria') else 'odore'; s.oggetti=[o for o,*_ in s.O] if s.palline else []; s.palline or [setattr(o,'hide_render',True) for o,*_ in s.O]; ODORI_.append(s)
    def posto(s,v,su=False): i=np.where(s.L[:,1]<=v)[0]; q=np.linspace(0,1,400)*s.t[-1]; V=np.interp(q,s.t,s.L[:,1]); j=np.where(V<=v)[0]; return (float(j[-1] if su else j[0])/399) if len(j) else 1.
    def posa(s,f,giro=90.,fino=1.,forza=1.,riesce=None,tb=0.):
        for o,q,p0,l,a,v in s.O:
            x=(p0+f/giro)%1.; via=False
            if riesce is not None and x>=riesce: via=f-(x-riesce)*giro>tb; blocca=False
            else: blocca=x>fino
            y=max(0,min(x,fino-.004-.03*abs(math.sin(a+f*.05)))) if blocca else x; d=y*s.t[-1]; u,w=np.interp(d,s.t,s.L[:,0]),np.interp(d,s.t,s.L[:,1]); b=np.interp(d,s.t,s.L[:,2]) if s.L.shape[1]>2 else s.largo; k=1.55*q*(1+.25*math.sin(f*.12+a))*min(1,x/.06,(1-x)/.10)*forza; k=k*max(.0,1-(x-fino)/.18) if blocca else k; o.hide_render=bool(k<.02 or via or not s.palline); o['c_e']=int(not(k<.02 or via)); o.location=s.P(u+l*b*math.cos(a+f*.04),w+l*b*math.sin(a+f*.05),-.15+.3*math.sin(a)); o.scale=(k*K,)*3
MURIT={}
class MuroT:
    def __init__(s,P,u0,u1,v0,v1,r=.05,d=.0,nome='muro',luce=.62): P.mosso=True; s.P=P; s.u0,s.v0,s.r,s.d,s.nome,s.luce=u0,v0,r,d,nome,luce; s.w=int((u1-u0)/r); s.h=int((v1-v0)/r); s.A=np.zeros((s.h,s.w,4),np.float32); s.rg=np.random.default_rng(7)
    def _k(s,a,b,c,d): f=lambda x,o,m: int(np.clip(round((x-o)/s.r),0,m)); return f(a,s.u0,s.w),f(b,s.u0,s.w),f(c,s.v0,s.h),f(d,s.v0,s.h)
    def _grana(s,h,w,k,g): n=cv2.resize(s.rg.normal(0,1,(max(2,int(h/g)),max(2,int(w/g)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); return 1+k*n
    def strato(s,u0,u1,v0,v1,c,grana=.05,passo=6):
        a,b,e,f=s._k(u0,u1,v0,v1)
        if b>a and f>e: s.A[e:f,a:b,:3]=np.array(c,np.float32)*s._grana(f-e,b-a,grana,passo)[...,None]*s._grana(f-e,b-a,grana*.8,1.6)[...,None]; s.A[e:f,a:b,3]=1
        return s
    def sassi(s,u0,u1,v0,v1,c,n=None,r=(.12,.55)):
        a,b,e,f=s._k(u0,u1,v0,v1); n=n or int((u1-u0)*(v1-v0)*.9)
        for i in range(n): x,y=s.rg.integers(a,max(a+1,b)),s.rg.integers(e,max(e+1,f)); q=s.rg.uniform(*r)/s.r; kc=s.rg.uniform(.66,1.32); col=[float(v*kc*s.rg.uniform(.95,1.05)) for v in c]; M=s.A[...,:3].copy(order='C') if False else None; T=np.zeros((s.h,s.w),np.uint8) if False else None; cv2.ellipse(s.A,(int(x),int(y)),(int(q),int(q*s.rg.uniform(.6,.95))),float(s.rg.uniform(0,180)),0,360,(*col,1.),-1,cv2.LINE_AA)
        return s
    def mattoni(s,u0,u1,v0,v1,alto=12.,giunto=.9,c=(.50,.19,.09),buchi=2,sfasa=0.):
        s.strato(u0,u1,v0,v1,(.46,.44,.40),.05); v=v0-sfasa
        while v<v1:
            a,b=max(v0,v),min(v1,v+alto)
            if b-a>.2:
                s.strato(u0+.12,u1-.12,a,b,c,.07); L=(u1-u0-.24); n=buchi; m=max(1,int(round(alto/ (L/n)))); hb=(alto)/m
                for i in range(n):
                    for j in range(m): x0,x1=u0+.12+L*i/n+.45,u0+.12+L*(i+1)/n-.45; y0,y1=v+hb*j+.42,v+hb*(j+1)-.42; y0,y1=max(a,y0),min(b,y1); y1>y0 and s.strato(x0,x1,y0,y1,tuple(q*.30 for q in c),.05)
            v+=alto+giunto
        return s
    def togli(s,quadri): m=np.zeros((s.h,s.w),np.uint8); [cv2.fillPoly(m,[np.round(np.c_[(q[:,0]-s.u0)/s.r,(q[:,1]-s.v0)/s.r]*16).astype(np.int32).reshape(-1,1,2)],255,cv2.LINE_AA,4) for q in quadri]; s.A[...,3]*=1-m/255.; return s
    def zone(s,*Z): s.Z=list(Z); return s
    def fine(s):
        im=bpy.data.images.new('muro_t',s.w,s.h,alpha=True,float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(np.clip(s.A,0,1).ravel()); im.update(); im.pack(); m=bpy.data.materials.new('muro_t'); n=N(m); L=n.t.links; n.n.remove(n.b); t=n('ShaderNodeTexImage'); t.image=im; t.extension='CLIP'; e=n('ShaderNodeEmission',{'Color':t.outputs[0],'Strength':s.luce}); tr=n('ShaderNodeBsdfTransparent'); x=n('ShaderNodeMixShader',{0:t.outputs[1]}); L.new(tr.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0]); u0,v0,u1,v1=s.u0,s.v0,s.u0+s.w*s.r,s.v0+s.h*s.r
        d_=s.d+.02; s.o=oggetto('muro_t',[tuple(s.P(*q)) for q in ((u0,v0,d_),(u1,v0,d_),(u1,v1,d_),(u0,v1,d_))],[(0,1,2,3)],m,False); uv=s.o.data.uv_layers.new(name='UV'); [setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,0),(1,0),(1,1),(0,1)))]; s.o['nome']=s.nome; MURIT[s.o.name]=s; return s
def pvc_grigio(): m,_=mat('pp_gr',c=(.46,.48,.50),r=.38); return m,tinta_taglio('pp_gr_t',(.60,.63,.66))
def capelli_(P,c,r,n=26,seme=3,nome='tappo_muro',filo=.007,m=None):
    if m is None: m=bpy.data.materials.get('capelli_b') or mat('capelli_b',c=(.045,.030,.020),r=.30,coat=.4)[0]
    rg=np.random.default_rng(seme); O=[]
    for i in range(n):
        p=rg.normal(0,.55,3); v=rg.normal(0,1,3); L=[]
        for k in range(7): L.append(P(c[0]+p[0]*r[0],c[1]+p[1]*r[1],c[2]+p[2]*r[2])); v=v*.5+rg.normal(0,1,3)-p*.9; v/=np.linalg.norm(v)+1e-6; p=p+v*.62; p/=max(1,np.linalg.norm(p)/1.15)
        o=tubo(curva(L,.03,.35),filo*rg.uniform(.7,1.3),5,m,'capello'); o['nome']=nome; O.append(o)
    return O
def gruppo(O,M=None):
    e=bpy.data.objects.new('gruppo',None); bpy.context.scene.collection.objects.link(e); 
    if M is not None: e.matrix_world=M
    bpy.context.view_layer.update(); I=e.matrix_world.inverted()
    for o in O: o.parent=e; o.matrix_parent_inverse=I
    return e

class Cascata:
    def __init__(s,p,r=.6,y=214,v=(0,-22,0),m=None,nome='acqua',bocca=(1.6,.35),verso=(1,0,0),seme=0,rompe=1.,sparge=5.,n=190,lati=16,gocce=22):
        from functools import partial
        s.p=np.array(p,float); s.v=np.array(v,float); s.r=r; s.y=y; s.n=n; s.l=lati; s.bo=bocca; s.rompe=rompe; s.sparge=sparge; s.seme=seme; a=np.array(verso,float); a/=np.linalg.norm(a); s.a=a; b=np.cross(a,(0,1,0)); s.b=b/np.linalg.norm(b)
        vy=-s.v[1]; h=s.p[1]-y; s.T=(-vy+math.sqrt(vy*vy+2*981*h))/981; s.rg=np.random.default_rng(seme+7); s.fz=s.rg.uniform(0,6.28,24); m=m or acqua(sporca=.05,nome='acqua_v')
        F=[(i*lati+j,(i+1)*lati+j,(i+1)*lati+(j+1)%lati,i*lati+(j+1)%lati) for i in range(n-1) for j in range(lati)]; s.o=oggetto('cascata',[(0,0,0)]*(n*lati),F,m); s.o['nome']=nome; s.G=[]
        for k in range(gocce): g=goccia_mesh(); g.data=g.data.copy(); g.data.materials.clear(); g.data.materials.append(m); g['nome']=nome; s.G.append((g,s.rg.uniform(0,1),s.rg.normal(0,1,3),s.rg.uniform(.10,.26)))
        s.oggetti=[s.o]+[g[0] for g in s.G]; s.posa(0,lambda t:0*t)
    def rumore(s,te,f,k): return (np.sin(te*f*6.283+s.fz[k])+.7*np.sin(te*f*1.7*6.283+s.fz[k+1])+.5*np.sin(te*f*2.9*6.283+s.fz[k+2]))/2.2
    def posa(s,t,portata,durata=3.):
        tau=s.T*np.linspace(0,1,s.n)**1.25; te=t-tau; q=np.clip(np.vectorize(portata,otypes=[float])(te),0,1); vy=-s.v[1]+981*tau; k=np.sqrt(max(30,-s.v[1]+30)/(vy+30)); f0=max(4.,min(14.,(-s.v[1]+40)/(9*s.r)))
        A=s.rompe*(.10+1.05*np.clip(tau/(.30*(.4+s.r)),0,1)**1.4); r=s.r*np.sqrt(q)*k*np.maximum(0,1+A*s.rumore(te,f0,0)); r[q<.015]=0
        e=1+.42*np.sin(te*f0*3.1+s.fz[5]+tau*14)*np.clip(tau/.05,0,1); g=np.clip(tau/.075,0,1); g=g*g*(3-2*g); wa=(1-g)*s.bo[0]*.5*np.sqrt(q)+g*r*e; wb=(1-g)*s.bo[1]*.5*np.sqrt(q)+g*r/e; gi=g*(s.rumore(te,2.3,9)*.8+tau*2.2)
        x=s.p[None,:]+np.outer(tau,s.v)*np.array([1,0,1])+np.array([0,1,0])*(-(-s.v[1]*tau+490.5*tau*tau))[:,None]+np.outer(tau*s.sparge*s.rumore(te,3.1,12),s.a)+np.outer(tau*s.sparge*.7*s.rumore(te,2.6,15),s.b)
        th=np.arange(s.l)*2*math.pi/s.l; c,d=np.cos(th),np.sin(th); U=wa[:,None]*c*np.cos(gi)[:,None]-wb[:,None]*d*np.sin(gi)[:,None]; W=wa[:,None]*c*np.sin(gi)[:,None]+wb[:,None]*d*np.cos(gi)[:,None]; P=x[:,None,:]+U[:,:,None]*s.a+W[:,:,None]*s.b
        P=P.reshape(-1,3); V=np.c_[P[:,0]*K,-P[:,2]*K,P[:,1]*K].astype(np.float32); s.o.data.vertices.foreach_set('co',V.ravel()); s.o.data.update(); s.o.hide_render=bool(r.max()<.01)
        for o,u,w,ra in s.G:
            D=s.T*1.02; te=math.floor((t-u*D)/D)*D+u*D; ta=t-te; q=float(portata(te)); y=s.p[1]-(-s.v[1]*ta+490.5*ta*ta)-w[1]*3*ta; o.hide_render=bool(q<.12 or y<s.y or ta<.05); c=s.p+np.array([0,y-s.p[1],0])+s.a*(w[0]*13*ta)+s.b*(w[2]*11*ta)+np.array([s.v[0],0,s.v[2]])*ta; o.location=v3(*c); z=ra*s.r*1.2*K; o.scale=(z,z,z*(1+.9*min(1,ta/.3)))
