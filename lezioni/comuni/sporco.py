
from mathutils import noise as NZ_
def rum(x,y,z,o=4): return NZ_.fractal(Vector((x,y,z)),1.0,2.0,o,noise_basis='PERLIN_NEW')
def melma_vera(nome='melma_v',chiara=1.):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,r=.24,coat=.75,spec=.55,sss=.03); tc=n('ShaderNodeNewGeometry').outputs['Position']; t=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':7.5,'Detail':9.0,'Roughness':.63,'Distortion':.7}); c=n('ShaderNodeValToRGB',{0:t.outputs[0]}); e=c.color_ramp.elements; e[0].position=.30; e[0].color=(.012,.010,.007,1); e[1].position=.74; e[1].color=(.23*chiara,.205*chiara,.155*chiara,1)
    for p,q in ((.47,(.040,.032,.020,1)),(.60,(.105*chiara,.083*chiara,.050*chiara,1))): x=e.new(p); x.color=q
    n.su('Base Color',c.outputs[0]); r=n('ShaderNodeMapRange',{'Value':t.outputs[0],'From Min':.35,'From Max':.7,'To Min':.13,'To Max':.46}); n.su('Roughness',r.outputs[0]); f=n('ShaderNodeTexNoise',{'Vector':tc,'Scale':42.,'Detail':6.0,'Roughness':.6}); b1=n('ShaderNodeBump',{'Height':t.outputs[0],'Strength':.75,'Distance':.045}); b2=n('ShaderNodeBump',{'Height':f.outputs[0],'Strength':.45,'Distance':.010,'Normal':b1.outputs[0]}); n.su('Normal',b2.outputs[0]); return m
def capelli(L,nome='capelli',r=.0026,col=(.030,.019,.011)):
    m=bpy.data.materials.get('capello_v') or mat('capello_v',c=col,r=.34,spec=.6,coat=.3)[0]; V=[]; F=[]; k=5
    for P in L:
        P=np.array([tuple(p) for p in P],float); n=len(P)
        if n<3: continue
        T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; U=np.cross(T,(0.31,.17,.93)); U/=np.linalg.norm(U,axis=1)[:,None]+1e-9; W_=np.cross(T,U); b=len(V)
        for i in range(n):
            q=r*(1-.55*(i/(n-1)))
            for j in range(k): a=2*math.pi*j/k; V.append(tuple(P[i]+q*(U[i]*math.cos(a)+W_[i]*math.sin(a))))
        F+=[(b+i*k+j,b+i*k+(j+1)%k,b+(i+1)*k+(j+1)%k,b+(i+1)*k+j) for i in range(n-1) for j in range(k)]
    o=oggetto(nome,V,F,m); o['nome']='capelli'; return o
def ricciolo(p,d,lung,seme,n=26,giro=2.2,pav=None):
    rg=np.random.default_rng(seme); p=np.array(p,float); d=np.array(d,float); d/=np.linalg.norm(d)+1e-9; L=[tuple(p)]; w=rg.normal(size=3)*giro
    for i in range(n):
        w+=rg.normal(size=3)*giro*.35; d=d+np.cross(w,d)*lung/n*3.2; d/=np.linalg.norm(d)+1e-9; p=p+d*lung/n
        if pav is not None: p[2]=max(p[2],pav(p[0],p[1])+.002)
        L.append(tuple(p))
    return L
class Cumulo:
    def __init__(s,R=.330,z0=4.062,h=.42,seme=3,meta=True,cx=0.,cy=0.,crat=.13,rc=.145,nr=44,nt=88,nome='melma',spigolo=.07):
        s.R,s.z0,s.h,s.seme,s.cx,s.cy,s.crat,s.rc,s.sp=R,z0,h,seme,cx,cy,crat,rc,spigolo; m=melma_vera(); A=np.linspace(0,math.pi,nt+1) if meta else np.linspace(0,2*math.pi,nt+1)[:-1]; V=[(cx,cy,s.z(0,0))]; F=[]; na=len(A)
        for i in range(1,nr+1):
            r=R*i/nr
            for a in A: x,y=r*math.cos(a),r*math.sin(a); V.append((cx+x,cy+y,s.z(x,y)))
        q=lambda i,j: 1+(i-1)*na+(j%na if not meta else j); J=range(na-1) if meta else range(na)
        F=[(0,q(1,j),q(1,j+1)) for j in J]+[(q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)) for i in range(1,nr) for j in J]; s.o=nm(oggetto('melma_c',V,F,m),nome); s.O=[s.o]
        if meta:
            X=np.linspace(-R,R,90); su=[(x,s.z(x,0.)) for x in X]; giu=[(x,z0+(0 if abs(x)<R-spigolo else spigolo-math.sqrt(max(0,spigolo**2-(abs(x)-(R-spigolo))**2)))) for x in X]; V2=[(cx+x,cy-.0015,z) for x,z in su+giu]; n=len(X); s.f=nm(oggetto('melma_f',V2,[(i,n+i,n+i+1,i+1) for i in range(n-1)],m,False),nome); s.O.append(s.f)
    def z(s,x,y):
        r=math.hypot(x,y); e=1-(max(0,r-(s.R-.05))/.05)**2*.0; b=.70+.30*min(1,r/s.R)**1.6; g=rum(x*6.0+s.seme,y*6.0,s.seme*1.7,4)*.24+rum(x*17+s.seme*2,y*17,s.seme,3)*.075; return s.z0+max(.03,s.h*(b+g)*e-s.crat*math.exp(-(r/s.rc)**2))
