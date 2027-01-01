# IL FILMATO «PULIRE IL SIFONE» CON LE MANI NUOVE (1/1/2027): una ripresa sola, 24 fotogrammi al secondo. Da eseguire dentro l'ambiente di _U4 (lezioni/E04/unico.py): la scena, i pezzi, l'acqua e la telecamera sono quelli di prima.
exec(compile(open('/home/claude/corso/lezioni/E04/mani_mh.py').read(),'mani_mh.py','exec'),globals()); exec(compile(open('/home/claude/corso/lezioni/E13/mani13.py').read(),'mani13.py','exec'),globals())
import gesti13 as G13
from gesti13 import ang_ as _ang13, tempo as _tempo13
POSE13='/home/claude/corso/mani/mh/pose13.npz'
NF13=int(round((TOT_-1+G13.CT-(G13.GUAi-G13.POSi))*2))+1    # quanti fotogrammi ha tutta la ripresa
class Tratti13:                                            # le maniche calcolate a tratti (mani/mh/stoffa13.py): manica13_right_0288.npz … Dove due tratti si sovrappongono si passa dall'uno all'altro piano piano
    def __init__(s,lato): import glob; s.f=sorted(glob.glob(f'/home/claude/corso/lezioni/E13/manica13_{lato}_*.npz')); s.k=[int(x[-8:-4]) for x in s.f]; s.c={}; s.N=[int(np.load(f)['nf']) if 'nf' in np.load(f).files else len(np.load(f)['I']) for f in s.f]
    def _v(s,j,k):
        if j not in s.c: Z=np.load(s.f[j]); [s.c.pop(q) for q in list(s.c)[:-1]]; s.c[j]=(np.cumsum(Z['I'].astype(np.int64),axis=0)%65536).astype(np.uint16),{q:Z[q] for q in ('mi','ma','F','rip','n','nt')}
        I,Z=s.c[j]; return I[k-s.k[j]]/65535.*(Z['ma']-Z['mi'])+Z['mi'],Z
    def dai(s,k,W):
        L=[j for j,a in enumerate(s.k) if a<=k<a+s.N[j]]
        if not L: return None
        V,Z=s._v(L[-1],k)
        if len(L)>1:
            a=s.k[L[-1]]; b=s.k[L[-2]]+s.N[L[-2]]; e=min(1.,max(0.,(k-a-10)/max(1.,b-a-11))); e=e*e*(3-2*e); V=V*e+s._v(L[-2],k)[0]*(1-e)      # i primi 10 fotogrammi la stoffa nuova si assesta
        return V+np.asarray(W),Z['F'],Z['rip'],int(Z['n']),int(Z['nt'])
class AcquaQ(FX.AcquaF):                                    # l'acqua a 24 fotogrammi al secondo, schiacciata (acqua/flussi/*q)
    def posa(s,k):
        q=FX.D+f'{s.n}/p{int(k):04d}.npz'; o=s.o
        if not os.path.exists(q): o.hide_render=True; return
        d=np.load(q); dF=d['dF'].astype(np.int64); o.hide_render=len(dF)==0
        if not len(dF): return
        V=(d['Q'].astype(float)/65535*(d['ma']-d['mi'])+d['mi']).astype(np.float32); F=dF.copy(); F[:,0]=np.cumsum(dF[:,0]); F[:,1]+=F[:,0]; F[:,2]+=F[:,0]; F=F.astype(np.int32); me=bpy.data.meshes.new('acqua_f'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); v=o.data; me.materials.append(v.materials[0]); o.data=me
        if v.users==0: bpy.data.meshes.remove(v)
