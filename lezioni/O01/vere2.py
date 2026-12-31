
def terra(o,x,y,z,g=0.,M=None): o.matrix_world=Matrix.Translation(v3(x,y,z))@Matrix.Rotation(math.radians(g),4,'Z')@(M or Matrix.Identity(4)); return o
def gomma9(r,s,nome='guarnizioni9',c=(.030,.030,.032)): m,_=mat('gomma9_%d'%int(c[0]*999),c=c,r=.55); V,F=tornio([((r-s)*K,.0),((r+s)*K,.0),((r+s)*K,s*1.1*K),((r-s)*K,s*1.1*K)],56,True); o=oggetto('gomma9',V,F,m); o['nome']=nome; return o
def cartuccia9(nome='cartuccia5',k=1.):
    from types import SimpleNamespace; Z=importa('D02',solo=('mix.cartuccia',)); Z.libera('mix.cartuccia'); nm2(Z.P['mix.cartuccia'],nome); O=[o for o in Z.oggetti('mix.cartuccia') if o.type=='MESH']; S=SimpleNamespace(O=O); bpy.context.view_layer.update(); Z.metti('mix.cartuccia',Matrix.Identity(4)); bpy.context.view_layer.update(); B=np.array([tuple(o.matrix_world@Vector(c)) for o in O for c in o.bound_box])/K; c=((B[:,0].min()+B[:,0].max())/2,B[:,2].min(),-(B[:,1].min()+B[:,1].max())/2); S.h=(B[:,2].max()-B[:,2].min())*k; S.r=(B[:,0].max()-B[:,0].min())/2*k
    S.metti=lambda p,g=0.,rx=0.: Z.metti('mix.cartuccia',Matrix.Translation(p)@Matrix.Rotation(math.radians(g),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Scale(k,4)@Matrix.Translation(tuple(-q for q in c))); return S
def cartellino(testo,x,z,g=0.,w=9.,h=3.6,nome='cartellino9',s=1.5,c=NERO):
    F_=Foglio(w,h,x,z,g,.05,11,nome,70,.25); I=F_.vuoto((252,248,226)); d=ImageDraw.Draw(I); f=car('manob',s*70); l=f.getlength(testo); f=f if l<=(w-.8)*70 else car('manob',s*70*(w-.8)*70/l); d.text((w*35,h*35),testo,font=f,fill=c,anchor='mm'); F_.mostra(I); return F_
def arrivo(f,a,b): return sm(min(1,max(0,fra(f,a,b))))
@ripresa
def o05_cartucce():
    C,B=quaderno(tazza=False); A,D=cartuccia9(),cartuccia9(k=40/35.); a,d=C.dove(6.2*48,6.6*48),C.dove(15.0*48,6.6*48); A.metti((a.x,.07,a.z),14); D.metti((d.x,.07,d.z),-18)
    r=scrive(46,C,B,[O_(3,12,6.2,6.6,2.02,2.02,g=.09),W_(14,22,4.2,10.4,'35 mm',1.7,NERO,'manob'),O_(24,32,15.0,6.6,2.28,2.28,g=.09),W_(34,42,13.0,10.4,'40 mm',1.7,ROSSO,'manob')],anche=[(p.x+q,7.4,p.z-1.2) for p in (a,d) for q in (-2.4,2.4)],da=(.03,.76,.65)); return r
def valvola9(nome='valvola5',righe=(('PN 40',1.20,.78,0.,'pn9'),('CW617N',.86,2.28,0.,'lega9')),leva=True):
    ni,n=mat('nichel9',c=(.62,.585,.51),m=1.,r=.27); no=n('ShaderNodeTexNoise',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':26.,'Detail':4.}); bu=n('ShaderNodeBump',{'Height':no.outputs[0],'Strength':.05,'Distance':.02}); n.su('Normal',bu.outputs[0]); ro,_=mat('leva9r',c=(.52,.020,.014),r=.34,coat=.5); bui,_=mat('buio9',c=(.01,.01,.01),r=1.); O=[]; RY=Matrix.Rotation(math.pi/2,4,'Y')
    def giro(P,k,m=ni,l=True): V,F=tornio([(max(r,.001)*K,x*K) for r,x in P],k,False); o=oggetto('valv9',V,F,m,l); o.data.transform(RY); o['nome']=nome; O.append(o); return o
    giro([(2.02,-3.0),(2.28,-2.7),(2.36,-2.2),(2.36,2.2),(2.28,2.7),(2.02,3.0)],96)
    for s in (-1,1):
        P=[(1.75,2.9),(2.12,2.98),(2.12,4.5),(2.05,4.62),(1.55,4.66),(1.32,4.5),(1.30,3.2)]; q=giro([(r,s*x) for r,x in P][::s],6,ni,False); q.data.transform(Matrix.Rotation(math.radians(30),4,'X')); b=giro([(1.31,s*3.6),(.001,s*3.6)][::s],40,bui)
    if leva:
     st=[(.95,0),(.95,.9),(.62,1.0),(.62,1.9),(.001,1.95)]; V,F=tornio([(max(r,.001)*K,(2.2+y)*K) for r,y in st],40); o=oggetto('stelo9',V,F,ni); o.data.transform(Matrix.Rotation(-math.pi/2,4,'X')); o['nome']=nome; O.append(o)
     L=[(-1.1,-1.0),(1.1,-1.0),(1.25,1.0),(2.2,1.25),(9.2,1.35),(10.0,.9),(10.0,-.35),(9.2,-.75),(2.0,-.65),(1.2,-1.0)]; bm=bmesh.new(); vs=[bm.verts.new((x*K,(4.0)*K,z*K)) for x,z in L[:1]+L[2:]]; fa=bm.faces.new(vs); r=bmesh.ops.extrude_face_region(bm,geom=[fa]); [setattr(v,'co',v.co+Vector((0,.26*K,0))) for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('leva9'); bm.to_mesh(me); bm.free(); me.materials.append(ro); o=bpy.data.objects.new('leva9',me); bpy.context.scene.collection.objects.link(o); bv=o.modifiers.new('b','BEVEL'); bv.width=.012; bv.segments=3; o['nome']=nome; O.append(o)
    def scritta(t,h,z0,nm_):
        k=bpy.data.curves.new('t9','FONT'); k.body=t; k.size=h*1.38*K; k.align_x='CENTER'; k.align_y='CENTER'; k.extrude=.05*K; k.bevel_depth=.02*K; k.resolution_u=4
        try: k.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True)
        except Exception: pass
        q=bpy.data.objects.new('t9',k); bpy.context.scene.collection.objects.link(q); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(q.evaluated_get(dg)); bpy.data.objects.remove(q); R_=2.36*K; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.10*K*4],cuts=2,use_grid_fill=False)
        for v in bm.verts: x,y,z=v.co; a=(y-z0*K)/R_; rr=R_+max(-.02*K,z)+.02*K; v.co=Vector((x,rr*math.sin(a),rr*math.cos(a)))
        bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(mat('patina9',c=(.105,.088,.066),m=.55,r=.50)[0]); o=bpy.data.objects.new(nm_,me); bpy.context.scene.collection.objects.link(o); o['nome']=nm_; O.append(o); return o
    for t_,h_,z_,x_,n_ in righe: scritta(t_,h_,z_,n_).data.transform(Matrix.Translation((x_*K,0,0)))
    p=bpy.data.objects.new('valvola9',None); bpy.context.scene.collection.objects.link(p); [setattr(o,'parent',p) for o in O]; return p,O