class Strato:
    def __init__(s,R=.327,za=4.36,zb=5.08,sp=.085,seme=5,cx=0.,cy=0.,nz=54,nt=72,nome='melma'):
        s.R,s.za,s.zb,s.sp,s.seme,s.cx,s.cy,s.nz,s.nt=R,za,zb,sp,seme,cx,cy,nz,nt; m=melma_vera(); s.A=np.linspace(0,math.pi,nt+1); s.Z=np.linspace(za,zb,nz+1); T=np.zeros((nz+1,nt+1))
        for i,z in enumerate(s.Z):
            u=(z-za)/(zb-za); p=min(1,(1-u)/.16)**.6*(.62+.38*math.cos(u*2.6))
            for j,a in enumerate(s.A): T[i,j]=max(.004,sp*p*(1+.62*rum(math.cos(a)*1.7+seme,math.sin(a)*1.7,z*4.2,4)+.22*rum(math.cos(a)*5.5+seme*2,math.sin(a)*5.5,z*13,3)))
        s.T=T; na=nt+1; F=[(i*na+j,i*na+j+1,(i+1)*na+j+1,(i+1)*na+j) for i in range(nz) for j in range(nt)]; s.o=nm(oggetto('melma_p',[(0,0,0)]*((nz+1)*na),F,m),nome); s.lati=[]
        for k in (0,1): s.lati.append(nm(oggetto('melma_l',[(0,0,0)]*(2*(nz+1)),[(i,i+1,nz+1+i+1,nz+1+i) for i in range(nz)],m,False),nome))
        s.O=[s.o]+s.lati; s.posa(1.)
    def posa(s,k):
        k=np.broadcast_to(np.asarray(k,float),(s.nz+1,))[:,None]; T=np.maximum(s.T*k,.0006); r=s.R-T; X=s.cx+r*np.cos(s.A)[None,:]; Y=s.cy+r*np.sin(s.A)[None,:]; Zz=np.repeat(s.Z[:,None],s.nt+1,1); C=np.stack([X,Y,Zz],2).reshape(-1,3).astype(np.float32); s.o.data.vertices.foreach_set('co',C.ravel()); s.o.data.update()
        for g,(o,j) in enumerate(zip(s.lati,(0,s.nt))):
            v=1 if j==0 else -1; a=np.stack([np.full(s.nz+1,s.cx+v*s.R),np.full(s.nz+1,s.cy-.0015),s.Z],1); b=np.stack([s.cx+v*(s.R-T[:,j]),np.full(s.nz+1,s.cy-.0015),s.Z],1); o.data.vertices.foreach_set('co',np.r_[a,b].astype(np.float32).ravel()); o.data.update()
        vis=bool(k.max()<.03); [setattr(o,'hide_render',vis) for o in s.O]
class Massa:
    def __init__(s,n,nome='melma',ris=.028):
        s.b=bpy.data.metaballs.new('mb'); s.b.resolution=ris; s.b.render_resolution=ris; s.b.threshold=.42; s.mo=bpy.data.objects.new('mb_melma',s.b); bpy.context.scene.collection.objects.link(s.mo); s.E=[s.b.elements.new() for _ in range(n)]; s.o=nm(oggetto('massa_melma',[(0,0,0),(.001,0,0),(0,.001,0)],[(0,1,2)],melma_vera()),nome); s.mo.hide_render=True
    def posa(s,P):
        for e,p in zip(s.E,P): e.co=p[:3]; e.radius=max(1e-4,p[3]*1.75); e.hide=p[3]<=0
        s.mo.hide_render=False; s.mo.hide_viewport=False; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(s.mo.evaluated_get(dg)); s.mo.hide_render=True; vecchia=s.o.data
        if len(me.vertices)<3: s.o.hide_render=True; bpy.data.meshes.remove(me); return
        me.materials.clear(); me.materials.append(melma_vera()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); s.o.data=me; s.o.hide_render=False; bpy.data.meshes.remove(vecchia)
