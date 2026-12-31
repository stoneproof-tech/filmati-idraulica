

import os,sys,math,time,json,struct,subprocess,numpy as np
D='/home/claude/corso/acqua/flussi/'; ESE='/home/claude/corso/acqua/flusso2'
def _maglia(o,mondo,chiuso=True):
    import bpy,bmesh; dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e); bm=bmesh.new(); bm.from_mesh(me)
    if chiuso: bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    bm.verts.index_update(); M=np.array(o.matrix_world) if mondo else np.eye(4); V=np.array([v.co[:] for v in bm.verts]).reshape(-1,3); V=V@M[:3,:3].T+M[:3,3]; F=[[v.index for v in f.verts] for f in bm.faces]; bm.free(); bpy.data.meshes.remove(me)
    if chiuso and np.linalg.det(M[:3,:3])<0: F=[f[::-1] for f in F]
    if chiuso:
        from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; A=np.array([(f[0],f[i]) for f in F for i in range(1,len(f))]); k,L=connected_components(coo_matrix((np.ones(len(A)),(A[:,0],A[:,1])),shape=(len(V),len(V))),directed=False); vo=np.zeros(k); c0=V.mean(0)
        T=np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]); q=np.einsum('ij,ij->i',V[T[:,0]]-c0,np.cross(V[T[:,1]]-c0,V[T[:,2]]-c0)); np.add.at(vo,L[T[:,0]],q); F=[f[::-1] if vo[L[f[0]]]<0 else f for f in F]
    return V,[tuple(f) for f in F]
