

import sys,os,math,time,numpy as np,pysplashsurf as ps
from scipy.spatial import cKDTree
from scene import S,PASSO,LIV,ZF,APP_Z
D='/home/claude/corso/acqua/'; HW,HD,RA,PIANO,Z1,ZB,SC,ZC=1.70,2.02,.74,.034,-1.366,-1.806,1.1,.409
def rientra(z):
    h=np.clip(PIANO-z,0,None); a=.09*np.sqrt(np.clip(1-(1-np.clip(h,0,.09)/.09)**2,0,1)); b=.09+.055*(h-.09)/1.31; s=np.clip((Z1-z)/.44,0,1); c=.145+.44*(1-np.sqrt(np.clip(1-s*s,0,1))); return np.where(h<.09,a,np.where(z>=Z1,b,c))
def parete(p):
    d=rientra(np.maximum(p[:,2],ZB)); r=np.maximum(.30,RA-.75*d); ax=np.abs(p[:,0])-(HW-d-r); ay=np.abs(p[:,1])-(HD-d-r); return np.where((ax>0)&(ay>0),r-np.hypot(np.maximum(ax,0),np.maximum(ay,0)),r-np.maximum(ax,ay))
def fondo(p):
    ro=np.hypot(p[:,0],p[:,1])+1e-6; c,s=np.abs(p[:,0])/ro,np.abs(p[:,1])/ro; e=np.minimum(1.115/np.maximum(c,1e-4),1.435/np.maximum(s,1e-4)); t=np.clip((e-ro)/np.maximum(e-.60,1e-3),0,1); z=np.where(ro<.555,ZF,np.where(ro<.60,-1.861-.055*(.60-ro)/.045,ZB-.055*t)); R=np.where(p[:,2]>ZF-.10,.435,np.where(p[:,2]>ZF-.42,.415,.30)); return np.where((ro<.44)|(p[:,2]<ZF-.02),R-ro,p[:,2]-z)
def raggio(z):
    s=np.clip((z-.055)/(ZC-.055),0,1); return np.where(z<.014,.579+.021*z/.014,np.where(z<.036,.600-.011*(z-.014)/.022,np.where(z<.055,.589-.036*(z-.036)/.019,np.where(z<ZC,.180+.373*np.sqrt(1-s*s)**.974,np.where(z<.759,.171-.028*(z-ZC)/.35,.125-.013*(z-.70)/2.535)))))
def ventosa(p,P):
    x,y,z,inc,g=P; a=(p-np.array([x,y,z]))/SC; C,Se=math.cos(inc),math.sin(inc); l=np.c_[a[:,0]*C-a[:,2]*Se,a[:,1],a[:,0]*Se+a[:,2]*C]; s=1-.55*g if g>=0 else 1-.12*g; zm=np.where(l[:,2]<ZC*s,l[:,2]/s,l[:,2]+ZC*(1-s)); d=np.hypot(l[:,0],l[:,1])+1e-6; R=raggio(np.clip(zm,0,3.2))*(1+.13*max(0,g)*np.where(zm<ZC*.92,np.sin(np.pi*np.clip(zm/(ZC*.92),0,1)),0)); e=(d-R)*SC; e=np.where(l[:,2]<0,np.hypot(np.maximum(0,d-.6),l[:,2])*SC,e); e=np.where(l[:,2]>3.235,9,e); return e,l,d
