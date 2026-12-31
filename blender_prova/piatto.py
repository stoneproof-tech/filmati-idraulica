

def _emis(m):
    if m is None or not m.node_tree: return None
    o=[n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL']
    if not o or not o[0].inputs[0].links: return None
    e=o[0].inputs[0].links[0].from_node
    if e.type!='EMISSION' or e.inputs['Color'].links or e.inputs['Strength'].links: return None
    return (*[round(x,5) for x in e.inputs['Color'].default_value[:3]],round(e.inputs['Strength'].default_value,4))
def piatto1(o):
    if o.type!='MESH' or not o.data.vertices or len(o.material_slots)!=1: return False
    if _emis(o.material_slots[0].material) is None: return False
    V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); M=np.array(o.matrix_world); P=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; c=P.mean(0); s=np.linalg.svd(P-c,full_matrices=False)[1] if len(P)<4000 else [1,1,1]; return bool(s[-1]<2e-3*max(1e-6,s[0]))
def analisi(d):
    L=d.get('mobili'); L=L(0) if callable(L) else (L or []); vis=[o for o in bpy.data.objects if o.type in('MESH','CURVE','SURFACE','FONT') and (not o.hide_render or o in L)]; mob=all(piatto1(o) for o in L); st=[o for o in vis if o not in L and not piatto1(o)]; return mob,[o.get('nome') or o.name for o in st]
