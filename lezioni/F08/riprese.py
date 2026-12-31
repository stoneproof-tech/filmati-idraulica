
exec(compile(open('/home/claude/corso/lezioni/F05/riprese.py').read(),'/home/claude/corso/lezioni/F05/riprese.py','exec'),globals())
NB={'bd':'bidet','bd.scarico':'attacco_scarico','bd.sifone':'sifone_bd','bd.vite_dx':'vite_bd','bd.vite_sx':'vite_bd','arresto_c.comando':'arresto_c','arresto_f.comando':'arresto_f','flexb_c.dado':'dado_c','flexb_f.dado':'dado_f','flexb_c':'fless_c','flexb_f':'fless_f','flexb_c.codolo':'fless_c','flexb_f.codolo':'fless_f','bd.foro_sx':'foro','bd.foro_dx':'foro','bd.segni':'segni','nm.s0':'scarico_muro','nm.colonna':'colonna','nm.c0':'tubo_calda','nm.f0':'tubo_fredda'}
def rin8():
    for o in bpy.data.objects:
        n=o.get('nome')
        if n in NB: o['nome']=NB[n]
        elif n and n.startswith('mixb'): o['nome']='mixb'
def treccia_m():
    tr=bpy.data.materials.get('treccia_8')
    if tr: return tr
    tr,n=mat('treccia_8',c=(.62,.63,.64),m=1.0,r=.30); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':14.0,'Distortion':.6}); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.5,'Distance':.02}); n.su('Normal',b.outputs[0]); return tr
class Fless:
    def __init__(s,x0,x1,nome): s.x0,s.x1=x0,x1; s.n=60; s.k=14; s.o=oggetto('fless',[(0,0,0)]*(s.n*s.k),[(i*s.k+j,i*s.k+(j+1)%s.k,(i+1)*s.k+(j+1)%s.k,(i+1)*s.k+j) for i in range(s.n-1) for j in range(s.k)],treccia_m()); s.o['nome']=nome
    def posa(s,dz,r=.46,y0=20.8,stacca=(0,0,0)):
        A=Vector((s.x0+stacca[0],y0+stacca[1],3.6+stacca[2])); D=Vector((s.x1,37.6,13.0+dz)); L=34.; B=A+Vector((0,9+3*(1-min(1,dz/30)),0)); C=D+Vector((0,-(7+4*(1-min(1,dz/30))),0)); P=[]
        for i in range(s.n): t=i/(s.n-1); k=1-t; P.append(A*k**3+B*3*k*k*t+C*3*k*t*t+D*t**3)
        V=[]
        for i,p in enumerate(P):
            t=(P[min(s.n-1,i+1)]-P[max(0,i-1)]).normalized(); u=t.cross(Vector((1,0,0))).normalized(); w=t.cross(u)
            for j in range(s.k): a=2*math.pi*j/s.k; V.append(tuple(v3(*(p+u*(r*math.cos(a))+w*(r*math.sin(a))))))
        s.o.data.vertices.foreach_set('co',np.array(V,np.float32).ravel()); s.o.data.update()
def bagno_f08(cam=None,bidet=True,fless=True,sif=True,viti=False,mix=True,amb=.85,aperti=False):
    Z=importa('F08',togli=('telo',)); luce_bagno(amb=amb); [Z.mostra(i,si) for i,si in (('bd',bidet),('mixb',mix and bidet),('bd.sifone',sif and bidet),('bd.vite_dx',viti),('bd.vite_sx',viti),('flexb_c.dado',False),('flexb_f.dado',False))]; [Z.mostra(i,False) for i in ('mixb.calcare','mixb.incrostazione','mixb.cartuccia','mixb.ghiera','mixb.sede','mixb.retina')]; [Z.mostra(i,False) for i in ('bd.silicone','bd.segni','bd.foro_dx','bd.foro_sx')]; Z.mostra('bd.scarico'); [Z.mostra(i,viti) for i in ('bd.vite_dx','bd.vite_sx')]; Z.mostra('bd.sifone',sif and bidet); Z.libera('flexb_c.dado','flexb_f.dado','bd.sifone','bd.vite_dx','bd.vite_sx','bd.mix'); Z.G=[]
    if fless: Z.G=[Fless(-7.5,-1.1,'fless_c'),Fless(7.5,1.1,'fless_f')]; [Z.mostra(i) for i in ('flexb_c.dado','flexb_f.dado')]; [o.__setattr__('hide_render',True) for i in ('flexb_c','flexb_f','flexb_c.codolo','flexb_f.codolo') for o in Z.O[i]]
    aperti or [Z.muovi(k+'.comando',giri=-.25) for k in ('arresto_c','arresto_f')]
    rin8()
    if cam: cam_cm(*cam)
    return Z