@ripresa
def o05_scritte():
    tavolo_vero(C_DOC,tazza=False); p,O=valvola9(); inquadra([(x,y,z) for x in (-5.6,8.0) for z in (-3.6,3.4) for y in (0,4.6)],(.05,.78,.62),marg=(.07,.09))
    def anim(f): u=arrivo(f,3,30); a=118*(1-u); p.matrix_world=Matrix.Translation(v3(0,2.40+.9*math.sin(math.pi*u),0))@Matrix.Rotation(math.radians(a),4,'X')@Matrix.Rotation(math.radians(3),4,'Z')
    return dict(n=46,anim=anim,camp=12,lastra=30,mobili=O,mar=.03,ombra=(.04,.04,.05,.02))
class Treccia9:
    def __init__(s,x0,x1,y,z,xg=None,nome='treccia5',seme=1):
        s.X=np.linspace(x0,x1,150); s.y,s.z,s.xg,s.n=y,z,xg,28; F=[(i*s.n+k,(i+1)*s.n+k,(i+1)*s.n+(k+1)%s.n,i*s.n+(k+1)%s.n) for i in range(149) for k in range(s.n)]; s.me=bpy.data.meshes.new(nome); s.me.from_pydata([(0,0,0)]*(150*s.n),[],F); s.me.materials.append(mat_treccia()); s.me.polygons.foreach_set('use_smooth',[True]*len(F)); l=s.me.uv_layers.new(name='UVMap'); L=x1-x0
        for q in s.me.polygons:
            v=list(q.vertices)
            for li,vi in zip(q.loop_indices,v): a,k=divmod(vi,s.n); k=s.n if (k==0 and any(t%s.n==s.n-1 for t in v)) else k; l.data[li].uv=(a/149.*L*2.76,k/s.n*8.*1.1)
        s.o=bpy.data.objects.new(nome,s.me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']=nome; ot,_=mat('dado9',c=(.70,.60,.42),m=1.,r=.24); s.D=[]
        for x,g in ((x0,-1),(x1,1)):
            for P,k in (([(.62,-.3),(.80,-.2),(.80,1.3),(.62,1.4)],40),([(.55,1.3),(1.12,1.38),(1.12,2.7),(1.02,2.8),(.62,2.8),(.60,1.6)],6)):
                V,F2=tornio([(r*K,g*h*K) for r,h in P][::g],k); o=oggetto('dado9',V,F2,ot,k>6); o.data.transform(Matrix.Rotation(math.pi/2,4,'Y')); o.location=v3(x,y,z); o['nome']=nome; s.D.append(o)
        s.gonfia(0.)
    def gonfia(s,u): r=.62+(1.02*u*np.exp(-((s.X-s.xg)/1.45)**2) if s.xg is not None else 0*s.X); a=np.arange(s.n)*2*np.pi/s.n; yy=s.y+np.maximum(0,r-s.y+.0)[:,None]+r[:,None]*np.sin(a)[None]; zz=s.z+r[:,None]*np.cos(a)[None]; xx=np.repeat(s.X[:,None],s.n,1); s.me.vertices.foreach_set('co',(np.stack([xx,-zz,yy],2)*K).astype(np.float32).ravel()); s.me.update()
@ripresa
def o05_flessibili():
    tavolo_vero(C_DOC,tazza=False); A=Treccia9(-12,12,.62,-4.2); B_=Treccia9(-12,12,.62,4.2,xg=2.2,seme=3); ma,_=mat('fascia9',c=(.86,.86,.84),r=.45); V,F=tornio([(.655*K,-3.9*K),(.70*K,-3.85*K),(.70*K,3.85*K),(.655*K,3.9*K)],48); q=oggetto('fascia9',V,F,ma); q.data.transform(Matrix.Rotation(math.pi/2,4,'Y')); q.location=v3(-1.5,.62,-4.2); q['nome']='marcatura5'
    k=bpy.data.curves.new('mk','FONT'); k.body='ACQUA POTABILE'; k.size=.80*1.38*K*.82; k.align_x='CENTER'; k.align_y='CENTER'
    try: k.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True)
    except Exception: pass
    t=bpy.data.objects.new('mk',k); bpy.context.scene.collection.objects.link(t); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); R_=.712*K; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.012],cuts=2)
    for v in bm.verts: a=(v.co.y-.12*K)/R_; v.co=Vector((v.co.x,R_*math.sin(a),R_*math.cos(a)))
    bm.to_mesh(me); bm.free(); me.materials.append(mat('inch9',c=(.02,.07,.26),r=.5)[0]); t=bpy.data.objects.new('mk',me); bpy.context.scene.collection.objects.link(t); t.location=v3(-1.5,.62,-4.2); t['nome']='marcatura5'
    fi=bpy.data.materials.get('filo9') or mat('filo9',c=(.60,.61,.62),m=1.,r=.28)[0]; rg=np.random.default_rng(3); L=[]
    for i in range(70): a=rg.uniform(.25,2.9); x=rg.normal(0,.75); r=1.5*math.exp(-(x/1.45)**2)+.10; L.append(ricciolo((x*.1,-r*.1*math.cos(a),r*.1*math.sin(a)),(rg.normal(0,1.1),-math.cos(a)+rg.normal(0,.3),math.sin(a)+.4),rg.uniform(.10,.24),i+7,18,2.4))
    W_9=capelli(L,'fili9',.0021); W_9.data.materials.clear(); W_9.data.materials.append(fi); W_9['nome']='strappo9'; go,_=mat('gomma_sc',c=(.020,.020,.022),r=.42,coat=.2); bo=zolla(.105,.070,.085,5,peli=0,sudd=5,nome='strappo9'); bo.data.materials.clear(); bo.data.materials.append(go)
    PO=None
    try: exec(compile(open('/home/claude/corso/lezioni/comuni/banco.py').read(),'banco.py','exec'),globals()); PO=pozza_b(3.2,6.4,5.4,4,'acqua',0.)
    except Exception as e: print('pozza',repr(e)[:120])
    G=[goccia_mesh('acqua') for _ in range(9)]; [g.__setitem__('nome','acqua') for g in G]; Q=[(rg.uniform(-3.2,3.6),rg.uniform(-2.6,4.2),rg.uniform(3.5,8.5),rg.uniform(42,60)) for _ in G]; inquadra([(x,y,z) for x in (-15.2,15.2) for z in (-6.0,8.6) for y in (0,1.6)],(.03,.84,.54),marg=(.05,.07))
    def anim(f):
        u=min(1,max(0,fra(f,8,40)))**2; B_.gonfia(u); s=f>=42; W_9.hide_render=bo.hide_render=not s; W_9.location=v3(2.2,1.10,4.2); bo.location=v3(2.35,2.05,4.6); e=min(1,max(0,fra(f,42,57)))
        if PO: PO.hide_render=not s; PO.matrix_world=Matrix.Translation(v3(3.2,.012,6.4))@Matrix.Diagonal((.25+.75*e**.5,.25+.75*e**.5,1,1))
        for g,(dx,dz,vy,t0) in zip(G,Q): h=(f-t0)/24.; y=2.2+vy*4.4*h-490*h*h; g.hide_render=not(h>=0 and y>.2); g.location=v3(2.3+dx*3.2*h,max(.2,y),4.6+dz*3.2*h); g.scale=(.016,.016,.021)
    return dict(n=58,anim=anim,camp=12,lastra=30,mobili=[B_.o,W_9,bo]+([PO] if PO else [])+G,mar=.03,ombra=(.04,.04,.05,.02))