def leggi(q): return (np.fromfile(q,np.uint16).reshape(-1,3).astype(np.float32)*(4.6/65535)+np.array([-1.85,-2.20,-2.70],np.float32)) if not os.path.exists(os.path.dirname(q)+'/float') else np.fromfile(q,np.float32).reshape(-1,3)
def pelle(Q,P,liscia=34):
    if len(Q)<400: return np.zeros((0,3),np.float32),np.zeros((0,3),np.int32)
    lo=Q[:,:2].min(0); ij=((Q[:,:2]-lo)/.08).astype(int); nx=ij[:,0].max()+1; k=ij[:,0]+nx*ij[:,1]; mx=np.full(k.max()+1,-9.); np.maximum.at(mx,k,Q[:,2]); M=mx.reshape(-1,nx) if len(mx)%nx==0 else np.pad(mx,(0,nx-len(mx)%nx),constant_values=-9).reshape(-1,nx)
    from scipy.ndimage import minimum_filter; A=np.where(M<-8,9,M); A=minimum_filter(A,5,mode='nearest').ravel(); q=Q[Q[:,2]>A[k]-.34].astype(np.float64)
    r=ps.reconstruction_pipeline(q,particle_radius=.0155,rest_density=1000,smoothing_length=2.4,cube_size=1.15,iso_surface_threshold=.55,mesh_cleanup=True,mesh_smoothing_iters=liscia,mesh_smoothing_weights=True,compute_normals=False,output_mesh_smoothing_weights=False); m=r[0]; m=getattr(m,'mesh',m); V=np.asarray(m.vertices,np.float64); F=np.asarray(m.triangles,np.int64)
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; n=np.cross(b-a,c-a); n/=np.linalg.norm(n,axis=1)[:,None]+1e-12; ce=(a+b+c)/3; o=ce+.055*n; ix=np.clip(((ce[:,:2]-lo)/.08).astype(int),0,[nx-1,M.shape[0]-1]); sotto=(n[:,2]<-.2)&(ce[:,2]<A[ix[:,0]+nx*ix[:,1]]-.24)
    via=(parete(o)<.012)|(fondo(o)<.012)|sotto
    if P is not None: ev,l,d=ventosa(o,P); via|=(ev<.012)&(l[:,2]>-.05)
    F=F[~via]; n=n[~via]

    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; N=len(V); g=coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(N,N)); _,co=connected_components(g,directed=False); cf=np.bincount(co[F[:,0]],minlength=co.max()+1); F_=cf[co[F[:,0]]]>60; F=F[F_]; n=n[F_]
    us=np.unique(F); mp=-np.ones(N,np.int64); mp[us]=np.arange(len(us)); V=V[us]; F=mp[F]; N=len(V)
    e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); u,ct=np.unique(e[:,0]*N+e[:,1],return_counts=True); u=u[ct==1]; bo=np.zeros(N,bool); bo[u//N]=1; bo[u%N]=1
    nz=np.zeros(N); w=np.zeros(N)
    for j in range(3): np.add.at(nz,F[:,j],n[:,2]); np.add.at(w,F[:,j],1)
    nz/=w; ss=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1)); dw=parete(V); dv=np.full(N,9.) if P is None else ventosa(V,P)[0]; dm=np.minimum(dw,dv); buoni=(dm>.085)&(nz>.5)
    vic=dm<.09
    if buoni.sum()>50 and vic.any():
        T=cKDTree(V[buoni,:2]); dd,jj=T.query(V[vic,:2],k=10); zz=V[buoni,2][jj]; pe=1/(dd+.02)**2; zt=(zz*pe).sum(1)/pe.sum(1); sp=np.ptp(zz,axis=1); ok=(dd[:,0]<.14)&(np.abs(zt-V[vic,2])<.12)&(sp<.12); iv=np.where(vic)[0][ok]; zt=zt[ok]; q=ss(dm[iv]/.09); V[iv,2]=zt*(1-q)+V[iv,2]*q

        s=np.where(bo[iv],dw[iv]+.012,.040*(1-ss(dw[iv]/.09))); k=dw[iv]<.09; i2=iv[k]; s=s[k]; h=1e-3; gx=(parete(V[i2]+[h,0,0])-parete(V[i2]))/h; gy=(parete(V[i2]+[0,h,0])-parete(V[i2]))/h; g_=np.hypot(gx,gy)+1e-9; V[i2,0]-=s*gx/g_; V[i2,1]-=s*gy/g_; V[i2,2]+=.020*np.exp(-np.maximum(0,parete(V[i2]))/.028)
        if P is not None:
            k=dv[iv]<.09; i2=iv[k]; s=np.where(bo[i2],dv[i2]+.012,.040*(1-ss(dv[i2]/.09))); f=lambda v:ventosa(v,P)[0]; gx=(f(V[i2]+[h,0,0])-f(V[i2]))/h; gy=(f(V[i2]+[0,h,0])-f(V[i2]))/h; g_=np.hypot(gx,gy)+1e-9; o2=g_>.3; V[i2[o2],0]-=(s*gx/g_)[o2]; V[i2[o2],1]-=(s*gy/g_)[o2]; V[i2[o2],2]+=.014*np.exp(-np.maximum(0,f(V[i2[o2]]))/.028)
    return V.astype(np.float32),F.astype(np.int32)
if __name__=='__main__':
    nome=sys.argv[1]; d=S[nome]; pr=d.get('prima',0); n=d['n']; fs=range(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else range(n); os.makedirs(D+f'pelle/{nome}',exist_ok=True); t=time.time()
    for f in fs:
        q=D+f'part/{nome}/{(f+pr)*2:04d}.bin'
        while not os.path.exists(q) or not (os.path.exists(D+f'part/{nome}/{(f+pr)*2+1:04d}.bin') or f==n-1): time.sleep(1)
        Q=leggi(q); V,F=pelle(Q,None if d.get('senza') else d['p'](f*PASSO)); np.savez(D+f'pelle/{nome}/{f:04d}.npz',V=V,F=F); print(nome,f,len(V),len(F),round(time.time()-t,1),flush=True)