PB=('bd','bd.mix','bd.sifone','bd.vite_dx','bd.vite_sx')
def porta_bd(Z,dz,dy=0): [Z.metti(i,Matrix.Translation((0,dy,dz))@Z.MW[i]) for i in PB if i in Z.P]; [g.posa(dz) for g in Z.G]
def mob_bd(Z): return [o for o in Z.oggetti(*[i for i in PB if i in Z.P]) if not o.hide_render]+[g.o for g in Z.G]
DIST=28.
@ripresa
def f08_attacchi():
    Z=bagno_f08(((38,46,92),(0,13,2),52,9,(0,14,4)),bidet=False,fless=False); return dict(n=1,anim=lambda f:None,camp=10,lastra=48,mobili=[])
@ripresa
def f08_prepara():
    Z=bagno_f08(((44,104,206),(0,30,118),50,9,(0,38,112)),fless=False); m,_=mat('cartone',c=(.42,.29,.17),r=.9); nm(scatola('cartone',v3(0,.3,122),(8,8.6,.05),m,.01),'cartone'); porta_bd(Z,86); M0=[Z.P['bd.mix'].matrix_basis.copy()]
    def anim(f): s=1-sm(fra(f,3,34)); Z.metti('bd.mix',Matrix.Translation((16*max(0,s-.4),24*s,86))@Z.MW['bd.mix'])
    return dict(n=42,anim=anim,camp=8,lastra=44,mobili=[o for o in Z.oggetti('mixb') if not o.hide_render],mar=.03)
@ripresa
def f08_dietro():
    Z=bagno_f08(((52,58,-2),(0,24,100),46,9,(0,28,96)),fless=False); [Z.mostra(i,False) for i in ('muro',)]; porta_bd(Z,86); L=[]
    for x,n_ in ((-1.1,'fless_c'),(1.1,'fless_f')): t=tubo(curva([Vector(v3(*p)) for p in ((x,37.6,99),(x*1.2,30,97.5),(x*3.4,20,94),(x*5.2,9,90),(x*6,4,88))],.05,.6),.046,14,treccia_m(),'fl'); t['nome']=n_; L.append(t)
    for o,x in zip(L,(-6.6,6.6)): V,F=tornio([(.045,0),(.10,0),(.10,.13),(.045,.13)],6); ni,_=mat('nichel_8',c=(.70,.69,.66),m=1.0,r=.22); d=oggetto('dado_8',V,F,ni,False); d.location=v3(x,3.4,87.8); d.rotation_euler=(.4,0,0); d['nome']='dado_c' if x<0 else 'dado_f'
    m,_=mat('parete_b',c=(.62,.60,.57),r=.8); nm(scatola('retro',v3(0,100,230),(60,.6,40),m),'muro'); return dict(n=1,anim=lambda f:None,camp=10,lastra=44,mobili=[])
@ripresa
def f08_avvicina():
    Z=bagno_f08(((96,78,128),(0,18,46),42,10,(0,20,46)),fless=False)
    def anim(f): porta_bd(Z,mix(86,DIST,sm(fra(f,3,44))))
    return dict(n=50,anim=anim,camp=8,lastra=40,mobili=mob_bd(Z),mar=.03)
C8_FLEX=((62,70,56),(0,20,10),46,8,(-4,20,8))
def _stringi(i,x,g_,cam):
    Z=bagno_f08(cam); porta_bd(Z,DIST); A_,c=attrezzo('chiave_fissa'); altro=1-g_
    if i=='flexb_c.dado': Z.G[1].o.hide_render=True; Z.mostra('flexb_f.dado',False)
    def anim(f):
        s=1-sm(fra(f,2,14)); t=1-min(1,max(0,fra(f,14,34))); Z.G[g_].posa(DIST,stacca=(2*s,2.4*s+1.0*t,5*s)); Z.metti(i,Matrix.Translation((2*s,2.4*s+1.0*t,5*s))@Matrix.Translation((x,20.3,3.6))@Matrix.Rotation(-2.5*2*math.pi*(1-t)-math.radians(90)*sm(fra(f,44,54)),4,'Y')@Matrix.Translation((-x,-20.3,-3.6))@Z.MW[i])
        e=sm(fra(f,33,43)); u=sm(fra(f,56,66)); q=1-e+u; a=math.radians(12-88*sm(fra(f,44,54))); [setattr(o,'hide_render',bool(e<.004)) for o in A_.oggetti('a.chiave_fissa')]; c.matrix_basis=W0@Matrix.Translation((x+16*(1-e)-62*u,20.3+20*(1-e)+6*u*u,3.6+58*(1-e)+6*u+40*u*u))@Matrix.Rotation(a+math.radians(90),4,'Y')
    return dict(n=70,anim=anim,camp=8,lastra=40,mobili=[Z.G[g_].o]+Z.oggetti(i)+A_.oggetti('a.chiave_fissa'),mar=.03)
