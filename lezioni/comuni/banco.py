
def legno_b():
    m,n=mat('banco_l',c=(.45,.29,.16),r=.55,coat=.05); tc=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping',{'Vector':tc.outputs['Object']}); mp.inputs['Scale'].default_value=(.35,2.2,2.2); w=n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':3.0,'Detail':8.0,'Roughness':.62,'Distortion':.6}); c=n('ShaderNodeValToRGB',{0:w.outputs[0]}); e=c.color_ramp.elements; e[0].position=.30; e[0].color=(.20,.115,.055,1); e[1].position=.68; e[1].color=(.47,.31,.175,1); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':1.1,'Detail':5.0}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.35,'From Max':.65,'To Min':.72,'To Max':1.08}); v=n('ShaderNodeVectorMath',{0:c.outputs[0],1:q.outputs[0]},operation='MULTIPLY'); n.su('Base Color',v.outputs[0]); b=n('ShaderNodeBump',{'Height':w.outputs[0],'Strength':.25,'Distance':.02}); n.su('Normal',b.outputs[0]); r=n('ShaderNodeMapRange',{'Value':w.outputs[0],'To Min':.42,'To Max':.70}); n.su('Roughness',r.outputs[0]); return m
Y_BANCO=-9.
def banco_b(cam=None,morsa=True,xm=-9.,luce=1.,hd='workshop'):
    luce_stanza(hd,210,.55,[('finestra',(-8,-9,11),(.2,0,0),(6,6),1150*luce,(1,.98,.95)),('riempi',(9,-8,7),(.2,0,0),(6,6),340*luce,(.95,.97,1)),('dietro',(1,8,8),(.3,0,0),(8,2),420*luce,(1,.96,.90))]); L=legno_b()
    for k in range(-4,3): o=scatola('asse',v3(0,Y_BANCO-1.6,-k*12.2-6),(16,1.21,.32),L,.012); o.location.x=.8*((k*37)%5-2); o['nome']='banco'
    M=morsa_b(xm) if morsa else None
    if cam: cam_cm(*cam)
    return M
def morsa_b(x,r=1.065,largo=7.,apre=None):
    bl,n=mat('ghisa_bl',c=(.035,.115,.25),r=.48,coat=.2); g=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Object'],'Scale':20.0,'Detail':4.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.25,'Distance':.02}); n.su('Normal',b.outputs[0]); ac,n2=mat('ganasc',c=(.42,.43,.45),m=1.,r=.36); w=n2('ShaderNodeTexCoord'); wv=n2('ShaderNodeTexWave',{'Vector':w.outputs['Object'],'Scale':12.0},wave_type='BANDS',bands_direction='DIAGONAL'); bb=n2('ShaderNodeBump',{'Height':wv.outputs[0],'Strength':.5,'Distance':.02}); n2.su('Normal',bb.outputs[0]); cr,_=mat('vite_m',c=(.60,.61,.62),m=1.,r=.24); O=[]
    for s in (1,-1):
        z=r*.985; O.append(scatola('morsa',v3(x,-.2,s*(z+.35)),(largo*K,.07,.30),ac,.004)); O.append(scatola('morsa',v3(x,-1.7,s*(z+1.75)),(largo*1.02*K,.21,.62),bl,.04)); O.append(scatola('morsa',v3(x,-5.0,s*(z+1.9)),(largo*.72*K,.26,.50),bl,.05))
    O.append(scatola('morsa',v3(x,-7.4,-1.0),(largo*.62*K,1.0,.30),bl,.04)); O.append(scatola('morsa',v3(x,-8.6,-2.5),(largo*1.35*K,.72,.10),bl,.03))
    for a in (-1,1): V,F=tornio([(.001,.06),(.055,.055),(.06,.0)],6); o=oggetto('morsa',V,F,cr,False); o.location=v3(x+a*largo*.55,-8.1,-2.5); O.append(o)
    v=tubo([v3(x,-5.2,r+3.2),v3(x,-5.2,r+9.5)],.085,24,cr,'v'); O.append(v); t_=tubo([v3(x,-9.6+1.2,r+9.0),v3(x,-1.2,r+9.0)],.042,14,cr,'l'); O.append(t_)
    for y in (-8.4,-1.2): bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=.075); me=bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); me.materials.append(cr); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('p',me); o.location=v3(x,y,r+9.0); bpy.context.scene.collection.objects.link(o); O.append(o)
    [o.__setitem__('nome','morsa') for o in O]; return O
RX=lambda x0=0.: Matrix.Translation(v3(x0,0,0))@Matrix.Rotation(math.pi/2,4,'Y')
def lungo_x(O,x0=0.,g=0.):
    M=RX(x0)@Matrix.Rotation(math.radians(g),4,'Z')
    for o in (O if isinstance(O,(list,tuple)) else [O]): o.matrix_world=M
    return O
def filetto_b(nome,x0,x1,r0,m,passo=.1814,prof=.116,cono=1/16.,verso=1,nth=112,smusso=True,ri=.80,dentro=False):
    nx=max(8,int(abs(x1-x0)/passo*9)); X=np.linspace(x0,x1,nx); th=np.linspace(0,2*math.pi,nth,endpoint=False); TT,XX=np.meshgrid(th,X); s=1 if x1>x0 else -1; f=((XX-x0)*s/passo-verso*s*TT/(2*math.pi)*1)%1.; tri=1-np.abs(2*f-1); d=prof*np.clip((tri-.10)/.80,0,1); R_=r0+(XX-(x0+x1)/2)*s*cono/2; R=R_-prof+d if not dentro else R_+prof-d
    if smusso: e=np.clip((XX-x0)*s/.16,0,1); R=np.where(e<1,np.minimum(R,R_-prof*.9+prof*.9*e),R)
    V=np.stack([R*np.cos(TT),R*np.sin(TT),XX],-1).reshape(-1,3)*K; I=np.arange(nx*nth).reshape(nx,nth); F=np.stack([I[:-1],np.roll(I[:-1],-1,1),np.roll(I[1:],-1,1),I[1:]],-1).reshape(-1,4)
    if s<0: F=F[:,::-1]
    if dentro: F=F[:,::-1]
    me=bpy.data.meshes.new(nome); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.ravel().astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True); me.materials.append(m); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
def zinco_b(nome='zinco_b'):
    m,n=mat(nome,c=(.56,.57,.58),m=1.,r=.34); g=n('ShaderNodeTexCoord'); v=n('ShaderNodeTexVoronoi',{'Vector':g.outputs['Object'],'Scale':9.0}); q=n('ShaderNodeMapRange',{'Value':v.outputs['Color'] if False else v.outputs[0],'From Min':0.,'From Max':.6,'To Min':.26,'To Max':.44}); n.su('Roughness',q.outputs[0]); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Object'],'Scale':14.0,'Detail':4.0}); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.12,'Distance':.02}); n.su('Normal',b.outputs[0]); c=n('ShaderNodeValToRGB',{0:v.outputs[0]}); e=c.color_ramp.elements; e[0].color=(.60,.61,.63,1); e[1].position=.7; e[1].color=(.44,.45,.47,1); n.su('Base Color',c.outputs[0]); return m
def tubo_ferro_b(x0=-22.,x1=0.,filetto=True,nome='tubo_b'):
    m=zinco_b(); O=[cil(nome,[(.80,x0),(1.065,x0),(1.065,x1),(.80,x1)],m,72,True)]; L=1.75
    if filetto: fl,n=mat('filetto_m',c=(.52,.53,.55),m=1.,r=.24); O.append(filetto_b('filetto_b',x1+L,x1-.02,1.032,fl)); O.append(cil('filetto_b',[(.80,x1-.1),(.80,x1+L)],mat('dentro_b',c=(.30,.31,.32),m=.8,r=.5)[0],48)); O.append(cil('filetto_b',[(.80,x1+L),(.90,x1+L)][::-1],fl,64)); O.append(cil(nome,[(.80,x1+L-1.2),(.001,x1+L-1.2)],mat('buio_p',c=(.006,.006,.006),r=1.)[0],32))
    lungo_x(O); return O
def tinta_fibre(me,C): a=me.color_attributes.new('strato','FLOAT_COLOR','POINT'); C=np.clip(C,.02,.95); a.data.foreach_set('color',np.c_[C,np.ones(len(C))].astype(np.float32).ravel())
def tubetti(nome,N,n,k,m,col=None):
    I=np.arange(N*n*k).reshape(N,n,k); F=np.stack([I[:,:-1],np.roll(I[:,:-1],-1,2),np.roll(I[:,1:],-1,2),I[:,1:]],-1).reshape(-1,4); me=bpy.data.meshes.new(nome); me.vertices.add(N*n*k); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.ravel().astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True); me.materials.append(m)
    if col is not None: tinta_fibre(me,np.repeat(col,n*k,0))
    o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
def riempi_t(o,D,sp,k):
    T=np.gradient(D,axis=1); T/=np.linalg.norm(T,axis=2)[:,:,None]+1e-9; A=np.cross(T,(1.,.02,.03)); A/=np.linalg.norm(A,axis=2)[:,:,None]+1e-9; B=np.cross(T,A); a=np.linspace(0,2*math.pi,k,endpoint=False); P=(D[:,:,None]+sp[:,None,None,None]*(np.cos(a)[None,None,:,None]*A[:,:,None]+np.sin(a)[None,None,:,None]*B[:,:,None])).reshape(-1,3)
    o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); o.data.update()
