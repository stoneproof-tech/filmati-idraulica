

import sys,time; LZ,*AA=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals())
from mathutils.bvhtree import BVHTree
_MOLLI_=('acqua','getto','goccia','bolle','aria','luce','ombra','melma','schiuma','polvere','fumo','colorante','gas','freccia','spruzzo','calcare','fango','silicone','pasta','teflon','stoppa')
_nome_=lambda o: str(o.get('nome') or o.name.split('.0')[0])
def _dati_(o,dg):
    e=o.evaluated_get(dg); m=e.to_mesh(); V=np.empty(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',V); V=V.reshape(-1,3); M=np.array(o.matrix_world); V=V@M[:3,:3].T+M[:3,3]; m.calc_loop_triangles(); T=np.empty(len(m.loop_triangles)*3,np.int32); m.loop_triangles.foreach_get('vertices',T); e.to_mesh_clear(); return V/K,T.reshape(-1,3)
def _prova_(nome):
    pulisci(); d=R[nome](); S=bpy.context.scene; n=d['n']; mob=d.get('mobili'); an=d.get('anim',lambda f:None); TR={}
    if not mob: return
    CH={}
    fs=sorted({int(round(x)) for x in np.linspace(0,n-1,min(n,30))}); FI={}
    for f in fs:
        an(f); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); L=(mob(f) if callable(mob) else mob) or []; L=[o for o in L if hasattr(o,'data') and hasattr(o,'type') and o.type=='MESH' and not o.hide_render and len(o.data.vertices)]; ids={o.name for o in L}
        for o in L:
            if _nome_(o) in ('chiave_rullino','chiave_fissa','giratubi','pappagallo') and _nome_(o) not in {k for k,v in CH.items() if v and v[-1][0]==f}: CH.setdefault(_nome_(o),[]).append((f,o.matrix_world.to_3x3().normalized()))
        X=[]
        for o in S.objects:
            if o.type!='MESH' or o.hide_render or not len(o.data.vertices): continue
            C=np.array([o.matrix_world@Vector(c) for c in o.bound_box])/K; X.append((o,C.min(0),C.max(0)))
        D={}
        def D_(o):
            if o.name in ids:
                if o.name not in D: D[o.name]=_dati_(o,dg)
                return D[o.name]
            if o.name not in FI: FI[o.name]=_dati_(o,dg)
            return FI[o.name]
        B={}
        def B_(o):
            H=B if o.name in ids else _FB_
            if o.name not in H: V,T=D_(o); H[o.name]=BVHTree.FromPolygons(V.tolist(),T.tolist())
            return H[o.name]
        for o,a,b in X:
            if o.name not in ids: continue
            na=_nome_(o)
            if any(m in na for m in _MOLLI_): continue
            for q,c,e in X:
                nb=_nome_(q)
                if q is o or nb==na or any(m in nb for m in _MOLLI_) or (q.name in ids and q.name<o.name): continue
                if (np.minimum(b,e)-np.maximum(a,c)<=.05).any(): continue
                if nb in ('pavimento','muro_casa') and False: continue
                try:
                    ov=B_(o).overlap(B_(q))
                    if not ov: continue
                except Exception: continue
                prof=0
                for (u,ua,ub),(w,wa,wb) in (((o,a,b),(q,c,e)),((q,c,e),(o,a,b))):
                    V=D_(u)[0]; V=V[((V>=wa)&(V<=wb)).all(1)]
                    if len(V)>400: V=V[np.random.RandomState(1).choice(len(V),400,False)]
                    T=B_(w)
                    for v in V:
                        r=T.find_nearest(Vector(v))
                        if r[0] is None: continue
                        dv=Vector(v)-r[0]
                        if dv.dot(r[1])<0 and r[3]>prof:
                            k=0; o_=Vector(v); di=Vector((.031,.047,.998))
                            while k<40:
                                h=T.ray_cast(o_,di)
                                if h[0] is None: break
                                k+=1; o_=h[0]+di*1e-3
                            if k%2: prof=r[3]
                if prof<=.15 and len({i for i,_ in ov})>=8 and len({j for _,j in ov})>=8 and any(w in na+nb for w in ('cavo','tubo','fless','brocca','secchio','chiave','pinza','cacciavite','seghetto','martello','trapano')): prof=.16+min(.8,len(ov)/200)
                if prof>.15: TR.setdefault((na,nb),{})[f]=max(prof,TR.get((na,nb),{}).get(f,0))
    for k,v in CH.items():
        storti=giusti=0
        for (f1,m1),(f2,m2) in zip(v,v[1:]):
            q=(m1.inverted()@m2).to_quaternion(); g=math.degrees(2*math.acos(max(-1,min(1,abs(q.w)))))
            if g>2: ax=Vector((q.x,q.y,q.z)).normalized(); giusti+=abs(ax.z)>.9; storti+=abs(ax.z)<=.9
        if storti>giusti: print(f"{nome:18s} {k}: GIRA STORTA (asse sbagliato in {storti} tratti su {storti+giusti})",flush=True)
    for (a,b),H in sorted(TR.items(),key=lambda t:-max(t[1].values())):
        f0=H.get(fs[0],0); mx=max(H.values())
        if mx-f0<.35: continue
        print(f"{nome:18s} {a[:22]:22s} x {b[:22]:22s} fino a {mx:4.1f} cm   "+' '.join(f'{f}:{v:.1f}' for f,v in sorted(H.items())),flush=True)
_FB_={}
for x in (AA or [k for k in R if k.startswith(LZ.lower()+'_')]):
    _FB_.clear(); t=time.time()
    try: _prova_(x)
    except Exception as e: print(x,'ERRORE',repr(e)[:160],flush=True)
    if AA: print(x,round(time.time()-t,1),'s',flush=True)
print('FINE',LZ,flush=True)
