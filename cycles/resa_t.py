
import bpy, sys, os, json, struct, base64, time, math, numpy as np, glob
from mathutils import Matrix, Vector, Euler
CODA,USC=sys.argv[1],sys.argv[2]; CAMP=int(sys.argv[3]) if len(sys.argv)>3 else 14; LARG=int(sys.argv[4]) if len(sys.argv)>4 else 960
os.makedirs(USC,exist_ok=True); APP='/home/claude/corso/app'; MAT=json.load(open(APP+'/motore/materiali.json'))
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; K=.1
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=CAMP; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_quality='FAST'; c.max_bounces=6; c.diffuse_bounces=2; c.glossy_bounces=4; c.transmission_bounces=6; c.transparent_max_bounces=8; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.blur_glossy=.6; c.use_light_tree=False
sc.render.use_persistent_data=False; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=90; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
C2=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
lin=lambda h:[((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)/255<=.04045 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in(1,3,5)]
IMG={}
def imm(n,s,colore):
    k=(n,s)
    if k not in IMG:
        p=f'{APP}/tex/{n}_{s}.webp'; q=f'/tmp/trame/{n}_{s}.png'
        if not os.path.exists(q):
            import cv2; os.makedirs('/tmp/trame',exist_ok=True); cv2.imwrite(q,cv2.imread(p,cv2.IMREAD_UNCHANGED))
        i=bpy.data.images.load(q); i.colorspace_settings.name='sRGB' if colore else 'Non-Color'; IMG[k]=i
    return IMG[k]
def disegno(d):
    k=('d',d)
    if k not in IMG:
        import disegni; IMG[k]=bpy.data.images.load(disegni.fai(json.loads(d)))
    return IMG[k]
MM={}
def materiale(q):
    n,cc,op,dis=q['n'],q.get('c'),q.get('op',1),q.get('d'); k=(n,cc,round(op,2),dis)
    if k in MM: return MM[k]
    d=MAT.get(n) or MAT['acciaio']; m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs; L=nt.links
    base=lin(cc or d['c']); I['Base Color'].default_value=(*base,1); I['Metallic'].default_value=d.get('m',0); I['Roughness'].default_value=d.get('r',.5)
    t=d.get('t')
    if t:
        s=t.get('s','cnr'); uv=nt.nodes.new('ShaderNodeUVMap')
        def tex(suf,col): x=nt.nodes.new('ShaderNodeTexImage'); x.image=imm(t['n'],suf,col); x.interpolation='Cubic' if suf=='n' else 'Linear'; L.new(uv.outputs[0],x.inputs[0]); return x
        if 'c' in s:
            x=tex('c',True); mu=nt.nodes.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; L.new(x.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(*base,1); L.new(mu.outputs[2],I['Base Color'])
        if 'n' in s:
            x=tex('n',False); nm=nt.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=t.get('k',1); L.new(x.outputs[0],nm.inputs[1]); L.new(nm.outputs[0],I['Normal'])
        if 'r' in s:
            x=tex('r',False); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(x.outputs[0],mu.inputs[0]); mu.inputs[1].default_value=d.get('r',1); L.new(mu.outputs[0],I['Roughness'])
    if t and t.get('uno'):
        x=[q for q in nt.nodes if q.type=='TEX_IMAGE'][0]; L.new(x.outputs[1],I['Alpha'])
    if dis or d.get('d'):
        x=nt.nodes.new('ShaderNodeTexImage'); x.image=disegno(dis or json.dumps(d['d'])); x.extension='EXTEND'; L.new(x.outputs[0],I['Base Color'])
    if n in('ceramica',): I['Coat Weight'].default_value=.6; I['Coat Roughness'].default_value=.04; I['Subsurface Weight'].default_value=0
    if n in('acqua','acqua_goccia','vetro','bolla'): I['Transmission Weight'].default_value=1; I['IOR'].default_value=1.33 if n!='vetro' else 1.45; I['Roughness'].default_value=.02; I['Base Color'].default_value=(.93,.98,1,1)
    elif n in('acqua_sporca',): I['Transmission Weight'].default_value=.55; I['IOR'].default_value=1.33
    elif op<.99: I['Alpha'].default_value=op*(.4 if op<.5 else 1)
    if d.get('luce'): I['Emission Color'].default_value=(*lin(d['luce']),1); I['Emission Strength'].default_value=3
    MM[k]=m; return m
sole=bpy.data.lights.new('sole','SUN'); so=bpy.data.objects.new('sole',sole); sc.collection.objects.link(so)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.sensor_fit='VERTICAL'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; wn=w.node_tree; bg=wn.nodes['Background']; env=wn.nodes.new('ShaderNodeTexEnvironment'); mp=wn.nodes.new('ShaderNodeMapping'); tc=wn.nodes.new('ShaderNodeTexCoord'); wn.links.new(tc.outputs['Generated'],mp.inputs[0]); wn.links.new(mp.outputs[0],env.inputs[0]); wn.links.new(env.outputs[0],bg.inputs[0])

lp=wn.nodes.new('ShaderNodeLightPath'); fo=wn.nodes.new('ShaderNodeBackground'); fo.inputs[0].default_value=(.60,.575,.54,1); mm_=wn.nodes.new('ShaderNodeMixShader'); mu_=wn.nodes.new('ShaderNodeMath'); mu_.operation='MULTIPLY'; mu_.inputs[1].default_value=0; ou=[q for q in wn.nodes if q.type=='OUTPUT_WORLD'][0]
wn.links.new(lp.outputs['Is Camera Ray'],mu_.inputs[0]); wn.links.new(mu_.outputs[0],mm_.inputs[0]); wn.links.new(bg.outputs[0],mm_.inputs[1]); wn.links.new(fo.outputs[0],mm_.inputs[2]); wn.links.new(mm_.outputs[0],ou.inputs[0])
def hdr(n):
    k=('h',n)
    if k not in IMG:
        q=f'/tmp/trame/{n}.exr'; os.makedirs('/tmp/trame',exist_ok=True); open(q,'wb').write(base64.b64decode(open(f'{APP}/hdr/{n}.exr.txt').read())); IMG[k]=bpy.data.images.load(q)
    return IMG[k]
lam=bpy.data.lights.new('torcia','AREA'); lam.shape='DISK'; lo=bpy.data.objects.new('torcia',lam); sc.collection.objects.link(lo); lo.hide_render=True
def luce_media(p):
    import cv2; im=cv2.imread(p,0); h,w_=im.shape; return float(im[h//4:h*3//4,w_//4:w_*3//4].mean())
GEO={}; OGG=[]
def rendi(p,out,opz):
    global OGG
    t0=time.time(); B=open(p,'rb').read(); n=struct.unpack('<I',B[:4])[0]; H=json.loads(B[4:4+n]); base=(4+n+3)//4*4; arr=lambda q,T:np.frombuffer(B,T,q[1],base+q[0])
    for o in OGG: bpy.data.objects.remove(o,do_unlink=True)
    OGG=[]; usati=set()
    for q in H['pezzi']:
        g=H['geo'][q['g']]; gk=q['g']+('s' if q.get('s') else ''); usati.add(gk)
        if gk not in GEO:
            P=arr(g['p'],'<f4').reshape(-1,3); N=arr(g['n'],'<f4').reshape(-1,3); T=(arr(g['i'],'<u4') if g['i'] else np.arange(len(P),dtype='u4')).reshape(-1,3).copy()
            pass
            mt=np.zeros(len(T),int)
            if g['gr']:
                for a,cn,mi in g['gr']: mt[a//3:(a+cn)//3]=mi or 0
            me=bpy.data.meshes.new(gk[:40]); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.astype('f4').ravel()); me.loops.add(len(T)*3); me.loops.foreach_set('vertex_index',T.astype('i4').ravel()); me.polygons.add(len(T)); me.polygons.foreach_set('loop_start',np.arange(0,len(T)*3,3,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(len(T),bool)); me.polygons.foreach_set('material_index',mt.astype('i4'))
            if g['uv']: U=arr(g['uv'],'<f4').reshape(-1,2); ul=me.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv',U[T.ravel()].ravel())
            me.update(calc_edges=True); me.validate(clean_customdata=False)
            if len(me.loops)==len(T)*3:
                Nn=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); me.normals_split_custom_set(Nn[T.ravel()].tolist())
            GEO[gk]=me
        me=GEO[gk]; o=bpy.data.objects.new('o',me); sc.collection.objects.link(o); OGG.append(o); e=q['m']; M=Matrix([[e[r+cc*4] for cc in range(4)] for r in range(4)]); o.matrix_world=Matrix.Scale(K,4)@C2@M
        mats=[materiale(x) for x in q['mat']]
        while len(me.materials)<len(mats): me.materials.append(None)
        for i,x in enumerate(mats): o.material_slots[i].link='OBJECT'; o.material_slots[i].material=x
        if q['mat'][0]['n'] in('acqua','acqua_goccia','polvere','vetro'): o.visible_shadow=False
    for k in [k for k in GEO if k not in usati and k[0]=='v']: bpy.data.meshes.remove(GEO.pop(k))
    cm=H['cam']; cp=C2.to_3x3()@Vector(cm['p'])*K; ct=C2.to_3x3()@Vector(cm['t'])*K; co.location=cp; co.rotation_euler=(ct-cp).to_track_quat('-Z','Y').to_euler(); cam.angle_y=math.radians(cm['fov']); cam.clip_start=.02; cam.clip_end=400
    f=cm['f']*K; cam.dof.use_dof=True; cam.dof.focus_distance=f; A=cm['a']*f*opz.get('lente',.75); cam.dof.aperture_fstop=max(.02,cam.lens/1000/max(1e-6,A)); cam.dof.aperture_blades=8
    l=H['luce']; d=C2.to_3x3()@Vector(l['d']); so.rotation_euler=d.to_track_quat('Z','Y').to_euler(); sole.energy=l['i']*opz.get('sole',.95); sole.color=lin(l['c']); sole.angle=.13
    env.image=hdr(l['hdr']); mu_.inputs[1].default_value=1 if l['hdr']=='studio' else 0; mp.inputs['Rotation'].default_value[2]=l['giro']+opz.get('giro',0); bg.inputs[1].default_value=l['amb']*opz.get('amb',1.15); sc.view_settings.exposure=opz.get('espo',.15)
    W=opz.get('w',LARG); sc.render.resolution_x=W; sc.render.resolution_y=opz.get('h',W*9//16); sc.cycles.samples=opz.get('camp',CAMP); sc.render.filepath=out; t1=time.time(); lo.hide_render=True; bpy.ops.render.render(write_still=True); m=luce_media(out); nota=''
    if m<4:
        bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); mw=co.matrix_world.copy(); th=math.tan(cam.angle_y/2); tolti=set()
        for u in (-.8,-.4,0,.4,.8):
            for v in (-.8,0,.8):
                d=(mw.to_3x3()@Vector((u*th*16/9,v*th,-1))).normalized(); q=mw.translation.copy()
                for _ in range(8):
                    ok,loc,nor,_i,ob,_m=sc.ray_cast(dg,q,d)
                    if not ok or nor.dot(d)<=0 or (loc-mw.translation).length>f*.98: break
                    ob.original.visible_camera=False; tolti.add(ob.name); q=loc+d*1e-4
        bpy.ops.render.render(write_still=True); m=luce_media(out); nota+=f' tolti {len(tolti)}'
    if m<72:
        m0=m; mw=co.matrix_world; r3=mw.to_3x3(); lam.size=.16*f; lam.energy=f*f*(6+16*(72-m)/72)*opz.get('torcia',1); buona=False; lo.hide_render=False
        for tx,ty in ((.34,.30),(-.34,.30),(0,-.32)):
            pos=mw.translation+(r3@Vector((tx,ty,.05)))*f; lo.location=pos; lo.rotation_euler=(ct-pos).to_track_quat('-Z','Y').to_euler(); bpy.ops.render.render(write_still=True); m=luce_media(out)
            if m<=175: buona=True; break
        lo.hide_render=True; nota+=f' torcia {m0:.0f}->{m:.0f}'
        if not buona or m<m0*1.15: sc.view_settings.exposure+=min(1.6,math.log2(92/max(m0,12))); bpy.ops.render.render(write_still=True); nota+=f' esposizione {luce_media(out):.0f}'
    print(f'{os.path.basename(out)} scena {t1-t0:.1f}s resa {time.time()-t1:.1f}s pezzi {len(OGG)}{nota}',flush=True)
vuoto=0
while True:
    l=sorted(glob.glob(CODA+'/*.bin')); l=[p for p in l if not p.endswith('.tmp.bin')]
    if not l:
        if '--finito' in sys.argv or os.path.exists(CODA+'/FINE'): break
        time.sleep(1); vuoto+=1
        if vuoto>5400: break
        continue
    vuoto=0; p=l[0]; o=p[:-4]+'.json'; opz=json.load(open(o)) if os.path.exists(o) else {}
    out=USC+'/'+os.path.basename(p)[:-4]+'.jpg'
    try: rendi(p,out,opz)
    except Exception as e: print('ERRORE',p,repr(e),flush=True)
    os.rename(p,p[:-4]+'.fatto') if '--tieni' in sys.argv else os.remove(p)
