import sys,time; sys.path.insert(0,'/home/claude/corso/blender_prova'); from scena import *
pulisci(); s=bpy.context.scene; print([e.identifier for e in s.render.bl_rna.properties['engine'].enum_items])
V,F=tornio([(1,0),(1,1),(.001,1.2)],32); oggetto('a',V,F,acciaio()); luce(); camera((3,-5,3),(0,0,.5))
s.render.engine='BLENDER_EEVEE'; s.render.resolution_x=320; s.render.resolution_y=180; s.eevee.taa_render_samples=8; s.render.filepath=TMP+'ee.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('eevee',time.time()-t)