@ripresa
def f08_calda(): return _stringi('flexb_c.dado',-7.5,0,C8_FLEX)
@ripresa
def f08_fredda(): return _stringi('flexb_f.dado',7.5,1,((68,70,56),(4,20,10),46,8,(6,20,8)))
@ripresa
def f08_spingi():
    Z=bagno_f08(((94,58,62),(0,17,22),44,9,(4,16,20)))
    def anim(f): porta_bd(Z,DIST*(1-sm(fra(f,4,48))))
    return dict(n=54,anim=anim,camp=8,lastra=40,mobili=mob_bd(Z),mar=.03)
@ripresa
def f08_fori():
    Z=bagno_f08(((34,72,104),(0,3,36),46,9,(0,1,38)),bidet=False,fless=False); Z.mostra('bd'); L=contorno(bvh_di(Z.O['bd']),.6,(0,34),-128,128,70); Z.mostra('bd',False); m,_=mat('grafite',c=(.05,.05,.06),r=.6); g=Rivolo([(x+.35*math.sin(math.radians(a)),.06,z+.35*math.cos(math.radians(a))) for x,_,z,a in L[::-1]],None,.16,.03,m=m,onde=0,nome='segni',norm=(0,1,0)); g.posa(0,1.); mm,_=mat('nylon',c=(.50,.52,.55),r=.45); V,F=tornio([(.001,-.40),(.036,-.40),(.044,-.30),(.046,-.02),(.064,-.02),(.064,.0),(.030,.0),(.028,-.30),(.001,-.30)],32)
    for x in (10.8,-10.8): Buco_(x,40,.52); o=oggetto('tass',V,F,mm); o['nome']='foro'; o.location=v3(x,.13,40)
    return dict(n=1,anim=lambda f:None,camp=10,lastra=48,mobili=[])
@ripresa
def f08_viti():
    Z=bagno_f08(C5_VITE,viti=True); porta_bd(Z,0); ax=(1,.5,0); A_,c=attrezzo('cacciavite_croce')
    def anim(f): g=1-min(1,max(0,fra(f,14,52))); e=sm(fra(f,2,12)); u=sm(fra(f,54,66)); chiave_su(c,(8.3,3.75,40),ax,-g*4*2*math.pi,1.9+1.6*g+(1-e)*26+u*26); Z.metti('bd.vite_dx',Matrix.Translation(Vector(ax).normalized()*1.6*g)@Z.MW['bd.vite_dx'])
    return dict(n=68,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.cacciavite_croce')+Z.oggetti('bd.vite_dx'),mar=.03)
GET=110
C8_GET=((46,96,104),(0,38,32),50,9,(0,40,34))
def acqua_getto():
    Z=bagno_f08(fless=False); porta_bd(Z,0); bpy.context.view_layer.update(); n=math.ceil(GET/PASSO); fl=FX.Flusso('f08_get',tuple(v3(-16.5,22,62)),tuple(v3(16.5,46.5,15)),dx=.045,passi=2*n-1,assesta=2,ss=4,flip=.86,nmax=900000); fl.solido(*[o for o in Z.O['bd'] if not o.hide_render and len(o.data.vertices)>400]); fl.fonte(tuple(v3(0,44.8,27.6)),.085,(0,-9.0,-11.0),da=8,a=2*n-56,apre=8,agita=.05); fl.lancia(); os.environ.get('SOLO') or FX.pelli('f08_get')
R_ACQUA['f08_get']=acqua_getto
@ripresa
def f08_getto():
    Z=bagno_f08(C8_GET,fless=False,aperti=True); porta_bd(Z,0); w=FX.AcquaF('f08_get',acqua(sporca=.05,nome='acqua_v')); n=math.ceil(GET/PASSO); j=tubo([tuple(v3(0,45.3-110*t-490*t*t,27.2+90*t)) for t in np.linspace(0,.088,18)],[.075-.0012*i for i in range(18)],16,acqua(sporca=.42,nome='getto_b8',tinta=(.92,.95,.96)),'getto'); j['nome']='acqua'
    def anim(f): w.posa(min(round(f/PASSO),n-1)); k=round(f/PASSO); j.hide_render=not(5<=2*k<2*n-54); a=.30*(sm(fra(f,2,9))-sm(fra(f,GET-38,GET-30))); Z.muovi('mixb.leva',asse=(1,0,0),perno=(0,-1.4,-2),ang=-a)
    return dict(n=GET,anim=anim,camp=8,lastra=40,mobili=[w.o,j]+[o for o in Z.oggetti('mixb.leva') if not o.hide_render],mar=.02)
@ripresa
def f08_vuota():
    Z=bagno_f08(C8_GET,fless=False,aperti=True); porta_bd(Z,0); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); YL=np.arange(29.4,36.3,.4); nt,nr=96,34; TB=np.zeros((len(YL),nt)); sc=bpy.context.scene
    for i,y in enumerate(YL):
        for k in range(nt):
            t=2*math.pi*k/nt; d=(math.sin(t),math.cos(t)); ok,loc,*_r=sc.ray_cast(dg,v3(0,y,38),(v3(d[0],0,d[1])-v3(0,0,0)).normalized()); TB[i,k]=min(26,math.hypot(loc.x/K,-loc.y/K-38)) if ok else (TB[i,k-1] if k else 7)
    rho=np.linspace(0,1,nr)**.8; T=np.linspace(0,2*math.pi,nt,endpoint=False); V0=[(0,0,0)]*(nr*nt); F=[(j*nt+k,j*nt+(k+1)%nt,(j+1)*nt+(k+1)%nt,(j+1)*nt+k) for j in range(nr-1) for k in range(nt)]; o=oggetto('acqua_bd',V0,F,acqua(sporca=.20,nome='acqua_bd',tinta=(.66,.80,.86))); o['nome']='acqua'
    def anim(f):
        t=fra(min(70,max(7,f)),7,70); liv=35.4-6.0*t**1.15; g=sm(fra(f,8,18)); R_=np.array([np.interp(liv,YL,TB[:,k]) for k in range(nt)])*1.012; r=rho[:,None]*R_[None,:]; y=liv-1.5*g*np.exp(-(r/1.9)**1.15)+.05*np.sin(r*1.3-f*.5+2*T[None,:])*np.exp(-r/12)*(.4+.6*g); X=r*np.sin(T)[None,:]; Z_=38+r*np.cos(T)[None,:]; o.data.vertices.foreach_set('co',np.stack([X*K,-Z_*K,y*K],-1).astype(np.float32).ravel()); o.data.update(); o.hide_render=bool(t>.99)
    return dict(n=84,anim=anim,camp=8,lastra=40,mobili=[o],mar=.02)