# ---------- carta da cucina ----------
def carta_mat_v(nome='carta_vera'):
    m=bpy.data.materials.get(nome)
    if m: return m
    m,n=mat(nome,c=(.90,.895,.87),r=.86,sss=.12); uv=n('ShaderNodeTexCoord').outputs['UV']; se=n('ShaderNodeSeparateXYZ',{0:uv}); G_=2*math.pi*21
    def onda(a,b): s_=n('ShaderNodeMath',{0:se.outputs[0],1:a*G_},operation='MULTIPLY'); r_=n('ShaderNodeMath',{0:se.outputs[1],1:b*G_},operation='MULTIPLY'); q_=n('ShaderNodeMath',{0:s_.outputs[0],1:r_.outputs[0]},operation='ADD'); return n('ShaderNodeMath',{0:q_.outputs[0]},operation='COSINE').outputs[0]
    k=n('ShaderNodeMath',{0:onda(1.,.58),1:onda(-1.,.58)},operation='ADD'); q=n('ShaderNodeMapRange',{'Value':k.outputs[0],'From Min':1.15,'From Max':1.75,'To Min':1.,'To Max':0.},interpolation_type='SMOOTHSTEP'); f=n('ShaderNodeTexNoise',{'Vector':uv,'Scale':120.,'Detail':3.}); b1=n('ShaderNodeBump',{'Height':q.outputs[0],'Strength':.6,'Distance':.010}); b2=n('ShaderNodeBump',{'Height':f.outputs[0],'Strength':.14,'Distance':.004,'Normal':b1.outputs[0]}); n.su('Normal',b2.outputs[0]); return m
def carta_stropicciata(r,seme=4,n=78,nome='carta'):
    NZ_.seed_set(int(seme)); V=[]; U=[]; q=Vector((seme*3.17,seme*1.31,seme*.77)); piega=lambda p,f,s: Vector([abs(((c*f+s*k)%2)-1)*2-1 for k,c in enumerate(p)])
    for j in range(n):
        for i in range(n):
            a=Vector((i/(n-1)*2-1,j/(n-1)*2-1,0)); g=NZ_.noise_vector(a*1.05+q)*1.15+NZ_.noise_vector(a*2.3+q*2)*.50; c=NZ_.cell_vector(a*2.6+q)*.0
            f=Vector([1-2*abs(x) for x in NZ_.noise_vector(a*3.4+q*3)])*.24+Vector([1-2*abs(x) for x in NZ_.noise_vector(a*7.5+q*5)])*.085; p=g+f+Vector((a.x,a.y,0))*.40+c; V.append(tuple(p)); U.append((i/(n-1),j/(n-1)))
    P=np.array(V); P-=P.mean(0); P*=r/np.percentile(np.linalg.norm(P,axis=1),92); F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; o=oggetto('carta_v',P.tolist(),F,carta_mat_v(),True); uv=o.data.uv_layers.new(name='UV'); L=np.empty(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L); uv.data.foreach_set('uv',np.array(U)[L].ravel()); sp=o.modifiers.new('s','SOLIDIFY'); sp.thickness=.006; sp.offset=0; o['nome']=nome; return o