class Avvolge:
    def __init__(s,m,fili=18,giri=8.,x0=1.60,x1=.10,r0=.975,spes=.0085,verso=1,seme=2,nome='canapa',sparso=.13,cresce=.018,nt=30,fini=15,sotto=.0062):
        rg=np.random.default_rng(seme); s.nome=nome; s.v=verso; s.x0,s.x1,s.giri=x0,x1,giri; n=int(giri*nt); s.n=n; N=fili*fini; s.k=3; A=np.linspace(0,1,n)[None]; R_=lambda q: np.repeat(q,fini)[:,None]; un=lambda a,b: rg.uniform(a,b,N)[:,None]
        th=A*giri*2*math.pi*verso+R_(rg.normal(0,.05,fili))+rg.normal(0,.012,N)[:,None]; ro=spes/K*.62*np.sqrt(un(0,1))*np.where(un(0,1)<.07,3.2,1.); fi=un(0,6.28); x=x0+(x1-x0)*A+R_(rg.normal(0,sparso,fili))*(.35+.65*np.sin(np.pi*np.clip(A,0,1))**.3)+R_(rg.uniform(.3,1.,fili))*.05*np.sin(th*.37+R_(rg.uniform(0,6.28,fili)))+ro*np.cos(fi+th*.31)
        r=r0+(x0-x)*(1/32.)+R_(rg.uniform(0,1,fili))*spes*3+cresce*A*giri/8.+.006*np.sin(th*1.7+R_(rg.uniform(0,6.28,fili)))+ro*.55*(1+np.sin(fi+th*.31)); s.C=np.stack([x,r*np.sin(th),r*np.cos(th)],-1); s.th=th; s.sp=sotto*rg.uniform(.6,1.5,N); s.e=rg.normal(0,1,(N,3)); s.w=(un(0,6.28),un(2,7)); s.dx=ro*np.cos(fi)
        s.o=tubetti(nome,N,n,s.k,m,np.array([.86,.66,.36])*np.repeat(rg.uniform(.62,1.12,fili),fini)[:,None]*un(.80,1.18)+rg.normal(0,.015,(N,3))); s.metti(1.,False)
    def metti(s,kk,libero=True,lung=24.):
        j=int(max(2,min(s.n-1,kk*(s.n-1)))); D=s.C.copy()
        if j<s.n-1:
            p=s.C[:,j]; t=np.stack([np.zeros(len(p)),np.cos(s.th[:,j]),-np.sin(s.th[:,j])],-1)*s.v; nl=s.n-1-j; u=np.linspace(0,1,nl+1)[1:]
            if libero:
                cam=bpy.context.scene.camera; cc=np.array([cam.location.x,cam.location.z,-cam.location.y])/K-p.mean(0) if cam else np.array([0,0,1.]); cc/=np.linalg.norm(cc); c=max(0.,float(t.mean(0)@cc)); q=p+t*lung+np.array([.5+.85*lung*c*c,0,0])+s.e*np.array([.16,.12,.12])*min(1.,lung/8.); d=u[None,:,None]*lung
                D[:,j+1:]=p[:,None]+(q-p)[:,None]*u[None,:,None]+np.stack([.035*np.sin(s.w[0]+d[:,:,0]*s.w[1]*.35)]*3,-1)*np.array([1,.5,.5])*np.clip(d,0,1)
            else: D[:,j+1:]=p[:,None]
        riempi_t(s.o,D,s.sp,s.k); s.o.hide_render=kk<=.004
    def ruota(s,g,dx=0.): s.o.matrix_world=Matrix.Translation(v3(dx,0,0))@Matrix.Rotation(-math.radians(g),4,'X')
def m_canapa(bagnata=False):
    m=bpy.data.materials.get('canapa_b'+str(bagnata))
    if m: return m
    m,n=mat('canapa_b'+str(bagnata),c=(.60,.47,.26),r=.65,sss=.12); o=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':o.outputs['Object'],'Scale':30.0,'Detail':3.0}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.35; e[0].color=(.40,.285,.13,1); e[1].position=.68; e[1].color=(.74,.60,.36,1); at=n('ShaderNodeAttribute',attribute_name='strato'); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':.72,'To Max':1.25}); v=n('ShaderNodeVectorMath',{0:at.outputs['Color'],1:q.outputs[0]},operation='MULTIPLY'); n.su('Base Color',v.outputs[0]); return m
class Nastro:
    def __init__(s,m,giri=9.,x0=1.55,x1=.18,r0=1.03,larg=1.2,verso=1,nt=64,cresce=.0035,nome='teflon'):
        n=int(giri*nt); s.n=n; s.v=verso; A=np.linspace(0,1,n); s.th=A*giri*2*math.pi*verso; s.x=x0+(x1-x0)*np.minimum(1,A*1.0); s.r=r0+(x0-s.x)/32.+cresce*A*giri; s.w=26; s.larg=larg; s.nome=nome; F=[(i*s.w+j,i*s.w+j+1,(i+1)*s.w+j+1,(i+1)*s.w+j) for i in range(n-1) for j in range(s.w-1)]; s.o=oggetto(nome,[(0,0,0)]*(n*s.w),F,m); s.o['nome']=nome; s.metti(1.)
    def metti(s,k,libero=True,lung=8.):
        j=int(max(2,min(s.n-1,k*(s.n-1)))); u_=np.linspace(-.5,.5,s.w); th,x,r=s.th[j],s.x[j],s.r[j]; I=np.minimum(np.arange(s.n),j if True else 0); a=s.th[I][:,None]; xx=np.maximum(-.30,s.x[I][:,None]+u_*s.larg*.5); f=((1.75-xx)/.1814+np.arctan2(-np.cos(a),-np.sin(a))/(2*math.pi))%1; ro=s.r[I][:,None]+.040*(1-np.abs(2*f-1))-.030; P=np.stack([xx,ro*np.sin(a),ro*np.cos(a)],-1)
        if libero and j<s.n-1:
            d=((np.arange(j+1,s.n)-j)/(s.n-1-j)*lung)[:,None]; P[j+1:]=np.stack([x+u_*s.larg*(.5+.5*np.minimum(1,d/2.5))+.04*d,np.repeat(r*math.sin(th)+s.v*d*math.cos(th),s.w,1),np.repeat(r*math.cos(th)-s.v*d*math.sin(th),s.w,1)],-1)
        P=P.reshape(-1,3); V=None
        s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=k<=.004
        d=lung; return (x+.04*d,r*math.sin(th)+s.v*d*math.cos(th),r*math.cos(th)-s.v*d*math.sin(th)),th
