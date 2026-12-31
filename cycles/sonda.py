
import sys,re; src=open('/home/claude/corso/cycles/resa.py').read(); src=src[:src.index('\nvuoto=0')]; src=src.replace("bpy.ops.render.render(write_still=True)","None",1).replace("m=luce_media(out)","m=99",1); A=sys.argv; sys.argv=['x','/tmp/k','/tmp/k2','1','320']; exec(src); sys.argv=A
rendi(A[1],'/tmp/k2/x.jpg',{}); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); mw=co.matrix_world.copy(); th=math.tan(cam.angle_y/2)
B=open(A[1],'rb').read(); n=struct.unpack('<I',B[:4])[0]; H=json.loads(B[4:4+n]); print('camera',[round(x,1) for x in H['cam']['p']],'verso',[round(x,1) for x in H['cam']['t']],'luce',H['luce'])
P=[float(x) for x in A[2:]]
for u,v in zip(P[::2],P[1::2]):
    d=(mw.to_3x3()@Vector(((u*2-1)*th*16/9,(1-v*2)*th,-1))).normalized(); q=mw.translation.copy()
    for k in range(4):
        ok,loc,nor,_i,ob,_m=sc.ray_cast(dg,q,d)
        if not ok: print(u,v,'niente (cielo)'); break
        o=ob.original; m=o.material_slots[0].material; bb=[Vector(c) for c in o.bound_box]; dim=o.dimensions; w=C2.inverted()@(loc/K); print(u,v,'pezzo',OGG.index(o),'mat',m.name if m else None,'dim',[round(x/K) for x in dim],'punto',[round(x) for x in w],'dietro' if nor.dot(d)>0 else 'davanti'); q=loc+d*1e-3
        if nor.dot(d)<=0: break
