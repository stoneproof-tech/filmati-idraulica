
def rum_s(n,scala,det=6.,asse='Object'): t=n('ShaderNodeTexCoord'); return n('ShaderNodeTexNoise',{'Vector':t.outputs[asse],'Scale':scala,'Detail':det})
def m_spac(nome,c1,c2,r=.9,scala=3.,forza=.5,dist=.03,sassi=None,k_sassi=2.6):
    m=bpy.data.materials.get('sp_'+nome)
    if m: return m
    m,n=mat('sp_'+nome,c=c1,r=r); g=rum_s(n,scala); mx=n('ShaderNodeMix',{'A':(*c1,1),'B':(*c2,1)},data_type='RGBA'); rg=n('ShaderNodeMapRange',{'Value':g.outputs[0],'From Min':.34,'From Max':.66}); n.t.links.new(rg.outputs[0],mx.inputs[0]); fine_=rum_s(n,scala*7,4.); col=mx.outputs[2]; h=fine_.outputs[0]
    if sassi:
        v=n('ShaderNodeTexVoronoi',{'Vector':n('ShaderNodeTexCoord').outputs['Object'],'Scale':k_sassi}); s=n('ShaderNodeMapRange',{'Value':v.outputs['Distance'],'From Min':.30,'From Max':.24}); cs=n('ShaderNodeMix',{'A':(*sassi[0],1),'B':(*sassi[1],1)},data_type='RGBA'); sx=n('ShaderNodeSeparateColor',{0:v.outputs['Color']}); n.t.links.new(sx.outputs[0],cs.inputs[0]); m2=n('ShaderNodeMix',data_type='RGBA'); n.t.links.new(s.outputs[0],m2.inputs[0]); n.t.links.new(col,m2.inputs[6]); n.t.links.new(cs.outputs[2],m2.inputs[7]); col=m2.outputs[2]
    n.su('Base Color',col); b=n('ShaderNodeBump',{'Height':h,'Strength':forza,'Distance':dist}); n.su('Normal',b.outputs[0]); return m
def M_CEM(): return m_spac('cemento',(.36,.35,.335),(.46,.45,.43),.93,2.2,.6,.03,((.30,.29,.28),(.62,.60,.57)),3.4)
def M_MAS(): return m_spac('massetto',(.50,.48,.445),(.59,.57,.53),.95,4.,.8,.03,((.44,.42,.38),(.66,.64,.60)),9.)
def M_LAT(): return m_spac('laterizio',(.50,.19,.085),(.60,.26,.125),.88,3.,.5,.02)
def M_INT(): return m_spac('intonaco',(.74,.71,.64),(.80,.77,.71),.92,2.,.35,.015)
def M_MALTA(): return m_spac('malta',(.42,.41,.385),(.52,.505,.475),.95,5.,.8,.03)
def M_PARETE(c=(.78,.72,.62)): return m_spac('parete%.2f%.2f'%(c[0],c[2]),c,tuple(min(1,q*1.05) for q in c),.85,1.2,.12,.01)
def smalto_s(c,nome):
    m=bpy.data.materials.get('sm_'+nome)
    if m: return m
    m,n=mat('sm_'+nome,c=c,r=.12,coat=.35,spec=.5); oi=n('ShaderNodeObjectInfo'); q=n('ShaderNodeMapRange',{'Value':oi.outputs['Random'],'To Min':.90,'To Max':1.07}); h=n('ShaderNodeHueSaturation',{'Color':(*c,1),'Value':1.}); n.t.links.new(q.outputs[0],h.inputs['Value']); n.su('Base Color',h.outputs[0]); g=rum_s(n,1.4,2.); b=n('ShaderNodeBump',{'Height':g.outputs[0],'Strength':.08,'Distance':.04}); n.su('Normal',b.outputs[0]); return m
