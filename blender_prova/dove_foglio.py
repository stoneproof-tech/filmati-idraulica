
from bpy_extras.object_utils import world_to_camera_view as wcv_
ul_=None
for v_ in os.environ['DOVE'].split(';'):
    n_,f_,o_,r_=v_.split(':'); r_=[float(x) for x in r_.split(',')]
    if n_!=ul_: pulisci(); d_=prendi(n_); motore_clip(W,H,8); ul_=n_
    d_['anim'](float(f_)*PASSO); bpy.context.view_layer.update(); q_=[o for o in bpy.data.objects if o.get('nome')==o_ and o.type=='MESH']; o=q_[int(r_[4]) if len(r_)>4 else 0]; b_=[Vector(c) for c in o.bound_box]; x0,x1=min(c.x for c in b_),max(c.x for c in b_); y0,y1=min(c.y for c in b_),max(c.y for c in b_); P_=[wcv_(bpy.context.scene,bpy.context.scene.camera,o.matrix_world@Vector((x0+x*K,y1-y*K,0))) for x in (r_[0],r_[2]) for y in (r_[1],r_[3])]; X_=[p.x for p in P_]; Y_=[1-p.y for p in P_]; print('DOVE',n_,f_,o_,r_,'dove=(%.3f,%.3f,%.3f,%.3f)'%((min(X_)+max(X_))/2,(min(Y_)+max(Y_))/2,(max(X_)-min(X_))/2,(max(Y_)-min(Y_))/2),flush=True)
