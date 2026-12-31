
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
W_={'sale':{'acqua_sx':giro_(1,LIV,0,0) and [(-3.9+x,y,LIV) for x,y in rr(1.52,1.80,.6)]},'svuota':{'acqua_sx':[(-3.9+x,y,LIV) for x,y in rr(1.52,1.80,.6)],'acqua_dx':[(x,y,LIV) for x,y in rr(1.52,1.80,.6)]},'brocca':{'acqua_dx':[(x,y,LIV) for x,y in rr(1.52,1.80,.6)]},
'sez_unione':{'giunto':[(-.55,0,-3.02),(.35,0,-3.02),(-.1,0,-2.62),(-.1,0,-3.42)]},'sez_aperta':{'spruzzo':[(-4.35,0,-.8),(-3.45,0,-.8),(-3.9,0,-.05),(-3.9,0,-1.05)]},'sez_copre':{'due_dita':[(.30,0,LIV),(.30,0,APP_Z+.665)]},'sez_rompe':{'tubo_dx':[(-.28,0,-3.1),(.28,0,-3.1),(0,0,-2.45),(0,0,-3.75)]},
'entra':{'scarico':giro_(.56,ZF),'bolle':[(-.62,-.15,LIV),(.05,-.15,LIV),(-.3,.25,LIV),(-.3,-.55,LIV)],'ventosa_giu':coppa},'colpo':{'bordo':giro_(.70,APP_Z+.02),'ventosa':coppa},'via':{'ventosa':coppa},'soda':{'ventosa':coppa}}
V2=lambda z: [(cx+i,0,q) for cx in CX for i in(-1.55,1.55) for q in(LIV,-1.85)]
W_.update({'brocche':{'acqua_dx':[(x,y,LIV-.09) for x,y in rr(1.52,1.80,.6)],'fondo_dx':[(x,y,-1.745) for x,y in rr(1.30,1.55,.6)]},'sez_cade':{'acqua':V2(0)},'sez_filo':{'tubo_sifone':[(-.26,0,-2.75),(.26,0,-2.75),(0,0,-2.3),(0,0,-3.75)]},'sez_piena':{'tubo_sifone':[(-.26,0,-2.75),(.26,0,-2.75),(0,0,-2.3),(0,0,-3.75)]}})
W_['brocca']={'acqua_dx':[(x,y,LIV) for x,y in rr(1.52,1.80,.6)]}
O={}
import sys
if len(sys.argv)>1: O=json.load(open('/home/claude/corso/ventosa/cerchi.json')); W_={k:v for k,v in W_.items() if k in sys.argv[1:]}
for c in W_:
    pulisci(); d=R[c](); d['anim'](0)
    ACQUA=None if c.startswith('sez') else LIV
    for n,P in W_[c].items(): g=n.startswith('acqua'); O[f'{c}|{n}']=ell(P,1.0 if n in('due_dita','bordo') else .93 if g else 1.12,.0 if n=='due_dita' or g else .008,.0 if n=='due_dita' or g else .014)
O['riempi|rubinetto_']=[.565,.05,.115,.19]; O['prova_acqua|acqua_sx']=O['svuota|acqua_sx']; O['prova_acqua|acqua_dx']=O['svuota|acqua_dx']; O['foto:pinza|pinza']=[.5,.5,.235,.40]; O['sale|rubinetto']=[.565,.05,.115,.19]; O['entra|bolle']=[.472,.51,.062,.095]; O['due|ventosa']=[.228,.572,.148,.262]; O['due|ventosa_wc']=[.838,.555,.15,.27]
json.dump(O,open('/home/claude/corso/ventosa/cerchi.json','w'),indent=0); print(json.dumps(O,indent=0))
