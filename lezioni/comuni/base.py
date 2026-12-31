
from importa import *
def luce_bagno(amb=.75,forza=1.0): luce_stanza('apartment',330,amb,[('finestra',v3(-95,185,95),v3(0,86,12),(8,10),3000*forza,(1,.985,.96)),('riempi',v3(105,150,140),v3(0,86,10),(7,7),700*forza,(.97,.98,1)),('sopra',v3(0,215,40),v3(0,80,14),(10,3),420*forza,(1,.97,.93))])
def goccia_mesh(nome='goccia'):
    m=bpy.data.materials.get('goccia_v')
    if not m: m,_=mat('goccia_v',c=(.70,.80,.84),r=.03,tr=.85,ior=1.33,spec=.8)
    me=bpy.data.meshes.new(nome); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=16,radius=1)
    for v in bm.verts:
        if v.co.z>0: k=1-.6*v.co.z**1.5; v.co.x*=k; v.co.y*=k; v.co.z*=1.5
    bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']='goccia'; return o
def filo(n=30,k=18,m=None,nome='getto'):
    m=m or acqua(sporca=.34,nome='getto_g',tinta=(.86,.89,.90)); return getto_dritto(m,nome,n,k)
def lucida_acqua(): return acqua(sporca=.10,nome='acqua_v')
def nm2(o,n):
    for q in [o]+list(o.children_recursive): q['nome']=n
    return o
def chiudi_forellini(o,lim=.35):
    if o.type!='MESH' or not o.data.polygons or len(o.data.polygons)>60000: return 0
    me=o.data; V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); E=np.array([(p.vertices[i],p.vertices[(i+1)%len(p.vertices)]) for p in me.polygons for i in range(len(p.vertices))]); _,u=np.unique(V.round(4),axis=0,return_inverse=True); u=u.ravel(); Q=np.sort(u[E],1); Q=Q[Q[:,0]!=Q[:,1]]; K,n=np.unique(Q,axis=0,return_counts=True); B=K[n==1]
    if not len(B): return 0
    P={}
    def su(x):
        while P.setdefault(x,x)!=x: P[x]=P[P[x]]; x=P[x]
        return x
    for a,b in B: P[su(int(a))]=su(int(b))
    G={}; [G.setdefault(su(x),[]).append(x) for x in list(P)]; k=0
    for L in G.values():
        i=np.flatnonzero(np.isin(u,L)); d=V[i].max(0)-V[i].min(0)
        if len(L)>5 and d.max()<lim: V[i]=(V[i].max(0)+V[i].min(0))/2; k+=1
    if k:
        me.vertices.foreach_set('co',V.ravel())
        for q in ('custom_normal',):
            if q in me.attributes: me.attributes.remove(me.attributes[q])
        me.update()
    return k
def carta_vera(A):
    import random
    q0=A.P['a.carta']; vecchi=[q for q in A.oggetti('a.carta') if q.type=='MESH']; r=random.Random(5); np.random.seed(5); L,H,nl=4.3,5.5,4; S=[]
    for j in range(nl):
        xs=np.linspace(-L,L,34); xs=xs if j%2==0 else xs[::-1]; S+=[(x,j,0.) for x in xs]
        if j<nl-1: s_=1 if j%2==0 else -1; S+=[(s_*(L+.045*math.sin(a)),j+(1-math.cos(a))/2,1.) for a in (math.pi*.25,math.pi*.5,math.pi*.75)]
    nz=44; Z_=np.linspace(-H,H,nz); f=[r.uniform(0,6.28) for _ in range(9)]; V=[]; U=[]; l=0.; pr=None
    for x,j,_ in S:
        l+=abs(x-pr) if pr is not None else 0.; pr=x
        for k,z in enumerate(Z_):
            on=.050*math.sin(.75*x+f[0])*math.cos(.55*z+f[1])+.030*math.sin(1.7*x+1.1*z+f[2]); ap=.030*j*(abs(z)/H)**3*(1+.6*math.sin(j*2.1+f[3]))+.05*j*max(0.,x/L)**4*(.4+.3*math.sin(j*1.7+f[4])); an=.16*max(0.,(abs(x)/L)-.72)**1.5*max(0.,(abs(z)/H)-.72)**1.5*40*(.5+.5*math.sin(3*np.sign(x)+5*np.sign(z)+f[5])); V.append((x,.02+.075*j+on+ap+an*(.6+.2*j),z+.05*math.sin(1.3*x+f[6]+j)*(k in (0,nz-1)))); U.append((l,z))
    n=len(S); F=[(i*nz+k,(i+1)*nz+k,(i+1)*nz+k+1,i*nz+k+1) for i in range(n-1) for k in range(nz-1)]
    m=bpy.data.materials.get('carta_cucina')
    if not m:
        m,nd=mat('carta_cucina',c=(.90,.895,.88),r=.96); uv=nd('ShaderNodeTexCoord').outputs['UV']; vo=nd('ShaderNodeTexVoronoi',{'Vector':uv,'Scale':2.1,'Randomness':0.}); ra=nd('ShaderNodeValToRGB',{0:vo.outputs[0]}); ra.color_ramp.elements[0].position=.16; ra.color_ramp.elements[0].color=(0,0,0,1); ra.color_ramp.elements[1].position=.34; ra.color_ramp.elements[1].color=(1,1,1,1); no=nd('ShaderNodeTexNoise',{'Vector':uv,'Scale':9.,'Detail':8.,'Roughness':.65}); b=nd('ShaderNodeBump',{'Height':no.outputs[0],'Strength':.35,'Distance':.02}); b2=nd('ShaderNodeBump',{'Height':ra.outputs[0],'Normal':b.outputs[0],'Strength':.75,'Distance':.028}); nd.su('Normal',b2.outputs[0])
    o=oggetto('carta_vera',V,F,m); me=o.data; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); L_=me.uv_layers.new(name='UVMap'); I_=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',I_); L_.data.foreach_set('uv',(np.array(U)[I_]*1.0).ravel()); o['nome']='carta'
    for q in vecchi: q.hide_render=True; q['nome']='x_'
    for k in list(A.O): A.O[k]=[q for q in A.O[k] if q not in vecchi]+([o] if k=='a.carta' else [])
    bpy.context.view_layer.update(); o.parent=q0; o.matrix_parent_inverse=Matrix.Identity(4); o.matrix_basis=Matrix.Identity(4)
    return o
