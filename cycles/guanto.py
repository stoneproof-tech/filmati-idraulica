
import bpy, bmesh, math, numpy as np, sys, json
from mathutils import Vector, Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath='/home/claude/corso/mani/right.glb')
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; me=[o for o in bpy.data.objects if o.type=='MESH' and o.vertex_groups][0]
print('ossa',len(arm.data.bones),'vertici',len(me.data.vertices),[tuple(round(v,3) for v in arm.matrix_world.translation)])
for b in arm.data.bones:
    if b.name in('wrist','index-finger-phalanx-proximal','thumb-phalanx-proximal'): 
        m=(arm.matrix_world@b.matrix_local); print(b.name,'pos',[round(v,3) for v in m.translation],'X',[round(v,2) for v in m.col[0][:3]],'Y',[round(v,2) for v in m.col[1][:3]],'Z',[round(v,2) for v in m.col[2][:3]],'parent',b.parent and b.parent.name)
bb=[me.matrix_world@v.co for v in me.data.vertices]; print('min',[round(min(p[i] for p in bb),3) for i in range(3)],'max',[round(max(p[i] for p in bb),3) for i in range(3)])

bm=bmesh.new(); bm.from_mesh(me.data); bo=[e for e in bm.edges if e.is_boundary]; print('spigoli di bordo',len(bo)); 
if bo: print('centro bordo',[round(sum((me.matrix_world@v.co)[i] for e in bo for v in e.verts)/(2*len(bo)),3) for i in range(3)])
bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5); bo=[e for e in bm.edges if e.is_boundary]; print('dopo unione: vertici',len(bm.verts),'bordo',len(bo),'centro',[round(sum((me.matrix_world@v.co)[i] for e in bo for v in e.verts)/max(1,2*len(bo)),3) for i in range(3)])
bm.to_mesh(me.data); me.data.update()
for p in me.data.polygons: p.use_smooth=True
md=me.modifiers.new('sub','SUBSURF'); md.levels=1; md.render_levels=2
sc=bpy.context.scene; m=bpy.data.materials.new('g'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.35,.36,.38,1); b.inputs['Roughness'].default_value=.5; me.data.materials.clear(); me.data.materials.append(m)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.6,1)
bpy.ops.object.light_add(type='AREA',location=(.3,-.3,.4)); L=bpy.context.object; L.data.energy=6; L.data.size=.2; L.rotation_euler=(Vector((0,0,0))-L.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES'; c=sc.cycles; c.samples=10; c.use_denoising=True; c.max_bounces=3; sc.render.resolution_x=360; sc.render.resolution_y=420; sc.render.image_settings.file_format='JPEG'
bpy.ops.object.camera_add(); cam=bpy.context.object; sc.camera=cam; cam.data.lens=60
import cv2
ims=[]
for i,p in enumerate([(.55,0,-.02),(-.55,0,-.02),(.02,.5,.1),(.25,-.45,-.15)]):
    cam.location=p; cam.rotation_euler=(Vector((.02,0,-.03))-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'/tmp/h{i}.jpg'; bpy.ops.render.render(write_still=True); ims.append(cv2.imread(f'/tmp/h{i}.jpg'))
cv2.imwrite('/tmp/mano.jpg',np.hstack(ims))