class Valvola_b:
    def __init__(s,nome='valvola_b',leva=True):
        bu,_=mat('buio_p',c=(.006,.006,.006),r=1.); fl,_=mat('ottone_f',c=(.60,.455,.24),m=1.,r=.30); O=[filetto_b(nome,0.02,1.5,1.05,fl,dentro=True,smusso=False,cono=0.),filetto_b(nome,5.18,3.7,1.05,fl,dentro=True,smusso=False,cono=0.),cil(nome,[(1.1,1.5),(.001,1.5)][::-1],bu,40),cil(nome,[(1.1,3.7),(.001,3.7)],bu,40)]; s.E=bpy.data.objects.new('valv',None); bpy.context.scene.collection.objects.link(s.E)
        for o in O: o.parent=s.E; o.matrix_basis=Matrix.Rotation(math.pi/2,4,'Y')
        def metti(tipo,n_): A_,c=attrezzo(tipo); c.parent=s.E; c.matrix_basis=W0.copy(); L=A_.oggetti('a.'+tipo); [q.__setitem__('nome',n_) for q in L]; return L
        [o.__setitem__('nome',nome) for o in O]; s.oggetti=O+metti('valvb9',nome)
        if leva: L=metti('levab9','leva_b'); s.leva=L[0]; s.oggetti+=L
    def posa(s,x,giro=0.,y=0.,z=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(-math.radians(giro),4,'X')
def piatto(nome,G,z0,z1,m,sm=.04):
    bm=bmesh.new(); V=[bm.verts.new((x*K,-z0*K,y*K)) for x,y in G]; f=bm.faces.new(V); r=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,verts=[e for e in r['geom'] if isinstance(e,bmesh.types.BMVert)],vec=(0,-(z1-z0)*K,0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if sm: ed=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.6]; bmesh.ops.bevel(bm,geom=ed,offset=sm*K,segments=2,affect='EDGES',profile=.6,clamp_overlap=True)
    me=bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
class Calibro_b:
    def __init__(s,nome='calibro',x=2.9):
        ac,_=mat('cal_ac',c=(.55,.56,.57),m=1.,r=.26); gr,_=mat('cal_gr',c=(.07,.075,.08),r=.5); lc,n=mat('cal_lc',c=(.46,.56,.42),r=.25,coat=.5); n.su('Emission Color',(.46,.56,.42,1)); n.b.inputs['Emission Strength'].default_value=.12; s.F=bpy.data.objects.new('calF',None); s.M=bpy.data.objects.new('calM',None); [bpy.context.scene.collection.objects.link(e) for e in (s.F,s.M)]; A=[piatto(nome,[(0,-.0),(1.5,-.0),(1.5,-14.5),(0,-14.5)],-.16,.16,ac,.02),piatto(nome,[(-3.4,0),(-3.2,.55),(-.6,1.1),(0,1.9),(1.5,1.9),(1.5,-.02),(0,-.02),(0,0)],-.17,.17,ac,.02)]; s.C=None
        B=[piatto(nome,[(-3.4,0),(-3.2,-.55),(-.6,-1.1),(0,-1.9),(0,0)],-.17,.17,ac,.02),piatto(nome,[(-.25,-1.7),(1.75,-1.7),(1.75,-6.7),(-.25,-6.7)],-.30,.62,gr,.12),piatto(nome,[(.0,-2.5),(1.5,-2.5),(1.5,-4.6),(.0,-4.6)],.60,.66,lc,.03),cil(nome,[(.001,0),(.42,0),(.46,.05),(.46,.45),(.001,.5)],ac,20)]; B[3].rotation_euler=(math.pi/2,0,0); B[3].location=(.75*K,-.62*K,-5.6*K)
        for o in A: o.parent=s.F
        for o in B: o.parent=s.M
        s.oggetti=A+B; s.M.parent=s.F; s.E=s.F; s.x=x; s.nome=nome
    def apri(s,d): s.M.location=(0,0,-d*K); s.d=d
    def posa(s,x,y,z): s.E.matrix_world=Matrix.Translation(v3(x+s.x,y,z)); 
    def testo(s,t):
        if s.C is not None: m=s.C.data; bpy.data.objects.remove(s.C); bpy.data.meshes.remove(m)
        s.C=testo12(t,.075,mat('cifra10',c=(.02,.02,.02),r=.5)[0],Matrix.Identity(4),s.nome); s.C.parent=s.M; s.C.matrix_basis=Matrix.Translation((.75*K,-.67*K,-3.55*K))@Matrix.Rotation(math.pi/2,4,'X'); return s.C
def chiave_x(c,x,g,q=(0,0,0),y=0.,z=0.): c.matrix_basis=W0@Matrix.Translation((x+q[0],y+q[1],z+q[2]))@Matrix.Rotation(-math.radians(g),4,'X')@Matrix.Rotation(math.radians(-90),4,'Z')
class Ciuffo:
    def __init__(s,m,n=54,seme=4,nome='canapa',r0=1.10,r1=2.0):
        rg=np.random.default_rng(seme); s.L=[]; s.r0,s.r1=r0,r1; F=[]; b=0; s.p=16; n*=5
        for i in range(n): a=rg.uniform(0,6.28); s.L.append((a,rg.uniform(.5,2.1),rg.uniform(.25,1.),rg.uniform(-.55,.12),rg.uniform(0,6.28),rg.uniform(.10,.40),rg.uniform(.0008,.0018))); F+=[(b+j*4+q,b+j*4+(q+1)%4,b+(j+1)*4+(q+1)%4,b+(j+1)*4+q) for j in range(s.p-1) for q in range(4)]; b+=s.p*4
        me=bpy.data.meshes.new(nome); me.from_pydata([(0,0,0)]*b,[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); tinta_fibre(me,np.repeat(np.array([[.86,.66,.36]])*rg.uniform(.60,1.20,(n,1)),s.p*4,0)); s.o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']=nome
    def posa(s,x,k,g=0.):
        P=[]; t=np.linspace(0,1,s.p)
        for a,l,h,dx,w,am,sp in s.L: k_=min(1,max(0,k*1.25-.25*h)); an=a-math.radians(g)+t*l*(.4+.6*k_); r=s.r0+.03+(s.r1-s.r0)*h*k_*np.sin(t*math.pi)**.7+am*k_*np.sin(t*7+w)*.4; xx=x-.05+dx*k_*np.sin(t*math.pi)+am*.6*k_*np.cos(t*6+w); C=np.stack([xx,r*np.cos(an),r*np.sin(an)],-1); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; A=np.cross(T,(1,.1,.2)); A/=np.linalg.norm(A,axis=1)[:,None]+1e-9; B=np.cross(T,A); q=np.linspace(0,2*math.pi,4,endpoint=False); P.append((C[:,None]+(sp/K)*(np.cos(q)[None,:,None]*A[:,None]+np.sin(q)[None,:,None]*B[:,None])).reshape(-1,3))
        P=np.concatenate(P); s.o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=k<.03
class Orologio:
    def __init__(s,x=0.,y=0.,z=0.,r=7.,rx=0.):
        bi,_=mat('oro_b',c=(.88,.88,.86),r=.4); ne,_=mat('oro_n',c=(.02,.02,.022),r=.4); ro,_=mat('oro_r',c=(.65,.04,.03),r=.4); O=[cil('orologio',[(r*1.02,-.9),(r*1.10,-.8),(r*1.10,.35),(r*1.02,.5),(r*.97,.3),(r*.97,0),(.001,0),(.001,-.9)],ne,72)]; V,F=tornio([(r*.98*K,.02*K),(.001,.02*K)],72); O.append(oggetto('orologio',V,F,bi)); s.E=gruppo_t(O,'orologio'); s.r=r
        for k in range(60): g=k%5==0; q=scatola('orologio',(0,0,0),((.09 if g else .035)*r*K*1.0,(.030 if g else .012)*r*K,.004),ne); q.parent=s.E; a=math.radians(90-6*k); q.matrix_basis=Matrix.Rotation(a,4,'Z')@Matrix.Translation((r*(.86 if g else .885)*K,0,.05*K)); q['nome']='orologio'; O.append(q)
        for k in (12,3,6,9): a=math.radians(90-30*k); q=testo12(k,r*.17*K,ne,Matrix.Identity(4),'orologio'); q.parent=s.E; q.matrix_basis=Matrix.Translation((r*.66*math.cos(a)*K,r*.66*math.sin(a)*K,.05*K)); O.append(q)
        s.h=[]
        for l,w,m,zz in ((.48,.055,ne,.12),(.76,.036,ne,.18)): q=oggetto('orologio',[(-.12*r*K,-w*r*K/2,zz*K),(l*r*K,-w*r*K*.3,zz*K),(l*r*K,w*r*K*.3,zz*K),(-.12*r*K,w*r*K/2,zz*K)],[(0,1,2,3)],m,False); q.parent=s.E; q['nome']='orologio'; s.h.append(q); O.append(q)
        q=cil('orologio',[(.05*r,.2),(.05*r,.35),(.001,.38)],ro,20); q.parent=s.E; O.append(q); s.oggetti=O; s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(90-rx),4,'X'); s.ore(9)
    def ore(s,h): s.h[0].rotation_euler=(0,0,math.radians(90-30*(h%12))); s.h[1].rotation_euler=(0,0,math.radians(90-360*(h%1)))
def rotolo_b(nome='teflon'):
    b,_=mat('rot_b',c=(.86,.86,.85),r=.6); c,_=mat('rot_c',c=(.02,.10,.42),r=.35,coat=.2); O=[cil(nome,[(.75,-.6),(1.75,-.6),(1.75,.6),(.75,.6)],b,48,True)]
    for s in (1,-1): O.append(cil(nome,[(.70,s*.62),(2.35,s*.62),(2.35,s*.74),(.70,s*.74)][::s],c,56,True))
    return O,gruppo_t(O,nome)
# ---------- attrezzi che lavorano su un tubo coricato lungo x ----------
def su_x(p,phi,w=-1):
    a=math.radians(phi); X=Vector((0,math.cos(a),-math.sin(a))); Z=Vector((w,0,0)); Y=Z.cross(X); M=Matrix((X,Y,Z)).transposed().to_4x4(); M.translation=v3(*p); return M
def su_x_cm(p,phi,s=1):
    a=math.radians(phi); X=Vector((0,-math.sin(a),-math.cos(a))); Y=Vector((s,0,0)); Z=X.cross(Y); M=Matrix((X,Y,Z)).transposed().to_4x4(); M.translation=Vector(p); return M
def punta_x(p,verso=-1,g=0.):
    return Matrix.Translation(p)@Matrix.Rotation(math.radians(-90 if verso<0 else 90),4,'Z')@Matrix.Rotation(math.radians(g),4,'Y')
def ovale(O,k,x0,x1):
    for o in O:
        if not hasattr(o.data,'vertices'): continue
        for v in o.data.vertices: t=min(1,max(0,(v.co.z/K-x0)/(x1-x0))); v.co.x*=1-k*t; v.co.y*=1+k*.75*t
def segno_x(x,r=1.0,nome='segni'): o=segno_t(x,r,None,nome); lungo_x(o); return o
class Raccordo4:
    def __init__(s,r=1.0,nome='raccordo4'):
        D=mats_tubo(); ot,_=mat('ottone_r',c=(.68,.52,.27),m=1.,r=.26); s.r=r; s.fin=[mat('fin_s',c=(.012,.012,.012),r=.8)[0],mat('fin_b',c=(.86,.87,.87),r=.35)[0]]; s.W={0:[],1:[]}; s.B={0:[],1:[]}; O=[cil(nome,[(.62,-.72),(r+.30,-.72),(r+.36,-.62),(r+.36,.62),(r+.30,.72),(.62,.72)],ot,6,True,False)]
        go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); s.inp,_=mat('inox_p4',c=(.62,.63,.64),m=1.,r=.36)
        for k,sg in ((0,-1),(1,1)):
            q=lambda P: [(a,sg*b) for a,b in P][::sg]; O.append(cil(nome,q([(.58,.70),(.74,.70),(.74,1.55),(.66,1.60),(.66,1.90),(.74,1.95),(.74,2.45),(.66,2.50),(.66,2.80),(.74,2.85),(.74,3.25),(.70,3.38),(.58,3.38)]),ot,48,True))
            for y in (1.75,2.65): O.append(cil('gomma4b',[(.66+.115*math.cos(t),sg*y+.13*math.sin(t)) for t in np.linspace(0,2*math.pi,16)[:-1]][::1],go,40,True))
            for pr in (0,1):
                P=[(r+.03,1.18),(r+.17,1.18)]
                if pr: P+=[(r+.17,1.50),(r+.165,1.56),(r+.075,1.62),(r+.06,1.68),(r+.06,1.98),(r+.075,2.04),(r+.165,2.10),(r+.17,2.16),(r+.17,2.50),(r+.165,2.56),(r+.075,2.62),(r+.06,2.68),(r+.06,2.98),(r+.075,3.04),(r+.165,3.10)]
                P+=[(r+.17,3.24),(r+.24,3.32),(r+.24,3.42),(r+.19,3.48),(r+.03,3.48)]; o=cil(nome,q(P),s.inp if pr else D['inox'],64,True); o.hide_render=bool(pr); O.append(o); s.B[k].append(o)
            O.append(cil(nome,q([(r+.02,.72),(r+.32,.72),(r+.36,.78),(r+.36,1.12),(r+.32,1.18),(r+.02,1.18)]),D['nero'],56,True))
            for j in range(4):
                a=j*math.pi/2+math.pi/2+.35
                for q_,(la,al_,ra) in enumerate(((.80,.34,.330),(.64,.24,.345))): w=scatola('finestra',(0,0,0),(la*K,.10*K,al_*K),s.fin[0],.001); w.matrix_basis=Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,-(r+ra)*K,sg*.95*K)); w['nome']='finestrella'; O.append(w); q_ and s.W[k].append(w)
        s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O if o.get('nome') not in ('finestrella','gomma4b')]
    def vede(s,k,si): [(setattr(w.material_slots[0],'link','OBJECT'),setattr(w.material_slots[0],'material',s.fin[1 if si else 0])) for w in s.W[k]]
    def pressato(s,k,si): s.B[k][0].hide_render=bool(si); s.B[k][1].hide_render=not si
    def posa(s,x,y=0.,z=0.,g=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.radians(g),4,'Z')
# ---------- metro a nastro vero: millimetri, numeri, dieci in rosso. Zero in x=0, nastro lungo x, faccia verso +z ----------
def _img_metro(L,q=56,al=1.9):
    import cairocffi as ca
    W,H=int(L*q),int(al*q); s=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); c=ca.Context(s); c.set_source_rgb(.985,.80,.10); c.paint(); c.set_source_rgb(.02,.02,.02)
    for k in range(int(L*10)+1):
        x=k*q/10; h=.62 if k%10==0 else .46 if k%5==0 else .30; w=.026 if k%10==0 else .016; c.rectangle(x-w*q/2,0,w*q,h*q*.9); c.fill()
        if k%10==0: c.rectangle(x-w*q/2,H-.22*q,w*q,.22*q); c.fill()
    c.select_font_face('DejaVu Sans Condensed',ca.FONT_SLANT_NORMAL,ca.FONT_WEIGHT_BOLD)
    for n in range(1,int(L)+1):
        d=n%10==0; c.set_font_size((.60 if not d else .70)*q); t=str(n); e=c.text_extents(t); x=n*q-.10*q-e[2]-e[0]; y=.66*q+e[3]+.13*q
        if d: c.set_source_rgb(.80,.05,.03); c.rectangle(n*q-.10*q-e[2]-.14*q,.55*q,e[2]+.20*q,H-.72*q); c.fill(); c.set_source_rgb(1,1,1)
        else: c.set_source_rgb(.02,.02,.02)
        c.move_to(x,y); c.show_text(t)
    p=f'/tmp/metro_{int(L)}.png'; s.write_to_png(p); return p
def metro_v(L=40,cassa=True,nome='metro_lungo',al=1.9):
    im=bpy.data.images.load(_img_metro(L)); m=bpy.data.materials.new('metro_v'); q=N(m); t=q('ShaderNodeTexImage'); t.image=im; t.interpolation='Cubic'; q.su('Base Color',t.outputs[0]); q.b.inputs['Roughness'].default_value=.38; q.b.inputs['Coat Weight'].default_value=.25
    n=9; X=np.linspace(0,L,int(L)+1); V=[]; F=[]; UV=[]
    for i,x in enumerate(X):
        for j in range(n): v=j/(n-1); V.append(v3(x,(v-.5)*al,.16*(1-(2*v-1)**2)*-1+.16)); UV.append((x/L,v))
    for i in range(len(X)-1):
        for j in range(n-1): a=i*n+j; F.append((a,a+n,a+n+1,a+1))
    me=bpy.data.meshes.new('metro_v'); me.from_pydata(V,[],F); u=me.uv_layers.new(); [setattr(u.data[l.index],'uv',UV[l.vertex_index]) for l in me.loops]; me.materials.append(m); me.update(); b=bpy.data.objects.new('metro_v',me); bpy.context.scene.collection.objects.link(b); [setattr(p,'use_smooth',True) for p in me.polygons]
    O=[nm(b,nome)]; ac,_=mat('gancio_m',c=(.72,.73,.75),m=1.,r=.28); O.append(nm(scatola('gancio',v3(-.03,0,-.18),(.005,.070,al*.096),ac,.001),nome)); O.append(nm(scatola('gancio2',v3(.55,0,.10),(.11,.005,al*.05),ac,.001),nome))
    if cassa: O+=[nm(o,nome) for o in cassa_metro(L,al)]
    return O,gruppo_t(O,None)