def attrezzo(tipo): A=importa('attrezzi',solo=('a.'+tipo,)); o=A.P['a.'+tipo]; o['A']=1; [q.__setitem__('nome',tipo) for q in A.oggetti('a.'+tipo)]; [chiudi_forellini(q) for q in A.oggetti('a.'+tipo)] if tipo in ('straccio','panno','spugna','carta_palla','cartone','telo') else None; tipo=='carta' and carta_vera(A); tipo=='aspiraliquidi' and stringi_tubo([q for q in A.oggetti('a.'+tipo) if q.name.endswith('.001')]); return A,o
def stringi_tubo(L,d=.16):
    for o in L:
        o.data=o.data.copy(); N_=[v.normal.copy() for v in o.data.vertices]
        for v,n in zip(o.data.vertices,N_): v.co=v.co-n*d
        o.data.update()
def taglia_a_meta(oggetti,p,n,colore=(.75,.42,.12)):
    fatti={}
    for o in oggetti:
        o['taglio_p']=[float(x) for x in p]; o['taglio_n']=[float(x) for x in n]
        for s in o.material_slots:
            m=s.material
            if m is None: continue
            if m.name not in fatti:
                q=m.copy(); fatti[m.name]=q; k=N(q); L=k.t.links; v=k.o.inputs[0].links[0].from_socket; g=k('ShaderNodeNewGeometry'); d=k('ShaderNodeVectorMath',{0:g.outputs['Position'],1:tuple(p)},operation='SUBTRACT'); e=k('ShaderNodeVectorMath',{0:d.outputs[0],1:tuple(n)},operation='DOT_PRODUCT'); c=k('ShaderNodeMath',{0:e.outputs['Value'],1:0.0},operation='GREATER_THAN'); em=k('ShaderNodeBsdfDiffuse',{'Color':(*colore,1)}); ee=k('ShaderNodeEmission',{'Color':(*colore,1),'Strength':.35}); ad=k('ShaderNodeAddShader'); L.new(em.outputs[0],ad.inputs[0]); L.new(ee.outputs[0],ad.inputs[1]); b=k('ShaderNodeMixShader',{0:g.outputs['Backfacing']}); L.new(v,b.inputs[1]); L.new(ad.outputs[0],b.inputs[2]); t=k('ShaderNodeBsdfTransparent'); x=k('ShaderNodeMixShader',{0:c.outputs[0]}); L.new(b.outputs[0],x.inputs[1]); L.new(t.outputs[0],x.inputs[2]); L.new(x.outputs[0],k.o.inputs[0])
            s.link='OBJECT'; s.material=fatti[m.name]
class Macchia:
    hide_render=False; type='MESH'
    def __init__(s,p,rx,ry=None,rz=None): s.matrix_world=Matrix.Translation(p); ry=ry or rx; rz=rz or rx; s.bound_box=[(i*rx,j*ry,k*rz) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
# ---------- il sifone a bottiglia del lavabo, tagliato a metà (misure della scena bagno: asse in x=0, z=26 cm; y in alto) ----------
def melma_mat():
    m=bpy.data.materials.get('melma_n')
    if m: return m
    m,n=mat('melma_n',r=.24,coat=.55,spec=.5); tc=n('ShaderNodeTexCoord'); t=n('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':5.0,'Detail':7.0,'Roughness':.65}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.35; e[0].color=(.016,.014,.011,1); e[1].position=.68; e[1].color=(.105,.090,.062,1); n.su('Base Color',c.outputs[0]); b=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.6,'Distance':.05}); n.su('Normal',b.outputs[0]); return m
