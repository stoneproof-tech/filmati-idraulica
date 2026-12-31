
for _q in ('vera.py','vera_sez.py','vera_ferme.py','vera_sotto.py'): exec(compile(open(QUI+_q).read(),_q,'exec'),globals())
exec(compile(open('/home/claude/corso/lezioni/comuni/tavolo.py').read(),'tavolo.py','exec'),globals()) if 'tavolo_vero' not in globals() else None
# ---------- sul tavolo: il bicchiere vero (filetto dentro la ghiera), appoggiato su uno straccio perché il fondo è tondo ----------
from mathutils import Quaternion
_evm=lambda k,d: os.environ.get(k,d)
AX4=Vector((.16,.90,.40)).normalized(); FO4=Vector((-7.,1.5,-2.)); BO4=FO4+AX4*9.65
def bic4(sporco=True):
    b=bicchiere_n(pp_foto(sporco=.35)); b.matrix_world=Matrix.Translation(v3(*BO4))@Vector((0,0,1)).rotation_difference(Vector((AX4.x,-AX4.z,AX4.y))).to_matrix().to_4x4()
    if not sporco: b.data.materials[1]=b.data.materials[0]
    A_,c=attrezzo('straccio'); c.matrix_basis=W0@Matrix.Translation((-7.6,-.35,-2.6))@Matrix.Rotation(math.radians(28),4,'Y')@Matrix.Diagonal((1.5,1.25,1.3,1)); return b
def grasso4(nome='grasso6',ogg=True):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,r=.30,coat=.55,spec=.5,sss=.05); tc=n('ShaderNodeTexCoord').outputs['Object'] if ogg else n('ShaderNodeNewGeometry').outputs['Position']; t=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':8.5,'Detail':9.,'Roughness':.62,'Distortion':.6}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.28; e[0].color=(.030,.023,.014,1); e[1].position=.76; e[1].color=(.42,.35,.23,1)
    for p,q in ((.42,(.105,.080,.046,1)),(.58,(.245,.195,.115,1))): x=e.new(p); x.color=q
    n.su('Base Color',c.outputs[0]); r=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.35,'From Max':.7,'To Min':.14,'To Max':.32}); n.su('Roughness',r.outputs[0]); f=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':46.,'Detail':6.,'Roughness':.6}); b1=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.38,'Distance':.030}); b2=n('ShaderNodeBump',{'Height':f.outputs[0],'Strength':.20,'Distance':.006,'Normal':b1.outputs[0]}); n.su('Normal',b2.outputs[0]); return m