def raccordo9(x,z,g=0.,nome='raccordi9'):
    ot,_=mat('ottone_r9',c=(.76,.55,.21),m=1.,r=.26); O=[]
    for P,k in (([(.85,-1.0),(1.02,-.95),(1.02,.95),(.85,1.0)],6),([(.95,1.05),(1.42,1.12),(1.42,2.5),(1.3,2.62),(.95,2.62),(.92,1.3)],6),([(.95,-2.62),(1.3,-2.62),(1.42,-2.5),(1.42,-1.12),(.95,-1.05),(.92,-2.3)],6)): V,F=tornio([(r*K,h*K) for r,h in P],k,True); o=oggetto('racc9',V,F,ot,False); o.data.transform(Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.radians(30),4,'Z')); o['nome']=nome; O.append(o)
    p=bpy.data.objects.new('racc9g',None); bpy.context.scene.collection.objects.link(p); [setattr(o,'parent',p) for o in O]; p.matrix_world=Matrix.Translation(v3(x,1.24,z))@Matrix.Rotation(math.radians(g),4,'Z'); return p,O
def gruppo9(O,nome=None): p=bpy.data.objects.new('g9',None); bpy.context.scene.collection.objects.link(p); bpy.context.view_layer.update(); R_=[]; [R_.append(q) for q in (lambda L: L)([_radice(o) for o in O]) if q not in R_]; [setattr(q,'parent',p) for q in R_]; M=[o for o in O if o.type in('MESH','CURVE')]; nome and [o.__setitem__('nome',nome) for o in M]; return p,M
def _radice(o):
    while o.parent is not None: o=o.parent
    return o
