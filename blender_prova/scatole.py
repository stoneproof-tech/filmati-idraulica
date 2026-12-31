
import sys; LZ,RIP,*AA=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals())
w=AA[0] if AA else ''; f=float(AA[1]) if len(AA)>1 else 0
if RIP=='-': importa(LZ,togli=())
else: pulisci(); d=R[RIP](); d.get('anim',lambda f:None)(f)
bpy.context.view_layer.update(); IM_=W0.inverted(); G={}
for o in bpy.context.scene.objects:
    if o.type!='MESH' or not len(o.data.vertices) or o.hide_render: continue
    k=str(o.get('nome') or o.name); 
    if w and w not in k and w not in o.name: continue
    P=[IM_@(o.matrix_world@Vector(c)) for c in o.bound_box]; G.setdefault((k,o.name[:22]),[]).extend(P)
for k,P in sorted(G.items()): a=[min(p[i] for p in P) for i in range(3)]; b=[max(p[i] for p in P) for i in range(3)]; print(f"{k[0][:26]:26s} {k[1]:22s} x {a[0]:7.1f} {b[0]:7.1f}  y {a[1]:7.1f} {b[1]:7.1f}  z {a[2]:7.1f} {b[2]:7.1f}")
