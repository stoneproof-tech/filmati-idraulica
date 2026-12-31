
import cv2,os,time
for n_ in os.environ['PULITE'].split(','):
    pulisci(); d=prendi(n_); S=bpy.context.scene; motore_clip(W,H,int(d.get('lastra') or 40)); d['anim'](0); 
    if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    f_=f'/home/claude/corso/blender_prova/fot_palline/{n_}/pulita.png'; S.render.filepath=f_; t_=time.time(); bpy.ops.render.render(write_still=True); print('PULITA',n_,round(time.time()-t_),'s',flush=True)
