

from bpy_extras.object_utils import world_to_camera_view as _w
for q in os.environ['PUNTI'].split('|'):
    n_,f_,P_=q.split(':'); pulisci(); d=prendi(n_,True)
    try: d['anim'](float(f_)*PASSO)
    except FileNotFoundError: pass
    bpy.context.view_layer.update(); S=bpy.context.scene; S.render.resolution_x,S.render.resolution_y=W,H; O=[]
    for p in P_.split(';'): v=_w(S,S.camera,Vector(tuple(eval(p))) if '(' in p else v3(*[float(x) for x in p.split(',')])); O.append((round(v.x,3),round(1-v.y,3)))
    print('PUNTI',n_,f_,O,flush=True)