def e13_mh():
    S=sotto_v4(bac=BAC,sporco=True); anta(S); cam_bac(); bpy.context.view_layer.update(); mel=melma_u(); w=AcquaQ('unico1hq',acqua_grigia()); w.o['nome']='acqua_bacinella'; pul=velo_u(S.bic); cm_=carta_mano(); RCM=np.array([v.co[:] for v in cm_.data.vertices]); fg=foglio_u(); chi=chiari_u(S); w2=AcquaQ('unico2hq',acqua(sporca=float(os.environ.get('SP2','.62')),nome='acqua_p',tinta=eval(os.environ.get('TI2','(.10,.36,.60)')))); w2.o['nome']='acqua'; WB=w.o.matrix_world.copy(); NA=2*N0A_-1; NB=2*N0P_-1
    def calma(u):
        if not hasattr(calma,'V'):
            from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
            w.posa(NA-1); me=w.o.data; V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); F=np.empty(len(me.polygons)*3,int); me.polygons.foreach_get('vertices',F); F=F.reshape(-1,3); N=len(V); k,l=cc(coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),(N,N)),directed=False); b=np.bincount(l).argmax(); F=F[l[F[:,0]]==b]; a=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); nz=np.zeros(N); [np.add.at(nz,F[:,i],a[:,2]/(np.linalg.norm(a,axis=1)+1e-12)) for i in range(3)]; ct=np.bincount(F.ravel(),minlength=N); nz/=np.maximum(1,ct); su=ct>0; z=np.median(V[su&(nz>.8),2]); calma.V,calma.F,calma.z=V,F,z; calma.p=np.where(su&(V[:,2]>z-.07),1.,0.); m2=bpy.data.meshes.new('acqua_ferma'); m2.from_pydata([(0,0,0)]*N,[],F.tolist()); m2.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); m2.materials.append(me.materials[0]); calma.m=m2
        V=calma.V.copy(); V[:,2]+=(calma.z-V[:,2])*calma.p*liscio(u); calma.m.vertices.foreach_set('co',V.astype(np.float32).ravel()); calma.m.update(); w.o.data=calma.m; w.o.hide_render=False
    A_,sc=attrezzo('scovolino'); bacO=[o for o in bpy.data.objects if o.get('nome')=='bacinella']; B0=[o.matrix_world.copy() for o in bacO]; M_=G13.PresaG(1); M_.prepara(); G=G13.Gesti13(M_); PO=np.load(POSE13); H=[ManoPezzo('right'),ManoPezzo('left')]; ST=[Tratti13(l) for l in ('right','left')]; NT=len(PO['t'])
    def mano(h,k):
        if k>=NT: H[h].togli(); return
        t=k/2.; R,W=PO['R'][h][k],PO['W'][h][k]; v=PO['v'][h][k]; che,sdf=G.che(('right','left')[h],t); q=dict(R=R,W=W,p=_ang13(v,PO['po'][h][k]),E=PO['E'][h][k],Sp=PO['Sp'][h][k]); m=None
        if os.environ.get('SENZA_MANICA'): m=False
        else: m=ST[h].dai(k,W)
        H[h].metti(q,sdf,m); P=np.c_[H[h].P2[::5,0],-H[h].P2[::5,2],H[h].P2[::5,1]]*.1; cv=bpy.context.scene.camera; Mi=np.array(cv.matrix_world.inverted()); Q_=P@Mi[:3,:3].T+Mi[:3,3]; f_=cv.data.lens/18.; de=-Q_[:,2]; dentro=((de>.1)&(np.abs(Q_[:,0]/de*f_)<1.03)&(np.abs(Q_[:,1]/de*f_*16/9)<1.03)).any()
        if not dentro: H[h].togli()                        # la mano è fuori dal quadro: il suo braccio non si mostra
        if os.environ.get('MISURE'): print('MANO',k,('destra','sinistra')[h],che,H[h].mis if sdf else '','polso',np.round(PO['po'][h][k]).tolist(),flush=True)
    def anim(k):
        k=int(round(k)); t=k/2.; i,j=_tempo13(t); i=float(i); j=None if j is None else float(j); g,I,_,_=G13.cop(i); S.bic.matrix_world=inB(I)@Matrix.Rotation(-2*math.pi*g,4,'Z')@T4; q=G13.bacinella(i); [setattr(o,'matrix_world',Matrix.Translation((0,-q*.1,0) if i>BAC0_-1 else (0,-9.,-3.))@M) for o,M in zip(bacO,B0)]; sc.matrix_world=cmM(G13.scov(i)@np.diag([1.,G13.CORTO,1.,1.])); pul(fra1(i,PUL_+8,FPU_-6))
        kw=int(round((i-I0A_)*2)); setattr(w.o,'hide_render',True) if kw<0 else w.posa(kw) if kw<NA-1 else calma((kw-NA+1)/44.); w.o.matrix_world=Matrix.Translation((0,-q*.1,0) if i>VB2_ else (0,0,0))@WB
        c_=G.carta_dove(t); cm_.hide_render=c_ is None
        if c_ is not None:                                # la carta si chiude attorno al pezzo quando la mano è arrivata, e si riapre prima di andare via: così non attraversa niente
            av=.56+.44*(min(passo_u(j,G13.C2-3.,G13.C2+.5),1-passo_u(j,G13.C5-.2,G13.C5+2.8)) if j is not None else min(passo_u(i,G13.CA2-3.,G13.CA2+.5),1-passo_u(i,G13.CA3-.2,G13.CA3+2.8)))
            Q_=RCM.copy(); q_=np.hypot(Q_[:,0],Q_[:,2]); th_=np.arctan2(Q_[:,2],Q_[:,0])*av; Q_[:,0]=q_*np.cos(th_); Q_[:,2]=q_*np.sin(th_); z_=(c_[1]-.10+q_-4.56)/q_ if j is not None else np.ones(len(q_)); Q_[:,0]*=z_; Q_[:,2]*=z_; Q_[:,1]*=.86 if j is not None else 1.; cm_.data.vertices.foreach_set('co',Q_.astype(np.float32).ravel()); cm_.data.update(); cm_.matrix_world=cmM(c_[0])
        carta_mano.macchia((.55*passo_u(j,C2_+4,C3_)+.45*passo_u(j,C4_+2,C5_-4)) if j is not None else .30*passo_u(i,CA2_+6,CA3_-4))
        mel(1. if t<=G13.POSi else (1-.55*passo_u(j,C2_+4,C3_)-.45*passo_u(j,C4_+2,C5_-4) if j<C5_-3 else 0.) if j is not None else 0.)
        fg.hide_render=bool(i<FO0_-2); u=1-passo_u(i,FO0_,FO1_); fg.matrix_world=cmM(mat4(np.eye(3),(1.5+3.*u,-72.55,1.5+50.*u))); chi(passo_u(i,TR0_,TR1_)); k2=int(round((i-AP0_)*2)); w2.posa(min(max(0,k2),NB-1)) if i>=TR0_-1 and os.environ.get('ACQUA2') else setattr(w2.o,'hide_render',True); bpy.context.view_layer.update(); mano(0,k); mano(1,k)
    anim.G=G; return dict(n=NF13,anim=anim,camp=8)
R['e13_mh']=e13_mh