@ripresa
def o05_dove():
    exec(compile(open('/home/claude/corso/lezioni/comuni/banco.py').read(),'banco.py','exec'),globals()); tavolo_vero(C_DOC,tazza=False); E=[]; prima=set(bpy.data.objects)
    def chiudi(nome): O=[o for o in bpy.data.objects if o not in prima]; bpy.context.view_layer.update(); p,M=gruppo9([o for o in O if o.type in('MESH','CURVE','EMPTY')],nome); E.append((p,M)); prima.update(bpy.data.objects)
    R_,g=rotolo_b('teflon'); g.matrix_world=Matrix.Translation(v3(-17.4,.76,-1.6)); [terra(gomma9(r,s),-13.6+dx,.05,.2+dz) for r,s,dx,dz in ((1.55,.22,0,0),(1.1,.18,2.9,-1.0),(.85,.17,1.0,-3.0),(1.3,.26,3.6,2.2))]; raccordo9(-16.6,3.0,24); cartellino('Ferramenta',-14.2,-6.6,2); chiudi('ferramenta9')
    a=cartuccia9(); a.metti((-1.8,.05,-.6),20); b=cartuccia9(); b.metti((2.8,1.75,1.8),35,-90); [terra(gomma9(r,.15,c=(.32,.05,.03)),x,.05,z) for r,x,z in ((1.0,-2.6,3.6),(.75,.2,4.4))]; cartellino('Idraulica',.4,-6.6,-1.5); chiudi('idraulica9')
    T_=Telefono(14.4,1.6,-4); I=Image.new('RGB',(T_.W,T_.H),(250,250,248)); d=ImageDraw.Draw(I); d.rectangle((0,0,T_.W,150),fill=(24,74,104)); d.text((44,58),'Ricambi: codice 1234',font=car('uib',46),fill=(255,255,255)); f_='/home/claude/corso/pezzi3d/sifone/b00.jpg'
    if os.path.exists(f_):
        q=Image.open(f_).convert('RGB'); q=q.crop((int(q.width*.27),0,int(q.width*.86),q.height)); k=T_.W/q.width; q=q.resize((T_.W,int(q.height*k))); I.paste(q,(0,190)); h=q.height
        for i,(u,v) in enumerate(((.42,.10),(.42,.27),(.42,.45),(.42,.70),(.42,.90),(.80,.66))): x,y=u*T_.W+70,190+v*h; d.line((x-52,y,x,y),fill=(20,24,28),width=4); d.ellipse((x,y-28,x+56,y+28),fill=(255,206,60),outline=(20,24,28),width=3); d.text((x+28,y),str(i+1),font=car('uib',38),fill=(20,24,28),anchor='mm')
        for i,t in enumerate(('1  Ghiera','2  Guarnizione','3  Corpo','4  Tazza')): d.text((60,230+h+i*92),t,font=car('ui',50),fill=(30,36,42)); d.line((60,300+h+i*92,T_.W-60,300+h+i*92),fill=(214,218,222),width=2)
    T_.mostra(I,'sito'); cartellino('Sito del marchio',14.4,-9.6,3,11.); chiudi('sito9'); inquadra([(x,.5,z) for x in (-19.8,19.6) for z in (-11.6,9.6)],(.02,.86,.50),marg=(.03,.04))
    def anim(f):
        for i,(p,M) in enumerate(E): e=arrivo(f,4+i*13,16+i*13); p.matrix_world=Matrix.Translation(v3((-34,0,34)[i]*(1-e),3.5*math.sin(math.pi*e)*(e<1),(6,26,6)[i]*(1-e))); [setattr(o,'hide_render',f<4+i*13) for o in M]
    return dict(n=46,anim=anim,camp=12,lastra=30,mobili=[o for _,M in E for o in M],mar=.02,ombra=(.03,.03,.04,.02))
@ripresa
def o05_borsa():
    tavolo_vero(C_DOC,tazza=False); E=[]; prima=set(bpy.data.objects)
    def chiudi(nome): O=[o for o in bpy.data.objects if o not in prima]; bpy.context.view_layer.update(); p,M=gruppo9([o for o in O if o.type in('MESH','CURVE','EMPTY')],nome); E.append((p,M)); prima.update(bpy.data.objects)
    pl,_=mat('scat9',c=(.030,.10,.22),r=.38,coat=.25); X0,Z0,LX,LZ=-10.6,-2.2,21.,14.4; a=scatola('scat9',v3(X0,.18,Z0),(LX*K,LZ*K,.36*K),pl,.01)
    for x,z,w,d_ in ((X0-LX/2,Z0,.24,LZ),(X0+LX/2,Z0,.24,LZ),(X0,Z0-LZ/2,LX,.24),(X0,Z0+LZ/2,LX,.24),(X0-LX/6,Z0,.16,LZ),(X0+LX/6,Z0,.16,LZ),(X0,Z0,LX,.16)): scatola('scat9',v3(x,1.35,z),(w*K,d_*K,2.5*K),pl,.006)
    rg=np.random.default_rng(2)
    for i in range(3):
        for j in range(2):
            r=(.55,.8,1.1,1.35,1.6,1.9)[i+j*3]; c=((.030,.030,.032),(.030,.030,.032),(.34,.055,.03),(.030,.030,.032),(.72,.70,.62),(.030,.030,.032))[i+j*3]
            for k in range((13,9,6,5,4,3)[i+j*3]): q=gomma9(r,r*.17,c=c); q.matrix_world=Matrix.Translation(v3(X0+(i-1)*LX/3+rg.uniform(-1,1)*(3.2-r)*.92,.42+.10*k,Z0+(j-.5)*LZ/2+rg.uniform(-1,1)*(3.3-r)*.92))@Matrix.Rotation(math.radians(rg.uniform(-9,9)),4,'X')@Matrix.Rotation(math.radians(rg.uniform(-9,9)),4,'Y')
    cartellino('Guarnizioni',X0,7.4,1,10.); chiudi('scatola9')
    a=cartuccia9(); a.metti((4.6,.05,-5.8),12); b=cartuccia9(k=40/35.); b.metti((10.2,.05,-5.4),-20); chiudi('cartucce9'); raccordo9(5.0,2.4,18); raccordo9(11.0,3.6,-24); chiudi('raccordi9')
    Z=importa('E01',solo=('arresto_f',)); Z.libera('arresto_f'); bpy.context.view_layer.update(); O=[o for i in Z.P if i.startswith('arresto_f') for o in Z.oggetti(i) if o.type=='MESH']; O=list(dict.fromkeys(O)); [setattr(o,'hide_render',True) for o in bpy.data.objects if o not in prima and o not in O and o.type=='MESH']; B=np.array([tuple(o.matrix_world@Vector(c)) for o in O for c in o.bound_box])/K; ce=((B[:,0].min()+B[:,0].max())/2,-(B[:,1].max()+B[:,1].min())/2,B[:,2].min()); M0=Matrix.Translation(v3(17.2,.05,-1.4))@Matrix.Rotation(math.radians(-25),4,'Z')@Matrix.Translation(-v3(ce[0],ce[2],ce[1])); [setattr(o,'matrix_world',M0@o.matrix_world) for o in [_radice(o) for o in O[:1]]]; chiudi('arresto9'); [setattr(o,'hide_render',False) for o in O]; VIS=set(O)
    cartellino('80 € in tutto',14.6,8.6,-3,11.,3.8,'euro9',1.6,ROSSO); chiudi('euro9'); inquadra([(x,.5,z) for x in (-21.8,21.0) for z in (-10.4,10.6)],(.02,.80,.60),marg=(.03,.04))
    DA=((-40,8),(4,-30),(10,34),(40,-6),(36,20))
    def anim(f):
        for i,(p,M) in enumerate(E): e=arrivo(f,4+i*13,16+i*13); p.matrix_world=Matrix.Translation(v3(DA[i][0]*(1-e),3.5*math.sin(math.pi*e)*(e<1),DA[i][1]*(1-e))); [setattr(o,'hide_render',f<4+i*13 or (i==3 and o not in VIS)) for o in M]
    return dict(n=74,anim=anim,camp=12,lastra=30,mobili=[o for _,M in E for o in M],mar=.02,ombra=(.03,.03,.04,.02))
