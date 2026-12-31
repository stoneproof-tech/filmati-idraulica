
import flusso as FX
def giu_piano(o): bpy.context.view_layer.update(); return o
def acqua_grigia(nome='acqua_g',sporca=float(os.environ.get('SPO','.62'))): return acqua(sporca=sporca,nome=nome,tinta=(.40,.36,.24))
def acqua_svita():
    S=sotto_n(bac=BAC); bpy.context.view_layer.update(); T=[o for o in bpy.data.objects if o.get('nome') in('sifone',)]; print('pezzi fermi',[o.name for o in T]); n=math.ceil(FI/PASSO); N2=2*n-1
    fl=FX.Flusso('svita',(-2.0,-1.6,-7.32),(2.0,1.35,-3.55),dx=.04,passi=N2,assesta=10,ss=4,flip=.90); fl.solido(*T); fl.solido(S.bac,spess=.012); fl.forma(lambda P: P[:,2]+7.26)
    def pose(k):
        p,r=posa_bic(k/2*PASSO); return Matrix.Translation(p)@Euler(r,'YXZ').to_matrix().to_4x4()
    fl.corpo(S.bic,pose,spess=.012); fl.riempi((-.45,-.45,-5.12),(.45,.45,-3.88),lambda P: np.hypot(P[:,0],P[:,1])<.345); fl.fonte((0,0,-3.62),.145,(0,0,-5.2),da=42,a=168,apre=16,agita=.03); fl.lancia(); os.environ.get('SOLO') or FX.pelli('svita')
@ripresa
def n_svita():
    S=sotto_n(bac=BAC); anta(S); cam_bac(); b=S.bic; gs=guarn_sede(); gs.parent=b; w=FX.AcquaF('svita',acqua_grigia()); z0=Q['testa1']+.10; g1=gocce_su(PB,46,3,r=(.005,.016)); g1.parent=b; g3=gocce_su([(.350,Q['testa1']+.55),(.357,Q['testa1']+.16),(.357,Q['testa1']+.06)],18,5,r=(.005,.015)); g4=gocce_su([(.192,Q['testa1']+.02),(.192,Q['pesca']+.02)],26,6,r=(.008,.022))
    def anim(f):
        p,r=posa_bic(f); b.rotation_mode='YXZ'; b.rotation_euler=r; b.location=p; g1.hide_render=f<44; g3.hide_render=f<60; g4.hide_render=f<100; w.posa(min(round(f/PASSO),math.ceil(FI/PASSO)-1))
    return dict(n=FI,anim=anim,camp=8,mobili=lambda f:[b]+list(b.children)+[g3,g4,w.o],mar=.03)
R_ACQUA={'svita':acqua_svita}
def col_nuovo(nome,vecchia,**piu):
    def r():
        g=vecchia.__globals__; s0=g['sotto']; g['sotto']=lambda con_bicchiere=True,bac=None: sotto_n(bac=bac,bic=con_bicchiere)
        try: d=vecchia()
        finally: g['sotto']=s0
        d.update(piu); return d
    r.__name__=nome; R[nome]=r
for a,b in (('n_sifone','sotto_sifone'),('n_bacinella','sotto_bacinella'),('n_avvita','sotto_avvita'),('n_via','via_bacinella'),('n_carta','sotto_carta'),('n_goccia','goccia')): col_nuovo(a,R[b])

def rett_acqua(m):
    import glob; q=sorted(glob.glob(FX.D+'svita/p*.npz'))[-1]; d=np.load(q); V,F=d['V'].astype(np.float64),d['F']; P=np.arange(len(V))
    def rad(i):
        while P[i]!=i: P[i]=P[P[i]]; i=P[i]
        return i
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; n,l=connected_components(coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(len(V),)*2),directed=False); g=np.argmax(np.bincount(l)); t=l==g; mp=-np.ones(len(V),int); mp[t]=np.arange(t.sum()); V=V[t]; F=mp[F[t[F[:,0]]]]; me=bpy.data.meshes.new('acqua_bac'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(acqua_grigia()); o=bpy.data.objects.new('acqua_bac',me); o['nome']='acqua'; bpy.context.scene.collection.objects.link(o); return o,V
def rett_posa(o,V,liv,f,amp,kx,ky,c):
    z0,z1=V[:,2].min(),V[:,2].max(); w=np.clip((V[:,2]-z0)/max(1e-6,z1-z0),0,1); W=V.copy(); W[:,2]+=w*amp*.10*(kx*math.sin(f*.42)*(V[:,0]-BAC[0])+ky*math.sin(f*.33+.6)*(V[:,1]-BAC[1])); o.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); o.data.update(); o.location=(c[0]-BAC[0],c[1]-BAC[1],c[2]-BAC[2]-.05)
for _n in ('sotto_avvita','via_bacinella'): R[_n].__globals__.update(rett_acqua=rett_acqua,rett_posa=rett_posa)

_av=R['n_avvita']
def _n_avvita():
    d=_av()
    for o in d['mobili']:
        if o.get('nome')=='guarnizione': q=guarn_sede(); o.data=q.data; o.scale=(1,1,1); o.location=(0,0,0); e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(40); bpy.data.objects.remove(q)
    d['mobili']=list(d['mobili'])+[c for o in d['mobili'] for c in o.children if c not in d['mobili']]
    for o in d['mobili']:
        if o.get('nome')=='bicchiere' and len(o.data.materials)>1: o.data.materials[1]=o.data.materials[0]
    return d
_n_avvita.__name__='n_avvita'; R['n_avvita']=_n_avvita
