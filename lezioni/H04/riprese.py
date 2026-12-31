
for _p in ('/home/claude/corso/lezioni/H03/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CH4=((22,46,132),(10,13,62),46,8,(10,12,64)); CH4V=((42,46,124),(11,6.6,68),46,8,(10,7,66))
def davanti4(cam=CH4,via=(),bac=False):
    Z=importa('H04',togli=('telo','cas','bacinella'),nomi={'muro':'piastrelle','muro_lato':'muro_casa','pavimento':'pavimento'}); luce_bagno(); area('davanti',v3(60,170,260),v3(10,30,60),(8,8),900,(1,.98,.95)); [Z.mostra(i,False) for i in via if i in Z.P]; cam_cm(*cam); torcia_luce((cam[0][0]+14,cam[0][1]+16,cam[0][2]+8),cam[1],26); return Z
def bacinella4(x=10.,z=80.5,y1=0.):
    ro,_=mat('bac4',c=(.42,.03,.02),r=.30,coat=.35); H4=3.0; o=estrudi('bacinella4',[(0,0)],0,1,ro) if False else None; O=[scat('bacinella4',x-17,x+17,.1,.5,z-14.5,z+14.5,ro,.2)]
    for x0,x1,z0,z1 in ((x-17.6,x-17,z-15.1,z+15.1),(x+17,x+17.6,z-15.1,z+15.1),(x-17.6,x+17.6,z-15.1,z-14.5),(x-17.6,x+17.6,z+14.5,z+15.1)): O.append(scat('bacinella4',x0,x1,.1,H4,z0,z1,ro,.25))
    m=acqua(sporca=1.3,nome='grigia4',tinta=(.34,.37,.36)); w=scat('acqua',x-17.05,x+17.05,.4,.42,z-14.55,z+14.55,m,.0); w['nome']='acqua'; me=w.data; V0=np.array([v.co[:] for v in me.vertices]); zt=V0[:,2].max()
    def livello(y):
        w.hide_render=y<.06; V=V0.copy(); V[V[:,2]>zt-1e-5,2]+=y*K; me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.update()
    livello(y1); return O[0],w,livello
def lanug4(M0,n=260,rx=1.5,ry=1.0,rz=.45,seme=8,nome='lanugine4'):
    rg=np.random.default_rng(seme); cu=bpy.data.curves.new('lan4','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0040; cu.bevel_resolution=1; cu.resolution_u=2; la,_=mat('lan4',c=(.20,.20,.23),r=1.)
    for _ in range(n):
        t=rg.uniform(0,6.28); q=rg.uniform(0,1)**.6; p=np.array([q*rx*math.cos(t),q*ry*math.sin(t),rz*rg.uniform(.1,1)*(1.05-q*.6)]); sp=cu.splines.new('POLY'); sp.points.add(8); d=rg.normal(0,1,3)*(.16,.16,.08)
        for j in range(9): sp.points[j].co=(*(p*K),1); d=d*.75+rg.normal(0,1,3)*(.11,.11,.055); p=p+d; p[2]=max(.05,p[2])
    cu.materials.append(la); o=bpy.data.objects.new(nome,cu); bpy.context.scene.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; o.matrix_world=M0; return o
def moneta_(nome,r,h,m): o=cil(nome,[(.001,-h),(r-.05,-h),(r,-h+.04),(r,h-.04),(r-.05,h),(.001,h)],m,56,False,False); o['nome']=nome; return o
def filtro4(sporco=True):
    bl,_=mat('fbl4',c=(.02,.10,.42),r=.35,coat=.2); gr,_=mat('fgr4',c=(.55,.56,.57),r=.45); go,_=mat('gom5',c=(.03,.03,.032),r=.5); O=[]; N='lav.filtro'
    O+=[cil(N,[(.001,.0),(3.2,.0),(3.35,.12),(3.35,1.0),(3.2,1.15),(.001,1.15)],bl,72),scatola(N,(0,0,1.75*K),(5.2*K,1.0*K,1.5*K),bl,.03),cil(N,[(.001,0),(2.45,0),(2.45,-2.0),(.001,-2.0)][::-1],gr,64),filetto_b(N,-1.9,-.9,2.42,gr,passo=.5,prof=.2,cono=0.,smusso=False),cil(N,[(.001,-7.4),(2.05,-7.4),(2.05,-6.9),(.001,-6.9)][::-1],gr,56)]
    for k in range(9): t=2*math.pi*k/9; O.append(scatola(N,(1.95*K*math.cos(t),1.95*K*math.sin(t),-4.5*K),(.26*K,.34*K,5.2*K),gr,.008)); O[-1].rotation_euler=(0,0,t)
    g_=cil('guarnizione4',[(2.42,-.62),(2.72,-.62),(2.84,-.44),(2.72,-.26),(2.42,-.26)],go,64,True); g_['nome']='guarnizione4'
    for t in np.linspace(0,2*math.pi,19)[:-1]: b=scatola(N,(3.33*K*math.cos(t),3.33*K*math.sin(t),.58*K),(.16*K,.34*K,.9*K),bl,.008); b.rotation_euler=(0,0,t); O.append(b)
    [o.__setitem__('nome',N) for o in O]; O.append(g_)
    if sporco:
        la=lanug4(Matrix.Translation((0,.0,-5.4*K))@Matrix.Rotation(math.pi/2,4,'X'),420,1.9,2.4,1.9,5,'lav.sporco'); la.matrix_world=Matrix.Translation((0,.10,-4.4*K))@Matrix.Rotation(math.pi/2,4,'X'); mo,_=mat('mon4',c=(.62,.44,.16),m=1.,r=.30); m1=moneta_('lav.sporco',1.1,.09,mo); m1.matrix_world=Matrix.Translation((.9*K,-1.7*K,-4.4*K))@Matrix.Rotation(1.25,4,'X')@Matrix.Rotation(.5,4,'Y'); f_=tubo([Vector(p)*K for p in ((-2.3,-1.6,-3),(-1.2,-2.2,-4.2),(.4,-2.3,-5.6),(.9,-2.4,-6.6))],.0075,8,mat('for4',c=(.03,.03,.035),m=.6,r=.35)[0],'lav.sporco'); f_['nome']='lav.sporco'; O+=[la,m1,f_]
    g=gruppo_t(O,None); return g,O
def vano4(Z):
    gr,_=mat('van4',c=(.50,.51,.52),r=.5); bu,_=mat('bui4',c=(.035,.035,.04),r=.8); a=scat('lavatrice',3.6,16.4,2.2,12.6,62.6,63.72,gr,.3); b=cil('lavatrice',[(3.45,0),(3.95,0),(4.05,.1),(4.05,.45),(3.95,.55),(3.45,.55)],gr,72,True); b.matrix_world=Matrix.Translation(v3(10,7.4,63.70))@Matrix.Rotation(math.pi/2,4,'X'); c=cil('lavatrice',[(.001,0),(3.5,0)],bu,56); c.matrix_world=Matrix.Translation(v3(10,7.4,63.76))@Matrix.Rotation(math.pi/2,4,'X'); [o.__setitem__('nome','lavatrice') for o in (a,b,c)]; return a,b,c
def posa4(g,giri=0.,fuori=0.,d=(0,0,0),incl=0.): g.matrix_world=Matrix.Translation(v3(10+d[0],7.4+d[1],63.9+fuori+d[2]))@Matrix.Rotation(math.radians(incl),4,'X')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(-giri*2*math.pi,4,'Z')
VIAF=('lav.sportello','lav.filtro','lav.sporco')
@ripresa
def h04_macchina(): davanti4(((96,96,246),(4,42,40),36,10,(0,44,60))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h04_sportello():
    Z=davanti4(); mo,_=mat('mon4',c=(.62,.44,.16),m=1.,r=.25); m=cil('moneta4',[(.001,-.12),(1.25,-.12),(1.32,-.05),(1.32,.05),(1.25,.12),(.001,.12)],mo,64); m['nome']='moneta4'; Z.libera('lav.sportello'); bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('lav.sportello')])/K; x0,x1,y0,y1,z1=V[:,0].min(),V[:,0].max(),V[:,2].min(),V[:,2].max(),(-V[:,1]).max()
    def anim(f): e=1-sm(fra(f,3,16)); l=sm(fra(f,16,30)); s=sm(fra(f,30,52)); m.matrix_world=Matrix.Translation(v3((x0+x1)/2+3*e+.6*l,y1+.1+5*e-.7*l+16*sm(fra(f,30,44)),z1+.7+7*e+.5*l+8*sm(fra(f,30,44))))@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Rotation(math.radians(-35*l),4,'X'); a=min(1.,l*.12+s); Z.metti('lav.sportello',Matrix.Translation((0,y0,z1))@Matrix.Rotation(math.radians(104*a),4,'X')@Matrix.Translation((0,-y0,-z1))@Z.MW['lav.sportello'])
    return dict(n=60,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('lav.sportello')+[m],mar=.03)
def svita4(f0,f1,f2):
    pass
@ripresa
def h04_piano():
    Z=davanti4(CH4V,via=VIAF); vano4(Z); g,O=filtro4(); o,w,L=bacinella4(); m=acqua(sporca=.55,nome='grigia5b',tinta=(.58,.62,.62)); P=[(10+a,3.95+.10*a*a,65.0) for a in np.linspace(-2.6,2.6,9)]; J=VeloD(P,[(a*4.,-6,42.) for a in np.linspace(-2.6,2.6,9)],m,fondo=1.0,sp=.42,seme=4); sp=Spruzzi(40,6,(.08,.20))
    def anim(f):
        t=.5*sm(fra(f,3,16))-.5*sm(fra(f,54,68)); fz=sm(fra(f,9,18))*(1-sm(fra(f,56,66))); posa4(g,t,.9*t); y=.05+2.1*fra1(min(64,max(12,f)),12,64); L(y); J.fo=.45+y; J.posa(f,fz,da=9,fino=66); sp.posa(f,(10,.45+y,71.5),fz*.6)
    return dict(n=76,anim=anim,camp=8,lastra=64,mobili=O+[J.o,w]+sp.o,mar=.03)
def roba4(M0):
    mo,_=mat('mon4',c=(.62,.44,.16),m=1.,r=.30); mg,_=mat('mon5',c=(.55,.56,.58),m=1.,r=.25); bo,_=mat('bot4',c=(.02,.10,.30),r=.3); ca,n=mat('cal4',c=(.72,.30,.38),r=.95); la,_=mat('lan4',c=(.24,.24,.27),r=1.); O=[]
    def met(o,x,y,z,*R): o['nome']=o.name.split('.0')[0]; o.matrix_world=M0@Matrix.Translation(Vector((x,y,z))*K); [setattr(o,'matrix_world',o.matrix_world@Matrix.Rotation(math.radians(a),4,b)) for a,b in R]; O.append(o)
    disco=moneta_
    met(disco('moneta4',1.25,.10,mo),-2.6,.3,.12,(8,'X')); met(disco('moneta4',1.10,.09,mg),-1.0,-1.5,.12,(-6,'Y')); met(disco('moneta4',.95,.08,mo),-1.4,.9,.34,(14,'Y')); b=disco('bottone4',.75,.12,bo); met(b,1.3,-1.8,.14)
    f_=tubo([Vector(p)*K for p in ((0,0,.1),(1.2,.1,.1),(2.6,.0,.1),(3.4,-.1,.12),(3.7,.15,.12),(3.4,.40,.12),(2.6,.34,.1),(1.2,.45,.1),(0,.55,.1))],.0075,10,mat('for4',c=(.03,.03,.035),m=.6,r=.35)[0],'forcina4'); met(f_,.9,1.0,.05,(-24,'Z'))
    rg=np.random.default_rng(8); me=bpy.data.meshes.new('calz4'); V=[];F=[]; nu,nv=22,20
    for i in range(nu+1):
        u=i/nu; cx,cy=(-2.6+4.4*u,0.) if u<.62 else (.13+2.0*(u-.62)/.38*.55,-2.3*((u-.62)/.38)**1.2); r=.95*(1-.18*u)*(1 if u<.94 else .75)
        for j in range(nv): t=2*math.pi*j/nv; w=.16*math.sin(3*t+5*u)+.12*math.sin(9*u+2*t); V.append(((cx+(0 if u<.62 else (r+w)*.7*math.cos(t)))*K,(cy+(r+w)*math.cos(t)*(1 if u<.62 else .5))*K,(.42+(.40+.3*w)*math.sin(t))*K))
    for i in range(nu):
        for j in range(nv): F.append((i*nv+j,i*nv+(j+1)%nv,(i+1)*nv+(j+1)%nv,(i+1)*nv+j))
    F.append(tuple(range(nu*nv,nu*nv+nv))); me.from_pydata(V,[],F); me.materials.append(ca); [setattr(p,'use_smooth',True) for p in me.polygons]; k_=bpy.data.objects.new('calzino4',me); bpy.context.scene.collection.objects.link(k_); met(k_,3.6,2.0,.05,(16,'Z'))
    l=lanug4(M0@Matrix.Translation((-4.3*K,-2.0*K,0)),420,1.7,1.2,.8); O.append(l); return O
@ripresa
def h04_roba(): banco_b(((0,17,17),(0,-8.6,.4),52,10,(0,-9,0)),False); roba4(Matrix.Translation(v3(0,-9,0))); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h04_estrai():
    Z=davanti4(CH4V,via=VIAF); vano4(Z); g,O=filtro4(); bacinella4(y1=2.1)
    def anim(f): t=min(1,max(0,fra1(f,3,34))); s=sm(fra(f,36,62)); posa4(g,2.0*t,1.6*t+13*s,(4*s,6.5*s,0),-24*s)
    return dict(n=70,anim=anim,camp=8,lastra=64,mobili=O,mar=.03)
def pompa4(cam=((0,.4,17),(0,0,0),50,10,(0,0,-.6)),bloccata=False):
    luce_stanza('apartment',200,.8,[('su',v3(20,60,60),v3(0,0,0),(5,5),520,(1,.98,.95)),('sx',v3(-60,30,60),v3(0,0,0),(5,5),240,(.95,.97,1))]); pl,_=mat('pla4',c=(.30,.31,.33),r=.42); bi,_=mat('ven4',c=(.70,.70,.66),r=.38,sss=.1); bu,_=mat('bui4',c=(.05,.05,.055),r=.7); sc=scatola('lavatrice',v3(0,0,-9.),(9,.6,6),mat('fro4',c=(.70,.71,.72),r=.35,coat=.3)[0],.0) if False else None
    a=cil('lavatrice',[(3.4,0),(9,0),(9,-.6),(3.9,-.6),(3.8,-1.2),(3.4,-5.0),(3.2,-5.2),(3.2,-7.5),(.001,-7.5)][::-1],pl,96); a.matrix_world=Matrix.Rotation(math.pi/2,4,'X'); a['nome']='lavatrice'; O=[cil('ventolina4',[(.001,0),(.75,0),(.75,1.3),(.55,1.55),(.001,1.6)][::-1] if False else [(.75,0),(.75,1.3),(.55,1.55),(.001,1.6)],bi,48)]
    for k in range(6): t=2*math.pi*k/6; q=scatola('ventolina4',(1.55*K*math.cos(t),1.55*K*math.sin(t),.65*K),(1.9*K,.20*K,1.25*K),bi,.012); q.rotation_euler=(0,0,t); O.append(q)
    g=gruppo_t(O,None); [o.__setitem__('nome','ventolina4') for o in O]; g.matrix_world=Matrix.Translation(v3(0,0,-7.3))@Matrix.Rotation(math.pi/2,4,'X'); cam_cm(*cam); return g,O
@ripresa
def h04_ventola():
    g,O=pompa4(((1.5,2.2,19),(0,0,-2),50,9,(0,0,-5.6))); B=g.matrix_world.copy(); le,_=mat('bac_l',c=(.52,.33,.16),r=.6); b=tubo([Vector((0,0,0)),Vector((0,0,1.9))],.030,16,le,'bacchetta4'); b['nome']='bacchetta4'
    def anim(f):
        e=1-sm(fra(f,2,14)); u=max(0,min(1,(f-16)/40.))*5; j=math.floor(u); a=(j+sm(min(1,(u-j)/.45)))*math.radians(60); g.matrix_world=B@Matrix.Rotation(-a,4,'Z'); q=math.radians(66)-(a%math.radians(60)); x,y=2.15*math.cos(q),2.15*math.sin(q); p=v3(x+2*e,y+2*e,-5.9+9*e); d=(v3(9,12,10)-v3(0,0,-6)).normalized(); b.matrix_world=Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()
    return dict(n=64,anim=anim,camp=8,lastra=64,mobili=O+[b],mar=.03)
@ripresa
def h04_guarn():
    banco_b(((5,13,17),(-.6,-6.2,.2),50,10,(0,-6,1)),False); g,O=filtro4(False); g.matrix_world=Matrix.Translation(v3(1.6,-5.6,0))@Matrix.Rotation(math.radians(-22),4,'Z')@Matrix.Rotation(math.radians(90),4,'Y'); ca_,_=mat('cap5',c=(.02,.014,.01),r=.5); H=[tubo([g.matrix_world@(Vector((2.92*math.cos(t+q),2.92*math.sin(t+q),-.45+.35*math.sin(3*q+k)))*K) for q in np.linspace(-.6,.6,14)],.007,6,ca_,'capello5') for k,t in enumerate((2.6,3.2,3.9))]; [h.__setitem__('nome','capello5') for h in H]; A_,c=attrezzo('spugna'); q0=g.matrix_world@(Vector((-3.0,0,-.45))*K); p0=Vector(in_cm(q0))
    def anim(f): e=1-sm(fra(f,3,18))+sm(fra(f,54,68)); s=math.sin((min(54,max(18,f))-18)*.42); c.matrix_basis=W0@Matrix.Translation(p0+Vector((-3*e,.05+5*e,1.7*s+4*e)))@Matrix.Rotation(math.radians(22),4,'Y')@Matrix.Scale(.40,4); [setattr(h,'hide_render',f>24+k*9) for k,h in enumerate(H)]
    return dict(n=74,anim=anim,camp=8,lastra=64,mobili=A_.oggetti('a.spugna')+H,mar=.03)
@ripresa
def h04_piegato():
    sala_sez(((0,-.2,23),(0,-.2,0),56,11,(0,0,0)),(.055,.075,.095)); P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1)); T=tinta_taglio; mu,ma,mb,tu,aq=T('mur2',(.60,.33,.22)),T('mac5',(.80,.81,.82)),T('mac7',(.52,.54,.57)),T('pvc9',(.44,.45,.47)),T('grig4',(.36,.39,.38)); polig(P,[(-9.5,-7),(-3.4,-7),(-3.4,7),(-9.5,7)],mu,0.,'muro_t2'); polig(P,[(-3.4,-7),(-3.15,-7),(-3.15,7),(-3.4,7)],T('int5',(.82,.80,.76)),-.001,'muro_t2'); M_=[polig(P,[(0,-5.6),(8.6,-5.6),(8.6,4.6),(0,4.6)],ma,.002,'lavatrice'),polig(P,[(.35,-5.2),(8.2,-5.2),(8.2,3.6),(.35,3.6)],mb,.001,'lavatrice'),polig(P,[(5.2+2.3*math.cos(t),-.8+2.3*math.sin(t)) for t in np.linspace(0,2*math.pi,40)[:-1]],ma,-.001,'lavatrice'),polig(P,[(5.2+1.9*math.cos(t),-.8+1.9*math.sin(t)) for t in np.linspace(0,2*math.pi,40)[:-1]],aq,-.002,'acqua')]; Mm=[m.matrix_world.copy() for m in M_]; X0=(-2.62,-.9); Y=np.linspace(-4.6,7,60); S=[]
    for k in np.linspace(0,1,9):
        xm=X0[0]+(X0[1]-X0[0])*k; g_=xm+3.15; w=np.minimum(1.5,np.where((Y>-5.6)&(Y<4.6),np.maximum(.44,g_-.04),1.5)); w=np.convolve(np.pad(w,4,'edge'),np.ones(9)/9,'valid'); w=np.where((Y<4.2),np.minimum(w,max(.44,g_-.04)),w); l=[(-3.13,y) for y in Y]; r=[(-3.13+b,y) for b,y in zip(w,Y)]; q=[polig(P,l+r[::-1],tu,-.004,'tubo_scarico_lav')]; i=np.maximum(.02,w-.36); lo=[(-3.13+(b-c)/2,y) for b,c,y in zip(w,i,Y)]; ro=[(-3.13+(b+c)/2,y) for b,c,y in zip(w,i,Y)]; q.append(polig(P,lo+ro[::-1],T('buio5',(.03,.035,.04)),-.006,'tubo_scarico_lav')); q.append(polig(P,lo+ro[::-1] if k>.45 else lo[:14]+ro[:14][::-1],aq,-.008,'acqua')); q.append(polig(P,[(xm-.02,-4.6),(xm-.02,-4.6+.02),(-1.7,-4.6+.02),(-1.7,-4.6)],tu,-.002,'tubo_scarico_lav')); S.append(q)
    def anim(f): k=sm(fra(f,18,50)); j=int(round(k*8)); xm=X0[0]+(X0[1]-X0[0])*j/8.; [setattr(o,'matrix_world',Matrix.Translation(v3(xm,0,0))@b) for o,b in zip(M_,Mm)]; [setattr(o,'hide_render',i!=j) for i,L in enumerate(S) for o in L]
    return dict(n=62,anim=anim,camp=8,lastra=48,mobili=M_+[o for L in S for o in L],mar=.03)