def sifone_taglio(Z,melma=1.0,liv=5.13,fondello=True,x=0.0,y=-2.6):
    from types import SimpleNamespace; S=SimpleNamespace(); ac,_=mat('sif_dentro',c=(.60,.61,.62),m=.55,r=.38); ta,_=mat('sif_taglio',c=(.30,.31,.33),r=.5); go,_=mat('gomma_t2',c=(.03,.03,.03),r=.6); bu,_=mat('buio_t',c=(.01,.01,.012),r=.9)
    Z and [Z.mostra(i,False) for i in ('sifone.corpo','sifone.fondello','sifone.canotto','sifone.ghiera_canotto','sifone.guarnizione','sifone.acqua','sifone.morchia','sifone.morchia_corpo')]
    def M(nome,P,m,t,n=56): o=mezzo_tornio(nome,P,m,t,n); o.location=(x,y,0); return o
    S.can=nm(M('canotto',[(.145,6.02),(.162,6.02),(.162,4.64),(.145,4.64)],ac,ta),'canotto'); S.ghi=nm(M('ghiera_t',[(.165,5.70),(.255,5.70),(.255,5.56),(.165,5.56)],ac,ta),'sifone.ghiera_canotto')
    S.cor=nm(M('corpo',[(.166,5.56),(.345,5.56),(.36,5.545),(.36,4.36),(.328,4.36),(.328,5.525),(.166,5.525)],ac,ta),'sifone.corpo'); f=[(.355,4.485),(.372,4.48),(.372,4.12),(.335,4.02),(.001,4.02),(.001,4.055),(.315,4.06),(.34,4.14),(.34,4.34),(.355,4.36)]
    S.fon=nm(M('fondello',f,ac,ta),'sifone.fondello') if fondello else None; S.gua=nm(M('guarn_t',[(.30,4.35),(.352,4.35),(.352,4.318),(.30,4.318)],go,go),'sifone.guarnizione')
    k=40; V=[(.150*math.cos(2*math.pi*i/k),0,.150*math.sin(2*math.pi*i/k)) for i in range(k)]; S.foro=nm(oggetto('foro',V,[tuple(range(k))],bu,False),'sifone.tubo'); S.foro.location=(x,y+.315,5.30); S.mel=[]; mm=melma_mat()
    if melma>0:
        S.str=Strato(R=.3285,za=4.375,zb=5.08,sp=.088*melma,seme=5,cx=x,cy=y); S.mel+=S.str.O; H=[]
        if fondello: S.cum=Cumulo(R=.327,z0=4.058,h=.20+.44*melma,seme=3,cx=x,cy=y,crat=.13*melma,rc=.150,spigolo=.085); S.mel+=S.cum.O; H=[ricciolo((x+a,y+.004,S.cum.z(a,0)-.015),(b,.15,.8),.30+.12*abs(a),i,pav=None) for i,(a,b) in enumerate(((-.25,.5),(-.20,-.2),(.17,.3),(.22,-.5),(.27,.1),(-.12,.7)))] if melma>.6 else []
        H+=[ricciolo((x+s_*.27,y+.01,z_),(-s_*.7,.1,-.5),.24,20+i) for i,(s_,z_) in enumerate(((1,4.86),(-1,4.95),(1,4.66),(-1,4.60)))] if melma>.6 else []
        if H: S.cap=capelli(H); S.mel.append(S.cap)
    if liv:
        S.am=acqua_tagliata_l(); a=M('acqua_s',[(0.,4.07),(.31,4.075),(.327,4.15),(.327,liv),(.164,liv),(.164,4.63),(.143,4.63),(.143,liv+.02),(0.,liv+.02)] if fondello else [(0.,4.40),(.327,4.40),(.327,liv),(.164,liv),(.164,4.63),(.143,4.63),(.143,liv),(0.,liv)],S.am,S.am,48); a['nome']='acqua'; a.location.y=y+.006; S.acq=a
        bm=bmesh.new(); bm.from_mesh(a.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.delete(bm,geom=[q for q in bm.faces if not(q.normal.y<-.9 or q.normal.z>.75)],context='FACES'); bm.to_mesh(a.data); bm.free()
    return S
def acqua_tagliata_l(nome='acqua_tl',k=1.0,c=(.16,.36,.42),tra=(.62,.80,.84)):
    m=bpy.data.materials.get(nome)
    if m: return m
    m=bpy.data.materials.new(nome); n=N(m); n.n.remove(n.b); L=n.t.links; tr=n('ShaderNodeBsdfTransparent',{'Color':(*tra,1)}); df=n('ShaderNodeBsdfDiffuse',{'Color':(*c,1)}); gs=n('ShaderNodeBsdfGlossy',{'Color':(1,1,1,1),'Roughness':.03}); fr=n('ShaderNodeFresnel',{'IOR':1.333}); a=n('ShaderNodeMixShader',{0:min(1,.42*k)}); L.new(tr.outputs[0],a.inputs[1]); L.new(df.outputs[0],a.inputs[2]); b=n('ShaderNodeMixShader',{0:fr.outputs[0]}); L.new(a.outputs[0],b.inputs[1]); L.new(gs.outputs[0],b.inputs[2])
    lp=n('ShaderNodeLightPath'); o=n('ShaderNodeMath',{0:lp.outputs['Is Shadow Ray'],1:lp.outputs['Is Diffuse Ray']},operation='MAXIMUM'); t2=n('ShaderNodeBsdfTransparent',{'Color':(.88,.93,.94,1)}); q=n('ShaderNodeMixShader',{0:o.outputs[0]}); L.new(b.outputs[0],q.inputs[1]); L.new(t2.outputs[0],q.inputs[2]); L.new(q.outputs[0],n.o.inputs[0]); return m
def grumo(r,seme,nome='melma'):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
    for v in bm.verts: v.co*=1+.24*math.sin(v.co.x*3+seme)*math.cos(v.co.y*4+seme*2)*math.sin(v.co.z*3.3+seme*.7)+.09*math.sin(v.co.x*9+seme)*math.sin(v.co.z*8)
    me=bpy.data.meshes.new('grumo'); bm.to_mesh(me); bm.free(); me.materials.append(melma_mat()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('grumo',me); o.scale=(r,r*.8,r*.65); o['nome']=nome; bpy.context.scene.collection.objects.link(o); o.hide_render=True; return o
def cade(o,p,t,fondo,v=(0,0,0)):
    s=t/24; y=p[1]+v[1]*s-490*s*s; o.hide_render=t<0; q=max(fondo,y); o.location=v3(p[0]+v[0]*min(s,.42),q,p[2]+v[2]*min(s,.42)); 
    if y<fondo: o.scale.z=min(o.scale.z,o.scale.x*.32)
def torcia_luce(p,verso,e=30):
    l=bpy.data.lights.new('torcia','SPOT'); l.energy=e; l.spot_size=math.radians(24); l.spot_blend=.5; l.shadow_soft_size=.05; o=bpy.data.objects.new('torcia',l); o.location=v3(*p); o.rotation_euler=(v3(*verso)-v3(*p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def boccetta(colore=(.01,.07,.42),nome='colorante'):
    m,_=mat('bocc_liq',c=colore,r=.12,coat=.6,sss=.15); t,_=mat('bocc_tappo',c=(.86,.86,.85),r=.35); e,_=mat('bocc_et',c=(.90,.89,.85),r=.6); L=[]
    for P,mm in (([(.001,.0),(.018,.0),(.028,.05),(.060,.22),(.10,.26),(.10,.36),(.001,.36)],t),([(.001,.35),(.12,.36),(.17,.42),(.185,.52),(.185,1.10),(.17,1.16),(.12,1.19),(.001,1.19)],m),([(.187,.60),(.190,.60),(.190,1.02),(.187,1.02)],e)): V,F=tornio(P,40); o=oggetto(nome,V,F,mm); o['nome']=nome; L.append(o)
    for o in L[1:]: o.parent=L[0]
    return L[0],L

def chiaro(nome,c,f=.08,r=.02):
    m,n=mat(nome,c=c); t=n('ShaderNodeBsdfTransparent',{0:(*c,1)}); g=n('ShaderNodeBsdfGlossy',{0:(1,1,1,1),1:r}); w=n('ShaderNodeLayerWeight',{0:.40}); r_=n('ShaderNodeMapRange',{'Value':w.outputs['Facing'],'From Min':.25,'From Max':1.0,'To Min':f*.5,'To Max':.62}); x=n('ShaderNodeMixShader',{0:r_.outputs[0]}); L=n.t.links; L.new(t.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],n.o.inputs[0]); return m
def fra1(f,a,b): return max(0.,min(1.,(f-a)/(b-a)))

def apri_buco(O,x0,x1,z0,z1,y0,y1):
    for o in O:
        if o.type!='MESH': continue
        M=o.matrix_world.copy(); bm=bmesh.new(); bm.from_mesh(o.data); bm.transform(M); X=[v.co for v in bm.verts]
        if not X or max(c.z for c in X)<y0*K: bm.free(); continue
        for co,no in ((v3(x0,0,0),(1,0,0)),(v3(x1,0,0),(1,0,0)),(v3(0,0,z0),(0,1,0)),(v3(0,0,z1),(0,1,0))): bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no,dist=1e-6)
        F=[f for f in bm.faces if x0<f.calc_center_median().x/K<x1 and z0<-f.calc_center_median().y/K<z1 and y0<f.calc_center_median().z/K<y1 and abs(f.normal.z)>.5]; bmesh.ops.delete(bm,geom=F,context='FACES'); bm.transform(M.inverted()); me=o.data.copy(); bm.to_mesh(me); bm.free(); o.data=me
class CavoV:
    def __init__(s,P,r,m,nome='cavo',n=12,q=44): s.r,s.n,s.q=r,n,q; V=s.anelli(P); F=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(q-1) for k in range(n)]+[tuple(reversed(range(n))),tuple(range((q-1)*n,q*n))]; s.o=oggetto(nome,[tuple(v) for v in V],F,m); s.o['nome']=nome
    def anelli(s,P):
        P=np.array(P,float); d=np.r_[0,np.cumsum(np.maximum(1e-6,np.linalg.norm(np.diff(P,axis=0),axis=1)**.5))]; T=np.gradient(P,d,axis=0) if len(P)>2 else np.repeat((P[1]-P[0])[None]/d[-1],2,0); u=np.linspace(0,d[-1],s.q); i=np.clip(np.searchsorted(d,u,side='right')-1,0,len(P)-2); h=(d[i+1]-d[i])[:,None]; t=((u-d[i])[:,None])/h
        C=(2*t**3-3*t**2+1)*P[i]+(t**3-2*t**2+t)*h*T[i]+(-2*t**3+3*t**2)*P[i+1]+(t**3-t**2)*h*T[i+1]; g=np.gradient(C,axis=0); g/=np.maximum(np.linalg.norm(g,axis=1),1e-9)[:,None]; up=np.cross(g[0],[0.,0.,1.]) if abs(g[0][2])<.9 else np.cross(g[0],[1.,0.,0.]); O=[]
        for c,e in zip(C,g): up=up-e*up.dot(e); up/=max(np.linalg.norm(up),1e-9); w=np.cross(e,up); a=np.arange(s.n)*2*np.pi/s.n; O.append(c+s.r*(np.cos(a)[:,None]*up+np.sin(a)[:,None]*w))
        Q=np.concatenate(O); return np.c_[Q[:,0],-Q[:,2],Q[:,1]]*K
    def posa(s,P): s.o.data.vertices.foreach_set('co',s.anelli(P).astype(np.float32).ravel()); s.o.data.update()
def mat_treccia(nome='treccia_f'):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,c=(.58,.59,.60),m=1.0,r=.34); uv=n('ShaderNodeTexCoord').outputs['UV']; W_=[]
    for g in (1,-1): mp=n('ShaderNodeMapping',{'Vector':uv}); mp.inputs['Rotation'].default_value=(0,0,math.radians(45*g)); w=n('ShaderNodeTexWave',{'Vector':mp.outputs[0],'Scale':.55,'Distortion':0.}); W_.append(w.outputs[1])
    mx=n('ShaderNodeMath',{0:W_[0],1:W_[1]},operation='MAXIMUM'); r=n('ShaderNodeValToRGB',{0:mx.outputs[0]}); r.color_ramp.elements[0].position=.25; r.color_ramp.elements[0].color=(.20,.205,.21,1); r.color_ramp.elements[1].position=.9; r.color_ramp.elements[1].color=(.72,.73,.74,1); n.su('Base Color',r.outputs[0]); b=n('ShaderNodeBump',{'Height':mx.outputs[0],'Strength':.55,'Distance':.012}); n.su('Normal',b.outputs[0]); return m