class Fondo4:
    def __init__(s,b,nr=46,nt=120,seme=6):
        s.nr,s.nt=nr,nt; F=[(0,1+j,1+(j+1)%nt) for j in range(nt)]+[(1+(i-1)*nt+j,1+i*nt+j,1+i*nt+(j+1)%nt,1+(i-1)*nt+(j+1)%nt) for i in range(1,nr) for j in range(nt)]; s.P=[(0.,0.)]+[(.3185*(i/nr)*math.cos(2*math.pi*j/nt),.3185*(i/nr)*math.sin(2*math.pi*j/nt)) for i in range(1,nr+1) for j in range(nt)]
        P=np.array(s.P); r=np.hypot(P[:,0],P[:,1]); a=np.arccos(np.clip((r-.046)/.262,0,1)); s.fl=np.where(r<.046,-.931,-.931+.2496*(1-np.sin(a))); s.g=np.array([rum(x*6+seme,y*6,1.7*seme,4)*.10+rum(x*17+seme,y*17,seme,3)*.030 for x,y in s.P]); s.w=np.array([.5+.5*rum(x*3.1+9,y*3.1,4.4,2) for x,y in s.P]); s.r=r
        s.o=oggetto('fondo_g',[(0,0,0)]*len(s.P),F,grasso4()); s.o['nome']='grasso'; [setattr(p,'use_smooth',True) for p in s.o.data.polygons]; s.o.parent=b; s.xy=P; s.posa(1.)
    def posa(s,k):
        liv=-.93+.36*k; z=liv+s.g*(.35+.65*k)+.09*(s.r/.3185)**3*(.4+k*.6)-.05*np.exp(-(s.r/.14)**2)*k; z=np.maximum(z,s.fl+.0015+.010*np.clip(s.w,0,1)*min(1,k*4+.12)); z=np.minimum(z,-.32); s.o.data.vertices.foreach_set('co',np.c_[s.xy,z].astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=bool(k<=.001)
def foglio4(x,z,gira=0.,l=23.,seme=3,m=None):
    n=230; U=np.linspace(-l/2,l/2,n); XX,ZZ=np.meshgrid(U,U); ps=.62; riga=np.round(ZZ/(ps*.866)); ox=(riga%2)*ps/2; dx=(XX-ox)-ps*np.round((XX-ox)/ps); dz=ZZ-riga*ps*.866; d=np.hypot(dx,dz); e=.042*np.clip(1-(d/.20)**2,0,1); r=np.random.default_rng(seme); f=r.uniform(0,6.28,6)
    y=.05+.16*(.5+.5*np.sin(XX*.32+f[0])*np.cos(ZZ*.27+f[1]))+.05*np.sin(XX*.9+ZZ*.5+f[2]); an=np.clip((np.abs(XX)+np.abs(ZZ)-l*.74)/(l*.26),0,1)**2; y=y+an*np.where(XX*ZZ>0,1.0,.45)+e; c,s_=math.cos(gira),math.sin(gira); P=np.stack([(x+c*XX+s_*ZZ)*K,-(z-s_*XX+c*ZZ)*K,y*K],-1).reshape(-1,3); I=np.arange(n*n).reshape(n,n); F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('foglio4'); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.astype(np.float32).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.ravel().astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True); me.materials.append(m or mat('carta_c4',c=(.86,.855,.83),r=.92,sss=.04)[0]); o=bpy.data.objects.new('foglio4',me); bpy.context.scene.collection.objects.link(o); o['nome']='carta'; return o
def liscia4(o,volte=14,fuori=1.):
    bm=bmesh.new(); bm.from_mesh(o.data); [bmesh.ops.smooth_vert(bm,verts=bm.verts,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True) for _ in range(volte)]; bm.to_mesh(o.data); bm.free(); o.data.update(); return o
def posa4(p,d,n_):
    d=d.normalized(); w=d.cross(n_).normalized(); z=w.cross(d).normalized(); return p,Matrix((w,d,z)).transposed().to_quaternion()
