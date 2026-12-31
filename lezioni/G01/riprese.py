
for _p in ('/home/claude/corso/lezioni/A02/riprese.py','/home/claude/corso/lezioni/comuni/doccia.py'): exec(compile(open(_p).read(),_p,'exec'),globals())
def docciaG(cam=None,via=(),forza=.8):
    Z=importa('G01',togli=('telo','catino','sez','panno_griglia','tubo_giu','silicone.vecchio','cristallo'),nomi={'muro':'piastrelle','muro_lato':'piastrelle','pavimento':'pavimento'}); luce_bagno(forza=forza); [Z.mostra(i,False) for i in via if i in Z.P]
    [setattr(o,'visible_glossy',False) for o in bpy.data.objects if o.type=='LIGHT']
    if cam: cam_cm(*cam)
    return Z
CG_D=((70,172,96),(23,176,28),44,8,(22,190,19)); BUCHI=((0,1),(.33,6),(.63,12),(.90,16))
def fili1(Z,puliti):
    c,n,a,b,R=faccia_ugelli(Z); P=rosa(c,n,a,b,R,BUCHI); rg=np.random.default_rng(4); V=[]; Q=[]; r=[]
    for i,p in enumerate(P):
        u=rg.uniform(); d=n.copy()
        if not puliti and u<.52: continue
        if not puliti and u<.80: d=d+np.array(a)*rg.normal(0,.55)+np.array(b)*rg.normal(0,.55); d/=np.linalg.norm(d)
        k=(300 if puliti else rg.uniform(150,260)); V.append(d*k); Q.append(p); r.append(.075 if puliti else rg.uniform(.035,.07))
    return GettiD(Q,V,r,fondo=8.,seme=3)
@ripresa
def g01_fili():
    Z=docciaG(CG_D); J=fili1(Z,False)
    def anim(f): J.posa(f,1.)
    return dict(n=48,anim=anim,camp=8,lastra=60,mobili=[J.o],mar=.02)