def _tinta(m,C_={}):
    import json; S=bpy.context.scene; q='/home/claude/corso/blender_prova/tinte.json'
    if not C_ and os.path.exists(q): C_.update(json.load(open(q)))
    k=repr((_emis(m),S.view_settings.view_transform,S.view_settings.look,round(S.view_settings.exposure,3)))
    if k in C_: return C_[k]
    r,C=S.render,S.cycles; cam=S.camera; ve=[(o,o.hide_render) for o in bpy.data.objects]; [setattr(o,'hide_render',True) for o,_ in ve if o.type!='CAMERA']; st=(r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,r.filepath)
    me=bpy.data.meshes.new('tinta_q'); me.from_pydata([(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],[],[(0,1,2,3)]); me.materials.append(m); o=bpy.data.objects.new('tinta_q',me); S.collection.objects.link(o); o.matrix_world=cam.matrix_world@Matrix.Translation((0,0,-.5)); r.resolution_x,r.resolution_y=16,9; r.use_border=False; C.samples=1; C.use_denoising=False; r.filepath=TMP+f'tinta_{os.getpid()}.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(r.filepath).reshape(-1,3).mean(0); bpy.data.objects.remove(o); r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,r.filepath=st; [setattr(o,'hide_render',h) for o,h in ve]
    if os.path.exists(q): C_.update(json.load(open(q)))
    C_[k]=[round(float(x),2) for x in z]; json.dump(C_,open(q+f'.{os.getpid()}','w')); os.replace(q+f'.{os.getpid()}',q); return C_[k]
class Disegno:
    S3=3
    def __init__(s,w,h):
        S=bpy.context.scene; s.w,s.h=w,h; vis=[o for o in bpy.data.objects if o.type=='MESH']; s.fig=[o for o in vis if piatto1(o)]; nas=[(o,o.hide_render) for o in s.fig]; s.T={}; s.B={}
        for o in s.fig: me=o.data; me.calc_loop_triangles(); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); t=t.reshape(-1,3); e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1); u,cn=np.unique(e,axis=0,return_counts=True); s.T[o.name]=(V.reshape(-1,3),t,_tinta(o.material_slots[0].material)); s.B[o.name]=u[cn==1]
        import hashlib; q=[o for o in vis if o.get('nome')=='muro']; k=hashlib.md5(repr((S.view_settings.view_transform,S.view_settings.look,[round(x,2) for r_ in S.camera.matrix_world for x in r_],round(S.camera.data.lens,1),[[round(v,3) for v in m_.material.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value[:3]] if m_.material and m_.material.node_tree.nodes.get('Principled BSDF') else m_.material.name for o in q for m_ in o.material_slots])).encode()).hexdigest(); D_='/home/claude/corso/blender_prova/muri/'; os.makedirs(D_,exist_ok=True)
        if not os.path.exists(D_+k+'.png'):
            [setattr(o,'hide_render',True) for o in s.fig]; r,C=S.render,S.cycles; st=(r.resolution_x,r.resolution_y,r.use_border,C.samples,r.filepath); r.resolution_x,r.resolution_y=320,180; r.use_border=False; C.samples=48; r.filepath=D_+k+f'_{os.getpid()}.png'; bpy.ops.render.render(write_still=True); os.replace(r.filepath,D_+k+'.png'); [setattr(o,'hide_render',h) for o,h in nas]; r.resolution_x,r.resolution_y,r.use_border,C.samples,r.filepath=st
        m=cv2.imread(D_+k+'.png'); s.muro=cv2.resize(cv2.GaussianBlur(m,(0,0),2.5),(w*3,h*3),interpolation=cv2.INTER_CUBIC); s.cam=S.camera
        cd=s.cam.data; s.fx=cd.lens/cd.sensor_width; bpy.context.view_layer.update(); s.Mi=np.array(s.cam.matrix_world.inverted())
    def pose(s):
        bpy.context.view_layer.update(); L=[]
        for o in s.fig:
            if o.hide_render: continue
            V,t,c=s.T[o.name]; M=s.Mi@np.array(o.matrix_world); P=V@M[:3,:3].T+M[:3,3]; z=-P[:,2]; L.append((float(z.mean()),o,np.c_[.5+P[:,0]/z*s.fx,.5-P[:,1]/z*s.fx*s.w/s.h],t,c))
        return sorted(L,key=lambda q:-q[0])
    def quadro(s):
        I=s.muro.copy(); k=np.array([s.w*3,s.h*3])
        for z,o,p,t,c in s.pose():
            q=np.round((p*k-.5)*16).astype(np.int32); [cv2.fillConvexPoly(I,a,c,cv2.LINE_8,4) for a in q[t]]; b=s.B[o.name]; sc=[x*.52 for x in c]
            if len(b) and not o.get('liscio'): cv2.polylines(I,list(q[b]),False,sc,max(1,round(s.w/320)),cv2.LINE_8,4)
        return cv2.resize(I,(s.w,s.h),interpolation=cv2.INTER_AREA)
    def mappa(s,ids,muro):
        I=np.full((180,320),muro,np.uint8); k=np.array([320,180])
        for z,o,p,t,c in s.pose(): v=ids.index(o['nome'])+1 if o.get('nome') in ids else 0; [cv2.fillConvexPoly(I,a,int(v),cv2.LINE_8,4) for a in np.round((p*k-.5)*16).astype(np.int32)[t]]
        return I
def tutta_piatta(d,n):
    for f in (0,n//2,n-1): d['anim'](f*PASSO)
    bpy.context.view_layer.update(); mob,st=analisi(d); return mob and set(st)<={'muro'}
def gira_piatta(nome,d,n,D,ids):
    t0=time.time(); G=(Disegno if os.environ.get('PIATTO') else Rilievo)(W,H); mu=ids.index('muro')+1 if 'muro' in ids else 0
    for f in range(n):
        d['anim'](f*PASSO); z=G.quadro(); cv2.imwrite(D+f'{f:04d}.jpg',z,[1,95])
        if f==0: cv2.imwrite(D+'lastra.png',z)
        if f%6==0: cv2.imwrite(D+f'm{f:04d}.png',G.mappa(ids,mu))
    open(D+'fatto','w').write(str(round(time.time()-t0))); print(nome,'FATTO (disegnata)',n,'fotogrammi in',round(time.time()-t0,1),'s',flush=True)