# ---------- O06: l'esame ----------
@ripresa
def o06_ordine(): return lista_spunte(74,'TRE GUASTI','Casa del signor Bruno',(('Le tre prove','tutte prima, una alla volta'),('Un solo preventivo','e un solo elenco per il negozio'),('Il rubinetto','cartuccia nuova'),('Il sifone','pulito e richiuso a mano'),('Il water','guarnizione nuova')))
@ripresa
def o06_via(): return lista_spunte(74,'PRIMA DI ANDARE VIA','Casa del signor Bruno',(('Pulisco','meglio di come ho trovato'),('Prova lui','apre e chiude il rubinetto'),('Spiego','che cosa si era rotto'),('Tra 7 giorni','che cosa deve guardare'),('La valvola','dove si chiude l’acqua')))
@ripresa
def o06_elenco():
    return su_foglio(56,C_DOC,'Per il negozio',(),gesti=[W_(5,18,2.4,5.9,'1 cartuccia da 35',1.45),W_(21,36,2.4,8.6,'1 guarnizione, cassetta',1.45),W_(39,52,2.4,11.3,'1 scatola di guanti',1.45)],giu=14.)
@ripresa
def o06_smontati():
    tavolo_vero(C_DOC,tazza=False); E=[]
    def pezzo_(ID,solo,i,g=0.,rx=0.,ry=0.):
        Z=importa(ID,solo=solo); bpy.context.view_layer.update(); O=[o for o in Z.oggetti(i) if o.type=='MESH' and not o.hide_render]; [setattr(o,'hide_render',True) for k in Z.P for o in Z.O[k] if o not in O]; B=np.array([tuple(o.matrix_world@Vector(c)) for o in O for c in o.bound_box]); c=Vector((B.min(0)+B.max(0))/2); R=Matrix.Rotation(math.radians(g),4,'Z')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(ry),4,'Y')
        for o in O: M=o.matrix_world.copy(); o.parent=None; o.matrix_world=R@Matrix.Translation(-c)@M
        bpy.context.view_layer.update(); V=np.concatenate([np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices]) for o in O]); return O,V.min(0),V.max(0)
    FILE=((('F01',('wc',),'wc.campana',0,0,90),('F01',('wc',),'wc.carico',0,0,90)),
          (('E01',('sifone',),'sifone.corpo',0,0,90),('E01',('sifone',),'sifone.tubo',90,0,90),('D02',('mix',),'mix.leva',0,0,0)),
          (('E01',('sifone',),'sifone.fondello'),('E01',('sifone',),'sifone.ghiera_alta'),('F01',('wc',),'wc.guarnizione'),('D02',('mix',),'mix.cartuccia'),('D02',('mix',),'mix.ghiera'),('D02',('mix',),'mix.calotta')))
    z=-15.; XX=[0.,0.]
    for riga in FILE:
        L=[]
        for a in riga:
            try: L.append((a[2],)+pezzo_(*a))
            except Exception as e: print('smontati',a[2],repr(e)[:140])
        w=[(b[0]-a[0])/K for _,_,a,b in L]; pr=max((b[1]-a[1])/K for _,_,a,b in L); gap=3.0; x=-(sum(w)+gap*(len(L)-1))/2; XX=[min(XX[0],x),max(XX[1],-x)]
        for (n_,O,a,b),q in zip(L,w): [setattr(o,'matrix_world',Matrix.Translation(v3(x,0,z+pr/2)+Vector((-a[0],-(a[1]+b[1])/2,.004-a[2])))@o.matrix_world) for o in O]; bpy.context.view_layer.update(); p_,M=gruppo9(O,'smontati9'); E.append((p_,M)); print('smontati',n_,'x',round(x,1),round(x+q,1),'z',round(z,1),'fondo',round(pr,1)); x+=q+gap
        z+=pr+2.6
    inquadra([(x,y_,z_) for x in (XX[0]-1.5,XX[1]+1.5) for y_,z_ in ((8.,-17.),(1.,z-1.))],(.02,.86,.50),marg=(.03,.04)); N_=len(E)
    def anim(f):
        for i,(p,M) in enumerate(E): e=arrivo(f,3+i*5.4,11+i*5.4); p.matrix_world=Matrix.Translation(v3(0,14*(1-e)**1.5,8*(1-e))); [setattr(o,'hide_render',f<3+i*5.4) for o in M]
    return dict(n=74,anim=anim,camp=12,lastra=30,mobili=[o for _,M in E for o in M],mar=.02,ombra=(.03,.03,.04,.02))
