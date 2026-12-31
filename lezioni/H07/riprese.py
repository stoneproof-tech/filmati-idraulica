
for _p in ('/home/claude/corso/lezioni/H06/riprese.py',): exec(compile(open(_p).read(),_p,'exec'),globals())
CH7=((-2,122,66),(-28,108.5,9),50,8,(-28,109,11)); CH7L=((30,146,176),(-24,106,8),36,9,(-28,108,10)); PEZZI7=('q.ghiera','q.bicchiere','q.fango','q.rete','q.rete_sporca','q.oring','q.spurgo')
def linea7(cam=CH7,via=(),pulito=False):
    Z=importa('H07',togli=('cas','telo','secchio'),nomi={'muro':'muro_casa','muro_lato':'muro_casa'}); luce_bagno(); area('davanti',v3(60,170,200),v3(-20,100,10),(8,8),620,(1,.98,.95)); [Z.mostra(i,False) for i in tuple(via)+(('q.fango','q.rete_sporca') if pulito else ()) if i in Z.P]; [Z.libera(i) for i in PEZZI7+('q.man.lancetta','q.v_monte.leva') if i in Z.P and Z.P[i].parent is not None]; cam_cm(*cam); return Z
def lancetta7(Z,bar,b0=None):
    c=Vector(in_cm(Z.P['q.man.lancetta'].matrix_world.translation)) if False else Z.C7; Z.metti('q.man.lancetta',Matrix.Translation(c)@Matrix.Rotation(-math.radians(27*(bar-Z.B7)),4,'Z')@Matrix.Translation(-c)@Z.MW['q.man.lancetta'])
def prepara7(Z,b0=3.0): Z.C7=Vector((-50,125.7,9.7)); Z.B7=lettura(Z,'q.man.lancetta',10.); ago_rosso(Z,'q.man.lancetta')
@ripresa
def h07_linea(): linea7(CH7L); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h07_sporco(): linea7(); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h07_spurgo():
    Z=linea7(((4,112,72),(-27,101,9),50,8,(-28,102,11))); s=secchio9(-28,62,12,12.5,24) if False else None; c=Vector((-28,95,9)); m=acqua(sporca=2.0,nome='ruggine7',tinta=(.42,.20,.07)); m2=acqua(sporca=.25,nome='chiara9',tinta=(.72,.86,.92)); J=GettiD([(-28,93.6,9.4)],[(0,-120,6)],[.42],m=m,fondo=60.,n=34,k=14,rompi=2.,seme=3); J2=GettiD([(-28,93.6,9.4)],[(0,-120,6)],[.42],m=m2,fondo=60.,n=34,k=14,rompi=2.,seme=3)
    bpy.context.view_layer.update(); F_=Z.oggetti('q.fango'); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in F_])/K if F_ else np.zeros((1,3)); y0=V[:,2].min()
    def anim(f):
        a=sm(fra(f,4,16)); t=fra1(f,16,62); Z.metti('q.spurgo',Matrix.Translation(c)@Matrix.Rotation(-math.pi/2*a,4,'Z')@Matrix.Translation(-c)@Z.MW['q.spurgo']); q=t<.62; J.posa(f,a if q and f>6 else 0.,da=6); J2.posa(f,a if not q else 0.,da=6); k=max(.02,1-t*1.2); C=Vector((-28,y0,9)); Z.metti('q.fango',Matrix.Translation(C)@Matrix.Diagonal((1,k,1,1))@Matrix.Translation(-C)@Z.MW['q.fango']); [setattr(o,'hide_render',k<.05) for o in F_]
    return dict(n=74,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('q.spurgo','q.fango')+[J.o,J2.o],mar=.03)
@ripresa
def h07_chiudi():
    Z=linea7(((-40,140,58),(-57,122.4,9),52,8,(-56,123,10))); prepara7(Z,3.); c=Vector((-66,122,9))
    def anim(f): Z.metti('q.v_monte.leva',Matrix.Translation(c)@Matrix.Rotation(-math.pi/2*sm(fra(f,4,26)),4,'Y')@Matrix.Translation(-c)@Z.MW['q.v_monte.leva']); lancetta7(Z,3.*(1-sm(fra(f,38,62))))
    return dict(n=74,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('q.v_monte.leva','q.man.lancetta'),mar=.03)
