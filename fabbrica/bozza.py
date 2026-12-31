


import os,ctypes,time,json
_R=ctypes.CDLL('/home/claude/corso/blender_prova/c/rast.so').rast; _R.restype=None; _COL={}; FERME={}
def colore_(o):
    m=next((s.material for s in o.material_slots if s.material),None)
    if m is None: return (.5,.5,.5)
    if m.name in _COL: return _COL[m.name]
    c=(.5,.5,.5)
    try:
        b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'); s=b.inputs['Base Color']; c=tuple(s.default_value)[:3]; vis=set()
        def giu(q,p=0):
            if q in vis or p>5: return []
            vis.add(q); L=[tuple(i.default_value)[:3] for i in q.inputs if i.type=='RGBA' and not i.is_linked]
            if q.type=='VALTORGB': L+=[tuple(e.color)[:3] for e in q.color_ramp.elements]
            for i in q.inputs:
                if i.is_linked and i.type=='RGBA': L+=giu(i.links[0].from_node,p+1)
            return L
        if s.is_linked: L=[x for x in giu(s.links[0].from_node) if x!=(1.,1.,1.) and x!=(0.,0.,0.)]; c=tuple(sum(v)/len(L) for v in zip(*L)) if L else (.5,.5,.5)
        if b.inputs['Metallic'].default_value>.5 and not b.inputs['Metallic'].is_linked: c=tuple(.35+.55*v for v in c)
    except StopIteration: pass
    _COL[m.name]=c; return c
def rete_(o,dg):
    e=o.evaluated_get(dg); me=e.to_mesh()
    try: me.calc_loop_triangles(); n=len(me.loop_triangles); T=np.empty(n*3,np.int32); me.loop_triangles.foreach_get('vertices',T); P=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',P); return n,T,P
    finally: e.to_mesh_clear()
def quadro_(w,mob=None):
    S=bpy.context.scene; cam=S.camera; h=w*9//16; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); zb=np.full((h,w),1e4,np.float32); ib=np.zeros((h,w),np.uint16); pb=np.zeros((h,w,3),np.float32); k=cam.data.lens/cam.data.sensor_width; PM=np.array([[w*k,0,-w*.5,0],[0,-w*k,-h*.5,0],[0,0,-1,0]])@np.linalg.inv(np.array(cam.matrix_world)); L=[o for o in S.objects if o.type=='MESH' and not o.hide_render and len(o.data.polygons)]; W_=np.zeros((h,w,3)); C=np.zeros((h,w,3))
    for i,o in enumerate(L):
        key=(o.name,len(o.data.vertices)); fermo=mob is not None and o.name not in mob
        r=FERME.get(key) if fermo else None
        if r is None: r=rete_(o,dg); FERME.__setitem__(key,r) if fermo else None
        n,T,P=r
        if n: _R(ctypes.c_long(n),T.ctypes.data_as(ctypes.c_void_p),P.ctypes.data_as(ctypes.c_void_p),(ctypes.c_double*12)(*(PM@np.array(o.matrix_world)).ravel()),w,h,(ctypes.c_int*4)(0,w,0,h),zb.ctypes.data_as(ctypes.c_void_p),ib.ctypes.data_as(ctypes.c_void_p),pb.ctypes.data_as(ctypes.c_void_p),i+1,ctypes.c_double(.05))
    for i in np.unique(ib):
        if i: o=L[i-1]; m=ib==i; M=np.array(o.matrix_world); W_[m]=pb[m]@M[:3,:3].T+M[:3,3]; C[m]=colore_(o)
    dx=np.zeros_like(W_); dy=np.zeros_like(W_); dx[:,1:-1]=W_[:,2:]-W_[:,:-2]; dy[1:-1]=W_[2:]-W_[:-2]; n=np.cross(dy,dx); n/=np.linalg.norm(n,axis=2)[...,None]+1e-9; v=np.array(cam.matrix_world)[:3,3]-W_; n=np.where(((n*v).sum(2)<0)[...,None],-n,n); l=np.array([-.5,-.55,.75]); l/=np.linalg.norm(l); s=.34+.62*np.clip(n@l,0,1)+.12*np.clip(n@np.array([.7,-.5,.5]),0,1); I=np.clip((C*s[...,None]),0,1)**(1/2.2); I[ib==0]=.72
    e=np.zeros((h,w),bool); e[:,1:]|=ib[:,1:]!=ib[:,:-1]; e[1:]|=ib[1:]!=ib[:-1]; j=np.zeros((h,w),bool); j[:,1:]|=np.abs(zb[:,1:]-zb[:,:-1])>.10; j[1:]|=np.abs(zb[1:]-zb[:-1])>.10; I[e]*=.6; I[j]*=.75; return (np.clip(I,0,1)[...,::-1]*255).astype(np.uint8),L,ib