def flessibile_t(P,r=.56,nome='flessibile',q=90):
    L=float(np.linalg.norm(np.diff(np.array(P,float),axis=0),axis=1).sum()); t=CavoV(P,r,mat_treccia(),nome,n=20,q=q); me=t.o.data; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); l=me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        v=list(p.vertices)
        for li,vi in zip(p.loop_indices,v): a,k=divmod(vi,20); k=20 if (k==0 and any(x%20==19 for x in v) and len(v)==4) else k; l.data[li].uv=(a/(q-1)*L*2.76,k/20*8.*r/.56)
    return t
def posa_chiave(u,c,asse,verso,gradi=0.,via=0.,alto=0.,entra=(0,0,0)):
    a=Vector(asse).normalized(); v=Vector(verso); v=(v-a*v.dot(a)).normalized(); x=-v; z=x.cross(a); B=Matrix((x,a,z)).transposed().to_4x4(); R=Matrix.Rotation(math.radians(gradi),4,a); u.matrix_basis=W0@Matrix.Translation(Vector(c)+(R@v)*via+a*alto+Vector(entra))@R@B
def corse(f,f0,N,gradi,C=14.,tira=.62):
    k=max(0.,(f-f0)/C); j=min(N-1,int(k)); u=min(1.,k-j); a=sm(min(1.,u/tira)); t=sm(max(0.,min(1.,(u-tira)/(1-tira)))) if j<N-1 else 0.; return gradi*(j+a),gradi*(a-t),math.sin(math.pi*t)