def cassa_metro(L,al=1.9,h=6.3,l=6.9):
    sp=max(2.9,al+1.1)
    def profilo(d,rr):
        x0,x1,z0,z1=L+.25-d,L+.25+l+d,-.12-d*.4,h+d; C=[(x0,z0,rr[0],180),(x1,z0,rr[1],270),(x1,z1,rr[2],0),(x0,z1,rr[3],90)]; P=[]
        for x,z,r,g in C:
            r=max(.16,r+d); cx=x+r if x==x0 else x-r; cz=z+r if z==z0 else z-r; P+=[(cx+r*math.cos(math.radians(g+90*i/10)),cz+r*math.sin(math.radians(g+90*i/10))) for i in range(11)]
        return P
    def lastra_c(nome,P,buchi,t,m,sm_=.05):
        c=bpy.data.curves.new(nome,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=max(.001,t*K/2-sm_*K); c.bevel_depth=sm_*K; c.bevel_resolution=3; c.offset=-sm_*K
        for q in [P]+list(buchi): z=c.splines.new('POLY'); z.points.add(len(q)-1); z.use_cyclic_u=True; [setattr(w,'co',(x*K,-y*K,0,1)) for w,(x,y) in zip(z.points,q)]
        c.materials.append(m); o=bpy.data.objects.new(nome,c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); [setattr(f,'use_smooth',True) for f in me.polygons]; me.set_sharp_from_angle(angle=.6); return o
    ne,_=mat('cassa_m',c=(.030,.030,.034),r=.62,sss=.02); gi,_=mat('cassa_g',c=(.90,.60,.025),r=.36,coat=.35); gr,_=mat('cassa_e',c=(.62,.63,.64),m=.6,r=.34); bu,_=mat('cassa_b',c=(.60,.045,.025),r=.45,coat=.2)
    R1=(.35,1.3,2.5,2.1); G=lastra_c('cassa_g',profilo(-.68,(1.0,1.5,2.6,2.2)),(),sp+.10,gi,.09); N_=lastra_c('cassa_n',profilo(.0,R1),(),sp,ne,.16)
    e=[(L+3.75+1.55*math.cos(t),3.05+1.55*math.sin(t)) for t in np.linspace(0,2*math.pi,49)[:-1]]; E_=lastra_c('cassa_et',e,(),sp+.16,gr,.03); B=scatola('cassa_bl',v3(L+1.35,0,h-1.05),(1.15*K,1.05*K,1.5*K),bu,.03); B.rotation_euler=(0,0,math.radians(-38)); F_=scatola('cassa_bo',v3(L+.22,0,.12),(.20*K,.42*K,(al+.35)*K),mat('cassa_bu',c=(.008,.008,.008),r=.9)[0],.004); T=[]
    for sg in (-1,1):
        cu=bpy.data.curves.new('cassa_t','FONT'); cu.body='5 m'; cu.size=.145; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.0015; o=bpy.data.objects.new('cassa_t',cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(ne); o.matrix_world=Matrix.Translation(v3(L+3.75,sg*(sp/2+.085),3.05))@(Matrix.Rotation(math.pi,4,'X') if sg<0 else Matrix.Identity(4))@(Matrix.Rotation(math.pi,4,'Z') if sg>0 else Matrix.Identity(4)); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(o.matrix_world); bpy.data.objects.remove(o); o=bpy.data.objects.new('cassa_t',me); bpy.context.scene.collection.objects.link(o); T.append(o)
    return [G,N_,E_,B,F_]+T
def semiganascia(nome,P,m,hb=2.7,wb=2.9,n=26):
    V=[];F=[]; N_=n+6
    for z,r in P:
        for a in np.linspace(0,math.pi,n): V.append(v3(r*math.cos(a),-r*math.sin(a),z))
        for x,y in ((-wb,0),(-wb,-.62*hb),(-.55*wb,-hb),(.55*wb,-hb),(wb,-.62*hb),(wb,0)): V.append(v3(x,y,z))
    for i in range(len(P)-1):
        for j in range(N_): a=i*N_+j; b=i*N_+(j+1)%N_; F.append((a,b,b+N_,a+N_))
    F.append(tuple(range(N_-1,-1,-1))); F.append(tuple(range((len(P)-1)*N_,len(P)*N_))); o=oggetto(nome,V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o['nome']=nome; return o
# ---------- raccordo a stringere per multistrato da 20: corpo con i due filetti e i portagomma, anello tagliato, dado. Asse z locale (poi lungo x) ----------
def giro_ap(nome,G,m,a0=8.,a1=352.,n=56):
    A=np.linspace(math.radians(a0),math.radians(a1),n); k=len(G); V=[(r*K*math.cos(a),r*K*math.sin(a),z*K) for a in A for r,z in G]; F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k-1,-1,-1)),tuple(range((n-1)*k,n*k))]; me=bpy.data.meshes.new(nome); me.from_pydata(V,[],F); me.materials.append(m); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and e.calc_face_angle(0)>.9],offset=.02*K,segments=2,affect='EDGES',clamp_overlap=True); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); [setattr(p,'use_smooth',True) for p in me.polygons]; me.set_sharp_from_angle(angle=.7); o['nome']=nome; return o
def ott_n(): return mat('ottone_n',c=(.62,.60,.55),m=1.,r=.24)[0]
class Stringi5:
    XC=.85
    def __init__(s,nome='corpo5'):
        m=ott_n(); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); fl,_=mat('ottone_fn',c=(.60,.57,.50),m=1.,r=.28); bi,_=mat('ras5',c=(.80,.81,.80),r=.4); O=[cil(nome,[(.60,-.62),(1.46,-.62),(1.54,-.54),(1.54,.54),(1.46,.62),(.60,.62)],m,6,True,False)]
        for sg in (-1,1):
            q=lambda P: [(a,sg*b) for a,b in P][::sg]; O.append(filetto_b(nome,sg*1.55,sg*.60,1.31,fl,passo=.15,prof=.085,cono=0.,verso=1)); O.append(cil(nome,q([(1.225,1.55),(1.10,1.36),(1.05,1.30),(1.05,.87),(.79,.87),(.79,1.38),(.72,1.42),(.72,1.68),(.79,1.72),(.79,2.05),(.72,2.09),(.72,2.35),(.79,2.39),(.79,2.80),(.74,2.90),(.60,2.90)]),m,48,False)); O.append(cil('ras5',q([(.80,.88),(1.04,.88),(1.04,.98),(.80,.98)]),bi,40,True))
            for y in (1.55,2.22): O.append(cil('gomma5b',[(.735+.115*math.cos(t),sg*y+.12*math.sin(t)) for t in np.linspace(0,2*math.pi,16)[:-1]],go,40,True))
            O.append(cil(nome,q([(.60,2.90),(.60,0)]),m,40))
        s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O if o.get('nome') not in ('gomma5b',)]; [o.__setitem__('nome',nome) for o in O if o.name.startswith('ras5')]
    def posa(s,dx=0.,y=0.,z=0.,g=0.): s.E.matrix_world=Matrix.Translation(v3(s.XC+dx,y,z))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.radians(g),4,'Z')
class Dado5:
    def __init__(s,sg=-1,nome='dado5',m=None,fl=None,rt=1.05,ra=1.70):
        m=m or ott_n(); fl=fl or mat('ottone_fn',c=(.60,.57,.50),m=1.,r=.28)[0]; e=ra-1.70; q=lambda P: [(a,sg*b) for a,b in P][::sg]; s.sg=sg; O=[cil(nome,q([(1.33,.02),(1.60+e,.02),(1.70+e,.12),(1.70+e,1.45),(1.60+e,1.55),(1.45+e*.6,1.62)]),m,6,False,False),cil(nome,q([(1.45+e*.6,1.60),(1.38+e*.3,1.95),(rt,1.95),(rt,1.70),(1.33,1.40),(1.33,1.30)]),m,56,False),filetto_b(nome,sg*.03,sg*1.32,1.31,fl,passo=.15,prof=.075,cono=0.,dentro=True,smusso=False)]; s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O]
    def posa(s,x,g=0.,y=0.,z=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g)*(-s.sg),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')
class Anello5:
    def __init__(s,sg=-1,nome='anello5'):
        ot,_=mat('ottone_r',c=(.68,.52,.27),m=1.,r=.26); s.sg=sg; s.o=giro_ap(nome,[(1.025,sg*.02),(1.12,sg*.02),(1.26,sg*.26),(1.26,sg*.54),(1.12,sg*.78),(1.025,sg*.78)],ot); s.o['nome']=nome; s.oggetti=[s.o]
    def posa(s,x,g=60.,y=0.,z=0.,largo=1.): s.o.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Diagonal((largo,largo,1,1))
# ---------- saldatura: rame lungo x, manicotto, fiamma, stagno ----------
def rame_x(x0,x1,nome='tubo_rame',vecchio=True,r=.9): O=rame(x0,x1,nome,r,vecchio); lungo_x(O); return O
def m_ossido(nome='rame_o'):
    m,n=mat(nome,c=(.5,.2,.1),m=1.,r=.3); g=n('ShaderNodeNewGeometry'); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':5.0,'Detail':6.0}); q=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=q.color_ramp.elements; e[0].position=.32; e[0].color=(.115,.050,.028,1); e[1].position=.66; e[1].color=(.36,.150,.075,1); sx=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); v=n('ShaderNodeValue'); v.outputs[0].default_value=99.; n.valore=v
    a=n('ShaderNodeMath',{0:sx.outputs[0],1:v.outputs[0]},operation='SUBTRACT'); b=n('ShaderNodeMath',{0:t.outputs[0],1:.12},operation='MULTIPLY_ADD'); b.inputs[2].default_value=-.06; c=n('ShaderNodeMath',{0:a.outputs[0],1:b.outputs[0]},operation='ADD'); k=n('ShaderNodeMapRange',{'Value':c.outputs[0],'From Min':-.02,'From Max':.03,'To Min':0.,'To Max':1.}); mx=n('ShaderNodeMix',data_type='RGBA'); n.t.links.new(k.outputs[0],mx.inputs[0]); n.t.links.new(q.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.86,.42,.25,1); n.su('Base Color',mx.outputs[2]); r=n('ShaderNodeMapRange',{'Value':k.outputs[0],'To Min':.46,'To Max':.17}); n.su('Roughness',r.outputs[0]); return m,v
