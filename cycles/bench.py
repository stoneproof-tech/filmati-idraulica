import bpy, time, math, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mat(n,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items(): b.inputs[a].default_value=v
    return m
chrome=mat('chrome',**{'Base Color':(.9,.9,.92,1),'Metallic':1,'Roughness':.08}); cer=mat('cer',**{'Base Color':(.85,.84,.8,1),'Roughness':.15,'Coat Weight':1.0}); wall=mat('wall',**{'Base Color':(.05,.2,.25,1),'Roughness':.12})
bpy.ops.mesh.primitive_plane_add(size=4,location=(0,.6,0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(wall)
bpy.ops.mesh.primitive_plane_add(size=4,location=(0,0,-.6)); bpy.context.object.data.materials.append(cer)
for i in range(14):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=.05+.01*(i%3),depth=.4,location=(-.7+.11*i,.1*(i%4),-.4)); bpy.context.object.data.materials.append(chrome if i%2 else cer); bpy.ops.object.shade_smooth()
bpy.ops.object.light_add(type='AREA',location=(1.2,-1.5,1.8)); L=bpy.context.object; L.data.energy=60; L.data.size=1.2; L.rotation_euler=(.8,0,.6)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.3,.35,.4,1)
bpy.ops.object.camera_add(location=(.4,-2.2,.3),rotation=(1.42,0,.15)); cam=bpy.context.object; sc.camera=cam; cam.data.lens=50; cam.data.dof.use_dof=True; cam.data.dof.focus_distance=2.2; cam.data.dof.aperture_fstop=1.8
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=int(sys.argv[1]); c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False
sc.render.resolution_x=960; sc.render.resolution_y=540; sc.render.threads_mode='AUTO'; sc.render.use_persistent_data=True
sc.render.image_settings.file_format='JPEG'; sc.render.filepath='/home/claude/corso/cycles/bench.jpg'
t=time.time(); bpy.ops.render.render(write_still=True); print('TEMPO',round(time.time()-t,1),'s a',sys.argv[1],'campioni')