def distanze(V,F,O,dim,h,dentro=None,banda=3.2,inverti=False):
    from mathutils.bvhtree import BVHTree; from mathutils import Vector; from scipy.ndimage import distance_transform_edt
    T=BVHTree.FromPolygons([tuple(v) for v in V],F,all_triangles=False,epsilon=0.0); X,Y,Z=dim; R=banda*h; sg=1.0
    if dentro is not None: l,n,i,d=T.find_nearest(Vector(dentro)); sg=1.0 if n.dot(Vector(dentro)-l)>0 else -1.0
    if inverti: sg=-sg
    S=np.full((Z,Y,X),np.nan,np.float32); q=4; lo,hi=V.min(0)-R-h,V.max(0)+R+h; ce=lambda i,k: O[k]+(i+.5)*h
    rx=[range(max(0,int((lo[k]-O[k])/h)//q),min(dim[k],int((hi[k]-O[k])/h)+2+q)//q+1) for k in range(3)]; RR=R+q*h*.9
    for c in rx[2]:
        for b in rx[1]:
            for a in rx[0]:
                p=Vector((O[0]+(a+.5)*q*h,O[1]+(b+.5)*q*h,O[2]+(c+.5)*q*h))
                if T.find_nearest(p,RR)[0] is None: continue
                for e in range(c*q,min(Z,c*q+q)):
                    for g in range(b*q,min(Y,b*q+q)):
                        for f in range(a*q,min(X,a*q+q)):
                            p=Vector((ce(f,0),ce(g,1),ce(e,2))); l,n,i,d=T.find_nearest(p,R)
                            if l is not None: S[e,g,f]=sg*(d if n.dot(p-l)>=0 else -d)
    m=np.isnan(S)
    if m.all(): return np.full((Z,Y,X),9.,np.float32)
    if dentro is None:
        from scipy.ndimage import label; g=m|(np.abs(np.nan_to_num(S))>.9*h); L_,nl=label(g); q=np.bincount(L_[g&~m],weights=np.sign(S[g&~m]),minlength=nl+1); s_=np.where(q>=0,1.,-1.); k_=g&~m; S[k_]=np.abs(S[k_])*s_[L_[k_]]
    if m.any(): di,ix=distance_transform_edt(m,return_indices=True); s=np.sign(S[tuple(ix)]); s[s==0]=1; s=s if dentro is not None else np.where(g,s_[L_],s); S=np.where(m,s*(di*h+R),S).astype(np.float32)
    return S
class Flusso:
    def __init__(s,nome,da,a,dx=.04,passi=100,assesta=8,ss=4,flip=.88,ogni=1.0,g=(0,0,-98.1),nmax=1500000,vel=False,ade=0.):
        s.n=nome; s.dx=dx; s.O=np.array(da,float); s.dim=[int(math.ceil((b-c)/dx)) for b,c in zip(a,da)]; s.sd=np.full((s.dim[2],s.dim[1],s.dim[0]),9.,np.float32); s.C=[]; s.S=[]; s.K=[]; s.P=np.zeros((0,3)); s.passi=passi; s.ass=assesta; s.ss=ss; s.flip=flip; s.ogni=ogni; s.g=g; s.nmax=nmax; s.vel=vel; s.ade=ade; s.W=[]; s.t=time.time()
    def solido(s,*O,spess=0.,inverti=False):
        for o in O: V,F=_maglia(o,True); s.sd=np.minimum(s.sd,distanze(V,F,s.O,s.dim,s.dx,inverti=inverti)-spess)
        return s
    def foglio(s,o,dentro,spess=0.): V,F=_maglia(o,True,False); s.sd=np.minimum(s.sd,distanze(V,F,s.O,s.dim,s.dx,dentro)-spess); return s
    def forma(s,f,spess=0.):
        X,Y,Z=s.dim; P=np.stack(np.meshgrid(*[s.O[k]+(np.arange(s.dim[k])+.5)*s.dx for k in range(3)],indexing='ij'),-1).transpose(2,1,0,3).reshape(-1,3); s.sd=np.minimum(s.sd,(f(P)-spess).reshape(Z,Y,X).astype(np.float32)); return s
    def corpo(s,o,pose,spess=0.,h=None,dentro=None):
        h=h or s.dx*.8; L=o if isinstance(o,list) else [o]; tot=None; M=[(_maglia(q,False) if not isinstance(q,tuple) else q) for q in L]; A=np.concatenate([m[0] for m in M]); lo=A.min(0)-3.5*h-spess; dim=[int(math.ceil(v)) for v in (A.max(0)+3.5*h+spess-lo)/h]
        for V,F in M: q=distanze(V,F,lo,dim,h,dentro)-spess; tot=q if tot is None else np.minimum(tot,q)
        s.C.append(dict(h=h,o=lo,dim=dim,s=tot,P=np.array([np.array(pose(k))[:3].ravel() for k in range(s.passi)],np.float32))); return s
    def fonte(s,p,r,v,da=0,a=1e9,apre=4,agita=.0): s.S.append((*p,r,*v,da,a,apre,agita)); return s
    def buco(s,a,b,da=-1e9,fino=1e9): s.K.append((*a,*b,da,fino)); return s
    def freno(s,a,b,k,da=-1e9,fino=1e9): s.W.append((1,(*a,*b,k,da,fino))); return s
    def giro(s,x,y,r,z0,z1,k,da=-1e9,fino=1e9): s.W.append((2,(x,y,r,z0,z1,k,da,fino))); return s
    def bolle(s,x,y,r,z0,z1,k,da=-1e9,fino=1e9): s.W.append((3,(x,y,r,z0,z1,k,da,fino))); return s
    def d(s,P):
        from scipy.ndimage import map_coordinates; q=(np.asarray(P,float)-s.O)/s.dx-.5; return map_coordinates(s.sd,[q[:,2],q[:,1],q[:,0]],order=1,mode='nearest')
    def riempi(s,a,b,dove=None,k=0):
        h=s.dx/2; G=np.stack(np.meshgrid(*[np.arange(a[i]+h/2,b[i],h) for i in range(3)],indexing='ij'),-1).reshape(-1,3); G+=np.random.default_rng(1).uniform(-.12,.12,G.shape)*h; m=s.d(G)>.12*s.dx
        for c in s.C: m&=dist_corpo(c,G,0)>.12*s.dx
        if dove is not None: m&=dove(G)
        s.P=np.r_[s.P,G[m]]; return s
    def lancia(s,fili=int(os.environ.get('FILI','1'))):
        q=D+s.n+'/'; os.makedirs(q,exist_ok=True); [os.remove(q+f) for f in os.listdir(q) if f.endswith(('.bin','.vel'))]; s.salva()
        with open(D+s.n+'.scena','wb') as f:
            f.write(struct.pack('<14i',1,*s.dim,s.passi,s.ass,s.ss,len(s.C),len(s.S),len(s.K),len(s.P),s.nmax,1 if s.vel else 0,len(s.W))); f.write(struct.pack('<10f',s.dx,*s.O,*s.g,s.flip,s.ogni,s.ade)); f.write(s.sd.tobytes())
            for c in s.C: f.write(struct.pack('<3i4f',*c['dim'],c['h'],*c['o'])); f.write(c['s'].astype(np.float32).tobytes()); f.write(c['P'].tobytes())
            for r in s.S: f.write(struct.pack('<11f',*map(float,(*r[:3],r[3],*r[4:7],r[7],min(r[8],1e8),r[9],r[10]))))
            for r in s.K: f.write(struct.pack('<8f',*[float(max(-1e8,min(1e8,v))) for v in r]))
            for ty,w_ in s.W: f.write(struct.pack('<12f',ty,*[float(max(-1e8,min(1e8,v))) for v in list(w_)+[0]*(11-len(w_))]))
            f.write(s.P.astype(np.float32).tobytes())
        print(s.n,'forme pronte in',round(time.time()-s.t,1),'s; griglia',s.dim,'particelle',len(s.P),flush=True); t=time.time(); subprocess.run([ESE,D+s.n+'.scena',q[:-1]],check=True,env={**os.environ,'OMP_NUM_THREADS':str(fili)}); print(s.n,'acqua in',round(time.time()-t),'s',flush=True); return s
    def salva(s): np.savez(D+s.n+'.npz',O=s.O,dx=s.dx,sd=s.sd,passi=s.passi,nc=len(s.C),**{f'c{i}_{k}':c[k] for i,c in enumerate(s.C) for k in('h','o','s','P')})
def dist_corpo(c,P,k):
    from scipy.ndimage import map_coordinates; M=np.asarray(c['P'][k]).reshape(3,4).astype(float); A=M[:,:3]; sc=math.sqrt((A[:,0]**2).sum()); q=((np.asarray(P,float)-M[:,3])@A/sc**2-c['o'])/c['h']-.5; return sc*map_coordinates(c['s'],[q[:,2],q[:,1],q[:,0]],order=1,mode='constant',cval=9.)
class Solidi:
    def __init__(s,nome): Z=np.load(D+nome+'.npz'); s.O=Z['O']; s.dx=float(Z['dx']); s.sd=Z['sd']; s.passi=int(Z['passi']); s.C=[{k:Z[f'c{i}_{k}'] for k in('h','o','s','P')} for i in range(int(Z['nc']))]; [c.__setitem__('h',float(c['h'])) for c in s.C]
    def __call__(s,P,k): d=Flusso.d(s,P); return np.min([d]+[dist_corpo(c,P,k) for c in s.C],0) if s.C else d
def pelle(Q,sol,k,liscia=22,bordo=True,taglio=None):
    import pysplashsurf as ps; dx=sol.dx; r_=.31*dx
    if len(Q)<30: return np.zeros((0,3),np.float32),np.zeros((0,3),np.int32)
    k_=np.floor((Q-Q.min(0))/(.5*dx)).astype(np.int64); k_=k_[:,0]+4096*(k_[:,1]+4096*k_[:,2]); so=np.argsort(k_,kind='stable'); ks=k_[so]; tieni_=np.ones(len(ks),bool); tieni_[2:]=ks[2:]!=ks[:-2]; Q=Q[so[tieni_]]
    r=ps.reconstruction_pipeline(Q.astype(np.float64),particle_radius=r_,rest_density=1000,smoothing_length=2.4,cube_size=1.15,iso_surface_threshold=.55,mesh_cleanup=True,mesh_smoothing_iters=liscia,mesh_smoothing_weights=True,compute_normals=False,output_mesh_smoothing_weights=False); m=r[0]; m=getattr(m,'mesh',m); V=np.asarray(m.vertices,np.float64); F=np.asarray(m.triangles,np.int64)
    if len(F)==0: return V.astype(np.float32),F.astype(np.int32)
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; n=np.cross(b-a,c-a); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; ce=(a+b+c)/3; F=F[sol(ce+1.05*dx*n,k)>.22*dx]
    if len(F)==0: return np.zeros((0,3),np.float32),np.zeros((0,3),np.int32)
    us=np.unique(F); mp=-np.ones(len(V),np.int64); mp[us]=np.arange(len(us)); V=V[us]; F=mp[F]; N=len(V)
    if bordo:
        e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); u,ct=np.unique(e[:,0]*N+e[:,1],return_counts=True); u=u[ct==1]; bo=np.zeros(N,bool); bo[u//N]=1; bo[u%N]=1; d=sol(V,k); v=np.where(d<1.7*dx)[0]
        if len(v):
            h=.25*dx; P=V[v]; g=np.stack([sol(P+np.eye(3)[i]*h,k)-sol(P-np.eye(3)[i]*h,k) for i in range(3)],1); g/=np.linalg.norm(g,axis=1)[:,None]+1e-9; t=np.clip(d[v]/(1.7*dx),0,1); s=np.where(bo[v],d[v]+.25*dx,.7*dx*(1-t*t*(3-2*t))); V[v]=P-g*s[:,None]
    return V.astype(np.float32),F.astype(np.int32)
def pelli(nome,da=0,a=None,ogni=2,liscia=22,tieni=False):
    sol=Solidi(nome); q=D+nome+'/'; n=(sol.passi-1)//ogni+1 if a is None else a; t=time.time()
    for f in range(da,n): V,F=pelle(np.fromfile(q+f'{f*ogni:04d}.bin',np.float32).reshape(-1,3),sol,f*ogni,liscia); np.savez(q+f'p{f:04d}.npz',V=V,F=F)
    print(nome,'pelli',n-da,'in',round(time.time()-t),'s; triangoli',len(F),flush=True)
    if not tieni: [os.remove(q+f) for f in os.listdir(q) if f.endswith('.bin')]
class AcquaF:
    def __init__(s,nome,mat):
        import bpy; s.n=nome; me=bpy.data.meshes.new('acqua_f'); me.from_pydata([(0,0,-90),(.01,0,-90),(0,.01,-90)],[],[(0,1,2)]); me.materials.append(mat); s.o=bpy.data.objects.new('acqua_f',me); s.o['nome']='acqua'; bpy.context.scene.collection.objects.link(s.o)
    def posa(s,k):
        import bpy; q=D+f'{s.n}/p{int(k):04d}.npz'; o=s.o
        if not os.path.exists(q): o.hide_render=True; return
        d=np.load(q); V,F=d['V'],d['F']; o.hide_render=len(F)==0
        if len(F)==0: return
        me=bpy.data.meshes.new('acqua_f'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); v=o.data; me.materials.append(v.materials[0]); o.data=me; bpy.data.meshes.remove(v)
if __name__=='__main__' and sys.argv[1]=='pelli': [pelli(n) for n in sys.argv[2:]]
