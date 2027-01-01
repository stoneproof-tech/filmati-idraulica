# le mani, le maniche e i tappi del filmato contro tutto il resto della scena, e una mano contro l'altra: che cosa si attraversa?  SOLI=... python3 giri.py E04 esegui …/tappi_tocca.py
exec(compile(open('/home/claude/corso/lezioni/E04/mani_mh.py').read(),'mani_mh.py','exec'),globals())
from mathutils.bvhtree import BVHTree as _BV
pulisci(); d=R['e04_tappi'](); dg=None
def _bv(o):
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=e.to_mesh(); M=np.array(o.matrix_world); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float)@M[:3,:3].T+M[:3,3]; F=[tuple(p.vertices) for p in me.polygons]; e.to_mesh_clear(); return _BV.FromPolygons(V.tolist(),F),V,F
NO_=('mh_','schiuma','acqua','buio','goccia','pomello','Cube'); fissi=None; tot={}
def _e(o,*p): return o.name.startswith(p)
for k in [int(x) for x in os.environ['SOLI'].split(',')]:
    d['anim'](k); bpy.context.view_layer.update(); A=[o for o in bpy.data.objects if _e(o,'mh_guanto','mh_orlo','mh_braccio','mh_manica')]; C=[q for o in bpy.data.objects if o.get('nome')=='cestello' for q in [o] if o.type=='MESH']
    if fissi is None: fissi={o.name:_bv(o) for o in bpy.data.objects if o.type=='MESH' and not _e(o,*NO_) and not o.hide_render and len(o.data.polygons) and o.get('nome')!='cestello'}
    TA={o.name:_bv(o) for o in A}; TC={o.name:_bv(o) for o in C}; L=[]
    def prova(na,a,nb,b):
        if not len(a[1]) or not len(b[1]) or (a[1].min(0)>b[1].max(0)).any() or (b[1].min(0)>a[1].max(0)).any(): return
        q=a[0].overlap(b[0])
        if q: P=np.array([a[1][list(a[2][i])].mean(0) for i,_ in q]); L.append(f'{na}×{nb} {len(q)} a {np.round(P.mean(0),2).tolist()}')
    for na,a in TA.items():
        for nb,b in list(fissi.items())+[(n,t) for n,t in TC.items() if not (n.startswith('pomello') and 'guanto' in na)]: prova(na,a,nb,b)
    for na,a in TC.items():
        for nb,b in fissi.items(): prova(na,a,nb,b)
    n=sorted(TA); [prova(x,TA[x],y,TA[y]) for x in n for y in n if x.endswith('.001') and not y.endswith('.001')]
    print('TOCCA',k,len(A),'pezzi',L if L else 'niente',flush=True)