@ripresa
def h07_chiave():
    Z=linea7(((0,124,60),(-26,110,9),50,8,(-28,111,11))); bpy.context.view_layer.update(); V=np.concatenate([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in Z.oggetti('q.ghiera')])/K; R=(V[:,0].max()-V[:,0].min())/2; ym=(V[:,2].min()+V[:,2].max())/2; g,O=chiave6(R); c=Vector((-28,0,9))
    def anim(f): e=1-sm(fra(f,3,22)); a=sm(fra(f,26,50)); t=a*math.radians(58); g.matrix_world=Matrix.Translation(v3(-28,ym-.9-17*e,9))@Matrix.Rotation(math.radians(-70)+t,4,'Z'); [Z.metti(i,Matrix.Translation(c+Vector((0,-.3*a,0)))@Matrix.Rotation(t,4,'Y')@Matrix.Translation(-c)@Z.MW[i]) for i in ('q.ghiera',)]
    return dict(n=58,anim=anim,camp=8,lastra=64,mobili=O+Z.oggetti('q.ghiera'),mar=.03)
def scende7(Z,rete=True):
    c=Vector((-28,0,9)); Mo=('q.ghiera','q.bicchiere','q.spurgo','q.fango')
    def anim(f):
        t=min(1,max(0,fra1(f,3,40))); s=sm(fra(f,42,62)); M=Matrix.Translation(c+Vector((0,-1.8*t-15*s,5*s)))@Matrix.Rotation(t*2*math.pi*1.5,4,'Y')@Matrix.Translation(-c); G=Matrix.Translation((0,-1.8*t-15*s,5*s)); [Z.metti(i,(M if i=='q.ghiera' else G)@Z.MW[i]) for i in Mo if i in Z.P]
    return dict(anim=anim,camp=8,lastra=64,mobili=Z.oggetti(*[i for i in Mo if i in Z.P]),mar=.03)
@ripresa
def h07_giu(): return dict(n=70,**scende7(linea7(((-2,118,78),(-27,103,10),52,8,(-28,104,12)))))
@ripresa
def h07_su(): return dict(n=70,**scende7(linea7(((-2,118,78),(-27,103,10),52,8,(-28,104,12)),pulito=True)))
@ripresa
def h07_rete():
    Z=linea7(((-2,118,78),(-27,103,10),52,8,(-28,104,12)),via=('q.ghiera','q.bicchiere','q.spurgo','q.fango','q.oring'))
    def anim(f): s=sm(fra(f,4,34)); [Z.metti(i,Matrix.Translation((2*s,-13*s,5*s))@Z.MW[i]) for i in ('q.rete','q.rete_sporca')]
    return dict(n=44,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('q.rete','q.rete_sporca'),mar=.03)