@ripresa
def f08_carta():
    Z=bagno_f08(((64,50,34),(3,16,5),50,8,(5,18,5)),aperti=True); porta_bd(Z,0); A_,c=attrezzo('carta')
    def anim(f): e=sm(fra(f,2,14)); g=sm(fra(f,24,38)); u=sm(fra(f,46,56)); x,y,z=mix(9.8,4.6,g),mix(20.2,8.6,g),mix(5.4,5.6,g); q=1-e+u; c.matrix_basis=W0@Matrix.Translation((x+44*q,y+2*q+2.0*math.sin(math.pi*g),z))@Matrix.Rotation(math.radians(74),4,'Y')@Matrix.Rotation(math.radians(80),4,'X')@Matrix.Diagonal((.55,.55,.55,1))
    return dict(n=60,anim=anim,camp=8,lastra=44,mobili=A_.oggetti('a.carta'),mar=.03)
@ripresa
def f08_silicone():
    Z=bagno_f08(((48,54,104),(3,6,40),46,8,(6,2,44)),viti=True,aperti=True); porta_bd(Z,0); T=bvh_di(Z.O['bd']); L=contorno(T,.5,(0,34),-118,118,64); g=Rivolo([(x,.35,z) for x,_,z,_ in L[::-1]],T,.55,.42,m=silicone_m(),onde=.0,nome='silicone',verso=(0,40,120)); A_,c=attrezzo('pistola_silicone'); q=[(x,z,a) for x,_,z,a in L[::-1]]
    def anim(f):
        t=fra(min(72,max(8,f)),8,72)*.93; g.posa(0,max(.0,t)); i=(len(q)-1)*t; k=int(i); r=i-k; x,z,a=[mix(q[k][j],q[min(len(q)-1,k+1)][j],r) for j in range(3)]; e=sm(fra(f,1,8)); u=sm(fra(f,73,84)); an=math.radians(a); d=(math.sin(an),math.cos(an)); h=80*(1-e)+64*u; c.matrix_basis=W0@Matrix.Translation((x+d[0]*(.5+h),.7+h*.6,z+d[1]*(.5+h)))@Matrix.Rotation(an+.5,4,'Y')@Matrix.Rotation(math.radians(48),4,'X')
    return dict(n=86,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.pistola_silicone')+[g.o],mar=.03)