def via4(A,B,t,su=0.): p=A[0].lerp(B[0],t)+Vector((0,su*math.sin(math.pi*t),0)); return p,A[1].slerp(B[1],t)
SC4=Matrix.Diagonal((.56,1.0,.70,1))
@ripresa
def e04_grasso():
    tavolo_vero(eval(_evm('CAM4G','((9,35,47),(3.2,4.4,1.2),50,11,(-3,7,0))')),tazza=False); b=bic4(); gs=guarn_sede(); gs.parent=b; G=Fondo4(b); A_,u=attrezzo('spatola'); OC=A_.oggetti('a.spatola'); [o.__setitem__('nome','spatola') for o in OC]; foglio=foglio4(14.5,4.4,math.radians(-13))
    m,n=mat('unto4',c=(.43,.36,.22),r=.30); g=n('ShaderNodeNewGeometry').outputs['Position']; d=n('ShaderNodeVectorMath',{0:g,1:v3(15.2,.3,4.6)},operation='DISTANCE'); no=n('ShaderNodeTexNoise',{'Vector':g,'Scale':5.5,'Detail':4.}); ra=n('ShaderNodeValue'); ra.outputs[0].default_value=0.; a_=n('ShaderNodeMath',{0:no.outputs[0],1:.26},operation='MULTIPLY'); s_=n('ShaderNodeMath',{0:d.outputs['Value'],1:a_.outputs[0]},operation='ADD'); e_=n('ShaderNodeMath',{0:ra.outputs[0],1:s_.outputs[0]},operation='SUBTRACT'); q=n('ShaderNodeMapRange',{'Value':e_.outputs[0],'From Min':-.015,'From Max':.09,'To Min':0.,'To Max':.62}); n.su('Alpha',q.outputs[0]); un=foglio.copy(); un.data=foglio.data.copy(); bpy.context.scene.collection.objects.link(un); un.data.materials.clear(); un.data.materials.append(m); un['nome']='carta'; bm=bmesh.new(); bm.from_mesh(un.data); ce=v3(15.2,.3,4.6); bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co-Vector((ce[0],ce[1],v.co.z))).length>.95],context='VERTS'); bm.to_mesh(un.data); bm.free()
    gm=grasso4(); L=[zolla(.155,.185,.060,11,0,'grasso',5),zolla(.120,.150,.052,17,0,'grasso',5)]; M=[zolla(.31,.055,.20,23,0,'grasso',5),zolla(.22,.050,.17,29,0,'grasso',5)]; bpy.context.view_layer.update()
    for o in L+M: o.data.materials[0]=gm; liscia4(o,16 if o in L else 9)
    un.location.z+=.0030
    n0=Vector((0,0,-1)); n0=(n0-AX4*n0.dot(AX4)).normalized(); ruo=lambda a: Quaternion(AX4,math.radians(a))@n0; dp=Vector((-.58,.70,-.42)).normalized(); wp=dp.cross(Vector((0,1,0))).normalized(); np_=wp.cross(dp).normalized()
    if np_.y>0: np_=-np_
    def passo(j):
        a=(-18,30)[j]; n1=ruo(a-26); n2=ruo(a+30); pd=lambda q: (AX4+.16*(-q)).normalized(); K0=posa4(BO4+AX4*15+Vector((3,3,0)),pd(n1),n1); K1=posa4(BO4-AX4*4.6+n1*.9,pd(n1),n1); K2=posa4(BO4-AX4*(8.5,8.95)[j]+n1*1.35,pd(n1),n1); K3=posa4(BO4-AX4*(8.5,8.95)[j]+n2*1.35,pd(n2),n2); K4=posa4(BO4+AX4*5.5,pd(n2),n2); X=(13.2,16.6)[j]; Z=(3.6,5.6)[j]; K5=posa4(Vector((X-1.,9.,Z-1.)),dp,np_); K6=posa4(Vector((X-1.6,1.0,Z-.9)),dp,np_); K7=posa4(Vector((X+2.6,.72,Z+1.4)),dp,np_); K8=posa4(Vector((X+3.6,11,Z+1.)),dp,np_); return K0,K1,K2,K3,K4,K5,K6,K7,K8
    PA=[passo(0),passo(1)]; TT=(0,66)
    def anim(f):
        j=0 if f<TT[1] else 1; v=f-TT[j]; K=PA[j]; S_=((0,10),(10,17),(17,26),(26,34),(34,43),(43,49),(49,58),(58,66)); i=next((k for k,(a,b_) in enumerate(S_) if v<b_),7); t=sm(fra(v,*S_[i])); p,q=via4(K[i],K[i+1],t,3.2 if i==4 else 0.)
        u.matrix_basis=W0@Matrix.Translation(p)@q.to_matrix().to_4x4()@SC4; [setattr(o,'hide_render',bool(j==1 and v>60)) for o in OC]
        pr=sm(fra(v,17,27)); la=sm(fra(v,50,58)); G.posa((1-.52*pr) if j==0 else .48*(1-pr))
        for k,o in enumerate(L):
            o.hide_render=not(k==j and pr>.03 and la<.97); c=p+(q@Vector((0,2.0,-.62))); o.matrix_world=Matrix.Translation(v3(*c))@(W0.to_3x3().normalized()@q.to_matrix()@W0.to_3x3().normalized().inverted()).to_4x4()@Matrix.Diagonal((pr*(1-.85*la)+.02,(pr*(1-.6*la)+.02),pr*(1-.55*la)+.02,1))
        for k,o in enumerate(M): z=sm(fra(f,TT[k]+49,TT[k]+58)); o.hide_render=z<.03; X=(14.6,17.6)[k]; Z=(4.4,6.2)[k]; o.matrix_world=Matrix.Translation(v3(X-1.4*(1-z),.42,Z))@Matrix.Rotation(-.35-.3*k,4,'Z')@Matrix.Diagonal((.35+.65*z,.5+.5*z,.4+.6*z,1))
        ra.outputs[0].default_value=.52*sm(fra(f,54,96))+.14*sm(fra(f,TT[1]+50,TT[1]+66)); un.hide_render=f<54
    return dict(n=134,anim=anim,camp=10,lastra=60,mobili=lambda f:[G.o,un]+OC+L+M,mar=.03)