@ripresa
def g01_calcare(): docciaG(((40,184,52),(22,191,17),56,8,(22,193,19))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def g01_cono():
    Z=docciaG(((52,170,58),(21.5,177,11),52,7,(22,177,10))); Z.libera('tubo_doccia.cono'); ax=(Vector((0,-.9135,-.4067))); C0=Z.MW['tubo_doccia.cono'].to_translation()
    def anim(f):
        t=min(1,max(0,fra(f,4,44))); s=sm(fra(f,46,64)); M=Matrix.Translation(ax*(1.5*t+9*s))@Matrix.Translation(C0)@Matrix.Rotation(-t*2*math.pi*2.6,4,ax)@Matrix.Translation(-C0); Z.metti('tubo_doccia.cono',M@Z.MW['tubo_doccia.cono'])
    return dict(n=70,anim=anim,camp=8,lastra=60,mobili=Z.oggetti('tubo_doccia.cono'),mar=.03)
def capo1(Z,forza_):
    Z.mostra('doccetta',False); Z.mostra('tubo_doccia',False); L=[(0,104.5,7.2),(0,80,9),(3,44,20),(14,26,34),(26,33,44),(31,47,48)]; o=tubetto_flex(L,'tubo_doccia'); d=(np.array(L[-1])-np.array(L[-2])); d=d/np.linalg.norm(d)+np.array([.25,-.35,.55]); d/=np.linalg.norm(d); p=np.array(L[-1])+d*1.0; return GettiD([p],[d*(230 if forza_ else 70)],[.62 if forza_ else .30],fondo=7.,n=46,k=14,rompi=.72,seme=2),L
@ripresa
def g01_forte():
    Z=docciaG(((66,72,118),(26,34,42),44,8,(30,42,46))); J,_=capo1(Z,True)
    def anim(f): J.posa(f,sm(fra(f,2,12)),da=2)
    return dict(n=56,anim=anim,camp=8,lastra=60,mobili=[J.o],mar=.02)
@ripresa
def g01_piano():
    Z=docciaG(((66,72,118),(26,34,42),44,8,(30,42,46))); J,_=capo1(Z,False)
    def anim(f): J.posa(f,sm(fra(f,2,12)),da=2)
    return dict(n=56,anim=anim,camp=8,lastra=60,mobili=[J.o],mar=.02)
@ripresa
def g01_aceto():
    banco_b(((4,30,40),(1,-5.4,0),43,10,(0,-5,0)),False); Z=importa('G01',solo=('doccetta',)); luce_p((0,20,20),12.,r=.6); c,n,a,b,R=faccia_ugelli(Z); [setattr(o,'hide_render',o.hide_render) for o in ()]; bl,_=mat('cat1',c=(.05,.24,.55),r=.35,coat=.2); ca_=cil('bacinella1',[(.001,.2),(8.6,.2),(10.4,6.2),(11.0,6.4),(11.0,6.0),(10.7,5.9),(8.9,0),(.001,0)],bl,80); ca_.matrix_world=Matrix.Translation(v3(0,-9,0)); ca_['nome']='bacinella1'; ac=cil('aceto',[(.001,3.6),(9.65,3.6)],m_acqua_ch('aceto1',.30,(.86,.80,.55)),80); ac.matrix_world=Matrix.Translation(v3(0,-9,0)); ac['nome']='aceto'; O=Orologio(14.5,-2.6,-6.0,5.6,-14.); r=Z.P['doccetta']; N0=Vector(n); Q=N0.rotation_difference(Vector((0,-1,0))).to_matrix().to_4x4(); T0=W0@Matrix.Translation((0,0,0))@Q@Matrix.Translation(Vector(-c))@Z.MW['doccetta']
    def anim(f): s=1-sm(fra(f,3,30)); r.matrix_basis=W0@Matrix.Translation((0,-7.4+13*s,0))@Matrix.Rotation(math.radians(-38),4,'Y')@Q@Matrix.Translation(Vector(-c))@Z.MW['doccetta']; O.ore(10+.5*sm(fra(f,36,72)))
    return dict(n=80,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('doccetta')+O.h,mar=.03)
@ripresa
def g01_sfrega():
    Z=docciaG(((44,180,50),(22.5,190.5,18),54,8,(22,193,19))); c,n,a,b,R=faccia_ugelli(Z); A_,s_=attrezzo('spugna'); Cr=Svanisce(Z.oggetti('doccetta.calcare')); Qz=Vector((0,1,0)).rotation_difference(Vector(n)).to_matrix().to_4x4()
    def anim(f): q=1-sm(fra(f,3,16))+sm(fra(f,66,80)); t=f*.32; p=Vector(c)+Vector(n)*(.5+13*q)+Vector(a)*(1.5*math.cos(t))+Vector(b)*(1.5*math.sin(t)); s_.matrix_basis=W0@Matrix.Translation(p)@Qz@Matrix.Rotation(t*.25,4,'Y')@Matrix.Scale(.62,4); Cr.metti(1-sm(fra(f,20,62)))
    return dict(n=84,anim=anim,camp=8,lastra=60,mobili=A_.oggetti('a.spugna')+Z.oggetti('doccetta.calcare'),mar=.03)
@ripresa
def g01_tubi():
    sala_sez(((0,0,20.5),(0,0,0),56,12,(0,0,0)),(.20,.30,.36)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; go,ac,vu=T('gom_t',(.055,.055,.06)),T('tre_t',(.80,.82,.84)),T('buc_t',(.42,.74,.86)); C=lambda x,r,w=0.: [(x+(r+w*(math.sin(3*t+1)*.5+math.sin(5*t)*.3+.5*math.sin(2*t+.6)))*math.cos(t),(r+w*(math.sin(3*t+1)*.5+math.sin(5*t)*.3+.5*math.sin(2*t+.6)))*math.sin(t)) for t in np.linspace(0,2*math.pi,121)]
    for x,ri,w,nm_ in ((-3.6,1.45,0.,'tubo_nuovo1'),(3.6,.42,.26,'tubo_vecchio1')): striscia(P,C(x,2.35),C(x,2.12),ac,0.,nm_); striscia(P,C(x,2.12),C(x,ri,w),go,-.002,nm_); polig(P,C(x,ri,w)[:-1],vu,.004,'acqua')
    for x in (-3.6,3.6):
        for i in range(40): t=2*math.pi*i/40; polig(P,[(x+2.36*math.cos(t+d)*q,2.36*math.sin(t+d)*q) for d,q in ((-.05,1.),(.05,1.),(.05,1.035),(-.05,1.035))],ac,.001,'tubo_nuovo1' if x<0 else 'tubo_vecchio1')
    return dict(n=1,anim=lambda f:None,camp=20,lastra=88)
@ripresa
def g01_bene():
    Z=docciaG(CG_D); Z.mostra('doccetta.calcare',False); J=fili1(Z,True)
    def anim(f): J.posa(f,1.,da=3)
    return dict(n=56,anim=anim,camp=8,lastra=60,mobili=[J.o],mar=.02)
exec(compile(open('/home/claude/corso/lezioni/G01/mani1.py').read(),'mani1.py','exec'),dict(globals()))