@ripresa
def o06_maestro():
    tavolo_vero(C_DOC,tazza=True); T=[]
    for k,nome in enumerate(('maestro9','allievo9')):
        A_,c=attrezzo('chiave_rullino'); O=[o for o in A_.oggetti('a.chiave_rullino') if o.type=='MESH' and not o.hide_render]; bpy.context.view_layer.update(); p=bpy.data.objects.new(nome+'_g',None); bpy.context.scene.collection.objects.link(p)
        for o in O: M=o.matrix_world.copy(); o.parent=None; o.matrix_world=M; o['nome']=nome; o.data=o.data.copy()
        V=np.concatenate([np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices]) for o in O]); a,b=V.min(0),V.max(0); d=b-a; ax=int(np.argmin(d)); lu=int(np.argmax(d)); ex=[Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))]; te=[i for i in range(3) if i not in(ax,lu)][0]; R=Matrix((ex[lu],ex[te],ex[ax])).to_4x4()
        if R.determinant()<0: R=Matrix((ex[lu],-ex[te],ex[ax])).to_4x4()
        c_=Vector((a+b)/2); [setattr(o,'matrix_world',R@Matrix.Translation(-c_)@o.matrix_world) for o in O]; bpy.context.view_layer.update(); h=min((o.matrix_world@v.co).z for o in O for v in o.data.vertices); [setattr(o,'matrix_world',Matrix.Translation((0,0,.004-h))@o.matrix_world) for o in O]; bpy.context.view_layer.update(); [setattr(o,'parent',p) for o in O]; T.append((p,O,d[lu]/K,d[te]/K))
    def usa_(m):
        q=m.copy(); b=q.node_tree.nodes.get('Principled BSDF') or next((n for n in q.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
        if b is None: return m
        nt=q.node_tree; I=b.inputs['Base Color']; tc=nt.nodes.new('ShaderNodeTexCoord'); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.6; no.inputs['Detail'].default_value=6.; no.inputs['Roughness'].default_value=.52; nt.links.new(tc.outputs['Object'],no.inputs['Vector']); ge=nt.nodes.new('ShaderNodeNewGeometry'); ad=nt.nodes.new('ShaderNodeMath'); ad.operation='ADD'; mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.55; nt.links.new(ge.outputs['Pointiness'],mu.inputs[0]); nt.links.new(mu.outputs[0],ad.inputs[0]); nt.links.new(no.outputs[0],ad.inputs[1]); ra=nt.nodes.new('ShaderNodeMapRange'); ra.inputs['From Min'].default_value=.76; ra.inputs['From Max'].default_value=.98; nt.links.new(ad.outputs[0],ra.inputs['Value']); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(ra.outputs[0],mx.inputs[0]); mx.inputs[7].default_value=(.105,.052,.026,1)
        if I.links: nt.links.new(I.links[0].from_socket,mx.inputs[6])
        else: mx.inputs[6].default_value=tuple(x*.40 for x in I.default_value[:3])+(1,)
        for l in list(I.links): nt.links.remove(l)
        nt.links.new(mx.outputs[2],I); rr=b.inputs['Roughness']; v=rr.default_value; [nt.links.remove(l) for l in list(rr.links)]; rm=nt.nodes.new('ShaderNodeMapRange'); rm.inputs['To Min'].default_value=max(.36,v); rm.inputs['To Max'].default_value=.78; nt.links.new(no.outputs[0],rm.inputs['Value']); nt.links.new(rm.outputs[0],rr); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.10; bu.inputs['Distance'].default_value=.02; nt.links.new(no.outputs[0],bu.inputs['Height']); (not b.inputs['Normal'].links) and nt.links.new(bu.outputs[0],b.inputs['Normal']); return q
    for o in T[0][1]:
        for sl in o.material_slots:
            if sl.material is not None: q_=usa_(sl.material); sl.link='OBJECT'; sl.material=q_
    lu,la=T[0][2],T[0][3]; print('chiave',round(lu,1),'x',round(la,1)); dz=la/2+1.8; inquadra([(x,1.5,z) for x in (-lu/2-2.5,lu/2+2.5) for z in (-dz-la/2-2.,dz+la/2+2.)],(.03,.86,.50),marg=(.04,.05)); T[0][0].matrix_world=Matrix.Translation(v3(-.6,0,-dz))@Matrix.Rotation(math.radians(3),4,'Z')
    def anim(f): e=arrivo(f,6,32); T[1][0].matrix_world=Matrix.Translation(v3(.6+(lu+26)*(1-e),0,dz))@Matrix.Rotation(math.radians(-2-14*(1-e)),4,'Z')
    return dict(n=56,anim=anim,camp=12,lastra=30,mobili=T[1][1],mar=.02,ombra=(.03,.03,.04,.02))
@ripresa
def e10_vicino():
    return chat(62,'Vicino del terzo piano',((36,'dx','Buongiorno. Posso vedere il suo bagno? Sotto c’è una macchia.'),(50,'sx','Certo, venga.')),((5,35,'Buongiorno. Posso vedere il suo bagno? Sotto c’è una macchia.',0),))

# ---------- le tavole di scuola di O01 e O05 (25/12, regola numero uno: il disegno nasce dalle cose vere) ----------
def su_tubo9(testo,h,R9,x,y,z,nome,c=(.02,.03,.07),su=.35):
    k=bpy.data.curves.new('st9','FONT'); k.body=testo; k.size=h*1.38*K; k.align_x='CENTER'; k.align_y='CENTER'
    try: k.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Bold.otf',check_existing=True)
    except Exception: pass
    q=bpy.data.objects.new('st9',k); bpy.context.scene.collection.objects.link(q); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(q); r=(R9+.012)*K; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.012],cuts=2)
    for v in bm.verts: a=(v.co.y-su*K)/r; v.co=Vector((v.co.x,r*math.sin(a),r*math.cos(a)))
    bm.to_mesh(me); bm.free(); me.materials.append(mat('inch_%s'%nome,c=c,r=.5)[0]); o=bpy.data.objects.new('st9',me); bpy.context.scene.collection.objects.link(o); o.location=v3(x,y,z); o['nome']=nome; return o