def bl(nome,x0,x1,y0,y1,z0,z1,m,sm=.12): o=scatola(nome,v3((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(abs(x1-x0)*K,abs(z1-z0)*K,abs(y1-y0)*K),m,sm*K); o['nome']=nome; return o
def pignatta(x0,x1,y0,y1,z0,z1,nx=4,ny=2,s=1.1,m=None,nome='solaio'):
    m=m or M_LAT(); w=(x1-x0-s)/nx; h=(y1-y0-s)/ny; O=[bl(nome,x0+i*w,x0+i*w+s,y0,y1,z0,z1,m,.10) for i in range(nx+1)]+[bl(nome,x0+.2,x1-.2,y0+j*h,y0+j*h+s,z0,z1-.03,m,.10) for j in range(ny+1)]; O.append(bl(nome,x0+.3,x1-.3,y0+.3,y1-.3,z0-.6,z0+.6,mat('buio_s',c=(.05,.02,.01),r=1.)[0])); return O
def solaio(x0,x1,y0,y1,z0,z1,passo=50.,trave=10.,cappa=4.,parti=None,nome='solaio'):
    c=M_CEM(); bl('cappa',x0,x1,y1-cappa,y1,z0,z1,c); x=x0
    while x<x1:
        a=min(x1,x+trave); bl('travetto',x,a,y0,y1-cappa+.05,z0,z1-.02,c); b=min(x1,x+passo)
        if b-a>6: n=max(1,round((b-a)/10)); pignatta(a,b,y0,y1-cappa,z0,z1-.01,n,2,nome=nome)
        x+=passo
def mattonelle(x0,x1,z0,z1,y,lato,m,fuga=.3,sp=1.,nome='piastrelle',vert=False,z=0.):
    O=[]; st=mat('fuga_s',c=(.62,.60,.56),r=.9)[0]; O.append(bl('fughe',x0,x1,y-sp,y-.15,z0,z1,st,.0) if not vert else bl('fughe',x0,x1,z0,z1,z-sp,z-.15,st,.0)); x=x0
    while x<x1-.5:
        q=z0
        while q<z1-.5:
            a,b,c,d=x+fuga/2,min(x1,x+lato)-fuga/2,q+fuga/2,min(z1,q+lato)-fuga/2
            if b-a>.8 and d-c>.8: O.append(bl(nome,a,b,y-sp+.02,y,c,d,m,.09) if not vert else bl(nome,a,b,c,d,z-sp+.02,z,m,.09))
            q+=lato
        x+=lato
    return O
def scava(o,taglia):
    for t in taglia:
        q=o.modifiers.new('b','BOOLEAN'); q.operation='DIFFERENCE'; q.object=t; q.solver='EXACT'; t.hide_render=True; t.hide_viewport=False
    bpy.context.view_layer.update(); d=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(d)); o.modifiers.clear(); o.data=me; [bpy.data.objects.remove(t) for t in taglia]; return o
def tubo_s(P,r,sp,m,nome,smussa=2.,n=48,cavo=True):
    C=[tuple(p) for p in curva([Vector(p) for p in P],.5,smussa)] if len(P)>2 else [tuple(p) for p in P]; C=[Vector(c) for c in C]; V=[]; F=[]; up=Vector((0,0,1)); A=[]
    for i,c in enumerate(C):
        t=(C[min(i+1,len(C)-1)]-C[max(0,i-1)]).normalized(); a=t.cross(up); a=a.normalized() if a.length>1e-4 else Vector((1,0,0)); A.append((c,a,a.cross(t).normalized()))
    for rr in ((r,r-sp) if cavo else (r,)):
        for c,a,b in A: V+=[tuple(v3(*(c+a*(rr*math.cos(2*math.pi*k/n))+b*(rr*math.sin(2*math.pi*k/n))))) for k in range(n)]
    m_=len(C)
    for q in range(2 if cavo else 1):
        for i in range(m_-1):
            for k in range(n): f=(q*m_*n+i*n+k,q*m_*n+i*n+(k+1)%n,q*m_*n+(i+1)*n+(k+1)%n,q*m_*n+(i+1)*n+k); F.append(f if q else f[::-1])
    for i in ((0,m_-1) if cavo else ()):
        for k in range(n): F.append((i*n+k,i*n+(k+1)%n,m_*n+i*n+(k+1)%n,m_*n+i*n+k))
    if not cavo: F+=[tuple(range(n)),tuple((m_-1)*n+k for k in range(n))]
    o=oggetto(nome,V,F,m); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(e,'smooth',e.calc_face_angle(0)<.7) for e in bm.edges]; bm.to_mesh(o.data); bm.free(); return o