class Manica6:
    H=1.55
    def __init__(s,r=.9,nome='manicotto6',m=None):
        m=m or m_rame(False); i=r+.012; e=r+.115; s.nome=nome; O=[cil(nome,[(i,-s.H),(e-.02,-s.H),(e,-s.H+.03),(e,-.16),(e-.055,0),(e,.16),(e,s.H-.03),(e-.02,s.H),(i,s.H),(i,.12),(r-.07,0),(i,-.12)],m,64,True)]; s.oggetti=O; s.E=gruppo_t(O,None); O[0]['nome']=nome
    def posa(s,x,g=0.,y=0.,z=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')
def m_fiamma(nome,c,f,alto,potere=1.6):
    m=bpy.data.materials.new(nome); q=N(m); q.n.remove(q.b); lw=q('ShaderNodeLayerWeight',{'Blend':.35}); a=q('ShaderNodeMath',{0:1.,1:lw.outputs['Facing']},operation='SUBTRACT'); p=q('ShaderNodeMath',{0:a.outputs[0],1:potere},operation='POWER'); g=q('ShaderNodeTexCoord'); sx=q('ShaderNodeSeparateXYZ',{0:g.outputs['Object']}); k=q('ShaderNodeMapRange',{'Value':sx.outputs[2],'From Min':0.,'From Max':alto,'To Min':1.,'To Max':.0}); w=q('ShaderNodeMath',{0:p.outputs[0],1:k.outputs[0]},operation='MULTIPLY'); e=q('ShaderNodeEmission',{'Color':(*c,1),'Strength':f}); t=q('ShaderNodeBsdfTransparent'); mx=q('ShaderNodeMixShader',{0:w.outputs[0],1:t.outputs[0],2:e.outputs[0]}); q.t.links.new(mx.outputs[0],q.o.inputs[0]); return m
class Fiamma6:
    def __init__(s,L=8.,r=.62):
        s.L=L; P=lambda R,l,b: [(max(.001,R*(math.sin(math.pi*min(1,t*.92+.08))**.75)*(1-t**3)**.6+b*(1-t)),l*t) for t in np.linspace(0,1,26)]
        s.a=cil('fiamma6',P(r*1.15,L,.12),m_fiamma('fiam_a',(.16,.32,1.),3.2,L*K,1.3),40); s.b=cil('fiamma6',P(r*.52,L*.42,.20),m_fiamma('fiam_b',(.40,.68,1.),16.,L*.44*K,.8),36); s.c=cil('fiamma6',P(r*1.5,L*1.25,.05),m_fiamma('fiam_c',(1.,.36,.10),.55,L*1.25*K,1.8),40); s.oggetti=[s.a,s.b,s.c]; s.E=gruppo_t(s.oggetti,None); [o.__setitem__('nome','fiamma6') for o in s.oggetti]; [setattr(o,'visible_shadow',False) for o in s.oggetti]
        l=bpy.data.lights.new('lfi','POINT'); l.energy=14.; l.color=(.55,.70,1.); l.shadow_soft_size=.05; s.l=bpy.data.objects.new('lfi',l); bpy.context.scene.collection.objects.link(s.l); s.l.parent=s.E; s.l.location=(0,0,L*.40*K)
    def posa(s,p,d,f=0.,acc=1.):
        d=v3(*d).normalized(); M=d.to_track_quat('Z','Y').to_matrix().to_4x4(); k=1+.05*math.sin(f*2.1)+.03*math.sin(f*5.3+1); s.E.matrix_world=Matrix.Translation(v3(*p))@M@Matrix.Diagonal((1+.04*math.sin(f*3.7),1+.04*math.cos(f*3.1),k*max(.02,acc),1)); [setattr(o,'hide_render',acc<.03) for o in s.oggetti]; s.l.data.energy=14.*acc*k; s.l.hide_render=acc<.03
def cannello_x(c,p,d):
    d=Vector(d).normalized(); y=-d; x=y.cross(Vector((0,0,1))); x=x.normalized() if x.length>.01 else Vector((1,0,0)); z=x.cross(y); M=Matrix((x,y,z)).transposed().to_4x4(); M.translation=Vector(p)-y*4.0; c.matrix_basis=W0@M
class Filo6:
    def __init__(s,r=.145,L=16.,nome='stagno6'):
        m,_=mat('stagno_l',c=(.50,.52,.56),m=.5,r=.40); s.L=L; s.n=70; s.o=tubo([(0,0,k*.01) for k in range(s.n)],r*K,12,m,nome); s.k=len(s.o.data.vertices)//s.n; s.r=r; s.o['nome']=nome; s.oggetti=[s.o]
    def posa(s,p,d,via=0.):
        d=Vector(d).normalized(); u=d.cross(Vector((.3,1,.2))).normalized(); w=d.cross(u); t=np.linspace(0,s.L,s.n); V=np.zeros((len(s.o.data.vertices),3)); a=np.linspace(0,2*math.pi,s.k,endpoint=False)
        for i in range(s.n): c=np.array(p)+np.array(d)*t[i]+np.array(w)*(.020*t[i]**2); rr=s.r*(.35 if i==0 else 1.); V[i*s.k:(i+1)*s.k]=c+rr*(np.cos(a)[:,None]*np.array(u)+np.sin(a)[:,None]*np.array(w))
        s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
class Anello6:
    def __init__(s,x,r=.9,sg=-1,g0=200.,nome='stagno6',n=14):
        m,_=mat('stagno_c',c=(.80,.81,.83),m=1.,r=.10); s.S=[]; G=[(r-.004,sg*.19),(r+.035,sg*.155),(r+.085,sg*.085),(r+.122,sg*.02),(r+.128,-sg*.03),(r-.004,-sg*.03)]
        for i in range(1,n+1): h=180.*i/n; o=giro_ap(nome,G,m,-h,h if h<180 else 179.99,max(8,int(64*i/n))); o.matrix_world=Matrix.Translation(v3(x,0,0))@Matrix.Rotation(math.radians(g0),4,'X')@Matrix.Rotation(math.pi/2,4,'Y'); o.hide_render=True; o['nome']=nome; s.S.append(o)
        s.oggetti=s.S
    def metti(s,k): j=int(round(min(1,max(0,k))*len(s.S))); [setattr(o,'hide_render',i+1!=j) for i,o in enumerate(s.S)]
class Flusso6:
    def __init__(s,x0,x1,r=.9,nome='disossidante6',seme=5):
        m,n=mat('fluss',c=(.97,.95,.80),r=.06); n.b.inputs['Transmission Weight'].default_value=1.; n.b.inputs['IOR'].default_value=1.36; y=np.linspace(x0,x1,30); rg=np.random.default_rng(seme); s.v=cil(nome,[(r+.012+.007*math.sin(v*21+1),v) for v in y],m,64); lungo_x(s.v); s.v['nome']=nome; s.B=[]; bm,_=mat('bolle6',c=(.93,.90,.74),r=.08,sss=.0); _.b.inputs['Transmission Weight'].default_value=.55
        for i in range(34): a=rg.uniform(0,6.28); q=bmesh.new(); bmesh.ops.create_uvsphere(q,u_segments=12,v_segments=8,radius=1.); me=bpy.data.meshes.new('b'); q.to_mesh(me); q.free(); me.materials.append(bm); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; o.location=v3(rg.uniform(x0+.05,x1-.02),(r+.03)*math.sin(a),(r+.03)*math.cos(a)); s.B.append((o,rg.uniform(0,6.28),rg.uniform(.5,1.),rg.uniform(.35,.75)))
        s.oggetti=[s.v]+[b[0] for b in s.B]; s.metti(0,0.)
    def metti(s,f,caldo=0.):
        for o,w,g,v in s.B: k=max(0.,math.sin(f*v+w))*g*caldo*.13*K; o.scale=(k,k,k); o.hide_render=k<.0008

class Corpo7:
    XC=.15
    def __init__(s,nome='corpo7'):
        m,_=mat('ottone_g7',c=(.70,.54,.29),m=1.,r=.24); fl,_=mat('ottone_f7',c=(.62,.475,.25),m=1.,r=.30); O=[cil(nome,[(.80,-.55),(1.44,-.55),(1.52,-.47),(1.52,.47),(1.44,.55),(.80,.55)],m,6,True,False)]
        for sg in (-1,1):
            q=lambda P: [(a,sg*b) for a,b in P][::sg]; O.append(filetto_b(nome,sg*1.50,sg*.54,1.31,fl,passo=.15,prof=.085,cono=0.)); O.append(cil(nome,q([(1.225,1.50),(1.16,1.50),(.93,1.18),(.93,.15),(.80,.15),(.80,0)]),m,56,False))
        s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O]
    def posa(s,dx=0.,y=0.,z=0.,g=0.): s.E.matrix_world=Matrix.Translation(v3(s.XC+dx,y,z))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.radians(g),4,'Z')
def dado7(sg=-1): m,_=mat('ottone_g7',c=(.70,.54,.29),m=1.,r=.24); fl,_=mat('ottone_f7',c=(.62,.475,.25),m=1.,r=.30); return Dado5(sg,'dado7',m,fl,rt=.935,ra=1.60)
class Ogiva7:
    def __init__(s,sg=-1,nome='ogiva7',r=.905):
        ot,_=mat('ottone_o7',c=(.80,.64,.36),m=1.,r=.18); q=lambda P: [(a,sg*b) for a,b in P][::sg]; s.o=cil(nome,q([(r,.0),(r+.05,.0),(r+.19,.24),(r+.21,.35),(r+.19,.46),(r+.05,.70),(r,.70)]),ot,64,True); s.o['nome']=nome; s.oggetti=[s.o]; s.sg=sg
    def posa(s,x,y=0.,z=0.): s.o.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.pi/2,4,'Y')

def cannello_banco(A_,c,x,z,giro=0.,su=62.,y=Y_BANCO):
    c.matrix_basis=W0@Matrix.Translation((x,y+3.9,z))@Matrix.Rotation(math.radians(giro),4,'Y')@Matrix.Rotation(math.radians(su),4,'X')@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.radians(120),4,'X')@Matrix.Translation((0,-27.8,-26.7))
    for o in A_.oggetti('a.cannello'):
        if 'fiamma' in ' '.join(q.material.name for q in o.material_slots if q.material): o.hide_render=True
# ---------- PPR: polifusore (piastra con le due matrici), manicotto, cordone ----------
RP=1.25
class Piastra8:
    G=1.7; F=1.62
    def __init__(s,nome='piastra8'):
        al,_=mat('pia_al',c=(.62,.63,.64),m=1.,r=.38); tf,n=mat('pia_tf',c=(.045,.050,.055),r=.40,coat=.15); pl,_=mat('pia_pl',c=(.60,.035,.02),r=.42,coat=.2); ne,_=mat('pia_ne',c=(.02,.02,.022),r=.5); G=s.G; O=[]
        P=[(-2.6,-3.0),(2.6,-3.0),(3.0,-2.6),(3.0,9.6),(2.2,10.6),(-2.2,10.6),(-3.0,9.6),(-3.0,-2.6)]; bm=bmesh.new(); V=[bm.verts.new((0,-z*K,y*K)) for z,y in P]; f=bm.faces.new(V); r=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,verts=[e for e in r['geom'] if isinstance(e,bmesh.types.BMVert)],vec=(G*K,0,0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>.6],offset=.12*K,segments=3,affect='EDGES'); me=bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); me.materials.append(al); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); O.append(o)
        F_=s.F; r=RP; A=[cil('matrice_f',[(.001,-.12),(r-.10,-.12),(r+.005,-.25),(r+.03,-F_-.12),(r+.10,-F_-.22),(r+.52,-F_-.22),(r+.58,-F_-.14),(r+.58,0)],tf,64),cil('matrice_m',[(r+.42,0),(r+.42,.35),(r-.02,.42),(r-.06,F_+.36),(r-.16,F_+.46),(.42,F_+.46),(.42,F_+.20),(.001,F_+.20)],tf,64),cil('matrice_m',[(.30,F_+.22),(.30,F_+.02),(.001,F_+.02)],ne,24)]
        for o in A: o.matrix_world=Matrix.Rotation(math.pi/2,4,'Y'); 
        for o in A[1:]: o.matrix_world=Matrix.Translation((G*K,0,0))@o.matrix_world
        O+=A; O.append(scatola(nome,v3(G/2,12.4,0),(.30,.44,.40),ne,.04)); O.append(scatola(nome,v3(G/2,18.0,0),(.34,.44,.78),pl,.12)); O.append(scatola(nome,v3(G/2-.02,16.2,2.22),(.24,.02,.13),ne,.01)); s.oggetti=O; s.E=gruppo_t(O,None)
        for o in O:
            if o.get('nome') is None or not str(o.get('nome')).startswith('matrice'): o['nome']=nome
    def posa(s,x,y=0.,z=0.,g=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'X')