def nel_bic4(V,fondo=.42):
    V=V.copy(); y=V[:,1]; y=np.where(y<fondo+.15,fondo+.15*np.exp((y-fondo-.15)/1.4),y); r=np.hypot(V[:,0],V[:,2]); R_=np.interp(y,(.4,1.2,2.8,6.6,6.95,9.7),(1.1,2.25,3.04,3.18,3.46,3.50))-.05; k=np.where(y<9.9,np.where(r>R_-.4,(R_-.4+.4*(1-np.exp(-(r-R_+.4)/.4)))/np.maximum(r,1e-6),1.),1.); V[:,0]*=k; V[:,2]*=k; V[:,1]=y; return V
def velo4(b):
    m=b.data.materials[1].copy(); T=m.node_tree; o=next(x for x in T.nodes if x.type=='OUTPUT_MATERIAL'); a=o.inputs[0].links[0].from_socket; c=T.nodes.new('ShaderNodeBsdfPrincipled'); c.inputs['Base Color'].default_value=(.74,.735,.71,1); c.inputs['Roughness'].default_value=.34; tc=T.nodes.new('ShaderNodeTexCoord'); n=T.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=7.; n.inputs['Detail'].default_value=6.; T.links.new(tc.outputs['Object'],n.inputs['Vector']); v=T.nodes.new('ShaderNodeValue'); s=T.nodes.new('ShaderNodeMath'); s.operation='SUBTRACT'; T.links.new(v.outputs[0],s.inputs[0]); T.links.new(n.outputs[0],s.inputs[1]); q=T.nodes.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value=-.04; q.inputs['From Max'].default_value=.05; T.links.new(s.outputs[0],q.inputs['Value']); x=T.nodes.new('ShaderNodeMixShader'); T.links.new(q.outputs[0],x.inputs[0]); T.links.new(a,x.inputs[1]); T.links.new(c.outputs[0],x.inputs[2]); T.links.new(x.outputs[0],o.inputs[0]); b.data.materials[1]=m
    def posa(k): v.outputs[0].default_value=.22+.74*k
    return posa
