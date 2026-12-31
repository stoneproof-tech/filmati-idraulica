
exec(compile(open('/home/claude/corso/lezioni/E06/riprese.py').read(),'/home/claude/corso/lezioni/E06/riprese.py','exec'),globals())
def ritaglia10(Z):
    import cv2
    for o in Z.oggetti('so.macchia'):
        if o.type!='MESH' or len(o.data.vertices)!=4: continue
        me=o.data; im=next((n.image for n in o.material_slots[0].material.node_tree.nodes if n.type=='TEX_IMAGE' and n.image),None); A=cv2.imread(bpy.path.abspath(im.filepath),-1) if im else None
        if A is None or A.shape[2]<4: continue
        h,w=A.shape[:2]; m=cv2.dilate((A[...,3]>3).astype(np.uint8),np.ones((9,9),np.uint8)); y,x=np.nonzero(m); H=cv2.convexHull(np.c_[x,y].astype(np.int32))[:,0].astype(float); H=H[::max(1,len(H)//60)]; U=np.c_[(H[:,0]+.5)/w,1-(H[:,1]+.5)/h]; uv=me.uv_layers.active.data; Q=np.array([uv[l.index].uv[:] for l in me.loops]); P=np.array([me.vertices[l.vertex_index].co[:] for l in me.loops]); T=np.linalg.lstsq(np.c_[Q,np.ones(len(Q))],P,rcond=None)[0]; V=np.c_[U,np.ones(len(U))]@T
        if np.dot(np.cross(V[1]-V[0],V[2]-V[0]),me.polygons[0].normal)<0: V,U=V[::-1],U[::-1]
        ma=o.material_slots[0].material; n_=me.uv_layers.active.name; me=bpy.data.meshes.new('so_macchia'); me.from_pydata(V.tolist(),[],[list(range(len(V)))]); l_=me.uv_layers.new(name=n_); [setattr(l_.data[k],'uv',tuple(U[me.loops[k].vertex_index])) for k in range(len(me.loops))]; me.materials.append(ma); me.update(); o.data=me
def salotto(cam=None,via=(),aperto=False):
    Z=importa('E10',togli=('so.scala',),nomi={'soff2':'soffitto','soff3':'soffitto','soff4':'soffitto','soff5':'soffitto','so.pannello':'so.pannello','muro':'parete'}); luce_stanza('apartment',330,.75,[('finestra',(-14,-22,14),(0,-4,26),(9,9),2600,(1,.985,.96)),('riempi',(14,-20,8),(0,-4,26),(9,9),1300,(.97,.98,1)),('basso',(0,-6,4),(0,-4,26),(10,10),900,(1,.97,.93))]); [Z.mostra(i,False) for i in via]; Z.metti('so.lampada',Matrix.Translation((40,0,-8))@Z.MW['so.lampada'])
    if aperto: Z.mostra('so.pannello',False); Z.mostra('so.macchia',False)
    ritaglia10(Z)
    if cam: cam_cm(*cam)
    return Z
def asse10(p,d,k=1.):
    y=Vector(d).normalized(); x=y.cross(Vector((0,1,0))).normalized(); z=x.cross(y); return Matrix.Translation(Vector(p))@Matrix((x,y,z)).transposed().to_4x4()@Matrix.Scale(k,4)
C10=((30,132,214),(4,258,40),42,11,(4,262,46)); C10_V=((12,212,100),(-1,270.5,43),58,8,(-4,272,44))
def riga10(o):
    n=len(o.data.vertices); V=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); V[:,2]=26.166+(V[:,2]-26.175)*.03; o.data.vertices.foreach_set('co',V.ravel()); o.data.update(); o.visible_shadow=False; o.visible_diffuse=False
def macchia10(Z,k): c=(4,261.9,46); Z.metti('so.macchia',Matrix.Translation(c)@Matrix.Diagonal((k,1,k,1))@Matrix.Translation(tuple(-q for q in c))@Z.MW['so.macchia'])
@ripresa
def e10_macchia():
    Z=salotto(C10)
    def anim(f): macchia10(Z,.80+.20*sm(fra(f,4,46)))
    return dict(n=52,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('so.macchia'),mar=.03)
@ripresa
def e10_matita():
    Z=salotto(C10); macchia10(Z,.80); rg=np.random.default_rng(3); n_=120; T=np.linspace(0,2*math.pi,n_); rr=1+.05*np.sin(T*3+1)+.035*np.sin(T*5+2)+.02*np.sin(T*9); X=4+31*rr*np.cos(T-.6); Zz=46+26*rr*np.sin(T-.6); gr,_=mat('grafite',c=(.06,.06,.065),r=.7); S=[]
    for i in range(n_-1): o=tubo([v3(X[i],261.75,Zz[i]),v3(X[i+1],261.75,Zz[i+1])],.019,6,gr,'segno10'); o['nome']='segno'; riga10(o); S.append(o)
    A_,c=attrezzo('matita')
    def anim(f): t=fra(min(66,max(8,f)),8,66); i=min(n_-2,int(t*(n_-1))); [setattr(o,'hide_render',bool(k>=i or t<=0)) for k,o in enumerate(S)]; q=1-sm(fra(f,1,8))+sm(fra(f,67,76)); c.matrix_basis=W0@asse10((X[i]+64*q,261.5-48*q,Zz[i]-24*q),(.70,-.55,-.46),2.1)
    return dict(n=80,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.matita')+S,mar=.03)
@ripresa
def e10_taglia():
    Z=salotto(C10); macchia10(Z,1.0); [Z.mostra(i,False) for i in ('so.lampada',)]; bu,_=mat('taglio10',c=(.05,.05,.05),r=.9); A_,c=attrezzo('cutter'); Q=[(-29.6,24.4),(29.6,24.4),(29.6,63.6),(-29.6,63.6),(-29.6,24.4)]; L=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(Q,Q[1:])])]; S=[]; N_=100
    pt=lambda s: (np.interp(s*L[-1],L,[q[0] for q in Q]),np.interp(s*L[-1],L,[q[1] for q in Q]))
    for i in range(N_): a,b=pt(i/N_),pt((i+1.1)/N_); o=tubo([v3(a[0],261.85,a[1]),v3(b[0],261.85,b[1])],.024,6,bu,'taglio10'); o['nome']='taglio'; S.append(o)
    mm=Z.oggetti('so.macchia')[0].material_slots[0].material; Z.mostra('so.macchia',False); PZ=[]
    for x0,x1,z0,z1 in ((-29.6,29.6,24.4,63.6),(-33,-29.6,15,77),(29.6,41,15,77),(-29.6,29.6,15,24.4),(-29.6,29.6,63.6,77)):
        q=oggetto('macchia_p',[v3(x0,261.9,z1),v3(x1,261.9,z1),v3(x0,261.9,z0),v3(x1,261.9,z0)],[(0,2,3,1)],mm,False); l=q.data.uv_layers.new(name='UVMap'); q['nome']='macchia'
        for li,vi in zip(q.data.polygons[0].loop_indices,q.data.polygons[0].vertices): v=q.data.vertices[vi].co; l.data[li].uv=((v.x/K+33)/74,(-v.y/K-15)/62)
        PZ.append(q)
    def anim(f):
        t=fra(min(56,max(8,f)),8,56); g=sm(fra(f,66,92)); [setattr(o,'hide_render',bool(i/N_>=t or g>.02)) for i,o in enumerate(S)]; x,z=pt(t); q=1-sm(fra(f,1,8))+sm(fra(f,57,66)); c.matrix_basis=W0@asse10((x+64*q,261.4-48*q,z-24*q),(.70,-.55,-.46),1.9); M=Matrix.Translation((0,-34*g,6*g))@Matrix.Translation((0,262,64))@Matrix.Rotation(math.radians(16*g),4,'X')@Matrix.Translation((0,-262,-64)); Z.metti('so.pannello',M@Z.MW['so.pannello']); PZ[0].matrix_world=W0@M@W0.inverted()
    return dict(n=96,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.cutter')+S+Z.oggetti('so.pannello')+PZ[:1],mar=.03)
def gocce10(n=4): return [goccia_mesh() for _ in range(n)]
def goccia10(G,f,p,T=20,giu=60,s0=0,k=1.):
    for j_,o in enumerate(G):
        u=(f+s0+j_*T/len(G)*1.0)%T if len(G)>1 else (f+s0)%T; a=T*.55
        if u<a: r=(.10+.20*u/a)*k; o.location=v3(p[0],p[1]-r*.8,p[2]); o.scale=(r*K,)*3; o.hide_render=bool(j_>0)
        else: w=(u-a)/24; y=p[1]-.4-490*w*w; o.location=v3(p[0],y,p[2]); o.scale=(.030*k,.030*k,.038*k); o.hide_render=bool(y<p[1]-giu)
@ripresa
def e10_dentro():
    Z=salotto(((12,212,100),(-2,269.0,43),86,8,(-4,272,44)),aperto=True); torcia_luce((10,214,110),(-4,274,44),60); G=gocce10(1); H=gocce10(1); pn=bagna10([o for o in Z.oggetti('so.ghiera')])
    def anim(f): goccia10(G,f,(-5,270.6,44.2),20,k=2.0); goccia10(H,f,(-3.4,270.4,45.0),29,s0=9,k=1.6)
    return dict(n=66,anim=anim,camp=8,lastra=36,mobili=G+H,mar=.02,bordo=(.2,.7,.0,.8))
def bagna10(O):
    rg=np.random.default_rng(4); me=goccia_mesh(); G=[me]; bpy.context.view_layer.update()
    for i in range(26): a=rg.uniform(.3,5.9); r=3.5; o=bpy.data.objects.new('g',me.data); bpy.context.scene.collection.objects.link(o); s=rg.uniform(.008,.020); o.scale=(s,s,s*1.1); x=rg.uniform(-6.0,-3.0); o.location=v3(x,274.0-r*math.cos(a)*(1 if math.cos(a)>0 else .2)*.98,44+r*math.sin(a)*.98); o['nome']='goccia'; G.append(o)
    me.hide_render=True; return G
@ripresa
def e10_svita():
    Z=salotto(C10_V,aperto=True); torcia_luce((10,214,110),(-4,274,44),60); R_=Cascata((-4.55,270.9,44.4),r=1.05,y=212,v=(-4,-16,3),m=acqua(sporca=.45,nome='acqua_n',tinta=(.40,.37,.30)),bocca=(3.4,.7),verso=(0,0,1),seme=3)
    def portata(te): f=te*24; return max(0,sm(fra(f,15,27))*(1-sm(fra(f,36,66)))-.02)
    def anim(f): t=min(1,max(0,fra(f,3,46))); Z.muovi('so.ghiera',giri=2.2*t,lungo=2.6*t); R_.posa(f/24,portata)
    return dict(n=82,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('so.ghiera')+R_.oggetti,mar=.03)
def labbro10(nome,storta=False):
    go,n=mat('gomma_v10' if storta else 'gomma_n10',c=(.06,.055,.05) if storta else (.022,.022,.024),r=.8 if storta else .36); P=[(.225,.0),(.300,.0),(.305,.03),(.300,.07),(.262,.075),(.240,.11),(.222,.115),(.234,.07),(.225,.0)]; V,F=tornio(P,96); V=[list(p) for p in V]
    if storta:
        for p in V: a=math.atan2(p[1],p[0]); s=math.exp(-((a-.9)/.55)**2); p[2]*=1-.72*s; k=1+.10*s; p[0]*=k; p[1]*=k; p[2]+=.02*math.sin(a*2)
    o=oggetto(nome,V,F,go); o['nome']=nome; return o
@ripresa
def e10_gomme():
    banco6(((1,22,23),(0,.3,0),60,9,(0,.8,0))); a=labbro10('gomma_vecchia_l',True); a.location=v3(-4.0,.05,0); b=labbro10('gomma_nuova_l'); b.location=v3(4.0,.05,.3); return dict(n=1,anim=lambda f:None,camp=12,lastra=60)
@ripresa
def e10_carta():
    Z=salotto(C10_V,aperto=True); torcia_luce((10,214,110),(-4,274,44),60); A_,c=attrezzo('carta')
    def anim(f): s=1-sm(fra(f,3,30)); c.matrix_basis=W0@Matrix.Translation((-5+3*s,270.0-20*s,45+12*s))@Matrix.Rotation(math.radians(10),4,'X')
    return dict(n=44,anim=anim,camp=8,lastra=40,mobili=A_.oggetti('a.carta'),mar=.03)
@ripresa
def e10_pressione():
    Z=salotto(((4,206,120),(-13.5,274.0,37),64,8,(-22,277,40)),aperto=True); torcia_luce((0,214,110),(-22,278,38),60); G=gocce10(1); H=gocce10(1); rg=np.random.default_rng(6); me=goccia_mesh(); me.hide_render=True
    for i in range(24): o=bpy.data.objects.new('g',me.data); bpy.context.scene.collection.objects.link(o); s=rg.uniform(.014,.030); o.scale=(s,s,s*1.1); o.location=v3(-20.0+rg.uniform(-.8,.8),277.9,rg.uniform(26,50)); o['nome']='goccia'
    def anim(f): goccia10(G,f,(-20,277.7,38),10,k=2.8); goccia10(H,f,(-20.1,277.7,43.4),13,s0=6,k=2.4)
    return dict(n=52,anim=anim,camp=8,lastra=36,mobili=G+H,mar=.02,bordo=(.1,.7,.0,.9))
# ---------- la sezione: la doccia di sopra, il solaio, il soffitto ----------
S10P=Piano((0,0,0),(1,0,0),(0,1,0),(0,0,-1))
LT10=[(4.9,-UO,1.75,1.75),(14,-UO-.3,1.75,1.75),(62,-UO-1.6,1.75,1.75),(86,-UO-2.25,1.75,1.75)]
def sez10(cam=((19.5,-7.0,76),(19.5,-12.4,0),50,11,(18,-10,2))):
    S=sez6(cam,0.); 
    for o in list(bpy.data.objects):
        if o.get('nome')=='muro': bpy.data.objects.remove(o)
    P=S10P; M=MuroT(P,-60,84,-40,34,.05); M.strato(-60,84,-1.5,-.9,(.44,.42,.38),.05); M.strato(-60,84,-1.1,0,(.42,.41,.39),.04); 
    M.strato(-60,84,-12.5,-1.1,(.46,.45,.43),.05).sassi(-60,84,-12.5,-1.3,(.54,.53,.52),500,(.1,.4)); la=(.52,.20,.09)
    for x0 in (-62,-34,50):
        x1=min(84,x0+26); M.strato(x0,x1,-12.5,-4.8,la,.07); L=(x1-x0)/4
        for i in range(4):
            for j in range(2): M.strato(x0+i*L+.6,x0+(i+1)*L-.6,-12.0+j*3.7,-9.0+j*3.7,tuple(q*.28 for q in la),.05)
    M.togli([np.array([(5.6,-12.7),(46,-12.7),(46,-1.6),(5.6,-1.6)])])
    M.strato(-60,84,-26.4,-25.2,(.80,.77,.68),.02).strato(-60,84,-26.6,-26.35,(.50,.47,.42),.02); [M.strato(x,x+3.0,-25.2,-22.6,(.50,.51,.53),.03) for x in (-46,-12,52,74)]; fo_,_=mat('vano10',c=(.115,.10,.085),r=.95); [scatola('muro',v3(12,y0,-7.5),(16,.04,h),fo_) for y0,h in ((-18.85,1.27),(-7.0,1.10))]; q=[np.array([(-5.6,-9),(5.6,-9),(5.6,2),(-5.6,2)]),np.array([(5,-UO-2.1),(14,-UO-2.4),(84,-UO-4.4),(84,-UO-0.0),(14,-UO+1.8),(5,-UO+2.1)])]; M.togli(q); M.fine(); a,b=pvc_grigio(); Canale(P,LT10,60).pezzo(a,b,.22,nome='so.tubo',fuori_m=a)
    giro(P,[(1.98,0),(2.7,0),(2.7,2.0),(1.98,2.0)],6.2,-UO-.05,-90,a,tinta_taglio('ghiera10',(.45,.48,.52)),'so.ghiera',48); return S
def bagnato_t10():
    m=bpy.data.materials.new('bagnato10b'); n=N(m); L=n.t.links; tc=n('ShaderNodeTexCoord'); x=n('ShaderNodeSeparateXYZ',{0:tc.outputs['Object']}); a=n('ShaderNodeMath',{0:x.outputs[0],1:10.},operation='MULTIPLY'); a=n('ShaderNodeMath',{0:a.outputs[0]},operation='ABSOLUTE'); g=n('ShaderNodeNewGeometry')
    z=n('ShaderNodeTexNoise',{'Vector':g.outputs['Position'],'Scale':3.2,'Detail':7.0}); z2=n('ShaderNodeMath',{0:z.outputs[0],1:.5},operation='SUBTRACT'); z3=n('ShaderNodeMath',{0:z2.outputs[0],1:1.1},operation='MULTIPLY'); k=n('ShaderNodeMath',{0:a.outputs[0],1:z3.outputs[0]},operation='ADD')
    r=n('ShaderNodeValToRGB',{0:k.outputs[0]}); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(.30,.22,.13,1); e[1].position=1.; e[1].color=(.52,.43,.30,1); n.su('Base Color',r.outputs[0]); n.su('Roughness',.85); v=n('ShaderNodeValToRGB',{0:k.outputs[0]}); e=v.color_ramp.elements; e[0].position=.62; e[0].color=(1,1,1,1); e[1].position=1.; e[1].color=(0,0,0,1); n.su('Alpha',v.outputs[0]); return m
def cil10(nome,G,m,n=40):
    V=[tuple(v3(r*math.cos(2*math.pi*i/n),y,r*math.sin(2*math.pi*i/n))) for r,y in G for i in range(n)]; F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(G)-1) for i in range(n)]; o=oggetto(nome,V,F,m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
CS10=((14,3.5,150),(14,-5.6,0),49,11,(14,-8,2))
def piast10():
    m,n=mat('piast10',c=(.60,.68,.70),r=.16,coat=.4); g=n('ShaderNodeNewGeometry'); q=n('ShaderNodeSeparateXYZ',{0:g.outputs['Position']}); v=n('ShaderNodeCombineXYZ',{0:q.outputs[0],1:q.outputs[2]}); b=n('ShaderNodeTexBrick',{'Vector':v.outputs[0],'Color1':(.50,.60,.62,1),'Color2':(.43,.53,.555,1),'Mortar':(.74,.73,.70,1),'Scale':1.,'Mortar Size':.012,'Mortar Smooth':.2,'Brick Width':1.5,'Row Height':1.5}); b.offset=0.; n.su('Base Color',b.outputs[0]); u=n('ShaderNodeBump',{'Height':b.outputs[1],'Strength':.35,'Distance':-.01}); n.su('Normal',u.outputs[0]); return m
def bagno_sopra10():
    nm(scatola('parete10',v3(12,20.1,-34.),(15.,.04,4.),piast10()),'parete'); cr,_=mat('cromo_a10',c=(.80,.81,.82),m=1.,r=.14); a=cil10('asta10',[(.95,1.2),(.95,46)],cr,32); a.location=v3(-19,0,-30.5); a['nome']='doccia10'
    for y in (8.,33.): t=cil10('fermo10',[(0.001,-3.4),(1.5,-3.4),(1.5,-2.9),(.7,-2.6),(.7,0)],cr,24); t.matrix_world=Matrix.Translation(v3(-19,y,-30.5))@Matrix.Rotation(math.pi/2,4,'X'); t['nome']='doccia10'
    ro,_=mat('rosone10',c=(.80,.79,.76),r=.45); r=cil10('ros10',[(0.001,-28.4),(2.2,-28.2),(3.1,-27.4),(3.2,-26.62)],ro,40); r.location=v3(2,0,-5); r['nome']='so.lampada'; fi,_=mat('filo10',c=(.03,.03,.03),r=.6); f=cil10('fil10',[(.18,-44),(.18,-28.2)],fi,12); f.location=v3(2,0,-5); f['nome']='so.lampada'
    G=[]; w=filo_acqua10(); rg=np.random.default_rng(4)
    for i in range(26): g=goccia_mesh(); g.data=g.data.copy(); g.data.materials.clear(); g.data.materials.append(w); g['nome']='acqua_doccia10'; g.scale=(.022,.022,.17); G.append((g,-15+rg.uniform(0,25),-17+rg.uniform(0,14),rg.uniform(0,46)))
    def cade(f): [setattr(g,'location',v3(x,46.-((y0+f*5.6)%45.4),z)) for g,x,z,y0 in G]
    return [g for g,*_ in G],cade
@ripresa
def e10_sezione():
    S=sez10(CS10); DO_,cade_=bagno_sopra10(); F=Faccia(S10P,-9,64,-9,6,.05); F.mostra(F.livello(buco6(F.zona([np.array([(-4.98,-8.18),(4.98,-8.18),(4.98,-1.3),(-4.98,-1.3)])]),F),-UO-1.62)); m=filo_acqua10(); R_=Rivolo([(6.6,-UO-2.05,-.3),(8.4,-UO-2.3,-.3),(20,-UO-2.60,-.3),(30,-UO-2.90,-.3),(35,-UO-3.05,-.3)],None,1.25,.62,m=m,norm=(0,-1,0),onde=.6,nome='acqua',seme=5); G=[]; mm,_=mat('macchia_t',c=(.42,.27,.10),r=.9); D=[]
    for i in range(6): g=goccia_mesh(); g.data=g.data.copy(); g.data.materials.clear(); g.data.materials.append(m); g['nome']='acqua'; G.append(g)
    ma=polig(S10P,[(-1.25,-26.35),(1.25,-26.35),(1.25,-25.25),(-1.25,-25.25)],bagnato_t10(),-.03,'so.macchia')
    def anim(f):
        t=sm(fra(f,3,40)); R_.posa(f*.7,.02+.98*t); cade_(f)
        for i,g in enumerate(G): u=(f-40-i*7)%42; y=-UO-3.4-490*(u/24)**2; g.hide_render=bool(f<40+i*7 or y<-25); g.location=S10P(35,y,-.2); g.scale=(.050,.050,.066)
        k=.05+.95*sm(fra(f,48,96)); ma.matrix_world=Matrix.Translation(S10P(35,0,0)-S10P(0,0,0))@Matrix.Diagonal((12.5*k,1,1,1))
    return dict(n=104,anim=anim,camp=8,lastra=40,mobili=[R_.o,ma]+G+DO_,mar=.02)
def filo_acqua10():
    m,_=mat('filo_acqua',c=(.10,.46,.58),r=.06,coat=.6); return m

def rotta10(nome,x0,x1,z0,z1,Y,m,am,se,n=70):
    r2=np.random.default_rng(se); X=np.linspace(x0,x1,n); b=np.cumsum(r2.normal(0,am,n)); b-=np.linspace(b[0],b[-1],n); V=[]; F=[]; q=n+2
    for y in Y: d=b+r2.normal(0,am*.45,n); V+=[tuple(v3(x0,y,z0))]+[tuple(v3(X[i]+r2.normal(0,.02),y,z1+d[i])) for i in range(n)]+[tuple(v3(x1,y,z0))]
    for j in range(len(Y)-1): F+=[(j*q+i,j*q+(i+1)%q,(j+1)*q+(i+1)%q,(j+1)*q+i) for i in range(q)]
    F+=[tuple(range(q))[::-1],tuple((len(Y)-1)*q+i for i in range(q))]; o=oggetto(nome,V,F,m,liscio=False); o['nome']=nome; return o,X,b
@ripresa
def e10_lastre():
    banco6(((0,17,27),(0,.2,.8),52,9,(0,.9,3.0))); rg=np.random.default_rng(10)
    def grana(nome,c,c2,sc,r,bu):
        m,_=mat(nome,c=c,r=r); tc=_('ShaderNodeTexCoord'); t=_('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':sc,'Detail':6.0}); mx=_('ShaderNodeMix',{0:t.outputs['Fac']},data_type='RGBA'); mx.inputs[6].default_value=(*c,1); mx.inputs[7].default_value=(*c2,1); m.node_tree.links.new(mx.outputs[2],_.b.inputs['Base Color']); b=_('ShaderNodeBump',{'Height':t.outputs['Fac'],'Strength':bu,'Distance':.02}); m.node_tree.links.new(b.outputs[0],_.b.inputs['Normal']); return m
    ge=grana('gesso10',(.88,.87,.84),(.78,.77,.73),40.,.95,.8); ca=grana('carta10',(.74,.71,.62),(.69,.66,.57),14.,.9,.12); ce=grana('cemento10',(.27,.28,.285),(.17,.175,.18),22.,.97,.9)
    rotta10('cartongesso10',-12.6,-1.2,-5.4,3.0,np.linspace(.05,1.15,7),ge,.10,3); rotta10('cartongesso10',-12.62,-1.18,-5.42,3.25,(0,.05),ca,.09,4); rotta10('cartongesso10',-12.62,-1.18,-5.42,2.35,(1.15,1.21),ca,.13,5)
    a,X,b=rotta10('amianto10',1.2,12.6,-5.4,3.0,np.linspace(0,.72,7),ce,.12,8); fi,_=mat('fibra10',c=(.62,.63,.62),r=.7)
    for i in range(230):
        k=int(rg.integers(2,68)); y=rg.uniform(.05,.70); l=rg.uniform(.25,.85); g=rg.normal(0,.9); h=rg.uniform(-.5,.5); z=3.0+b[k]-.12; P=[v3(X[k]+g*l*t+.06*math.sin(5*t+i),max(.02,y+h*l*t-.25*l*t*t),z+l*t) for t in (0,.35,.7,1)]; o=tubo(P,.0007,5,fi,'amianto10'); o['nome']='amianto10'
    return dict(n=1,anim=lambda f:None,camp=14,lastra=64)
