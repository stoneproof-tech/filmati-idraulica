
import sys,os,time,numpy as np,pysplashsurf as ps
D='/home/claude/corso/acqua/'
def pelle(P):
    m=P[:,1]<.09; Q=np.r_[P,P[m]*[1,-1,1]].astype(np.float64); r=ps.reconstruction_pipeline(Q,particle_radius=.0100,rest_density=1000,smoothing_length=2.4,cube_size=1.25,iso_surface_threshold=.55,mesh_cleanup=True,mesh_smoothing_iters=22,mesh_smoothing_weights=True,compute_normals=False,output_mesh_smoothing_weights=False); m=r[0]; m=getattr(m,'mesh',m); V=np.asarray(m.vertices,np.float64); F=np.asarray(m.triangles,np.int64)

    y0=.0; s=V[:,1]>=y0; k=s[F].sum(1); G=F[k==3]; C=F[k>0]; C=C[s[C].sum(1)<3]; N=len(V); ed={}; NV=[]; T=[]; seg=[]
    def pt(a,b):
        q=(a,b) if a<b else (b,a)
        if q not in ed: t=(y0-V[a,1])/(V[b,1]-V[a,1]); ed[q]=N+len(NV); NV.append(V[a]+(V[b]-V[a])*t)
        return ed[q]
    for a,b,c in C.tolist():
        while not (s[a] and not s[c]): a,b,c=b,c,a
        if s[b]: p,q=pt(b,c),pt(c,a); T+=[(a,b,p),(a,p,q)]; seg.append((p,q))
        else: p,q=pt(a,b),pt(c,a); T.append((a,p,q)); seg.append((p,q))
    V=np.r_[V,np.array(NV).reshape(-1,3)]; F=np.r_[G,np.array(T,np.int64).reshape(-1,3)]; S=np.array(seg,np.int64).reshape(-1,2)
    us=np.unique(F); mp=-np.ones(len(V),np.int64); mp[us]=np.arange(len(us)); return V[us].astype(np.float32),mp[F].astype(np.int32),mp[S].astype(np.int32)
if __name__=='__main__':
    fs=range(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else range(101); os.makedirs(D+'pelle/sez',exist_ok=True); t=time.time()
    for f in fs:
        q=D+f'part/sez/{2*f:04d}.bin'
        while not os.path.exists(q) or not (os.path.exists(D+f'part/sez/{2*f+1:04d}.bin') or f==100): time.sleep(1)
        V,F,S=pelle(np.fromfile(q,np.float32).reshape(-1,3)); np.savez(D+f'pelle/sez/{f:04d}.npz',V=V,F=F,S=S); print('sez',f,len(V),len(F),len(S),round(time.time()-t,1),flush=True)
