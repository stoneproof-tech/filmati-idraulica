
import sys,time; LZ,*AA=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals())
def _impronta_(o):
    m=o.data; n=len(m.vertices); 
    if n==0: return (0,)
    V=np.empty(n*3,np.float32); m.vertices.foreach_get('co',V); return (n,round(float(V.sum()),3),round(float(np.abs(V).sum()),3))
def _stato_(S):
    R_={}
    for o in S.objects:
        if o.type!='MESH': continue
        R_[o.name]=(tuple(round(v,4) for r in o.matrix_world for v in r),o.hide_render,_impronta_(o) if len(o.data.vertices)<60000 else (len(o.data.vertices),))
    return R_
for nome in (AA or [k for k in R if k.startswith(LZ.lower()+'_')]):
    try:
        pulisci(); d=R[nome](); S=bpy.context.scene; motore_clip(W,H,8); n=d['n']; mob=d.get('mobili')
        if n<3 or mob is None: continue
        d['anim'](0); bpy.context.view_layer.update(); s0=_stato_(S); FU={}; prec=None; cop=dict(s0)
        for f in sorted({int(round(x)) for x in np.linspace(0,n-1,min(n,44))}):
            d['anim'](f); bpy.context.view_layer.update(); L=[o for o in ((mob(f) if callable(mob) else mob) or [])]; r=riquadro(S,L,d.get('mar',.03),d.get('ombra',(0,0,0,0))) if L else d.get('bordo'); b=d.get('bordo'); ids={getattr(o,'name','') for o in L}; s1=_stato_(S)
            if r and b: r=[max(r[0],b[0]),min(r[1],b[1]),max(r[2],b[2]),min(r[3],b[3])]
            u=uni(prec,r) if r else prec; prec=r
            for k,v in s1.items():
                if k in ids: cop[k]=v; continue
                if cop.get(k)==v: continue
                o=S.objects[k]
                if o.hide_render and (k not in s0 or s0[k][1]): continue
                hr=o.hide_render; o.hide_render=False; q=riquadro(S,[o],0,(0,0,0,0)); o.hide_render=hr
                if not q or q[1]<=.001 or q[0]>=.999 or q[3]<=.001 or q[2]>=.999: continue
                q=[max(0,q[0]),min(1,q[1]),max(0,q[2]),min(1,q[3])]
                fuori=max(0,(u[0]-q[0]) if u else 1,(q[1]-u[1]) if u else 1,(u[2]-q[2]) if u else 1,(q[3]-u[3]) if u else 1)
                if fuori<=.012: cop[k]=v
                if fuori>.012: FU.setdefault(str(o.get('nome') or k.split('.0')[0]),[]).append((f,round(fuori,2)))
        PA=[o for o in S.objects if o.parent is not None and o.parent.parent is not None or (o.parent is not None and o.type=='EMPTY')]; T0={}
        d['anim'](0); bpy.context.view_layer.update()
        for o in PA: T0[o.name]=(o.parent.matrix_world.translation.copy(),(o.parent.matrix_world.inverted()@o.matrix_world).translation.copy())
        for f in (n*.5,n-1):
            d['anim'](f); bpy.context.view_layer.update()
            for o in PA:
                if o.name not in T0 or o.hide_render: continue
                a,b=T0[o.name]; dp=o.parent.matrix_world.translation-a; dc=o.parent.matrix_world.to_3x3()@((o.parent.matrix_world.inverted()@o.matrix_world).translation-b)
                if dp.length>.05 and (dp-dc).length<.12*dp.length: print(f"{nome:18s} DOPPIO {o.name[:30]:30s} si sposta due volte ({dp.length/K:.0f} cm) al fotogramma {f:.0f}",flush=True)
        for k,v in FU.items(): print(f"{nome:18s} DIMENTICATO {k[:26]:26s} "+' '.join(f'{f}:{x}' for f,x in v[:9]),flush=True)
    except Exception as e: print(nome,'ERRORE',repr(e)[:160],flush=True)
print('FINE',LZ,flush=True)