def torn_s(nome,P,m,c=(0,0,0),da=0.,a=2*math.pi,n=72,liscio=True):
    giro_=abs(a-da-2*math.pi)<1e-6; k=n if giro_ else n+1; q=len(P); V=[tuple(v3(c[0]+r*math.cos(da+(a-da)*i/n),c[1]+y,c[2]-r*math.sin(da+(a-da)*i/n))) for i in range(k) for r,y in P]; F=[(i*q+j,i*q+(j+1)%q,((i+1)%k)*q+(j+1)%q,((i+1)%k)*q+j) for i in range(n) for j in range(q)]
    if not giro_: F+=[tuple(range(q))[::-1],tuple((k-1)*q+j for j in range(q))]
    o=oggetto(nome,V,F,m,liscio); o['nome']=nome; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); [setattr(e,'smooth',e.calc_face_angle(0)<.7) for e in bm.edges]; bm.to_mesh(o.data); bm.free(); return o
class Velo:
    def __init__(s,x0,x1,y0,y1,z=.06,r=.18,c=(.085,.068,.046),nome='bagnato',forza=.72,buchi=()):
        s.x0,s.y0,s.r=x0,y0,r; s.w,s.h=int((x1-x0)/r),int((y1-y0)/r); s.X,s.Y=np.meshgrid(x0+(np.arange(s.w)+.5)*r,y0+(np.arange(s.h)+.5)*r); rg=np.random.default_rng(5); s.N=sum(cv2.resize(rg.normal(0,1,(max(2,int(s.h*r/g)),max(2,int(s.w*r/g)))).astype(np.float32),(s.w,s.h),interpolation=cv2.INTER_CUBIC)*k for g,k in ((9.,.9),(4.,.6),(1.6,.35),(.7,.18)))
        s.ok=np.ones((s.h,s.w),np.float32)
        for a,b,e,d in buchi: s.ok[(s.X>a)&(s.X<b)&(s.Y>e)&(s.Y<d)]=0
        m=bpy.data.materials.new('velo_'+nome); n=N(m); t=n('ShaderNodeTexImage'); s.nodo=t; t.extension='CLIP'; n.su('Base Color',(*c,1)); n.su('Roughness',.38); a=n('ShaderNodeMath',{0:t.outputs[1],1:forza},operation='MULTIPLY'); n.su('Alpha',a.outputs[0]); s.m=m
        V=[v3(x0,y0,z),v3(x1,y0,z),v3(x1,y1,z),v3(x0,y1,z)]; s.o=oggetto(nome,V,[(0,1,2,3)],m,False,uv=None); u=s.o.data.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',np.array([(0,0),(1,0),(1,1),(0,1)],np.float32).ravel()); s.o['nome']=nome; s.metti(np.zeros((s.h,s.w),np.float32))
    def lungo(s,P,k,largo,sfuma=2.2):
        P=[np.array(p,float) for p in P]; L=[np.linalg.norm(b-a) for a,b in zip(P,P[1:])]; T=sum(L)*k; D=np.full((s.h,s.w),1e3,np.float32); fatta=0.
        for a,b,l in zip(P,P[1:],L):
            if fatta>=T: break
            q=min(1.,(T-fatta)/l); e=a+(b-a)*q; d=e-a; n2=max(1e-6,float(d@d)); t=np.clip(((s.X-a[0])*d[0]+(s.Y-a[1])*d[1])/n2,0,1); D=np.minimum(D,np.hypot(s.X-a[0]-t*d[0],s.Y-a[1]-t*d[1]).astype(np.float32)); fatta+=l
        return np.clip((largo+s.N*largo*.42-D)/sfuma+.5,0,1)
    def metti(s,A):
        Q=np.zeros((s.h,s.w,4),np.float32); Q[...,3]=np.clip(A,0,1)*s.ok; im=bpy.data.images.new('velo',s.w,s.h,alpha=True,float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(Q.ravel()); im.update(); v=s.nodo.image; s.nodo.image=im
        if v: bpy.data.images.remove(v)
def dove_s(x,y,z):
    from bpy_extras.object_utils import world_to_camera_view as w_; bpy.context.view_layer.update(); S=bpy.context.scene; q=w_(S,S.camera,Vector(v3(x,y,z))); return round(q.x,3),round(1-q.y,3)