def m_ppr8(lucido=False): return mat('ppr_l8' if lucido else 'ppr_n8',c=(.045,.30,.12) if lucido else (.030,.200,.080),r=.07 if lucido else .40,coat=.9 if lucido else .12,sss=.03)[0]
def tubo8(x0,x1,nome='tubo_ppr',r=RP,riga=True):
    m=m_ppr8(); d,_=mat('ppr_d',c=(.02,.12,.06),r=.6); O=[cil(nome,[(r-.35,x0),(r-.03,x0),(r,x0+.03),(r,x1-.03),(r-.03,x1),(r-.35,x1)],m,64,True),cil(nome,[(r-.35,x1-.01),(r-.35,x1-2.4),(.001,x1-2.4)][::-1],d,40),cil(nome,[(r-.35,x0+.01),(r-.35,x0+2.4),(.001,x0+2.4)],d,40)]; lungo_x(O); return O
class Manica8:
    L=3.9
    def __init__(s,nome='manicotto8'):
        m=m_ppr8(); d,_=mat('ppr_d',c=(.02,.12,.06),r=.6); L=s.L; i=RP-.03; e=RP+.52; O=[cil(nome,[(i+.03,0),(e-.05,0),(e,.05),(e,.55),(e+.05,.62),(e+.05,L-.62),(e,L-.55),(e,L-.05),(e-.05,L),(i+.03,L),(i,L-.05),(i-.02,L-1.62),(RP-.35,L-1.66),(RP-.35,1.66),(i-.02,1.62),(i,.05)],m,64,True)]; s.oggetti=O; s.E=gruppo_t(O,None); O[0]['nome']=nome
    def posa(s,x,y=0.,z=0.,g=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')
class Cordone8:
    def __init__(s,sg=-1,nome='cordone8',a0=0.,a1=360.):
        m=m_ppr8(True); s.sg=sg; s.O=[]; s.nome=nome
        for x,R,r in ((-.13,RP+.055,.105),(.075,RP+.50,.10)):
            n=64; k=14; V=[];F=[]
            for i in range(n):
                a=2*math.pi*i/n; w=1+.05*math.sin(5*a+1)+.03*math.sin(9*a)
                for j in range(k): t=2*math.pi*j/k; V.append((R,r*w,a,t,sg*-x if False else x))
            for i in range(n):
                for j in range(k): F.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
            o=oggetto(nome,[(0,0,0)]*len(V),F,m); o['nome']=nome; [setattr(p,'use_smooth',True) for p in o.data.polygons]; s.O.append((o,np.array(V)))
        s.oggetti=[o for o,_ in s.O]
    def metti(s,x0,k,da=0.,largo=360.):
        for o,V in s.O:
            R,r,a,t,x=V.T; d=np.abs((np.degrees(a)-da+180)%360-180); f=np.clip((largo/2-d)/25+1,0,1) if largo<360 else 1.; q=r*max(.001,k)*f; rr=R-(1-k)*.06-(1-f)*.12+q*np.cos(t); X=x0+(x if s.sg<0 else -x)+q*1.05*np.sin(t); P=np.stack([X,rr*np.sin(a),rr*np.cos(a)],-1); o.data.vertices.foreach_set('co',(np.c_[P[:,0],-P[:,2],P[:,1]]*K).astype(np.float32).ravel()); o.data.update(); o.hide_render=k<.02
class Timer8:
    def __init__(s,x,z,ry=0.,h=.30,n=1,nome='timer8',y=Y_BANCO):
        bi,_=mat('tim_b',c=(.85,.85,.83),r=.4,coat=.2); lc,q=mat('tim_l',c=(.46,.56,.42),r=.25,coat=.5); q.su('Emission Color',(.46,.56,.42,1)); q.b.inputs['Emission Strength'].default_value=.15; B=Matrix.Translation(v3(x,y+3.0,z))@Matrix.Rotation(math.radians(ry),4,'Z')@Matrix.Rotation(math.radians(-14),4,'X'); a=scatola(nome,(0,0,0),(.62,.16,.56),bi,.05); a.matrix_world=B; b=scatola(nome,(0,0,0),(.48,.01,.38),lc,.01); b.matrix_world=B@Matrix.Translation((0,-.083,.02)); s.c=Cifre10(B@Matrix.Translation((0,-.0905,.02))@Matrix.Rotation(math.pi/2,4,'X'),h,None,n,False); [o.__setitem__('nome',nome) for o in [a,b]+s.c.oggetti]; s.oggetti=[a,b]+s.c.oggetti; s.metti=s.c.metti
# ---------- polietilene da 32: tubo nero con le righe blu, raccordo a compressione (corpo nero, ghiera azzurra, anello bianco che frena, spingi-gomma, gomma) ----------
RE=1.60; BOC=6.6
def m_pe(): return mat('pe_n',c=(.016,.017,.019),r=.36,coat=.1)[0]
def tubo_pe(x0,x1,nome='tubo_pe',smusso=(False,False)):
    bl,_=mat('pe_b',c=(.03,.12,.55),r=.4); d,_=mat('pe_d',c=(.006,.006,.007),r=.6); r=RE; a=.16 if smusso[0] else .012; b=.16 if smusso[1] else .012; O=[cil(nome,[(r-.30,x0),(r-a,x0),(r,x0+a*2.0),(r,x1-b*2.0),(r-b,x1),(r-.30,x1)],m_pe(),64,True),cil(nome,[(r-.30,x1-.01),(r-.30,x1-3),(.001,x1-3)][::-1],d,40),cil(nome,[(r-.30,x0+.01),(r-.30,x0+3),(.001,x0+3)],d,40)]
    for k in range(4):
        A=np.linspace(-.075,.075,5)+k*math.pi/2+.55; X=(x0+a*2.2,x1-b*2.2); V=[((r+.004)*K*math.cos(t),(r+.004)*K*math.sin(t),x*K) for x in X for t in A]; O.append(oggetto(nome,V,[(i,i+1,i+6,i+5) for i in range(4)],bl)); O[-1]['nome']=nome
    lungo_x(O); return O
class Corpo9:
    def __init__(s,nome='corpo9'):
        m,_=mat('pp_n',c=(.022,.023,.025),r=.45,coat=.12); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); O=[cil(nome,[(1.30,-.12),(2.34,-3.9),(2.52,-3.9),(2.52,-3.2),(2.30,-3.0),(2.26,-.8),(2.34,-.7),(2.34,.7),(2.26,.8),(2.30,3.0),(2.52,3.2),(2.52,3.9),(2.34,3.9),(1.30,.12)][1:-1],m,64,False)]
        for sg in (-1,1):
            q=lambda P: [(a,sg*b) for a,b in P][::sg]; O.append(filetto_b(nome,sg*BOC,sg*3.85,2.46,m,passo=.42,prof=.20,cono=0.,nth=96)); O.append(cil(nome,q([(2.28,BOC),(2.20,BOC),(2.05,BOC-.3),(2.05,3.6),(RE+.03,3.5),(RE+.03,.05),(1.30,.05),(1.30,0)]),m,64,False))
            for a in range(6): w=a*math.pi/3; b=scatola(nome,(0,0,0),(.10,.055,.46),m,.012); b.matrix_world=Matrix.Rotation(w,4,'Z')@Matrix.Translation((2.40*K,0,sg*1.9*K)); O.append(b)
            O.append(cil('gomma9',q([(1.63,4.35),(2.03,4.35),(2.03,3.75),(1.63,3.75)]),go,56,True))
        s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O if o.get('nome')!='gomma9']
    def posa(s,x,y=0.,z=0.,g=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.radians(g),4,'Z')
class Ghiera9:
    L=4.9
    def __init__(s,sg=-1,nome='ghiera9'):
        m,_=mat('gh_bl',c=(.02,.17,.50),r=.36,coat=.15,sss=.03); s.sg=sg; q=lambda P: [(a,sg*b) for a,b in P][::sg]; O=[cil(nome,q([(2.56,0),(2.86,0),(2.92,.08),(2.92,3.1),(2.80,3.3),(2.30,s.L-.15),(2.18,s.L),(RE+.06,s.L),(RE+.06,s.L-.3),(2.16,2.5),(2.36,2.3),(2.56,2.3)]),m,72,True),filetto_b(nome,sg*.06,sg*2.25,2.48,m,passo=.42,prof=.16,cono=0.,dentro=True,smusso=False,nth=96)]
        for a in range(18): w=a*math.pi/9; b=scatola(nome,(0,0,0),(.036,.040,.30),m,.010); b.matrix_world=Matrix.Rotation(w,4,'Z')@Matrix.Translation((2.98*K,0,sg*1.6*K)); O.append(b)
        s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O]
    def posa(s,x,g=0.,y=0.,z=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g)*(-s.sg),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')
class Anello9:
    def __init__(s,sg=-1,nome='anello9'):
        m,_=mat('pom_b',c=(.86,.86,.83),r=.38,sss=.08); s.sg=sg; z=[]
        for k in range(5): z+=[(RE+.10,.25+.36*k),(RE+.015,.25+.36*k+.30)]
        G=[(a,sg*b) for a,b in [(RE+.10,0),(2.12,0),(2.18,.07),(2.16,.35),(RE+.16,2.15),(RE+.03,2.15)]+z[::-1]]; s.o=giro_ap(nome,G,m,10,350,60); s.o['nome']=nome; s.oggetti=[s.o]
    def posa(s,x,g=65.,y=0.,z=0.,rov=False): s.o.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')@(Matrix.Rotation(math.pi,4,'Y') if rov else Matrix.Identity(4))
class Spingi9:
    def __init__(s,sg=-1,nome='spingi9'): m,_=mat('pp_n',c=(.022,.023,.025),r=.45,coat=.12); s.o=cil(nome,[(a,sg*b) for a,b in [(RE+.03,0),(2.02,0),(2.02,1.5),(2.16,1.55),(2.16,1.75),(RE+.03,1.75)]][::sg],m,56,True); s.o['nome']=nome; s.oggetti=[s.o]
    def posa(s,x,y=0.,z=0.): s.o.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.pi/2,4,'Y')