def scritte_(z,ib,L,sc,f):
    o=sc['o']; me=o.data; uv=me.uv_layers.active
    if uv is None: return z
    n=len(me.loops); U=np.empty(n*2,np.float32); uv.data.foreach_get('uv',U); U=U.reshape(-1,2); ix=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',ix); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); M=np.array(o.matrix_world); P=V[ix]@M[:3,:3].T+M[:3,3]
    h,w=z.shape[:2]; cam=bpy.context.scene.camera; k=cam.data.lens/cam.data.sensor_width; PM=np.array([[w*k,0,-w*.5,0],[0,-w*k,-h*.5,0],[0,0,-1,0]])@np.linalg.inv(np.array(cam.matrix_world)); Q=np.c_[P,np.ones(len(P))]@PM.T; Q=Q[:,:2]/Q[:,2:3]
    im=np.array(sc['img'](f).convert('RGB'))[...,::-1]; H_,W_=im.shape[:2]; S=np.c_[U[:,0]*W_,(1-U[:,1])*H_]; j=np.linspace(0,n-1,min(n,900)).astype(int); H,_=cv2.findHomography(S[j].astype(np.float64),Q[j].astype(np.float64),0)
    if H is None: return z
    q=cv2.warpPerspective(im,H,(w,h),flags=cv2.INTER_AREA); m=np.isin(ib,[i+1 for i,x in enumerate(L) if x is o]); z=z.copy(); z[m]=(q[m]*.97).astype(np.uint8); return z

_sv={}
try:
    import sys as _sy; _sy.path.insert(0,'/home/claude/corso/fabbrica'); import gesti as _G
    for _l in (os.environ.get('DI') or LEZ).split():
        for _c,_E in _G.leggi(_l).CAPITOLI:
            for _e in _E:
                if _e['t']=='V': _sv.setdefault(_e['img'],set()).add(int(_e['i']))
                else: _a,_b=_e['a'],_e['b']; _k=3 if abs(_b-_a)<30 else 4 if abs(_b-_a)<70 else 6; _sv.setdefault(_e['img'],set()).update(round(_a+(_b-_a)*_j/(_k-1)) for _j in range(_k))
except Exception as _x: print('copione non letto:',repr(_x)[:120],flush=True)
for _s in (os.environ.get('RIP') or '').split():
    try:
        t0=time.time(); pulisci(); FERME.clear(); _COL.clear(); d=prendi(_s); [setattr(m_,k_,0) for o_ in bpy.data.objects if o_.type=='MESH' and len(o_.data.vertices)>4000 for m_ in o_.modifiers if m_.type=='SUBSURF' for k_ in ('levels','render_levels')]; n=math.ceil(d['n']/PASSO); w=int(os.environ.get('LARGO','640')); D_=f'/home/claude/corso/blender_prova/fot_bozza/{_s}/'; os.makedirs(D_,exist_ok=True); [os.remove(D_+q) for q in os.listdir(D_)]; mob=d.get('mobili'); og=int(os.environ.get('OGNI','2')); NM=[]
        for i in sorted({x for x in set(range(0,n,og))|{n-1}|_sv.get(_s,set()) if 0<=x<n}):
            f=i*PASSO; d['anim'](f); m=mob(f) if callable(mob) else mob; z,L,ib=quadro_(w,set(o.name for o in m) if m and not callable(mob) else None); z=scritte_(z,ib,L,d['schermo'],f) if d.get('schermo') else z; cv2.imwrite(D_+f'{i:04d}.jpg',z,[1,90])

            if not NM: NM=sorted({o['nome'] for o in bpy.data.objects if 'nome' in o}) or ['-']; open(D_+'nomi.json','w').write(json.dumps({'nomi':NM,'n':n,'v2':1}))
            lut=np.zeros(len(L)+1,np.uint8); [lut.__setitem__(j+1,NM.index(o['nome'])+1) for j,o in enumerate(L) if o.get('nome') in NM]; cv2.imwrite(D_+f'm{i:04d}.png',lut[ib])
        open(D_+'n.txt','w').write(str(n)); print(_s,n,'fotogrammi',round(time.time()-t0,1),'s',flush=True)
    except Exception as e: import traceback; print('!!',_s,traceback.format_exc()[-500:],flush=True)
