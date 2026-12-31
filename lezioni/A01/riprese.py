
for _p in ('/home/claude/corso/lezioni/A10/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
C1A=((0,46,36),(0,-9,1.5),41,12,(0,-8,2))
def steso(tipo,x,z,ry=90.,h=.8,rx=0.,rz=0.): return in_borsa(tipo,x,-9+h,z,ry=ry,rx=rx,rz=rz,tip='libero')
@ripresa
def a01_girare(): banco_b(C1A,False); steso('chiave_rullino',-21,-9); steso('pappagallo',-10.5,-8,h=1.); steso('giratubi',0.5,-11,h=1.1); steso('chiave_fissa',11,-9,h=.35); steso('brugola',20,-4,h=.15,rx=0); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a01_tagliare(): banco_b(((0,48,38),(0,-9,.5),40,12,(0,-8,2)),False); steso('seghetto',10,-15.5,ry=0,h=1.3,rx=90); steso('forbice_tubi',-25,-11.5,h=1.); steso('tagliatubi',-13,4.5,ry=0,h=1.5); steso('calibro',5,3.2,ry=0,h=.25); steso('torcia',26,14,ry=0,h=2.0,rx=-90); steso('livella',-1,14.5,ry=0,h=1.3,rx=-90); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def a01_scorta():
    banco_b(((0,38,34),(0,-9,1.5),41,12,(0,-8,2)),False); anelli7(-20,2.); O=scatoletta(-17,-9,-6,14,5,9,'GUARNIZIONI',(.10,.34,.12)); tubetto_flex([(-6,-8.4,-8),(2,-8.4,-9),(9,-8.4,-5),(9,-8.4,2),(2,-8.4,4),(-6,-8.4,1)]); tubetto_flex([(-6,-8.4,10),(2,-8.4,8.5),(9,-8.4,10)]); C=Collare5() if 'Collare5' in globals() else None
    C.apri(38); C.E.matrix_world=Matrix.Translation(v3(20,-7.4,-2))@Matrix.Rotation(math.radians(24),4,'Z')@Matrix.Rotation(math.radians(58),4,'X')
    return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