@ripresa
def e10_avvita():
    Z=salotto(C10_V,aperto=True); torcia_luce((10,214,110),(-4,274,44),60)
    def anim(f): t=1-min(1,max(0,fra(f,3,46))); Z.muovi('so.ghiera',giri=2.2*t,lungo=2.6*t)
    return dict(n=64,anim=anim,camp=8,lastra=40,mobili=Z.oggetti('so.ghiera'),mar=.03)
@ripresa
def e10_spenta():
    Z=salotto(C10); macchia10(Z,.80)
    for o in Z.oggetti('so.lampada'):
        for k,sl in enumerate(getattr(o,'material_slots',[])):
            m=sl.material
            if m and m.use_nodes and any(n.type=='EMISSION' or (n.type=='BSDF_PRINCIPLED' and n.inputs['Emission Strength'].default_value>0) for n in m.node_tree.nodes): q,_=mat('lamp_spenta',c=(.62,.61,.58),r=.12,coat=.6); sl.link='OBJECT'; sl.material=q
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type=='LIGHT' and 'lamp' in o.name.lower()]
    return dict(n=1,anim=lambda f:None,camp=20,lastra=60,mobili=[])
exec(compile(open('/home/claude/corso/lezioni/E10/nuove10.py').read(),'nuove10.py','exec'),globals())

exec(compile(open('/home/claude/corso/lezioni/E10/piletta_vera.py').read(),'piletta_vera.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E10/gesti10.py').read(),'gesti10.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E10/rottura10.py').read(),'rottura10.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E10/mattonelle10.py').read(),'mattonelle10.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E10/mani10.py').read(),'mani10.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E10/nuove18.py').read(),'nuove18.py','exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/E10/soffitto10.py').read(),'soffitto10.py','exec'),globals())
for _q in ('stanza10.py','vero10.py'): exec(compile(open('/home/claude/corso/lezioni/E10/'+_q).read(),_q,'exec'),globals())
