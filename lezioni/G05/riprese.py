
for _p in ('/home/claude/corso/lezioni/G04/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
ECC5=('ecc_c','ecc_f','rosone_c','rosone_f','ghiera_c','ghiera_f','guarn_c','guarn_f','misc')
def attacchi5(Z):
    ot,_=mat('ottone_g7',c=(.74,.53,.21),m=1.,r=.24); fl,_=mat('ottone_f7',c=(.66,.47,.18),m=1.,r=.30); bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); ma,_=mat('malta5',c=(.46,.44,.40),r=.95); O=[]
    for x,n_ in ((-7.5,'attacco_c'),(7.5,'attacco_f')):
        L=[cil(n_,[(1.05,.10),(1.55,.10),(1.62,.02),(1.62,-1.5),(1.05,-1.5)][::-1],ot,48,True),filetto_b(n_,.08,-1.4,1.06,fl,dentro=True,smusso=False,cono=0.),cil(n_,[(1.05,-1.3),(.001,-1.3)][::-1],bu,40),cil(n_,[(1.63,.06),(2.3,.05),(2.3,-.3),(1.63,-.3)][::-1],ma,48,True)]
        for o in L: o.matrix_world=Matrix.Translation(v3(x,110,0))@Matrix.Rotation(math.pi/2,4,'X'); o['nome']=n_
        O+=L
    return O
C5M=((16,122,48),(0,109.6,1),46,9,(0,110,1))
@ripresa
def g05_attacchi(): Z=docciaG(C5M,ECC5+('tubo_doccia',)); attacchi5(Z); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def g05_metro():
    Z=docciaG(((3,118,46),(0,108.6,1),46,9,(0,109,1)),ECC5+('tubo_doccia',)); attacchi5(Z); O,E=metro_v(24); E.matrix_world=Matrix.Translation(v3(-7.5,106.6,.5)); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def g05_canapa():
    banco_b(((4,14,24),(1.4,-6.2,0),52,9,(1.2,-6,.6)),False); Z=importa('G01',solo=('ecc_c',)); Z.libera('ecc_c'); B=[]; bpy.context.view_layer.update(); V=np.concatenate([np.array([v.co[:] for v in o.data.vertices])@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3] for o in Z.oggetti('ecc_c')]); zmin=-V[:,1].max()/K; Z.metti('ecc_c',Matrix.Translation((1.8,-6.0,0))@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Rotation(math.pi,4,'Y')@Matrix.Translation((7.5,-110,-zmin))@Z.MW['ecc_c']) if False else Z.metti('ecc_c',Matrix.Translation((3.6,-6.0,0))@Matrix.Rotation(math.radians(-90),4,'Y')@Matrix.Translation((7.5,-110,-zmin))@Z.MW['ecc_c']); A=Avvolge(m_canapa(),x0=3.45,x1=2.1,r0=1.02,mano=(6.,3.,8.)); A.o.location=A.o.location+Vector((0,0,-.60))
    def anim(f): A.metti(fra(min(88,max(6,f)),6,88),f<92)
    return dict(n=98,anim=anim,camp=8,lastra=60,mobili=[A.o],mar=.03)
@ripresa
def g05_interasse():
    Z=docciaG(((4,120,40),(0,109.0,3),48,8,(0,110,4)),('misc','ghiera_c','ghiera_f','guarn_c','guarn_f','tubo_doccia','rosone_c','rosone_f')); O,E=metro_v(22); E.matrix_world=Matrix.Translation(v3(-7.5,106.8,4.3)); Z.libera('ecc_f'); C=Vector((7.5,110,0))
    def anim(f): a=math.radians(38)*(1-sm(fra(f,8,46))); Z.metti('ecc_f',Matrix.Translation(C)@Matrix.Rotation(a,4,'Z')@Matrix.Translation(-C)@Z.MW['ecc_f'])
    return dict(n=56,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('ecc_f'),mar=.03)
@ripresa
def g05_rosoni():
    Z=docciaG(((18,119,42),(0,109.6,2),48,8,(0,110,3)),('misc','ghiera_c','ghiera_f','guarn_c','guarn_f','tubo_doccia')); S=[]; [Z.libera(i) for i in ('rosone_c','rosone_f')]
    for x in (-7.5,7.5): r=Rivolo([(x+2.5*math.cos(a),110+2.5*math.sin(a),.12) for a in np.linspace(math.radians(-55),math.radians(235),60)],None,.24,.20,m=silicone_b(),norm=(0,0,1),onde=.0,nome='silicone'); r.posa(0,1.); S.append(r.o)
    def anim(f):
        for i,(n_,t0) in enumerate((('rosone_c',4),('rosone_f',26))): e=1-sm(fra(f,t0,t0+24)); Z.metti(n_,Matrix.Translation((4*e*(1 if i else -1),0,14*e))@Z.MW[n_])
    return dict(n=58,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('rosone_c','rosone_f'),mar=.03)
@ripresa
def g05_ghiere():
    Z=docciaG(((13,142,29),(0,109.8,5),44,9,(0,110.5,4.5)),('tubo_doccia',)); [Z.libera(i) for i in ('ghiera_c','ghiera_f')]
    def anim(f):
        for i,(n_,x) in enumerate((('ghiera_c',-7.5),('ghiera_f',7.5))): t=(1-min(1,max(0,fra(f,4+4*i,56+4*i)))); C=Vector((x,110,4.2)); Z.metti(n_,Matrix.Translation(C+Vector((0,0,1.1*t)))@Matrix.Rotation(t*2*math.pi*2.4,4,'Z')@Matrix.Translation(-C)@Z.MW[n_])
    return dict(n=68,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('ghiera_c','ghiera_f'),mar=.03)
@ripresa
def g05_finito(): Z=docciaG(((50,150,172),(10,142,8),34,9,(4,124,8)),('cristallo',)); Z.mostra('doccetta.calcare',False); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