def rete7(x,z,sporca,ry=0.):
    ne,_=mat('gab7',c=(.045,.05,.055),r=.45); m,n=mat('ret7'+str(sporca),c=(.55,.56,.57),m=.8,r=.4); g=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping',{'Vector':g.outputs['UV'],'Scale':(150.,95.,1.)}); w1=n('ShaderNodeTexWave',{'Vector':mp.outputs[0],'Scale':.32}); w2=n('ShaderNodeTexWave',{'Vector':mp.outputs[0],'Scale':.32}); w2.bands_direction='Y'; mx=n('ShaderNodeMath',{0:w1.outputs[1],1:w2.outputs[1]}); mx.operation='MAXIMUM'; b=n('ShaderNodeBump',{'Height':mx.outputs[0],'Strength':.5,'Distance':.02}); n.su('Normal',b.outputs[0]); N='rete_sporca' if sporca else 'rete_pulita'; O=[]
    nu,nv=72,2; V=[]; F=[]; U=[]
    for j,yy in enumerate((.9,10.6)):
        for i in range(nu+1): t=2*math.pi*i/nu; V.append((2.35*K*math.cos(t),2.35*K*math.sin(t),yy*K)); U.append((i/nu,j))
    F=[(i,i+1,nu+1+i+1,nu+1+i) for i in range(nu)]; me=bpy.data.meshes.new(N); me.from_pydata(V,[],F); uv=me.uv_layers.new(); [setattr(uv.data[l.index],'uv',U[l.vertex_index]) for l in me.loops]; me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new(N,me); bpy.context.scene.collection.objects.link(o); O.append(o)
    O+=[cil(N,[(1.9,0),(2.6,0),(2.65,.1),(2.65,.9),(2.55,1.0),(1.9,1.0)],ne,64,True),cil(N,[(.001,10.5),(2.5,10.5),(2.6,10.6),(2.6,11.4),(2.5,11.5),(.001,11.5)],ne,64)]+[scatola(N,(2.42*K*math.cos(t),2.42*K*math.sin(t),5.75*K),(.30*K,.34*K,9.8*K),ne,.01) for t in np.linspace(0,2*math.pi,5)[:-1]]
    for q,t in zip(O[-4:],np.linspace(0,2*math.pi,5)[:-1]): q.rotation_euler=(0,0,t)
    if sporca:
        rg=np.random.default_rng(6); ro,_=mat('rug7',c=(.36,.115,.035),r=.95); sa,_=mat('sab7',c=(.50,.38,.22),r=.95); C=[];R=[];C2=[];R2=[]
        for _ in range(2600):
            t=rg.uniform(0,6.28); h=1+9.4*rg.uniform(0,1)**1.35; d=2.36+.10*rg.uniform(0,1); 
            if math.sin(3*t+h*.9)+math.sin(5*t-h*1.7)+rg.normal(0,.7)<-.6: continue
            (C if rg.uniform()<.68 else C2).append((d*math.cos(t)*K,d*math.sin(t)*K,h*K)); (R if len(C)>len(R) else R2).append(rg.uniform(.045,.13)*K)
        O+=[palline(C,R,ro,N,6,4),palline(C2,R2,sa,N,6,4)]
    e=gruppo_t(O,None); [q.__setitem__('nome',N) for q in O]; e.matrix_world=Matrix.Translation(v3(x,-9,z))@Matrix.Rotation(ry,4,'Z'); return e,O
@ripresa
def h07_reti(): banco_b(((0,10,32),(0,-3.4,0),42,10,(0,-3.4,1)),False); rete7(-4.6,0,True,.3); rete7(4.6,0,False,.3); return dict(n=1,anim=lambda f:None,camp=20,lastra=92)
@ripresa
def h07_riapri():
    Z=linea7(((-20,136,84),(-46,115.5,9),50,9,(-42,117,10)),pulito=True); prepara7(Z,3.); c=Vector((-66,122,9)); rg=np.random.default_rng(5); bo,n=mat('bol7',c=(.95,.97,1),r=.05); n.su('Emission Color',(.9,.95,1,1)); n.b.inputs['Emission Strength'].default_value=.3; me=bpy.data.meshes.new('b7'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(bo); B=[]
    for i in range(46): q=bpy.data.objects.new('bolla7',me); q['nome']='bolla7'; bpy.context.scene.collection.objects.link(q); B.append((q,rg.uniform(0,6.28),rg.uniform(2.55,3.0),rg.uniform(0,1),rg.uniform(.07,.17)))
    def anim(f):
        a=.5*sm(fra(f,4,16))+.5*sm(fra(f,46,60)); Z.metti('q.v_monte.leva',Matrix.Translation(c)@Matrix.Rotation(-math.pi/2*(1-a),4,'Y')@Matrix.Translation(-c)@Z.MW['q.v_monte.leva']); lancetta7(Z,3.4*sm(fra(f,20,64))); k=sm(fra(f,12,20))*(1-sm(fra(f,44,56)))
        for q,t,r,u,s_ in B: h=(f/26.+u)%1; q.hide_render=u>k; q.location=v3(-28+r*math.cos(t+h*2),99+13.4*h,9+r*math.sin(t+h*2)); q.scale=(s_*K,)*3
    return dict(n=76,anim=anim,camp=8,lastra=64,mobili=Z.oggetti('q.v_monte.leva','q.man.lancetta')+[b[0] for b in B],mar=.03)
