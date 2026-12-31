
from clip import *; from bpy_extras.object_utils import world_to_camera_view as wcv
def appare(p,C,liv):
    p=Vector(p)
    if liv is None or p.z>=liv-1e-4: return p
    f=lambda t:(lambda s:(s-C).length+1.333*(p-s).length)(Vector((C.x+(p.x-C.x)*t,C.y+(p.y-C.y)*t,liv))); a,b=0.,1.
    for _ in range(60):
        x,y=a+(b-a)*.382,a+(b-a)*.618
        if f(x)<f(y): b=y
        else: a=x
    t=(a+b)/2; return Vector((C.x+(p.x-C.x)*t,C.y+(p.y-C.y)*t,liv))
ACQUA=None
def proietta(P): S=bpy.context.scene; bpy.context.view_layer.update(); C=S.camera.matrix_world.translation; Q=[wcv(S,S.camera,appare(p,C,ACQUA)) for p in P]; return [q.x for q in Q],[1-q.y for q in Q]
def ell(P,m=1.12,mx=.008,my=.014): x,y=proietta(P); return [round((min(x)+max(x))/2,4),round((min(y)+max(y))/2,4),round((max(x)-min(x))/2*m+mx,4),round((max(y)-min(y))/2*m+my,4)]
box=lambda cx,cy,cz,a,b,c:[(cx+i*a,cy+j*b,cz+k*c) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
giro_=lambda r,z,x=0,y=0:[(x+r*math.cos(a),y+r*math.sin(a),z) for a in np.linspace(0,6.28,40)]
coppa=giro_(.665,APP_Z+.06)+giro_(.46,APP_Z+.55)+giro_(.2,APP_Z+1.0)