@ripresa
def o05_tavola():
    tavolo_vero(C_DOC,tazza=False); p,O=valvola9('valvola5',(('DN 15',.80,.16,0.,'dn9'),('PN 40',.98,1.34,0.,'pn9'),('CW617N',.80,2.52,0.,'lega9'))); p.matrix_world=Matrix.Translation(v3(-7.2,2.40,-3.6))@Matrix.Rotation(math.radians(3),4,'Z')
    k=testo_su('VALIDRA',.78,(.90,.90,.88),'marca9'); k.data.extrude=.004; k.parent=p; k.matrix_basis=Matrix.Translation((5.8*K,3.97*K,.33*K))@Matrix.Rotation(math.pi/2,4,'X')
    r,O2=valvola9('ritegno9',(('\u2192',2.0,.30,0.,'freccia9'),('1/2',.62,1.95,0.,'ritegno9')),False); r.matrix_world=Matrix.Translation(v3(5.4,2.32,-1.2))@Matrix.Rotation(math.radians(-5),4,'Z')@Matrix.Scale(.84,4)
    A=cartuccia9(); A.metti((12.4,.05,-3.4),12); cartellino('cod. 4471',12.7,.4,-4,7.2,2.9,'codice9',1.25)
    T9=Treccia9(-12.6,8.4,.62,4.6); V,F=tornio([(.655*K,-4.1*K),(.70*K,-4.05*K),(.70*K,4.05*K),(.655*K,4.1*K)],48); q=oggetto('fascia9',V,F,mat('fascia9',c=(.86,.86,.84),r=.45)[0]); q.data.transform(Matrix.Rotation(math.pi/2,4,'Y')); q.location=v3(-4.6,.62,4.6); q['nome']='marcatura5'; su_tubo9('ACQUA POTABILE',.62,.70,-4.6,.62,4.6,'marcatura5',(.02,.07,.26),.12)
    bi,_=mat('pe9',c=(.86,.86,.84),r=.34,coat=.25,sss=.1); al,_=mat('al9',c=(.70,.72,.75),m=1.,r=.3); cr,_=mat('pex9',c=(.80,.79,.72),r=.4); bu,_=mat('buio_o',c=(.01,.01,.01),r=1.)
    for P,m in (([(1.0,-13.2),(1.0,10.8),(.985,10.82),(.90,10.82)],bi),([(.90,10.82),(.85,10.82)],al),([(.85,10.82),(.72,10.82),(.72,9.6)],cr),([(.72,9.6),(.001,9.6)],bu)): V,F=tornio([(a*K,b*K) for a,b in P],64,False); q=oggetto('multi9',V,F,m); q.data.transform(Matrix.Rotation(math.pi/2,4,'Y')); q.location=v3(0,1.0,8.1); q['nome']='multi9'
    su_tubo9('IDROTUBO   PE-X/AL/PE-X   20 x 2   CLASSE 2 / 10 BAR   12/05/26   034 m',.46,1.0,-1.4,1.0,8.1,'scritta_t9',(.02,.03,.07),.20)
    inquadra([(x,y,z) for x in (-13.6,16.0) for z,y in ((-6.6,5.2),(9.3,0))],(.03,.80,.60),marg=(.055,.05)); return dict(n=1,anim=lambda f: None,camp=22,lastra=96)
