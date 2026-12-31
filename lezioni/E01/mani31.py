






import json as _js31
G31=globals(); K31='/home/claude/corso/lezioni/'
exec(compile(open(K31+'comuni/dita.py').read(),'dita.py','exec'),G31)
def pezzo31(file,da,a=None):
    s=open(K31+file).read(); p=s.index(da); return compile(s[p:s.index(a,p) if a else len(s)],K31+file,'exec')
_ev27=os.environ.get; _cv27=lambda k,s: eval(_ev27(k,s)); va27=lambda i,a,b: sm(min(1.,max(0.,(i-a)/(b-a))))
exec(pezzo31('E08/mani27.py','# >>> MANI','# <<< MANI'),G31)
exec(pezzo31('E08/mani27b.py','class Torcia27:','YT27='),G31)
PRE27=os.environ.get('PRE31',K31+'E01/prese31.json')
_O4=dict(G31); exec(compile(open(K31+'O04/mani18.py').read(),'mani18.py','exec'),_O4); Pugno18=_O4['Pugno18']
def fila31(*P):
    from scipy.interpolate import PchipInterpolator as Q; x,y=zip(*P); q=Q(x,y); return lambda i: float(q(min(x[-1],max(x[0],i))))
def vede31(O,si): [setattr(o,'hide_render',not si) for o in O]
# ---------- A2. I CAPELLI: la sinistra tiene la torcia accesa, la destra scende con la pinza fra le sbarre, stringe e tira su
def mano_torcia31(L,c,as_,si=True):
    c,as_=np.array(c,float),np.array(as_,float)
    if not hasattr(L,'_to'): L._to=L.pugno(c,as_,np.cross(a27(-.80,-.05,.60),as_),1.45); L._c,L._a=c.copy(),as_.copy()
    v=np.cross(L._a,as_); X=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); M=np.eye(4); M[:3,:3]=np.eye(3)+X+X@X/(1+float(L._a@as_)); M[:3,3]=c-M[:3,:3]@L._c; si and L.posa(L._to[0],M@L._to[1],c+a27(-27,3.,21)); vede31(L.O,si)
class Pinza31:
    def __init__(s):
        s.A,s.c=attrezzo('pinza_becchi'); s.O=[o for o in s.A.oggetti('a.pinza_becchi') if o.type=='MESH']; s.c.matrix_basis=W0; bpy.context.view_layer.update(); s.M0=[o.matrix_world.copy() for o in s.O]; s.v=[-1,-1,-1,1,1,1]+[0]*(len(s.O)-6)
        for o in s.O: o['nome']='pinza'
    def posa(s,M,apre=0.):
        for o,m,v in zip(s.O,s.M0,s.v): R=Matrix.Translation((0,6.2,0))@Matrix.Rotation(math.radians(apre*v),4,'Z')@Matrix.Translation((0,-6.2,0)); o.matrix_world=W0@M@R@W9i@m
C_CAP31=((-15,126,85),(.5,80.5,25.5),53,6,(0,74,26))
@ripresa
def e01_capelli():
    Z=bagno_e01(_cv27('CAM31',repr(C_CAP31))); Z.mostra('piletta.capelli',False); T=Torcia27(30,.07); P=Pinza31(); L=Man10('left'); R=Pugno18('right',2.0); H_,_=ciocca9(); M_=melma_vera()
    G=[zolla(rx,ry,rz,40+i,sudd=4) for i,(rx,ry,rz) in enumerate(((.040,.060,.036),(.052,.085,.045),(.036,.055,.034),(.046,.075,.040),(.030,.060,.028)))]; PZ=[(.05,-2.3,.05),(-.12,-4.6,.10),(.12,-7.0,-.06),(-.05,-9.4,.08),(.06,-11.8,0)]; [o.__setitem__('nome','piletta.capelli') for o in G]
    Q1=Matrix.Rotation(math.radians(-24),4,'Z')@Matrix.Rotation(math.radians(14),4,'X')@Matrix.Rotation(math.radians(78),4,'Y'); k=lambda *p: Q1.to_3x3()@Vector(p)
    su=fila31((0,0),(20,0),(26,1.6),(38,8.2),(50,18.),(56,28.),(62,52.),(64,58.)); GI=Vector((-.62,70.9,26.75))
    def anim(f):
        i=f/1.25; h=su(i); s=h/37.; g=va27(i,4.,16.); ch=va27(i,16.2,19.6)
        pc=Vector((.1+.5*math.sin(min(s,1)*7)*min(s,1),73.75+h+.85*(1-va27(i,16.2,20.5)),26.2+s*7)); M=W0@Matrix.Translation(pc)@W0.inverted(); H_.matrix_world=M@Matrix.Rotation(.10*math.sin(s*9),4,'Y')@Matrix.Rotation(-.18*s,4,'X'); H_.hide_render=bool(i>62.4)
        for o,(x_,y_,z_) in zip(G,PZ): o.matrix_world=H_.matrix_world@Matrix.Translation((x_*.1,-z_*.1,y_*.1)); o.hide_render=bool(pc.y+y_<73.0 or i>62.4)
        po=GI+k(0,(1-va27(i,9.,16.))*7.,0)+Vector(((1-g)*15,(1-g)*19,(1-g)*4))+Vector((pc.x-.1,h,s*7)); P.posa(Matrix.Translation(po)@Q1,2.6*(1-ch)*va27(i,10.,15.)); R.tiene(po+k(0,12.8,0),k(0,1,0),(0,-.1,-1),(1,.42,.30),lungo=70.); vede31(P.O+[R.H.mo],3.9<i<62.4)
        v=1-va27(i,.6,8.)+va27(i,56.5,62.6); t=.25*math.sin(i*.27)*va27(i,8.,14.); c,as_=T.posa((-11.5-17*v+t,88.5+5*v,32.+9*v),(.1+.3*t-6*v,72.4,26.5),18.*va27(i,2.,8.)*(1-va27(i,57.,61.))); vede31(T.O,.7<i<62.5); mano_torcia31(L,tuple(c),tuple(as_),.7<i<62.5)
    return dict(n=80,anim=anim,camp=10,lastra=48,mobili=P.O+[H_]+G+T.O+[R.H.mo]+L.O,mar=.03,fuori_no=('mano','pinza','torcia'))