class ChiaveG9:
    def __init__(s,r=3.10,nome='chiave_g9',c=(.05,.05,.055)):
        m,_=mat('chg_'+nome,c=c,m=.85,r=.36); G=arco(r+.72,-58,238,44)+arco(r+.06,238,-58,44); o=estrudi(nome,G,-.55,.55,m,.05); O=[o]
        for a in range(-50,235,20): b=scatola(nome,(0,0,0),(.030,.045,.105),m,.004); w=math.radians(a); b.matrix_world=Matrix.Rotation(-w,4,'Z')@Matrix.Translation(((r+.02)*K,0,0)); O.append(b)
        h=estrudi(nome,[(-.95,r+.55),(-.75,r+6),(-.95,r+19),(-.4,r+20.2),(.4,r+20.2),(.95,r+19),(.75,r+6),(.95,r+.55)],-.40,.40,m,.10); O.append(h); s.oggetti=O; s.E=gruppo_t(O,None); [q.__setitem__('nome',nome) for q in O]
    def posa(s,x,g=0.,q=(0,0,0)): s.E.matrix_world=Matrix.Translation(v3(x+q[0],q[1],q[2]))@Matrix.Rotation(-math.radians(g),4,'X')@Matrix((Vector((0,-1,0)),Vector((0,0,-1)),Vector((1,0,0)))).transposed().to_4x4()
# ---------- fare il filetto: tubo senza filetto, filetto strappato, oliatore ----------
def tubo_liscio_b(x0=-22.,x1=1.75,smusso=False,nome='tubo_b'):
    m=zinco_b(); fl,_=mat('taglio_b',c=(.60,.61,.63),m=1.,r=.20); a=.14 if smusso else .008; r=1.065; O=[cil(nome,[(.80,x0),(r,x0),(r,x1-a*1.3),(.80,x1-.02)][:3],m,72,True) if False else cil(nome,[(.80,x0),(r,x0),(r,x1-a*1.3)],m,72,False),cil(nome,[(r,x1-a*1.3),(r-a,x1),(.80,x1)],fl,72,False),cil(nome,[(.80,x1),(.80,x1-1.2),(.001,x1-1.2)],mat('buio_p',c=(.006,.006,.006),r=1.)[0],32)]; lungo_x(O); [nm(o,nome) for o in O]; return O
def tubo_filettato_b(rotto=False,seme=4,x0=-22.):
    O=tubo_ferro_b(x0); f=[o for o in O if o.get('nome')=='filetto_b' or o.name.startswith('filetto_b')][0]; V=np.zeros(len(f.data.vertices)*3); f.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)
    if rotto:
        rg=np.random.default_rng(seme); a=np.arctan2(V[:,1],V[:,0]); z=V[:,2]/K; r=np.hypot(V[:,0],V[:,1])/K; g=np.zeros(len(V))
        for _ in range(70): c=rg.uniform(-math.pi,math.pi); y=rg.uniform(.1,1.75); w=rg.uniform(.12,.55); h=rg.uniform(.07,.22); d=np.abs((a-c+math.pi)%(2*math.pi)-math.pi); g=np.maximum(g,np.clip(1.4-d/w,0,1)*np.clip(1.4-np.abs(z-y)/h,0,1))
        n=rg.normal(0,.010,len(V)); q=np.minimum(r,r-(r-.93)*g*.95)+n*np.clip(g+.25,0,1); k=q/r; V[:,0]*=k; V[:,1]*=k; f.data.vertices.foreach_set('co',V.ravel()); f.data.update()
    return O
class Oliatore:
    def __init__(s,nome='oliatore'):
        ro,_=mat('olia_r',c=(.55,.03,.02),r=.32,coat=.4); ac,_=mat('olia_a',c=(.66,.67,.68),m=1.,r=.24); O=[cil(nome,[(.001,-17),(3.6,-17),(3.75,-16.8),(3.75,-11.6),(3.6,-11.2),(1.1,-9.4),(.9,-9.2),(.001,-9.2)],ro,56),cil(nome,[(1.0,-9.4),(1.15,-9.2),(1.15,-8.4),(.9,-8.2),(.45,-8.0),(.12,0),(.08,.02),(.001,.02)],ac,40)]; s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O]
    def posa(s,p,d): d=v3(*d).normalized(); M=d.to_track_quat('Z','Y').to_matrix().to_4x4(); s.E.matrix_world=Matrix.Translation(v3(*p))@M
class Gocce:
    def __init__(s,T,r=.10,m=None,nome='olio',h=1.2):
        m=m or mat('olio_m',c=(.62,.36,.04),r=.05,coat=.6)[0]; s.T=T; s.h=h; s.o=[]
        for t in T: q=bmesh.new(); bmesh.ops.create_uvsphere(q,u_segments=16,v_segments=12,radius=r*K); me=bpy.data.meshes.new(nome); q.to_mesh(me); q.free(); me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; s.o.append(o)
        s.oggetti=s.o
    def metti(s,f,p):
        for o,t in zip(s.o,s.T): u=(f-t)/24.; y=490*u*u if u>0 else 0; v=-6/24.<=u and y<=s.h; o.hide_render=not v; g=min(1,max(.15,(f-t+6)/6)); o.location=v3(p[0],p[1]-y-.08*g,p[2]); o.scale=(g,g,g*(1.25 if u>0 else 1))
# ---------- inox da 22 a pressare: tubo, manicotto con i due rigonfi e la gomma dentro, dima, goccia ----------
RI=1.10; EI=2.1
def m_inox11(r=.25):
    m,n=mat(f'inox11{int(r*100)}',c=(.62,.63,.645),m=1.,r=r); g=n('ShaderNodeTexCoord'); mp=n('ShaderNodeMapping',{'Vector':g.outputs['Object']}); mp.inputs['Scale'].default_value=(40,40,.8); t=n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':3.0,'Detail':2.0}); q=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.3,'From Max':.7,'To Min':r-.02,'To Max':r+.03}); n.su('Roughness',q.outputs[0]); return m
def inox_x(x0,x1,nome='tubo_inox',bava=False):
    m=m_inox11(); t,_=mat('inox_t',c=(.80,.81,.82),m=1.,r=.14); d,_=mat('inox_d',c=(.10,.10,.105),m=.7,r=.5); r=RI; O=[cil(nome,[(r-.12,x0),(r,x0),(r,x1-.01),(r-.01,x1),(r-.12,x1)],m,64,True),cil(nome,[(r-.12,x1-.01),(r-.12,x1-2.4),(.001,x1-2.4)][::-1],d,40),cil(nome,[(r-.12,x0+.01),(r-.12,x0+2.4),(.001,x0+2.4)],d,40)]; lungo_x(O); [nm(o,nome) for o in O]; return O
class Manica11:
    H=2.15
    def __init__(s,nome='manicotto11'):
        m=m_inox11(.31); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.5); r=RI; h=s.H; e=.10; s.P={}; O=[cil(nome,[(r+.02,-h+1.25),(r+.02+e,-h+1.25),(r+.02+e,-.12),(r-.02,-.03),(r-.02,.03),(r+.02+e,.12),(r+.02+e,h-1.25),(r+.02,h-1.25),(r+.02,.14),(r-.10,.04),(r-.10,-.04),(r+.02,-.14)],m,64,True)]
        for k,sg in ((0,-1),(1,1)):
            for pr in (0,1):
                a=h-1.25; E=[(r+.02+e,a)]
                if pr: E+=[(r+.12,a+.06),(r+.03,a+.12),(r+.03,a+.36),(r+.12,a+.43),(r+.22,a+.55),(r+.22,a+.80),(r+.12,a+.92),(r+.03,a+.98),(r+.03,a+1.10),(r+.13,a+1.2),(r+.15,a+1.25)]
                else: E+=[(r+.12,a+.34),(r+.22,a+.46),(r+.31,a+.58),(r+.31,a+.78),(r+.22,a+.92),(r+.14,a+1.02),(r+.14,a+1.18),(r+.17,a+1.25)]
                I=[(x-e,y) for x,y in E][::-1]; o=cil(nome,[(x,sg*y) for x,y in E+I][::sg],m,(6 if False else 64),True); o.hide_render=bool(pr); s.P[k,pr]=o; O.append(o)
            g=cil('gomma11',[(r+.125+.095*math.cos(t),sg*(h-1.25+.68)+.10*math.sin(t)) for t in np.linspace(0,2*math.pi,18)[:-1]],go,48,True); O.append(g)
        s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O if o.get('nome')!='gomma11']
    def posa(s,x,g=0.,y=0.,z=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')
    def pressato(s,k,si): s.P[k,0].hide_render=bool(si); s.P[k,1].hide_render=not si
def dima11(nome='dima11'):
    m,_=mat('dima_g',c=(.75,.46,.02),r=.40,coat=.1); o=cil(nome,[(RI+.03,-EI),(RI+.22,-EI),(RI+.25,-EI+.05),(RI+.25,.22),(RI+.20,.28),(.001,.28),(.001,.02),(RI+.03,.02)],m,64,True); o['nome']=nome; lungo_x(o); return o
# ---------- scarichi in polipropilene a innesto da 40: tubo grigio, bicchiere con la sede e la guarnizione a labbro ----------
RS=2.0; PB=4.6
def m_pp12(): return mat('pp12',c=(.150,.158,.170),r=.42,coat=.08)[0]
def tubo12(x0,x1,nome='tubo_pp',smusso=False,r=RS):
    m=m_pp12(); d,_=mat('pp12d',c=(.09,.092,.10),r=.6); a=.32 if smusso else .012; O=[cil(nome,[(r-.18,x0),(r-.012,x0),(r,x0+.02),(r,x1-a),(r-(.13 if smusso else .012),x1),(r-.18,x1)],m,72,True),cil(nome,[(r-.188,x1-.03),(r-.188,x1-3),(.001,x1-3)][::-1],d,48),cil(nome,[(r-.188,x0+.03),(r-.188,x0+3),(.001,x0+3)],d,48)]; lungo_x(O); return O
class Bicchiere12:
    def __init__(s,L=16.,nome='bicchiere12',gomma=True):
        m=m_pp12(); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.5); r=RS; d,_=mat('pp12d',c=(.09,.092,.10),r=.6); O=[cil(nome,[(r+.10,0),(r+.26,0),(r+.30,.06),(r+.30,.55),(r+.55,.75),(r+.55,1.55),(r+.24,1.80),(r+.22,PB),(r,PB+.75),(r,L),(r-.18,L),(r-.18,PB+.72),(r+.035,PB-.02),(r+.04,1.85),(r+.37,1.58),(r+.37,.80),(r+.10,.60)],m,72,True),cil(nome,[(r-.18,PB+2.5),(.001,PB+2.5)],d,48)]
        if gomma: O.append(cil('gomma12',[(r+.36,.82),(r+.36,1.55),(r+.16,1.55),(r+.13,1.42),(r-.10,1.66),(r-.13,1.60),(r+.04,1.20),(r+.13,.84)],go,72,True))
        s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O if o.get('nome')!='gomma12']
    def posa(s,x,y=0.,z=0.,g=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')
def pozza_b(x,z,r=2.4,seme=3,nome='perdita',y=Y_BANCO):
    m,n=mat('pozza_b',c=(.085,.050,.028),r=.035,coat=.6); n.b.inputs['Alpha'].default_value=.62; rg=np.random.default_rng(seme); p=rg.uniform(0,6.28,5); a=np.linspace(0,2*math.pi,72,endpoint=False); q=r*(1+.10*np.sin(2*a+p[0])+.07*np.sin(3*a+p[1])+.045*np.sin(5*a+p[2])+.03*np.sin(8*a+p[3])); V=[(0,0,.0016)]; F=[]
    for h,k in ((.0016,.72),(.0013,.93),(.0,1.0)): V+=[(k*q[i]*math.cos(a[i])*K,k*q[i]*.62*math.sin(a[i])*K,h) for i in range(72)]
    F+=[(0,1+i,1+(i+1)%72) for i in range(72)]
    for j in range(2): F+=[(1+j*72+i,1+(j+1)*72+i,1+(j+1)*72+(i+1)%72,1+j*72+(i+1)%72) for i in range(72)]
    o=oggetto(nome,V,F,m); o['nome']=nome; o.matrix_world=Matrix.Translation(v3(x,y+.012,z)); [setattr(p_,'use_smooth',True) for p_ in o.data.polygons]; return o
# ---------- PVC da incollare, 40: tubo e curva bianchi, barattolo di colla con il pennello nel tappo ----------
BV=2.7
def m_pvc13(opaco=False):
    m,n=mat('pvc13o' if opaco else 'pvc13',c=(.80,.79,.74),r=.16,coat=.25,sss=.04)
    if not opaco: return m
    g=n('ShaderNodeNewGeometry'); sx=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); v=n('ShaderNodeValue'); v.outputs[0].default_value=99.; t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':6.0,'Detail':4.0}); a=n('ShaderNodeMath',{0:sx.outputs[0],1:v.outputs[0]},operation='SUBTRACT'); b=n('ShaderNodeMath',{0:t.outputs[0],1:.10},operation='MULTIPLY_ADD'); b.inputs[2].default_value=-.05; c=n('ShaderNodeMath',{0:a.outputs[0],1:b.outputs[0]},operation='ADD'); k=n('ShaderNodeMapRange',{'Value':c.outputs[0],'From Min':-.01,'From Max':.02,'To Min':0.,'To Max':1.}); r=n('ShaderNodeMapRange',{'Value':k.outputs[0],'To Min':.14,'To Max':.80}); n.su('Roughness',r.outputs[0]); co=n('ShaderNodeMapRange',{'Value':k.outputs[0],'To Min':.35,'To Max':0.}); n.su('Coat Weight',co.outputs[0]); mx=n('ShaderNodeMix',data_type='RGBA'); n.t.links.new(k.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(.80,.79,.74,1); mx.inputs[7].default_value=(.70,.69,.65,1); n.su('Base Color',mx.outputs[2])
    mp=n('ShaderNodeMapping',{'Vector':g.outputs['Position']}); mp.inputs['Scale'].default_value=(90,6,6); w=n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':3.0,'Detail':2.0}); h=n('ShaderNodeMath',{0:w.outputs[0],1:k.outputs[0]},operation='MULTIPLY'); bu=n('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.35,'Distance':.004}); n.su('Normal',bu.outputs[0]); return m,v