@ripresa
def o01_plastico():
    exec(compile(open('/home/claude/corso/lezioni/comuni/casa.py').read(),'casa.py','exec'),globals()); tavolo_vero(C_DOC,tazza=False); Q9=.06; ox,oz=-5.6,-5.6; A9,B9=7.8,10.2; hi=10.6
    S_=lambda nome,x0,x1,y0,y1,z0,z1,m,s=.03: scat(nome,ox+x0,ox+x1,y0,y1,oz+z0,oz+z1,m,s)
    def mini_r(nome,x,y,z,solo,giro=0.,x0=0.,z0=0.):
        Z=importa(nome,solo=solo,nomi={}); S=Matrix.Translation(v3(ox+x,y,oz+z))@Matrix.Rotation(math.radians(giro),4,'Z')@Matrix.Diagonal((Q9,Q9,Q9,1))@Matrix.Translation(v3(-x0,0,-z0))
        for i,o in Z.P.items():
            if o.parent is None: o.matrix_basis=S@o.matrix_basis
        return Z
    base,_=mat('mdf9',c=(.52,.40,.27),r=.75); mu=m_muro_c('muro',(.82,.80,.75)); tg=m_muro_c('taglio',(.36,.13,.08)); pb=m_piastre_c('pbag',(.66,.69,.68),(.42,.44,.44),1.2); ri=m_piastre_c('rbag',(.16,.36,.39),(.66,.68,.66),.9); lg=legno_c('legno_c',(.24,.13,.06),(.44,.27,.14),0,.40,.15); bi=m_c('bianco9',(.86,.86,.84),.22,coat=.4)
    S_('base9',-A9-1.0,A9+1.0,.0,.55,-1.0,B9+1.0,base,.05); S_('pavimento',-A9,A9,.55,.62,0,B9,pb,.0); y0=.62

    fx0,fx1,fy0,fy1=-2.9,1.5,6.0,9.6
    for a,b,c,d in ((-A9-.7,fx0,y0,hi),(fx1,A9+.7,y0,hi),(fx0,fx1,y0,fy0),(fx0,fx1,fy1,hi)): S_('muro',a,b,c,d,-.7,0,mu,.0)
    S_('taglio',-A9-.7,A9+.7,hi,hi+.12,-.7,0,tg,.0); S_('muro',-A9,fx0,y0,8.2,0,.08,ri,.0); S_('muro',fx0,fx1,y0,fy0-.25,0,.08,ri,.0); S_('muro',fx1,A9,y0,8.2,0,.08,ri,.0)
    for s_ in (-1,1): a,b=(-A9-.7,-A9) if s_<0 else (A9,A9+.7); S_('muro',a,b,y0,3.0,-.02,B9+.7,mu,.0); S_('taglio',a,b,3.0,3.12,-.02,B9+.7,tg,.0)
    for a,b in ((-A9,2.7),(7.5,A9)): S_('muro',a,b,y0,1.25,B9,B9+.7,mu,.0); S_('taglio',a,b,1.25,1.37,B9,B9+.7,tg,.0)
    ve,n=mat('cielo9',c=(.55,.70,.80),r=.08); n.su('Emission Color',(.62,.80,.95,1)); n.su('Emission Strength',.9); S_('finestra',fx0,fx1,fy0,fy1,-.45,-.40,ve,.0); [S_('finestra',x-.16,x+.16,fy0-.05,fy1+.05,-.40,.10,bi,.02) for x in (fx0+.16,(fx0+fx1)/2,fx1-.16)]; [S_('finestra',fx0,fx1,y-.16,y+.16,-.40,.10,bi,.02) for y in (fy0+.16,fy1-.16)]

    S_('porta9',7.18,7.42,y0,3.6,B9-4.6,B9+.2,lg,.02); po=cil('porta9',[(.001,0),(.10,0),(.10,.5),(.001,.5)],mat('ott9p',c=(.70,.55,.28),m=1.,r=.3)[0],20); po.matrix_world=Matrix.Translation(v3(ox+7.10,2.6,oz+B9-4.2))@Matrix.Rotation(-math.pi/2,4,'Y'); po['nome']='porta9'
    ar=tubo([v3(ox+7.3-4.6*math.sin(a),y0+.05,oz+B9+.1-4.6*math.cos(a)) for a in np.linspace(.04,math.pi/2,40)],.035*K,8,mat('segno9',c=(.70,.10,.05),r=.6)[0],'arco9'); ar['nome']='porta9'

    c=cil('colonna9',[(.001,0),(.36,0),(.36,hi+.5-y0),(.30,hi+.5-y0),(.30,hi-y0-.6),(.001,hi-y0-.6)],mat('pvc9c',c=(.62,.26,.10),r=.4)[0],40); c.matrix_world=Matrix.Translation(v3(ox-A9+.55,y0,oz+.60)); c['nome']='colonna9'
    mini_r('F02',-5.0,y0,.08,('wc','arresto_wc','flex_wc'),0,x0=ZWC); mini_r('F02',-A9+.02,y0,7.5,('lavabo','piletta','sifone','mix','arresto_c','arresto_f','flex_c','flex_f'),90)
    S_('doccia9',2.9,A9,y0,y0+.32,.08,4.9,bi,.06); gl=chiaro('vetro9b',(.93,.98,.97)); S_('doccia9',2.94,3.02,y0+.32,9.6,.10,4.9,gl,.0); mini_r('E06',5.4,y0,.08,('misc','asta','doccetta','tubo_doccia','ecc_c','ecc_f','rosone_c','rosone_f','ghiera_c','ghiera_f'))

    ne=mat('nero9q',c=(.02,.02,.025),r=.6)[0]; zq=B9+2.6; xq=-A9-2.5
    S_('quote9',-A9,A9,.0,.06,zq-.05,zq+.05,ne,.0); [S_('quote9',x-.05,x+.05,.0,.06,zq-.55,zq+.55,ne,.0) for x in (-A9,A9)]; S_('quote9',xq-.05,xq+.05,.0,.06,0,B9,ne,.0); [S_('quote9',xq-.55,xq+.55,.0,.06,z-.05,z+.05,ne,.0) for z in (0,B9)]
    k=testo_su('2,60 m',1.05,(.02,.02,.025),'quote9'); k.matrix_world=Matrix.Translation(v3(ox,.03,oz+zq+1.15)); k=testo_su('1,70 m',1.05,(.02,.02,.025),'quote9'); k.matrix_world=Matrix.Translation(v3(ox+xq-1.15,.03,oz+B9/2))@Matrix.Rotation(math.pi/2,4,'Z')
    T=Telefono(9.6,-1.2,-7); I=Image.new('RGB',(686,1470),(6,7,9)); f=Image.open(foto_di('e08_bagno',0)).convert('RGB'); f=f.crop((90,0,90+470,720)).resize((686,1051)); I.paste(f,(0,170)); d=ImageDraw.Draw(I); d.ellipse((268,1268,418,1418),outline=(245,245,245),width=9); d.ellipse((288,1288,398,1398),fill=(245,245,245)); T.mostra(I)
    C=Foglio(9.6,13.6,18.6,.6,4,ppc=60,seme=5,nome='note9',ruga=.5); I=C.vuoto((252,251,246)); d=ImageDraw.Draw(I)
    for i,r in enumerate(('porta 80','finestra 90 x 70','colonna: angolo','muro: mattone','valvola: corridoio')): testo_mano(d,42,70+i*140,r,66)
    C.mostra(I); inquadra([(x,y,z) for x in (ox+xq-2.0,23.4) for z,y in ((oz-.7,hi*.92),(oz+zq+2.2,0))],(.02,.80,.62),marg=(.035,.03)); return dict(n=1,anim=lambda f: None,camp=22,lastra=96)