def esagono(o,asse):
    a=Vector(asse).normalized(); p=a.orthogonal().normalized(); q=a.cross(p); I=W0.inverted(); n=len(o.data.vertices)
    if n<6: return None
    V=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',V); M=np.array(I@o.matrix_world); V=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; P=np.c_[V@np.array(p),V@np.array(q)]; h=V@np.array(a); T=np.radians(np.arange(0,180,1.)); D=np.c_[np.cos(T),np.sin(T)]; w=(P@D.T); l=w.max(0)-w.min(0); i=int(l.argmin()); m=(P.max(0)+P.min(0))/2
    return float(l[i]),float(l[i]/l.max()),(p*math.cos(T[i])+q*math.sin(T[i])),p*float(m[0])+q*float(m[1])+a*float((h.max()+h.min())/2)
APRE={'chiave_fissa':2.8,'chiave_rullino':4.12}
def aggiusta_chiavi(d):
    bpy.context.view_layer.update(); O=bpy.context.scene.objects; I=W0.inverted(); n=d.get('n',1); an=d.get('anim')
    for t in APRE:
        K_=[o for o in O if o.get('nome')==t and o.type=='MESH' and o.parent is not None]
        if not K_ or an is None or n<8: continue
        P=K_[0].parent; X=[]; TO=[]; NO=[o for o in O if o.type=='MESH' and o.get('nome')!=t and 6<=len(o.data.vertices)<=6000 and max(o.dimensions)<1.6]
        for f in [float(x) for x in np.linspace(0,n-1,44)]:
            an(f); bpy.context.view_layer.update()
            if K_[0].hide_render: continue
            M=P.matrix_world; c=I@M.translation; R3=I.to_3x3()@M.to_3x3(); ax=(R3@Vector((0,1,0))).normalized(); zz=(R3@Vector((0,0,1))).normalized()
            for o in NO:
                if o.hide_render: continue
                q=I@(o.matrix_world@((Vector(o.bound_box[0])+Vector(o.bound_box[6]))/2)); w=q-c
                if abs(w.dot(ax))>2.6 or (w-ax*w.dot(ax)).length>1.4: continue
                e=esagono(o,ax)
                if not e or not .55<e[0]<6.6 or not .84<e[1]<=1.001: continue
                w=e[3]-c; r=(w-ax*w.dot(ax)).length
                if r>.7 or abs(w.dot(ax))>1.3: continue
                if e[1]>=.945: r<.3 and abs(w.dot(ax))<.7 and TO.append((o.name,round(e[0],2),0.)); continue
                g=math.degrees(math.atan2(ax.dot(zz.cross(e[2])),zz.dot(e[2])))%60; X.append((o.name,round(e[0],2),g if g<=30 else g-60,r+abs(w.dot(ax))*.5))
        an(0); bpy.context.view_layer.update()
        from collections import Counter
        if not X and TO: big=max(x[1] for x in TO); X=[x for x in TO if x[1]>big-.05]
        if not X: print('chiave',t,': nessun dado trovato',flush=True); continue
        no=Counter(x[0] for x in X).most_common(1)[0][0]; Y=[x for x in X if x[0]==no]; af=sorted(x[1] for x in Y)[len(Y)//2]; B=Counter(int(round(x[2]/4)) for x in Y); b=B.most_common(1)[0][0]; G=[x[2] for x in Y if abs(x[2]-4*b)<=4]; g=sum(G)/len(G); Rg=Matrix.Rotation(math.radians(g),4,'Y'); a_=APRE[t]; ap=af*1.04
        if t=='chiave_fissa':
            k=max(.36,min(1.35,ap/a_)); L=min(20.26,10+5.5*af); 
            for o in K_:
                M0=o.matrix_basis.copy(); inv=M0.inverted(); o.data=o.data.copy()
                for v in o.data.vertices:
                    p=M0@v.co; x=p.x; xr=-18.05; x=x*k if x>-3.6 else ((x-xr)*k-(L-2.21*k) if x<-15.9 else -3.6*k+(x+3.6)/(-15.9+3.6)*((( -15.9-xr)*k-(L-2.21*k))+3.6*k)); v.co=inv@Vector((x,p.y*max(k,.6),p.z*k))
                o.data.update(); o.matrix_basis=Rg@M0
        else:
            dd=max(0.,a_-ap); big=max(1.,ap/a_)
            for o in K_: o.matrix_basis=Rg@Matrix.Scale(big,4)@Matrix.Translation((0,0,dd/2))@(Matrix.Translation((0,0,-dd)) if o.name.split('.')[-1]=='001' or o.name.endswith('_001') else Matrix())@o.matrix_basis
        bpy.context.view_layer.update(); print(f"chiave {t}: dado {no} {af:.1f} cm, girata di {g:.0f} gradi",flush=True)
    return d
def avvolgi_chiavi(R):
    for k,f in list(R.items()):
        if getattr(f,'avvolta',0): continue
        def g_(f=f): return aggiusta_chiavi(f())
        g_.avvolta=1; R[k]=g_
def banco_panno(cam):
    luce_stanza('apartment',330,.75,[('finestra',(-9,-5,11),(0,0,.6),(6,6),1300,(1,.985,.96)),('riempi',(9,-9,8),(0,0,.6),(6,6),380,(.97,.98,1)),('dietro',(0,9,7),(0,0,.6),(8,2),420,(1,.97,.93))]); m,_=mat('panno_b',c=(.16,.20,.24),r=.95); tc=_('ShaderNodeTexCoord'); t=_('ShaderNodeTexNoise',{'Vector':tc.outputs['Object'],'Scale':60.0,'Detail':3.0}); b=_('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.35,'Distance':.02}); _.su('Normal',b.outputs[0]); o=scatola('panno_banco',v3(0,-.5,0),(12,10,.1),m,.02); o['nome']='panno'; cam_cm(*cam)
def spazzolino(colore=(.08,.30,.58),nome='spazzolino'):
    pl,_=mat('plast_sp',c=colore,r=.32,coat=.3); se,n=mat('setole_sp',c=(.86,.87,.85),r=.55,sss=.1); O=[]
    P=[(-1.35,1.30,0),(-.6,1.30,0),(.6,1.30,0),(1.35,1.31,0),(2.4,1.42,0),(4.2,1.70,0),(7.0,2.15,0),(11.0,2.65,0),(16.0,3.10,0)]; R_=[.42,.50,.50,.44,.24,.26,.42,.52,.46]; V=[]; F=[]; k_=20; Q=np.linspace(0,len(P)-1,90)
    for j,q in enumerate(Q):
        i=min(len(P)-2,int(q)); t=q-i; t=t*t*(3-2*t); c=[P[i][a]*(1-t)+P[i+1][a]*t for a in range(3)]; r=(R_[i]*(1-t)+R_[i+1]*t)*min(1,.35+math.sqrt(min(1,j/5)),.35+math.sqrt(min(1,(89-j)/5)))
        for a in range(k_): th=2*math.pi*a/k_; V.append(tuple(v3(c[0],c[1]+.50*r*math.sin(th),c[2]+r*math.cos(th))))
    F=[(j*k_+a,j*k_+(a+1)%k_,(j+1)*k_+(a+1)%k_,(j+1)*k_+a) for j in range(89) for a in range(k_)]+[tuple(range(k_))[::-1],tuple(89*k_+a for a in range(k_))]; O.append(oggetto('manico_sp',V,F,pl)); rg=np.random.default_rng(3)
    for i in range(10):
        for j in range(4):
            for h in range(5): x,z=-1.15+i*.256+rg.normal(0,.035),-.36+j*.24+rg.normal(0,.035); O.append(tubo([v3(x,1.14,z),v3(x+rg.normal(0,.03),.55,z+rg.normal(0,.03)),v3(x+rg.normal(0,.09),rg.uniform(0,.07),z+rg.normal(0,.09))],.0042,5,se,'setola'))
    [o.__setitem__('nome',nome) for o in O]; return gruppo(O),O
def cartone_terra(x,z,lx=74,lz=60,g=.10):
    m,n=mat('cartone5',c=(.46,.32,.19),r=.95); tc=n('ShaderNodeTexCoord'); w=n('ShaderNodeTexWave',{'Vector':tc.outputs['Object'],'Scale':2.2,'Distortion':.4}); b=n('ShaderNodeBump',{'Height':w.outputs[1],'Strength':.12,'Distance':.02}); n.su('Normal',b.outputs[0]); o=scatola('cartone',v3(x,.28,z),(lx*K,lz*K,.045),m,.006); o.rotation_euler=(0,0,g); o['nome']='cartone'; return o
def via_q(p,su=(1,0),r=4.):
    cam=bpy.context.scene.camera; bpy.context.view_layer.update(); M=cam.matrix_world; R_,U_,F_=[(M.to_3x3()@Vector(q)).normalized() for q in ((1,0,0),(0,1,0),(0,0,-1))]; P=v3(*p)-M.translation; d=max(.2,P.dot(F_)); hw=d*cam.data.sensor_width/2/cam.data.lens; hh=hw*9/16; x,y=P.dot(R_),P.dot(U_); n=Vector((su[0],su[1])).normalized(); L=[]
    if abs(n.x)>1e-3: L.append((hw+r*K-x*(1 if n.x>0 else -1))/abs(n.x))
    if abs(n.y)>1e-3: L.append((hh+r*K-y*(1 if n.y>0 else -1))/abs(n.y))
    D=(R_*n.x+U_*n.y)*max(0.,min(L)); return (D.x/K,D.z/K,-D.y/K)
class Esce:
    def __init__(s,p,su=(1,-.6),r=4.,ax=(0,0,0)): s.ax=ax; s.D=via_q(tuple(a+b for a,b in zip(p,ax)),su,r)
    def __call__(s,q): a=min(1.,q*2.6) if any(s.ax) else 1.; b=max(0.,(q-.20)/.80) if any(s.ax) else q; return Vector([s.ax[i]*a+s.D[i]*b for i in range(3)])

def carta_giro9(Z,id_,seme=1,alta=1.35,giri=1.16):
    from scipy.ndimage import gaussian_filter as gf; import importa as IM_
    bpy.context.view_layer.update(); O=[o for o in Z.oggetti(id_) if o.type=='MESH']; P=np.concatenate([np.array([tuple(o.matrix_world@v.co) for v in o.data.vertices]) for o in O]); c=(P.min(0)+P.max(0))/2; w,U=np.linalg.eigh(np.cov((P-c).T)); a=U[:,0]; a=a*(1 if a[np.argmax(np.abs(a))]>0 else -1); q=(P-c)@a; h=(q.max()-q.min())*alta; r=np.linalg.norm((P-c)-q[:,None]*a,axis=1); R=np.percentile(r,40)+.012; e1=np.cross(a,(0,0,1.)) if abs(a[2])<.9 else np.cross(a,(0,1.,0)); e1/=np.linalg.norm(e1); e2=np.cross(a,e1); rg=np.random.default_rng(seme); n,k=260,30; f=lambda s: (lambda x: x/np.abs(x).max())(gf(rg.normal(0,1,(n,k)),s)); th=np.linspace(0,2*math.pi*giri,n); v=np.linspace(-1,1,k); al=np.clip((th-2*math.pi*(giri-.055))/(2*math.pi*.055),0,1)
    ra=R*(1+.010*(th/6.28))[:,None]+.020*np.abs(f((6,4)))+.012*np.abs(f((2.5,2)))+.010*(1-np.abs(np.sin(th*7+f((30,30))[:,0]*4)))[:,None]**3+(al**1.6*.16)[:,None]+.02*np.clip(np.abs(v)-.7,0,1)[None]*(1+f((9,9))); y=v[None]*(h/2)*(1+.07*f((12,60))[:,:1])+.006*f((5,5)); X=c+ra[...,None]*(np.cos(th)[:,None,None]*e1+np.sin(th)[:,None,None]*e2)+y[...,None]*a
    m=IM_.materiale(dict(n='carta9',c='#f3f2ee')); I=O[0].matrix_world.inverted(); V=[tuple(I@Vector(p)) for p in X.reshape(-1,3)]; F=[(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1) for i in range(n-1) for j in range(k-1)]; me=bpy.data.meshes.new('carta_giro'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.update(); me.materials.append(m); O[0].data=me; O[0].material_slots[0].link='OBJECT'; O[0].material_slots[0].material=m; [setattr(o,'data',bpy.data.meshes.new('vuota')) for o in O[1:]]; return O[0]
def unisci_b(L,nome):
    bpy.context.view_layer.update(); M=[o.matrix_world.copy() for o in L]
    for o,m in zip(L,M): o.parent=None; o.data=o.data.copy(); o.data.transform(m); o.matrix_world=Matrix.Identity(4)
    [o.select_set(False) for o in bpy.context.scene.objects]; [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); L[0].name=nome; L[0]['nome']=nome; return L[0]
def dado_vero9(nome,ap,ri,h,m,mf=None,passo=.16,prof=.07,n=96):
    A=np.arange(n)*2*math.pi/n; hx=ap/np.cos(((A+math.pi/6)%(math.pi/3))-math.pi/6); Z=[z for z in (0,.03,.06,.10,.14,.19,.25,.32) if z<h/2]; zz=Z+[h-z for z in Z[::-1]]; R=[(np.minimum(hx,ap*.975+1.73*min(z,h-z)),z) for z in zz]; k=max(2,int(round((h-.2)/passo))); a=.10
    R.append((np.full(n,ri+a),h)); R.append((np.full(n,ri),h-a))
    for i in range(k): z=h-a-(h-2*a)*(i+.5)/k; R.append((np.full(n,ri+prof),z)); R.append((np.full(n,ri),h-a-(h-2*a)*(i+1)/k))
    R.append((np.full(n,ri+a),0)); q=len(R); V=[(float(r[i])*K*math.cos(A[i]),float(r[i])*K*math.sin(A[i]),z*K) for i in range(n) for r,z in R]; F=[(i*q+j,((i+1)%n)*q+j,((i+1)%n)*q+(j+1)%q,i*q+(j+1)%q) for i in range(n) for j in range(q)]
    me=bpy.data.meshes.new(nome); me.from_pydata(V,[],F); me.materials.append(m); me.materials.append(mf or m); [setattr(p,'use_smooth',True) for p in me.polygons]; [setattr(me.polygons[i*q+j],'material_index',1) for i in range(n) for j in range(len(zz)+1,q-1)]; me.update(); me.set_sharp_from_angle(angle=math.radians(28)); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; return o
def solco_scuro(o,r,h,z0=None,z1=None,k=.13):
    m=o.data.materials[0].copy(); T=m.node_tree; N=T.nodes; L=T.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); s=b.inputs['Base Color']; da=s.links[0].from_socket if s.links else None; c0=tuple(s.default_value)
    g=N.new('ShaderNodeTexCoord'); q=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Object'],q.inputs[0]); a=N.new('ShaderNodeCombineXYZ'); L.new(q.outputs[0],a.inputs[0]); L.new(q.outputs[1],a.inputs[1]); l=N.new('ShaderNodeVectorMath'); l.operation='LENGTH'; L.new(a.outputs[0],l.inputs[0])
    e=N.new('ShaderNodeMapRange'); e.inputs['From Min'].default_value=(r-h*.92)*K; e.inputs['From Max'].default_value=(r-h*.18)*K; e.inputs['To Min'].default_value=k; e.inputs['To Max'].default_value=1.; L.new(l.outputs['Value'],e.inputs['Value']); v=e.outputs[0]
    if z0 is not None:
        c=N.new('ShaderNodeMath'); c.operation='COMPARE'; c.inputs[1].default_value=(z0+z1)/2*K; c.inputs[2].default_value=abs(z1-z0)/2*K; L.new(q.outputs[2],c.inputs[0]); i=N.new('ShaderNodeMix'); i.data_type='FLOAT'; i.inputs[2].default_value=1.; L.new(c.outputs[0],i.inputs[0]); L.new(v,i.inputs[3]); v=i.outputs[0]
    x=N.new('ShaderNodeVectorMath'); x.operation='SCALE'; L.new(v,x.inputs['Scale'])
    if da: L.new(da,x.inputs[0])
    else: x.inputs[0].default_value=c0[:3]
    L.new(x.outputs[0],s); o.data.materials[0]=m; return o