def tubo13(x0,x1,nome='tubo_pvc',opaco=False,r=RS):
    q=m_pvc13(opaco); m,v=q if opaco else (q,None); d,_=mat('pvc13d',c=(.30,.29,.27),r=.6); O=[cil(nome,[(r-.19,x0),(r-.03,x0),(r,x0+.05),(r,x1-.14),(r-.07,x1),(r-.19,x1)],m,72,True),cil(nome,[(r-.198,x1-.03),(r-.198,x1-3),(.001,x1-3)][::-1],d,48),cil(nome,[(r-.198,x0+.03),(r-.198,x0+3),(.001,x0+3)],d,48)]; lungo_x(O); return O,v
class Curva13:
    def __init__(s,nome='curva13'):
        m=m_pvc13(); d,_=mat('pvc13d',c=(.30,.29,.27),r=.6); r=RS; R=2.5; ex=r+.24; O=[]; a=cil(nome,[(r+.012,0),(ex-.05,0),(ex,.05),(ex,BV-.05),(ex-.06,BV+.05),(r+.10,BV+.18),(r-.19,BV+.18),(r-.19,BV),(r+.004,BV-.03)],m,72,True); lungo_x(a); O.append(a); x=BV+.12; P=[v3(x+R*math.sin(t),R*(1-math.cos(t)),0) for t in np.linspace(0,math.pi/2,24)]; O.append(tubo(P,(r+.10)*K,56,m,nome)); b=cil(nome,[(r-.19,0),(r-.19,.12),(r+.004,.15),(r+.012,BV+.12),(ex-.05,BV+.12),(ex,BV+.07),(ex,.17),(ex-.06,.07),(r+.10,-.06)][::-1],m,72,True); b.matrix_world=Matrix.Translation(v3(x+R,R,0)); O.append(b); c=cil(nome,[(r-.19,.3),(.001,.3)],d,40); c.matrix_world=Matrix.Translation(v3(x+R,R,0)); O.append(c); e=cil(nome,[(r-.19,BV+.05),(.001,BV+.05)][::-1],d,40); lungo_x(e); O.append(e); s.oggetti=O; s.E=gruppo_t(O,None); [o.__setitem__('nome',nome) for o in O]
    def posa(s,x,y=0.,z=0.,g=0.): s.E.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'X')
def barattolo13(x,z,y=Y_BANCO,nome='colla13',aperto=False,testo='PVC',c=(.02,.20,.45),k=1.):
    ac,_=mat('bar_a',c=(.66,.67,.68),m=1.,r=.24); et,_=mat('bar_e'+testo,c=c,r=.35,coat=.3); bi,_=mat('bar_b',c=(.85,.85,.83),r=.35,coat=.3); O=[cil(nome,[(.001,0),(3.2,0),(3.35,.12),(3.35,8.0),(3.25,8.15),(1.8,8.3),(1.8,8.9),(1.62,8.9),(1.62,8.2),(.001,8.2)],ac,64),cil(nome,[(3.37,.7),(3.37,7.4)],et,64),cil(nome,[(3.38,2.6),(3.38,4.6)],bi,64)]
    if not aperto: O.append(cil(nome,[(.001,9.9),(1.85,9.9),(1.95,9.8),(1.95,8.75),(.001,8.75)][::-1],ac,48))
    B=Matrix.Translation(v3(x,y,z))@Matrix.Scale(k,4); [setattr(o,'matrix_world',B) for o in O]; [o.__setitem__('nome',nome) for o in O]; t=testo12(testo,.115,mat('bar_t',c=(.02,.02,.02),r=.5)[0],B@Matrix.Translation(v3(0,3.6,3.42))@Matrix.Rotation(math.pi/2,4,'X'),nome); return O

def luce_p(p,e=6.,c=(1,.98,.95),r=.08): l=bpy.data.lights.new('lp','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=bpy.data.objects.new('lp',l); bpy.context.scene.collection.objects.link(o); o.location=v3(*p); return o
# ---------- metalli diversi: ferro arrugginito vicino al rame, giunto dielettrico ----------
def m_ruggine16(x0=-7.,x1=.2,nome='zinco_rug'):
    m,n=mat(nome,c=(.56,.57,.58),m=1.,r=.36); g=n('ShaderNodeNewGeometry'); sx=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); t=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':9.0,'Detail':8.0,'Roughness':.62}); r=n('ShaderNodeMapRange',{'Value':sx.outputs[0],'From Min':x0*K,'From Max':x1*K,'To Min':-.32,'To Max':.55}); a=n('ShaderNodeMath',{0:r.outputs[0],1:t.outputs[0]},operation='ADD'); k=n('ShaderNodeMapRange',{'Value':a.outputs[0],'From Min':.50,'From Max':.66}); t2=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':26.0,'Detail':6.0}); q=n('ShaderNodeValToRGB',{0:t2.outputs[0]}); e=q.color_ramp.elements; e[0].position=.32; e[0].color=(.075,.022,.010,1); e[1].position=.68; e[1].color=(.40,.135,.040,1); mx=n('ShaderNodeMix',data_type='RGBA'); n.t.links.new(k.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(.56,.57,.58,1); n.t.links.new(q.outputs[0],mx.inputs[7]); n.su('Base Color',mx.outputs[2]); me=n('ShaderNodeMapRange',{'Value':k.outputs[0],'To Min':1.,'To Max':.05}); n.su('Metallic',me.outputs[0]); ro=n('ShaderNodeMapRange',{'Value':k.outputs[0],'To Min':.34,'To Max':.94}); n.su('Roughness',ro.outputs[0]); h=n('ShaderNodeMath',{0:t2.outputs[0],1:k.outputs[0]},operation='MULTIPLY'); b=n('ShaderNodeBump',{'Height':h.outputs[0],'Strength':.8,'Distance':.05}); n.su('Normal',b.outputs[0]); return m
class Diel16:
    def __init__(s):
        z=zinco_b(); ra=m_rame(False); bi,_=mat('nylon16',c=(.88,.88,.86),r=.38,sss=.06); fl,_=mat('filetto_m',c=(.52,.53,.55),m=1.,r=.24); N='giunto16'
        s.A=[cil('meta16',[(1.06,0),(1.40,0),(1.62,.10),(1.62,1.75),(1.50,1.88),(1.06,1.88)],z,6,True,False),filetto_b('meta16',2.0,3.2,1.64,fl,passo=.18,prof=.10,cono=0.,smusso=False),cil('meta16',[(1.55,1.86),(1.55,3.22),(.82,3.22),(.82,1.6)],z,56,False),filetto_b('meta16',.02,1.5,1.05,fl,dentro=True,smusso=False,cono=0.)]
        s.G=[cil('plastica16',[(.86,0),(1.60,0),(1.60,.30),(.86,.30)],bi,56,True)]
        s.C=[cil('codolo16',[(.80,0),(1.50,0),(1.52,.03),(1.52,.34),(1.10,.42),(.96,.60),(.90,1.0),(.90,1.4),(.80,1.4)],ra,56,True)]
        s.D=[cil('dado16',[(1.72,0),(2.05,0),(2.18,.10),(2.18,1.75),(2.05,1.88),(1.80,1.92)],z,6,False,False),cil('dado16',[(1.80,1.90),(1.26,1.95),(1.26,1.68),(1.72,1.60),(1.72,0)],z,56,False)]; s.B=[cil('plastica16',[(1.00,1.30),(1.70,1.30),(1.70,1.66),(1.24,1.66),(1.24,2.35),(1.00,2.35)],bi,56,True)]
        s.g={k:gruppo_t(L,None) for k,L in (('A',s.A),('G',s.G),('C',s.C),('D',s.D),('B',s.B))}; s.oggetti=s.A+s.G+s.C+s.D+s.B
        for L,n_ in ((s.A,'meta16'),(s.G,'plastica16'),(s.C,'codolo16'),(s.D,'dado16'),(s.B,'plastica16')): [o.__setitem__('nome',n_) for o in L]
    def posa(s,k,x,g=0.,y=0.,z=0.): s.g[k].matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(-math.radians(g),4,'X')@Matrix.Rotation(math.pi/2,4,'Y')