@ripresa
def e04_carta():
    tavolo_vero(eval(_evm('CAM4C','((-3.5,34,33),(-5.4,6.6,1.6),58,11,(-5.5,8,1))')),tazza=False); b=bic4(); gs=guarn_sede(); gs.parent=b; pul=velo4(b); o=carta_stropicciata(.235,4); o['nome']='carta'; m=o.data.materials[0]; k=N(m); L=k.t.links; col=k.b.inputs['Base Color']; tc=k('ShaderNodeTexCoord').outputs['Object']; nz=k('ShaderNodeTexNoise',{'Vector':tc,'Scale':6.,'Detail':5.}); so=k('ShaderNodeValue'); a_=k('ShaderNodeMath',{0:nz.outputs[0],1:so.outputs[0]},operation='ADD'); r_=k('ShaderNodeMapRange',{'Value':a_.outputs[0],'From Min':1.02,'From Max':1.16,'To Min':0.,'To Max':.80}); mx=k('ShaderNodeMix',{0:r_.outputs[0]},data_type='RGBA'); mx.inputs[6].default_value=(.90,.895,.87,1); mx.inputs[7].default_value=(.20,.155,.085,1); L.new(mx.outputs[2],col)
    Vb=np.array([v.co[:] for v in o.data.vertices]); Vc=np.c_[Vb[:,0],Vb[:,2],-Vb[:,1]]/K; q=Vector((0,1,0)).rotation_difference(AX4); TB=Matrix.Translation(FO4)@q.to_matrix().to_4x4(); TBi=TB.inverted(); o.matrix_world=W0@TB@W0.inverted()
    def anim(f):
        e=sm(fra(f,2,16)); u=min(1,max(0,fra(f,66,82)))**1.6; h=sm(fra(f,40,50)); a=max(0,f-15)*.40; r=1.0 if f<40 else mix(1.0,1.6,h); y=mix(17,2.3,e)+(mix(0,5.4,h) if f>=40 else .9*math.sin(max(0,f-15)*.21)**2)+u*15; Mo=np.array(Matrix.Translation((r*math.cos(a),y,r*math.sin(a)))@Matrix.Rotation(a*1.25,4,'Y')); Vt=nel_bic4(Vc@Mo[:3,:3].T+Mo[:3,3]); o.data.vertices.foreach_set('co',(np.c_[Vt[:,0],-Vt[:,2],Vt[:,1]]*K).astype(np.float32).ravel()); o.data.update(); so.outputs[0].default_value=.34+.25*sm(fra(f,17,58)); pul(sm(fra(f,16,58)))
    return dict(n=86,anim=anim,camp=12,lastra=60,mobili=[o,b]+list(b.children),mar=.03)
@ripresa
def e04_guarn():
    tavolo_vero(eval(_evm('CAM4H','((-3.5,34,33),(-5.4,6.6,1.6),58,11,(-5.5,8,1))')),tazza=False); b=bic4(False); g=guarn_sede(); bpy.context.view_layer.update(); B0=b.matrix_world.copy(); c0=Matrix.Translation((0,0,-.262))
    alto=Vector(v3(*(BO4+AX4*1.4+Vector((5.6,.0,6.0))))); vis=Vector(v3(-3.5,34,33))-alto; G1=Matrix.Translation(alto)@Vector((0,0,1)).rotation_difference(vis.normalized()+Vector((.35,.1,.25))).to_matrix().to_4x4()
    def anim(f):
        su=sm(fra(f,3,17)); la=sm(fra(f,17,30)); gu=math.sin(max(0,min(1,fra(f,30,46)))*2*math.pi)*.42; gi=sm(fra(f,48,61)); ps=sm(fra(f,61,74)); k=la*(1-gi); h=.62*su*(1-ps); A=B0@Matrix.Translation((0,0,h))@c0; p=A.translation.lerp(G1.translation,k); q=A.to_quaternion().slerp(G1.to_quaternion(),k); g.matrix_world=Matrix.Translation(p)@q.to_matrix().to_4x4()@Matrix.Rotation(gu,4,'X')@c0.inverted()
    return dict(n=84,anim=anim,camp=12,lastra=64,mobili=[g],mar=.03)
exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals()) if 'Mano' not in globals() else None
def tiene_corpo():
    H=Mano('left',k=.1); H.presa((0,0,(Q['testa0']+Q['testa1'])/2+.05),(0,0,1),(-.75,-.65,0),3.6); return H
def con_mano(nome):
    v=R[nome]
    def r():
        d=v(); tiene_corpo(); return d
    r.__name__=nome; R[nome]=r
for _n in ('n_svita','n_avvita'): con_mano(_n)

exec(compile(open('/home/claude/corso/lezioni/E04/nuove18.py').read(),'nuove18.py','exec'),globals())

exec(compile(open('/home/claude/corso/lezioni/E04/nuove27.py').read(),'nuove27.py','exec'),globals())

_U4=dict(globals()); exec(compile(open('/home/claude/corso/lezioni/E04/unico.py').read(),'unico.py','exec'),_U4)
exec(compile(open('/home/claude/corso/lezioni/E04/unico_sopra.py').read(),'unico_sopra.py','exec'),_U4)