class Fascia:
    def __init__(s,R=3.78,L=20.,H=6.2,nome='carta',ns=96,nh=22,seme=2):
        s.R,s.L,s.H,s.ns,s.nh,s.sm=R,L,H,ns,nh,seme; s.S=np.linspace(-L/2,L/2,ns); s.Q=np.linspace(-H/2,H/2,nh); s.B=np.array([[rum(x*.11+seme,z*.13,seme,4)*.55+rum(x*.42+seme,z*.38,seme*2,3)*.20 for z in s.Q] for x in s.S]); F=[(i*nh+j,(i+1)*nh+j,(i+1)*nh+j+1,i*nh+j+1) for i in range(ns-1) for j in range(nh-1)]; s.o=oggetto('fascia',[(0,0,0)]*(ns*nh),F,carta_mat_v(),True); uv=s.o.data.uv_layers.new(name='UV'); L_=np.empty(len(s.o.data.loops),int); s.o.data.loops.foreach_get('vertex_index',L_); U=np.array([((x+L/2)/22.,(z+H/2)/22.) for x in s.S for z in s.Q]); uv.data.foreach_set('uv',U[L_].ravel()); m=s.o.modifiers.new('s','SOLIDIFY'); m.thickness=.004; m.offset=1; s.o['nome']=nome; s.P1=np.array([[rum(x*.33+z*.45+seme*5,z*.22,seme,2) for z in s.Q] for x in s.S]); s.P2=np.array([[rum(x*.30-z*.60+seme*8,z*.18,seme*2,2) for z in s.Q] for x in s.S])
    def posa(s,c,w,giro=0.,incl=0.,stropiccia=1.):
        w=max(.02,w); ro=s.R/w; a=s.S/ro; g=(s.S/s.L+.5); st=np.array([rum(x*.55+s.sm,1.7,s.sm*3,3) for x in s.S]); sov=np.where(np.abs(s.S)>math.pi*s.R*.93,.22,0.)*w*(s.S>0); r=ro+sov[:,None]+s.B*stropiccia*(.35+.65*(1-w)); r=r+stropiccia*(.15*(1-np.abs(s.P1)/.16).clip(0,1)**1.5+.12*(1-np.abs(s.P2)/.13).clip(0,1)**1.5)*(.55+.45*(1-w)); X=r*np.sin(a)[:,None]; Zc=r*np.cos(a)[:,None]-ro+s.R; Y=np.repeat(s.Q[None,:],s.ns,0)*(1+.05*st[:,None])+.10*np.sin(a*3)[:,None]; M=Matrix.Rotation(math.radians(giro),3,'Y')@Matrix.Rotation(math.radians(incl),3,'X'); P=np.stack([X,Y,Zc],2).reshape(-1,3)@np.array(M).T+np.array(c); C=np.c_[P[:,0],-P[:,2],P[:,1]]*K; s.o.data.vertices.foreach_set('co',C.astype(np.float32).ravel()); s.o.data.update()

# ---------- la melma che cade a pezzi: zolle vere (non palline), con capelli attaccati ----------
def melma_ogg():
    m=bpy.data.materials.get('melma_o')
    if m: return m
    a=melma_vera(); m=a.copy(); m.name='melma_o'; T_=m.node_tree; g=[n for n in T_.nodes if n.type=='NEW_GEOMETRY'][0]; tc=T_.nodes.new('ShaderNodeTexCoord'); L=[l.to_socket for l in g.outputs['Position'].links]; [T_.links.new(tc.outputs['Object'],s_) for s_ in L]; return m
def zolla(rx,ry,rz,seme=1,peli=4,nome='melma',sudd=5):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sudd,radius=1); s=seme*3.7
    for v in bm.verts:
        c=v.co.copy(); d=1+.42*rum(c.x*1.15+s,c.y*1.15,c.z*1.15,2)+.20*rum(c.x*2.6+s,c.y*2.6+s,c.z*2.6,2)+.05*rum(c.x*7+s,c.y*7,c.z*7,2); v.co=Vector((c.x*d*rx,c.y*d*rz,c.z*d*ry))
    me=bpy.data.meshes.new('zolla'); bm.to_mesh(me); V=[tuple(v.co) for v in bm.verts]; bm.free(); me.materials.append(melma_ogg()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('zolla',me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; o.rotation_mode='QUATERNION'
    if peli:
        rg=np.random.default_rng(seme+90); L=[]
        for i in range(peli): q=V[int(rg.integers(len(V)))]; q=Vector(q); L.append(ricciolo(tuple(q*.93),tuple(q.normalized()+Vector(rg.normal(size=3))*.5),rg.uniform(.16,.42),seme*50+i,n=22,giro=2.4))
        h=capelli(L); h.parent=o
    return o

class Getto:
    def __init__(s,m,q=22.,v0=28.,seme=1,nome='acqua',n=150,k=18,storto=.10,rompe=.10,lato=2.2): s.m,s.q,s.v0,s.seme,s.n,s.k,s.st,s.ro,s.la=m,q,v0,seme,n,k,storto,rompe,lato; F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]; s.o=oggetto('filo',[(0,0,-9)]*(n*k),F,m); s.o['nome']=nome; s.a=np.linspace(0,2*math.pi,k,endpoint=False)
    def posa(s,f,p,fondo,da,a,apre=8.,chiude=22.):
        h=max(.1,p[1]-fondo); T=(-s.v0+math.sqrt(s.v0**2+1960*h))/980.; tau=np.linspace(0,1,s.n)**.8*T; te=f/24.-tau; ff=te*24; Q=np.clip((ff-da)/apre,0,1)*np.clip((a-ff)/chiude,0,1); vivo=(ff>da)&(ff<a); s.o.hide_render=not bool(vivo.any())
        if s.o.hide_render: return
        N1=np.array([rum(x*7.3+s.seme*9,s.seme,1.3,3) for x in te]); N2=np.array([rum(x*3.1+s.seme*5,2.1,s.seme,2) for x in te]); N3=np.array([rum(x*3.4+s.seme*7,s.seme*2,4.1,2) for x in te]); N4=np.array([rum(x*19+s.seme*3,s.seme*4,.7,2) for x in te])
        v=s.v0+980*tau; r=np.sqrt(np.maximum(s.q*Q,0)/(math.pi*v)); cr=np.exp(tau/T*2.2)*s.ro; r=r*np.clip(1+cr*(1.5*N1+1.1*N4),0,2.0); r=r*(.45+.55*np.clip((s.v0*tau+490*tau*tau)/1.1,0,1)); r=np.where(vivo,r,0); r=np.where(r<.035,0,r); X=p[0]+s.st*N2+s.la*N3*tau; Z=p[2]+s.st*N3*.7+s.la*N2*tau*.8; Y=p[1]-s.v0*tau-490*tau*tau; el=1+.22*N4; ang=s.a[None,:]+(N3*2.)[:,None]; C=np.stack([X[:,None]+(r*el)[:,None]*np.cos(ang),-(Z[:,None]+(r/np.maximum(el,.5))[:,None]*np.sin(ang)),np.repeat(Y[:,None],s.k,1)],2)*K; s.o.data.vertices.foreach_set('co',C.reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
        s.piede=(float(X[-1]),float(Z[-1]),float(r[-1]))

class Velo_t:
    def __init__(s,m,prof,cx=0.,cz=26.,a0=-150.,a1=-35.,na=150,nome='acqua'):
        P=np.array(prof,float); l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s.nl=70; q=np.linspace(0,l[-1],s.nl); s.R=np.interp(q,l,P[:,0]); s.Y=np.interp(q,l,P[:,1]); s.L=q; s.lu=l[-1]; dR,dY=np.gradient(s.R,q),np.gradient(s.Y,q); s.nr,s.ny=-dY,dR; s.A=np.radians(np.linspace(a0,a1,na)); s.na=na; s.cx,s.cz=cx,cz; F=[(i*na+j,(i+1)*na+j,(i+1)*na+j+1,i*na+j+1) for i in range(s.nl-1) for j in range(na-1)]; s.o=oggetto('velo_t',[(0,0,-9)]*(s.nl*na),F,m); s.o['nome']=nome
    def posa(s,f,rivoli,sp=.115):
        T=np.zeros((s.nl,s.na)); u=s.L[:,None]/s.lu; arc=s.A[None,:]*np.maximum(s.R,1.)[:,None]
        for a,w,t0,t1,sd in rivoli:
            te=np.clip((f-t0)/9.,0,1); via=np.clip((f-t1)/16.,0,1); fr=te*1.12*s.lu; c=math.radians(a)*s.R+np.array([.30*rum(x*.55+sd,sd,f*.012,2)*min(1,x) for x in s.L]); W_=w*(1.25-.45*u[:,0]+.30*u[:,0]**6)*(1-.72*via)*np.clip((fr-s.L)/.5,0,1)**.5+1e-6; d=(arc-c[:,None])/W_[:,None]; g=np.where(np.abs(d)<1,(1-d*d)**.75,0); on=1+.30*np.array([rum(x*1.1-f*.16+sd*3,sd,.5,2) for x in s.L]); go=1+.55*np.exp(-((s.L-min(fr,s.lu))/.35)**2); T=np.maximum(T,g*(on*go)[:,None]*(1-.55*via)*(te>0))
        h=np.where(T>.02,sp*T,-.06); r=s.R[:,None]+h*s.nr[:,None]; y=s.Y[:,None]+h*s.ny[:,None]; X=s.cx+r*np.cos(s.A)[None,:]; Z=s.cz-r*np.sin(s.A)[None,:]; C=np.stack([X,-Z,np.broadcast_to(y,X.shape)],2)*K; s.o.data.vertices.foreach_set('co',C.reshape(-1,3).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=bool(T.max()<.03)

def nella_tazza(V,q=.12,pareti=((.65,2.66),(1.1,2.68),(2.95,2.70),(3.25,3.34),(9.,3.36))):
    V=V.copy(); y=V[:,1]; y=np.where(y<.72+q,.72+q*np.exp((y-.72-q)/1.2),y); r=np.hypot(V[:,0],V[:,2]); R=np.interp(y,[a for a,_ in pareti],[b for _,b in pareti])-.04; k=np.where(y<4.7,np.where(r>R-.35,(R-.35+.35*(1-np.exp(-(r-R+.35)/.35)))/np.maximum(r,1e-6),1.),1.); V[:,0]*=k; V[:,2]*=k; V[:,1]=y; return V

def apri_muro(muro,x0,x1,y0,y1,fondo=-12.4,seme=3,bordo=(1.5,.6),tubo=None):
    if 'Campo' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/parete.py').read(),'parete.py','exec'),globals())
    C=Campo(x0-2.5,x1+2.5,y0-2.5,y1+2.5,.15,mat_strati(),'muro_aperto'); X,Y=C.X,C.Y; n1=rum2(X,Y,5,seme,5)-.5; n2=rum2(X,Y,1.5,seme+3,4)-.5; n3=rum2(X,Y,9,seme+5,4); n4=rum2(X,Y,.55,seme+7,3)-.5
    b=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))+bordo[0]*n1*2+bordo[1]*n2*2; w=lambda a,l: np.clip((b-a)/l,0,1); liv=lambda H,a,l,z: H*(1-w(a,l))+w(a,l)*z
    can=(Y-y0)/4.6; u=can-np.floor(can); rib=np.exp(-((u-.03)**2)/.004)+np.exp(-((u-.97)**2)/.004); rotta=rum2(X,np.floor(can+.5)*50.,6,seme+11,3); H2=fondo+.7*np.abs(u-.5)**2*4+2.4*np.clip(rib,0,1)*(.25+.75*rotta)+.35*n1+.25*n2; mal=(rum2(X,Y,5,seme+21,4)>.62); H2=np.where(mal,np.maximum(H2,fondo+1.6+.6*n1+.4*n2),H2)
    if tubo: ax_,rt,zt=tubo; dt=np.abs(Y-ax_(X)); H2=np.where(dt<rt+.35,np.minimum(H2,zt-rt-.35+.15*n2),H2)
    H=np.full(X.shape,-.03); H=liv(H,.02,.10,-1.0+.08*n4); H=liv(H,.38+.5*n2,.16,-1.55+.14*n2+.06*n4); H=liv(H,.95+.6*n1,.35,-3.0+.35*n2+.10*n4); H=liv(H,1.35+.8*n1,.55,H2)
    k=lambda a,l: np.clip((a-H)/l,0,1)[...,None]; CER,COLL,INT,LAT,MALT=[np.array(c) for c in ((.66,.47,.33),(.62,.61,.58),(.50,.47,.42),(.47,.175,.085),(.43,.41,.38))]; c=CER*(1-k(-.98,.10))+COLL*k(-.98,.10); c=c*(1-k(-1.62+.12*n2,.14))+INT*k(-1.62+.12*n2,.14); j=k(-3.35+.3*n1,.30); c=c*(1-j)+LAT*(.78+.5*n3[...,None])*j; c=np.where(mal[...,None]&(j>.5),MALT,c); C.metti(H,c*(1+.35*n2[...,None])*(1+.25*n4[...,None]))
    M=(b>-.02).astype(np.uint8); M=cv2.resize(M*255,None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR); L_,_=cv2.findContours((M>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); L_=max(L_,key=cv2.contourArea)[:,0,:].astype(float)[::2]; x_=C.x[0]+(L_[:,0]+.5)/2*.15-.07; y_=C.y[0]+(L_[:,1]+.5)/2*.15-.07; n=len(x_); V=[tuple(v3(a,c_,2.)) for a,c_ in zip(x_,y_)]+[tuple(v3(a,c_,fondo-1.6)) for a,c_ in zip(x_,y_)]
    F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]; q=oggetto('taglia_muro',V,F,None,False); bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(q.data); bm.free(); q.hide_render=True; d=muro.modifiers.new('buco','BOOLEAN'); d.object=q; d.operation='DIFFERENCE'; d.solver='EXACT'; return C

