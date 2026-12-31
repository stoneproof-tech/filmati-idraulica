


if 'Mano' not in globals(): exec(compile(open('/home/claude/corso/lezioni/comuni/mani.py').read(),'mani.py','exec'),globals())
from mathutils import Quaternion
C10K=eval(_ev('CAM10K','((13,66,80),(14,-4,-3),47,13,(9,-4,3))'))
RIGA10,GIRO10=10.,14.
yc10=lambda x: YT-.03-(np.asarray(x)-3.)*.01574
dB=lambda a: Vector((a[0],-a[2],a[1]))
def rumf(X,Z,g,seme=1):
    from scipy.ndimage import map_coordinates; return map_coordinates(np.random.default_rng(seme).normal(0,1,(128,128)),[np.asarray(Z,float)/g+40,np.asarray(X,float)/g+40],order=3,mode='grid-wrap')
# ---------- il massetto: una rete più fitta dove si lavora, così le rotture hanno il bordo netto ----------
class Terra10:
    def __init__(s,O):
        from scipy.ndimage import map_coordinates
        o,X0,Z0,H0,b0=O['_M']; r=float(X0[0,1]-X0[0,0]); s.xs=np.r_[np.arange(-52,-21,.7),np.arange(-21,36.2,.2),np.arange(36.2,66,.55)]; s.zs=np.r_[np.arange(-42.2,-17,.6),np.arange(-17,17,.2),np.arange(17,46.8,.6)]; X,Z=s.X,s.Z=np.meshgrid(s.xs,s.zs); q=lambda A,o_=1: map_coordinates(A,[(Z-Z0[0,0])/r,(X-X0[0,0])/r],order=o_,mode='nearest'); s.H=np.where((X<34)&(X>-44)&(np.abs(Z)<19),q(H0,3),q(H0))+.07*rumf(X,Z,.5,11); b=s.b=q(b0); s.rr=np.hypot(X-XP,Z)
        global yc10
        t=O['tubo']; B=np.array([tuple(t.matrix_world@v.co) for v in t.data.vertices])/K; xa,xb=B[:,0].min(),B[:,0].max(); ya,yb=[float((B[m,2].min()+B[m,2].max())/2) for m in (B[:,0]<xa+.3,B[:,0]>xb-.3)]; yc10=lambda x: ya+(np.asarray(x)-xa)*(yb-ya)/(xb-xa)
        da=O['dado']; B=np.array([tuple(da.matrix_world@v.co) for v in da.data.vertices])/K; s.dx0,s.dx1,cima=B[:,0].min(),B[:,0].max(),B[:,2].max(); xm=(s.dx0+s.dx1)/2; I=np.maximum(s.H,b); gob=np.exp(-((X-xm)/((s.dx1-s.dx0)/2+.7))**4-(Z/1.5)**4); I=np.maximum(I,(cima+.07)*gob+(1-gob)*-3.5-.05*(1-gob)) if cima>-3.6 else I
        w_=np.clip((7.8-s.rr)/.55,0,1); I=I*(1-w_)+np.minimum(I,-4.0+.12*np.sin(X*2.1+Z))*w_; s.I=np.where(s.rr<5.6,s.H,I); s.rt=np.where(X<s.dx0-.1,2.66,np.where(X<s.dx1+.1,3.2,RT)); s.tubo=np.where((np.abs(Z)<s.rt)&(X>.3),yc10(X)+np.sqrt(np.maximum(0,s.rt**2-Z**2)),-99.)
        s.S=np.maximum(np.where(X>XP,RIGA10-np.abs(Z),-99.),GIRO10-s.rr)
        g=np.clip(1-(np.abs(s.S+.22*rumf(X,Z,1.6,21)+.06*rumf(X,Z,.7,22))/1.36)**2,0,1)**.85; s.prof=(2.05+.25*rumf(X,Z,1.6,23)+.14*rumf(X,Z,.5,24))*g*np.clip((35.-X)/.5,0,1)
        ny,nx=X.shape; I_=np.arange(ny*nx).reshape(ny,nx); F=np.stack([I_[:-1,:-1],I_[1:,:-1],I_[1:,1:],I_[:-1,1:]],-1).reshape(-1,4); me=bpy.data.meshes.new('massetto'); me.vertices.add(nx*ny); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.ravel().astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True)
        m0=o.data.materials[0]; s.m=s.colore(m0); s.mb=s.colore(m0,.42,'briciole10'); me.materials.append(s.m); s.at=me.attributes.new('rotto','FLOAT','POINT'); bpy.data.objects.remove(o); s.o=bpy.data.objects.new('massetto',me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']='massetto'; s.metti(s.I); O['_M']=(s.o,X,Z,s.H,b)
    def colore(s,m,fine=.78,nome='massetto_rotto'):
        m=m.copy(); m.name=nome; t=m.node_tree; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); da=b.inputs['Base Color'].links[0].from_socket; a=t.nodes.new('ShaderNodeAttribute'); a.attribute_name='rotto'; r=t.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=1.; r.inputs['To Max'].default_value=fine; t.links.new(a.outputs['Fac'],r.inputs['Value']); v=t.nodes.new('ShaderNodeVectorMath'); v.operation='SCALE'; t.links.new(da,v.inputs[0]); t.links.new(r.outputs[0],v.inputs['Scale']); t.links.new(v.outputs[0],b.inputs['Base Color']); return m
    def metti(s,H):
        if getattr(s,'A',None) is not None and np.array_equal(H,s.A): return
        s.A=H; me=s.o.data; me.vertices.foreach_set('co',(np.stack([s.X,-s.Z,H],-1)*K).astype(np.float32).ravel()); s.at.data.foreach_set('value',np.clip((s.I-H-.10)/.30,0,1).astype(np.float32).ravel()); me.set_sharp_from_angle(angle=math.radians(38)); me.update()
    def alto(s,x,z,H=None):
        from scipy.ndimage import map_coordinates; return map_coordinates(s.A if H is None else H,[np.interp(z,s.zs,np.arange(len(s.zs))),np.interp(x,s.xs,np.arange(len(s.xs)))],order=1,mode='nearest')
    def ostacoli(s,H):
        return np.maximum(np.maximum(H,s.tubo),np.where(s.rr<6.9,-2.6,-99.))
# ---------- le scaglie: dove si dividono, quanto sono fonde, e i pezzi veri che si staccano ----------

POSTI10=[((-7.4,11.0),(10,15,20),[(-12.0,8.5)],[(-3.3,3.3,20,0)]),
         ((.6,10.3),(29,34),[(-3.4,10.7)],[(-2.2,6.6,-24,1)]),
         ((9.0,5.6),(43,48),[(5.0,5.6)],[(-2.9,7.6,31,0)]),
         ((16.6,5.3),(55,),[(12.8,5.2)],[(-3.4,1.2,-28,0)]),
         ((24.2,5.3),(60,),[(20.4,5.2)],[(-1.4,8.2,22,1)]),
         ((-7.4,-10.9),(67,),[(-12.0,-8.5),(-16.0,0.)],[(-2.8,-4.0,-20,0),(-4.4,-.6,14,0)]),
         ((.6,-10.3),(72,),[(-3.4,-10.7)],[(-1.4,-6.6,26,1)]),
         ((9.0,-5.5),(77,),[(5.0,-5.4)],[(-1.8,-7.6,-33,0)]),
         ((16.6,-5.3),(82,),[(12.8,-5.2)],[(-3.2,-1.0,24,0)]),
         ((24.2,-5.3),(87,),[(20.4,-5.2)],[(-.8,-8.0,-18,1)])]
FINE10=[(28.2,5.2),(28.2,-5.2)]
def spacca10(T):
    X,Z=T.X,T.Z; C=[c for _,_,L,_ in POSTI10 for c in L]; n=len(C); C=np.array(C+FINE10); wx=1.15*rumf(X,Z,3.1,41)+.38*rumf(X,Z,1.1,42)+.12*rumf(X,Z,.5,43); wz=1.15*rumf(X,Z,3.1,44)+.38*rumf(X,Z,1.1,45)+.12*rumf(X,Z,.5,46); D=np.stack([np.hypot(X+.62*wx-a,Z+.62*wz-b) for a,b in C]); o=np.sort(D,0); P=D.argmin(0); T.P=np.where((P<n)&(T.S>-.15)&(T.rr>6.98),P,-1); cresta=np.exp(-((o[1]-o[0])/1.7)**2)
    n1,n2,n3=rumf(X,Z,2.4,31),rumf(X,Z,1.1,32),rumf(X,Z,.5,33); H1=T.I-(3.35+.34*n1+.24*n2+.13*n3-.85*cresta); t=T.rt-.10+.42*np.clip((np.abs(Z)-.5)/1.3,0,1)+.17*n2+.09*n3; H1=np.maximum(H1,np.where((np.abs(Z)<t)&(X>.3),yc10(X)+np.sqrt(np.maximum(0,t*t-Z*Z)),-99)); T.H1=np.minimum(np.minimum(H1,T.I-.3),T.I-T.prof); T.n10=n; T.crepa=[]
    for j in range(n): m=(T.P==j).astype(np.uint8); e=cv2.distanceTransform(m,cv2.DIST_L2,3)*.2; T.crepa.append(np.where(m>0,np.exp(-(np.maximum(0,e-.2)/.17)**2),0.))
    return T
def scaglia10(T,m,su,giu,nome='calcinacci'):
    iz,ix=np.where(m); a,b,c,d=iz.min(),iz.max()+1,ix.min(),ix.max()+1; M=m[a:b,c:d]; ce=M[:-1,:-1]&M[1:,:-1]&M[1:,1:]&M[:-1,1:]; N_=np.arange(M.size).reshape(M.shape); F=np.stack([N_[:-1,:-1],N_[1:,:-1],N_[1:,1:],N_[:-1,1:]],-1)[ce]; u=np.unique(F); mp=np.full(M.size,-1); mp[u]=np.arange(len(u)); F=mp[F]; k=len(u); q=lambda A: A[a:b,c:d].ravel()[u]; e=cv2.distanceTransform(np.pad(M,1).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1].ravel()[u]*.2; x,z=q(T.X),q(T.Z); y1=q(su)-.20*np.exp(-(np.maximum(0,e-.2)/.22)**2); y0=q(su)-np.maximum(.45,(q(su)-q(giu))*(.36+.64*np.clip(e/2.1,0,1)**.75)+.10*rumf(x,z,.6,61))
    E=np.concatenate([F[:,[i,(i+1)%4]] for i in range(4)]); E=E[~np.isin(E[:,0]*k+E[:,1],E[:,1]*k+E[:,0])]; V=np.concatenate([np.c_[x,y1,z],np.c_[x,y0,z],np.c_[x,y1,z]]); ce=V[:2*k].mean(0); V=V-ce; FF=[tuple(f) for f in F.tolist()]+[tuple((f+k)[::-1]) for f in F]+[(int(j)+2*k,int(i)+2*k,int(i)+k,int(j)+k) for i,j in E]
    me=bpy.data.meshes.new('scaglia'); me.from_pydata((np.c_[V[:,0],-V[:,2],V[:,1]]*K).tolist(),[],FF); me.materials.append(T.m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); w=me.attributes.new('rotto','FLOAT','POINT'); w.data.foreach_set('value',np.r_[np.zeros(k),np.ones(2*k)].astype(np.float32)); me.set_sharp_from_angle(angle=math.radians(40)); me.update(); o=bpy.data.objects.new('scaglia',me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; o['c']=tuple(float(v) for v in ce); return o,V[:2*k],ce
RB=lambda M: C2.to_3x3()@M@C2.to_3x3().inverted()
def posa10(T,V,c,dx,dz,giro,capo,H):
    rg=np.random.default_rng(3); W=V[rg.choice(len(V),min(len(V),220),replace=False)]; B=Matrix.Rotation(math.radians(giro),3,'Y')@Matrix.Rotation(math.pi*capo,3,'X'); best=None
    def prova(a,b):
        nonlocal best
        R_=Matrix.Rotation(math.radians(a),3,'X')@Matrix.Rotation(math.radians(b),3,'Z')@B; P=W@np.array(R_).T; h=float((T.alto(P[:,0]+c[0]+dx,P[:,2]+c[2]+dz,H)-P[:,1]).max())
        if best is None or h<best[0]: best=(h,a,b,R_)
    for a in range(-32,33,8):
        for b in range(-32,33,8): prova(a,b)
    for st in (3.,1.):
        _,a0,b0,_=best
        for a in (-2,-1,0,1,2):
            for b in (-2,-1,0,1,2): prova(a0+a*st,b0+b*st)
    return Vector((c[0]+dx,best[0]-.10,c[2]+dz)),best[3]
class Scaglie10:
    def __init__(s,T):
        s.T=T; s.L=[]; H=T.I-T.prof; Q=T.ostacoli(H); j=0; s.t=[]
        for (px,pz),colpi_,C,G in POSTI10:
            t=colpi_[-1]*1.25; mm=[]
            for (dx,dz,g,capo) in G: m=T.P==j; mm.append((j,m,dx,dz,g,capo)); j+=1
            su=T.I-T.prof; N_=[scaglia10(T,m,su,T.H1) for _,m,*_ in mm]
            for _,m,*_ in mm: H=np.where(m,T.H1,H); Q=np.where(m,np.maximum(T.H1,T.tubo),Q)
            for (k,m,dx,dz,g,capo),(o,V,c) in zip(mm,N_):
                p,R_=posa10(T,V,c,dx,dz,g,capo,Q); P=V@np.array(R_).T+np.array(p); iz=np.clip(np.rint(np.interp(P[:,2],T.zs,np.arange(len(T.zs)))).astype(int),0,len(T.zs)-1); ix=np.clip(np.rint(np.interp(P[:,0],T.xs,np.arange(len(T.xs)))).astype(int),0,len(T.xs)-1); A=np.full(Q.shape,-99.,np.float32); np.maximum.at(A,(iz,ix),P[:,1]); Q=np.maximum(Q,cv2.dilate(A,np.ones((3,3),np.uint8))); s.L.append((o,Vector(c),p,R_.to_quaternion(),t,m,capo)); s.t.append(t)
        s.O=[q[0] for q in s.L]
        s.v=[(c[-2]*1.25 if len(c)>1 else 0) for _,c,C,_ in POSTI10 for _ in C]
    def metti(s,f,dura=9.):
        T=s.T; H=T.I-T.prof
        for k,(o,c,p,q,t,m,capo) in enumerate(s.L):
            v=s.v[k]
            if v and v-.01<=f<t: H=H-.62*T.crepa[k]*min(1.,.45+(f-v)/9.)
            o.hide_render=f<t
            if f<t: continue
            H=np.where(m,T.H1,H); u=min(1.,(f-t)/(dura*(1.25 if capo else 1.))); e=1-(1-u)**1.7; w=c.lerp(p,e)+Vector((0,(4.2 if capo else 2.3)*4*u*(1-u),0)); R_=Quaternion().slerp(q,e).to_matrix(); o.matrix_world=Matrix.Translation(v3(*w))@RB(R_).to_4x4()
        return H
# ---------- le briciole ----------
class Briciole10:
    def __init__(s,T,L,seme=5,nome='calcinacci'):
        rg=np.random.default_rng(seme); s.T=T; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1.); U=np.array([v.co[:] for v in bm.verts]); F=[tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); D=[]
        for t,p,n,(r0,r1),v,sp,H in L:
            for _ in range(n):
                r=r0+(r1-r0)*rg.uniform()**2.4; a=np.array(p)+rg.normal(0,.55,3)*(1,.3,1); w=np.array(v)*rg.uniform(.45,1.25)+rg.normal(0,1,3)*sp; w[1]=abs(w[1]); q=0.; dt=.004
                while True:
                    q+=dt; x,y,z=a[0]+w[0]*q,a[1]+w[1]*q-490*q*q,a[2]+w[2]*q
                    if y<float(T.alto(np.array([x]),np.array([z]),H)[0])+.3*r and q>.02 or q>1.: break
                D.append((t+rg.uniform(0,1.),*a,*w,q,r,*rg.normal(0,1,3),rg.uniform(4,14),rg.uniform(0,6)))
        s.D=np.array(D); N_=len(D); k=len(U); s.U=U[None]*(1+rg.normal(0,.17,(N_,k)))[...,None]*rg.uniform(.6,1.,(N_,1,3)); me=bpy.data.meshes.new('briciole'); me.from_pydata([(0,0,0)]*(N_*k),[],[tuple(j+i*k for j in f) for i in range(N_) for f in F]); me.materials.append(T.mb); w=me.attributes.new('rotto','FLOAT','POINT'); w.data.foreach_set('value',np.repeat(rg.uniform(.35,1.,N_),k).astype(np.float32)); s.o=bpy.data.objects.new('briciole',me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']=nome
    def metti(s,f,H,dopo=None):
        D=s.D; q=(f-D[:,0])/24.; vivo=q>0; b=np.clip(q,0,D[:,7]); P=D[:,1:4]+D[:,4:7]*b[:,None]; P[:,1]-=490*b*b
        g=s.T.alto(P[:,0],P[:,2],np.maximum(H,s.T.tubo))+.42*D[:,8]; P[:,1]=np.where(q>=D[:,7],g,np.maximum(P[:,1],g)); P[:,1]=np.where(vivo,P[:,1],-14.); s.P=P=dopo(P) if dopo else P; a=D[:,9:12]/np.linalg.norm(D[:,9:12],axis=1)[:,None]; th=D[:,13]+D[:,12]*b; c,s_=np.cos(th)[:,None,None],np.sin(th)[:,None,None]; V=s.U*D[:,8][:,None,None]; A=a[:,None]; V=V*c+np.cross(np.broadcast_to(A,V.shape),V)*s_+A*(V*A).sum(2,keepdims=True)*(1-c); V=(V+P[:,None]).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
def straccio10():
    A_,c=attrezzo('straccio'); o=[q for q in A_.oggetti('a.straccio') if q.type=='MESH'][0]; o.data=o.data.copy(); V=np.array([v.co[:] for v in o.data.vertices]); x,y,z=V[:,0]*.92,V[:,1],V[:,2]*.80; r=np.hypot(x-.2,z); a=np.arctan2(z,x); q=np.exp(-(r/2.9)**2); y=y*(1+.5*q)-4.4*q+.5*np.exp(-((r-4.6)/1.3)**2)*(1+.5*np.sin(5*a+1)); o.data.vertices.foreach_set('co',np.c_[x,y,z].astype(np.float32).ravel()); o.data.update(); c.matrix_basis=W0@Matrix.Translation((XP,-3.15,0))@Matrix.Rotation(.5,4,'Y'); return o
# ---------- gli attrezzi e le mani ----------
def allunga10(H,cm=34.):
    me=H.mo.data; V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); m=len(H.S.orlo) if hasattr(H.S,'orlo') else len(H.orlo); a,b=V[-2*m:-m].mean(0),V[-m:].mean(0); d=(b-a)/np.linalg.norm(b-a); V[-m:]+=d*cm*K; me.vertices.foreach_set('co',V.ravel()); me.update()
LS10=5.
class Attrezzi10:
    def __init__(s,mani=True):
        s.A,s.c=attrezzo('mazzetta'); O=s.A.oggetti('a.mazzetta'); s.ma=[o for o in O if o.material_slots[0].material.name.split('.')[0] in ('acciaio_scuro','legno')]; s.sc=[o for o in O if o not in s.ma]; s.E=bpy.data.objects.new('martello',None); bpy.context.scene.collection.objects.link(s.E)
        for h in s.ma: b=h.matrix_basis.copy(); h.parent=s.E; h.matrix_parent_inverse=Matrix.Identity(4); h.matrix_basis=b; h['nome']='mazzetta'
        for h in s.sc:
            h['nome']='scalpello'
            if h.matrix_basis.translation.y>4.5: h.matrix_basis=Matrix.Translation((0,LS10,0))@h.matrix_basis; continue
            h.data=h.data.copy(); V=np.empty(len(h.data.vertices)*3,np.float32); h.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); V[:,1]+=np.where(V[:,1]>4.6,LS10,0); h.data.vertices.foreach_set('co',V.ravel()); h.data.update()
        s.L=Mano('left',k=K) if mani else None; s.R=Mano('right',k=K) if mani else None; s.O=O+(s.L.O+s.R.O if mani else [])
    def posa(s,p,d,b=(1,0,0),h=(.55,0,.83),g=0.,vl=(-1,0,0),ol=0.,vr=0.,obl=42.,gomL=(-6,16,60),gomR=(36,24,72),lm=9.9+LS10,perno=38.,via=(0,0,0)):

        p=Vector(p); d=Vector(d).normalized(); b=Vector(b); b=(b-d*b.dot(d)).normalized(); z=b.cross(d); s.c.matrix_basis=W0@Matrix.Translation(p)@Matrix((b,d,z)).transposed().to_4x4()
        h=Vector(h); h=(h-d*h.dot(d)).normalized(); x=-h; z=x.cross(d); P_=Vector((-perno,24.4,0)); E=Matrix.Translation(p+Vector(via)+d*LS10)@Matrix((x,d,z)).transposed().to_4x4()@Matrix.Translation(P_)@Matrix.Rotation(math.radians(g),4,'Z')@Matrix.Translation(-P_); s.E.matrix_basis=W0@E
        if s.L is None: return
        cl=p+d*lm; v=Vector(vl); v=(v-d*v.dot(d)).normalized(); s.L.piega_braccio=tuple(dB((Vector(gomL)-cl).normalized())); s.L.presa(v3(*cl),dB(Matrix.Rotation(math.radians(ol),3,v)@d),dB(v),1.15)
        q=E@Vector((-22,24.4,0)); R3=E.to_3x3(); a=math.radians(vr); w=R3@Vector((0,math.sin(a),math.cos(a))); t=R3@Vector((1,0,0)); s.R.piega_braccio=tuple(dB((Vector(gomR)-q).normalized())); s.R.presa(v3(*q),dB(Matrix.Rotation(math.radians(obl),3,w)@t),dB(w),1.75); allunga10(s.L); allunga10(s.R)
def giro10(f,PO,entra,esce,su=2.6):
    a0,_,p0=PO[0]; _,z1,p1=PO[-1]
    if f<=a0: v=1-sm(fra(f,entra,a0)); return Vector(p0),v,0.
    if f>=z1: return Vector(p1),sm(fra(f,z1,esce)),0.
    for (a,b,p),(c,_,q) in zip(PO,PO[1:]+[PO[-1]]):
        if a<=f<=b: return Vector(p),0.,0.
        if b<f<c: u=sm(fra(f,b,c)); w=math.sin(math.pi*u); return Vector(p).lerp(Vector(q),u)+Vector((0,(su+.35*abs(q[2]-p[2]))*w,0)),0.,w
def scena10(cam=None):
    O=aperto10(cam or C10K); T=Terra10(O); via_calcinacci(); straccio10(); bl('massetto',-100,120,-7,-.2,-44,-41.3,M_MALTA(),0); return O,T
class Riga10:
    def __init__(s,T,n=5,r=.115):
        a=math.asin(RIGA10/GIRO10); xa=XP+GIRO10*math.cos(a); L=[(x,RIGA10) for x in np.arange(34.6,xa,-.3)]+[(XP+GIRO10*math.cos(q),GIRO10*math.sin(q)) for q in np.arange(a,2*math.pi-a,.3/GIRO10)]+[(x,-RIGA10) for x in np.arange(xa,34.7,.3)]; P=np.array(L); k=np.arange(len(P)); P=P+.10*np.c_[rumf(k,k*0,40.,71),rumf(k,k*0,40.,72)]; s.P=P; s.T=T; s.n=n; s.r=r; t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; s.N=np.c_[-t[:,1],t[:,0]]; s.y=T.alto(P[:,0],P[:,1],T.I); m=mat('grafite10',c=(.035,.036,.042),r=.55)[0]; N_=len(P); s.o=oggetto('segno',[(0,0,0)]*(N_*n),[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(N_-1) for j in range(n)],m); s.o['nome']='segno'
    def dove(s,k): i=k*(len(s.P)-1); a=int(min(len(s.P)-2,max(0,i))); p=s.P[a]+(s.P[a+1]-s.P[a])*(i-a); return float(p[0]),float(s.y[a]),float(p[1])
    def metti(s,k,H=None):
        i=int(k*(len(s.P)-1)); P,y,N_=s.P.copy(),s.y.copy()+.02,s.N
        if H is not None: h=s.T.alto(P[:,0],P[:,1],H); y=np.where(h<s.y-.12,h-.7,y)
        P[i+1:]=P[i]; y[i+1:]=y[i]-(.4 if i==0 else 0); th=np.arange(s.n)*2*math.pi/s.n; V=np.stack([np.stack([P[:,0]+N_[:,0]*s.r*math.cos(q),y+.6*s.r*math.sin(q),P[:,1]+N_[:,1]*s.r*math.cos(q)],-1) for q in th],1).reshape(-1,3); s.o.data.vertices.foreach_set('co',(np.c_[V[:,0],-V[:,2],V[:,1]]*K).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=k<=0
def scrive10(H,p,d,giu=(0,-1,0),dist=5.4,r=.5):
    S=H.S; ix=lambda n: S.nomi.index(n)
    if not hasattr(H,'_scr'):
        R={}
        for f,g in (('index-finger',(46,40,14)),('middle-finger',(56,56,26)),('ring-finger',(66,74,40)),('pinky-finger',(70,78,42))):
            for x,a in zip(('-phalanx-proximal','-phalanx-intermediate','-phalanx-distal'),g): R[f+x]=rot4('x',-a)
        M=S.posa(R); t=M[ix('index-finger-tip')]; c=t[:3,3]*100-t[:3,1]*(.62+r)+t[:3,2]*.5; w=M[ix('index-finger-phalanx-proximal')][:3,3]*100-H.A*(1.25+r)-H.P*.9; a=(w-c)/np.linalg.norm(w-c); rg=np.random.default_rng(4); ni=t[:3,3]*100-c; ni=ni-a*(ni@a); ni/=np.linalg.norm(ni)
        def costo(g):
            Q=S.posa({**R,'thumb-metacarpal':rot4('y',g[0])@rot4('x',-g[1])@rot4('z',g[4]),'thumb-phalanx-proximal':rot4('x',-g[2]),'thumb-phalanx-distal':rot4('x',-g[3])}); e=0.
            for n_,s0,q,pe in (('thumb-tip',.2,.80,3.),('thumb-phalanx-distal',2.8,1.0,1.)):
                b=Q[ix(n_)][:3,3]*100-c; s_=b@a; l=b-a*s_; di=np.linalg.norm(l); e+=pe*((di-r-q)**2*(1 if di>r+q else 6)+.10*(s_-s0)**2)+pe*.6*(1+(l/di)@ni)
            return e+.0003*sum(x*x for x in g)
        g=np.array([20.,20.,25.,20.,0.]); c0=costo(g); s_=20.
        for it in range(1500):
            q=np.clip(g+rg.normal(0,s_,5),(-50,-30,-10,-10,-45),(50,65,65,70,45)); c1=costo(q)
            if c1<c0: g,c0=q,c1
            if it%250==249: s_*=.6
        R.update({'thumb-metacarpal':rot4('y',g[0])@rot4('x',-g[1])@rot4('z',g[4]),'thumb-phalanx-proximal':rot4('x',-g[2]),'thumb-phalanx-distal':rot4('x',-g[3])}); H._scr=(R,c,a); print('pollice',g.round(),round(c0,2),'asse',a.round(2),flush=True)
    R,c,a=H._scr; d=Vector(d).normalized(); g_=Vector(giu); g_=(g_-d*g_.dot(d)).normalized(); A_=Vector(H.A); A_=(A_-Vector(a)*A_.dot(Vector(a))).normalized(); m0=np.array(Matrix((Vector(a),A_,Vector(a).cross(A_)))).T; w=np.array(Matrix((dB(d),dB(g_),dB(d).cross(dB(g_))))).T; Q=w@m0.T; T=np.eye(4); T[:3,:3]=Q*K; T[:3,3]=np.array(v3(*(Vector(p)+d*dist)))-Q@c*K; H.scrivi(R,T); allunga10(H); return T
@ripresa
def e10_segna():
    O,T=scena10(); S=Riga10(T); A_,c=attrezzo('matita'); H=Mano('right',k=K)
    def anim(f):
        i=f/1.25; k=min(1.,max(0.,(i-6)/38.)); S.metti(k); v=1-sm(fra(i,.5,6))+sm(fra(i,44.5,50)); x,y,z=S.dove(k); d=Vector((.68,.72,.12)).normalized(); p=Vector((x+12*v,y+.05+9*v,z+50*v)); c.matrix_basis=W0@asse10(tuple(p),d,1.45); go=Vector((p.x*.55+22,24,76)); H.piega_braccio=tuple(dB((go-p).normalized())); scrive10(H,p,d,(.15,-1,.25))
    return dict(n=53*1.25,anim=anim,camp=8,lastra=56,mobili=A_.oggetti('a.matita')+[S.o]+H.O,mar=.02,fuori_no=('matita','segno','mano'))
SOLCO10=[(6.6,(10,15)),(11.9,(21,25)),(17.2,(31,35)),(22.5,(41,45)),(27.8,(51,55))]
@ripresa
def e10_solco():
    O,T=scena10(); S=Riga10(T); S.metti(1.); U=Attrezzi10(); X,Z=T.X,T.Z; w=.45*rumf(X,Z,1.2,81)+.2*rumf(X,Z,.5,82); q=np.stack([np.abs(X+w-x) for x,_ in SOLCO10]); posto=np.where((np.abs(T.S)<1.6)&(Z>0)&(X>2.4)&(q.min(0)<2.95),q.argmin(0),-1); s_=Z-RIGA10+.10*rumf(X,Z,.8,83); tacca=[(1.15+.2*rumf(X,Z,.6,84))*np.exp(-(s_/.50)**2)*np.clip((1.75-np.abs(X-x+.3*w))/.35,0,1) for x,_ in SOLCO10]; L=[]; H=T.I; PO=[]
    def terra(f):
        H=T.I
        for k,(x,(a,b)) in enumerate(SOLCO10):
            if f>=b*1.25-.01: H=np.where(posto==k,T.I-T.prof,H)
            elif f>=a*1.25-.01: H=H-tacca[k]
        return H
    for k,(x,c) in enumerate(SOLCO10):
        y=float(T.alto(np.array([x]),np.array([RIGA10]),T.I)[0]); PO.append(((c[0]-4)*1.25,(c[1]+1.6)*1.25,(x,y,RIGA10)))
        for i,t in enumerate(c): H=terra(t*1.25); L+=[(t*1.25,(x+q_,y+.2,RIGA10),(7,4)[i],(.10,.50),(26*q_,88,4),26.,H) for q_ in ((-1.,1.) if i else (-.6,.6))]
    B=Briciole10(T,L,8); TT=[t*1.25 for _,c in SOLCO10 for t in c]; d=Vector((.03,1,.05)).normalized()
    def anim(f):
        p,v,w=giro10(f,PO,1.25,62*1.25,3.); pen=0.
        for (x,c),(a,b,_) in zip(SOLCO10,PO):
            if a<=f<=b: pen=sum((.75,.95)[i]*min(1.,max(0.,(f-t*1.25+.01)/1.3)) for i,t in enumerate(c) if f>=t*1.25-.01)
        e=Vector((3*v,7*v,56*v)); x=p.x; U.posa(p-d*(.10+pen)+e,d,b=(1,0,0),h=(.52-.018*(x-6.6),0,.85+.006*(x-6.6)),g=max(colpi(f,TT,24,6.2 if f<20 else 5.),9*w+12*v),vl=(-.5,0,-.87),gomL=Vector((x-30,18,50))+e,gomR=Vector((x*.6+36,26,76))+e); M=terra(f); T.metti(M); S.metti(1.,M); B.metti(f,M)
    return dict(n=68*1.25,anim=anim,camp=8,lastra=56,mobili=U.O+[T.o,B.o,S.o],mar=.02,ricalco=False,fuori_no=('mano','mazzetta','scalpello','massetto','calcinacci','segno'))
@ripresa
def e10_rompe():
    O,T=scena10(); spacca10(T); S=Scaglie10(T); U=Attrezzi10(); d=Vector((.66,.75,.02)).normalized(); TT=[t*1.25 for _,c,_,_ in POSTI10 for t in c]; PO=[]; L=[]; H=T.I-T.prof; j=0
    for k,((x,z),c,C,_) in enumerate(POSTI10):
        y=float(T.alto(np.array([x]),np.array([z]),T.I)[0]); a=(c[0]-(4 if len(c)>1 else 2.))*1.25; PO.append((a,(c[-1]+(3 if len(c)>1 else 1.4))*1.25,(x,y,z)))
        for i,t in enumerate(c):
            u=i==len(c)-1; H=np.where(np.isin(T.P,range(j,j+len(C))),T.H1,H) if u else H; L.append((t*1.25,(x-.6,y+.2,z),30 if u else 14,(.10,.95) if u else (.08,.34),(-46,96,6),30.,H))
        j+=len(C)
    B=Briciole10(T,L)
    def anim(f):
        p,v,w=giro10(f,PO,1.25,94*1.25); n=0
        for (x,z),c,_,_ in POSTI10:
            if c[0]*1.25-.01<=f: n=sum(1 for t in c if f>=t*1.25-.01); u=min(1.,(f-c[n-1]*1.25)/1.3); q=(.5*(n-1)+.5*u)*(1.5 if n==len(c) else 1.)
        fuori_=[k for k,(a,b,_) in enumerate(PO) if a<=f<=b]; pen=q if n and fuori_ and f>=POSTI10[fuori_[0]][1][0]*1.25-.01 else 0.; e=Vector((4*v,7*v,52*v)); x=p.x
        U.posa(p-d*(.12+pen)+e,d,b=(0,0,1),h=(-.009*max(0,x),.008*max(0,x),1),g=max(colpi(f,TT,25,6.2),9*w+12*v),vl=(-.62,.58,.53),gomL=Vector((x+11,18,66))+e,gomR=Vector((x*.6+34,24,74))+e); M=S.metti(f); T.metti(M); B.metti(f,M)
    return dict(n=98*1.25,anim=anim,camp=8,lastra=56,mobili=U.O+[T.o,B.o]+S.O,mar=.02,ricalco=False,fuori_no=('mano','mazzetta','scalpello','massetto','calcinacci'))
# ---------- vicino al tubo ----------
C10P=eval(_ev('CAM10P','((19,62,77),(20,-5,0),50,13,(8,-6,3))'))
def aperta10(T,sinistra=False):
    H=np.where(T.P>=0,T.H1,T.I-T.prof)
    if sinistra: H=np.where(T.X+.55*rumf(T.X,T.Z,1.7,93)+.22*rumf(T.X,T.Z,.6,94)<-3.,np.minimum(H,T.H),H)
    return H
LIBERA10=[((15.2,-7.0,5.9),(8,12),(9.3,17.0)),((9.2,-7.2,5.9),(19,23),(3.3,9.3)),((3.4,-7.2,6.3),(30,34),(-3.,3.3)),((13.6,-7.0,-5.9),(41,45),(5.0,17.0)),((5.2,-7.2,-6.2),(52,56),(-3.,5.0))]
@ripresa
def e10_libera():
    O,T=scena10(C10P); spacca10(T); X,Z=T.X,T.Z; U=Attrezzi10(); H0=aperta10(T,True); xw=X+.55*rumf(X,Z,1.7,93)+.22*rumf(X,Z,.6,94); zw=Z+.4*rumf(X,Z,1.5,95); scende=T.H<H0-.15; ZO=[scende&(xw>=a)&(xw<b)&((zw>-.3) if p[2]>0 else (zw<=-.3)) for p,_,(a,b) in LIBERA10]; mezzo=np.minimum(H0,np.maximum(T.H,-9.6+.45*rumf(X,Z,2.2,96)+.3*rumf(X,Z,.9,97)+.12*rumf(X,Z,.45,98))); fondo=np.minimum(H0,T.H); d=Vector((.885,.465,0)).normalized(); L=[]; PO=[]
    def terra(f):
        H=H0
        for m,(_,(a,b),_) in zip(ZO,LIBERA10):
            if f>=b*1.25-.01: H=np.where(m,fondo,H)
            elif f>=a*1.25-.01: H=np.where(m,mezzo,H)
        return H
    for k,((x,y,z),c,(a,b)) in enumerate(LIBERA10):
        PO.append(((c[0]-2.6)*1.25,(c[1]+1.6)*1.25,(x,y,z))); s=1 if z>0 else -1
        for i,t in enumerate(c): H=terra(t*1.25); L+=[(t*1.25,(q_*a+(1-q_)*x,y+.4,z+.6*s),n,r,(-16,104,s*62),24.,H) for q_ in (.25,.65) for n,r in ((6,(.25,1.05)),(9,(.08,.4)))]
    B=Briciole10(T,L,12); TT=[t*1.25 for _,c,_ in LIBERA10 for t in c]; xm=11.6; i0=66
    def anim(f):
        i=f/1.25; p,v,w=giro10(f,PO,1.0,63*1.25,2.2); pen=0.
        for (_,c,_),(a,b,_) in zip(LIBERA10,PO):
            if a<=f<=b: pen=sum((.7,.9)[j]*min(1.,max(0.,(f-t*1.25+.01)/1.3)) for j,t in enumerate(c) if f>=t*1.25-.01)
        e=Vector((12*v,7*v,54*v)); x=p.x; U.posa(p-d*(.05+pen)+e,d,b=(0,0,1),h=(-.12,.23,.97),g=max(colpi(f,TT,12,4.6),5*w+9*v),vl=(-.40,.80,.42),gomL=Vector((x+12,20,66))+e,gomR=Vector((x*.6+40,20,70))+e)
        if i>=i0-4:
            en=1-sm(fra(i,i0-3,i0+4)); ch=sm(fra(i,i0+3,i0+9)); xx=xm+1.5*math.sin(2*math.pi*min(1,max(0,fra(i,i0+10,i0+20)))); cc=Vector((xx,float(yc10(xx)),0)); be=math.radians(50); v_=Vector((0,-math.sin(be),math.cos(be))); a_=Matrix.Rotation(math.radians(-28),3,v_)@Vector((1,0,0)); q=cc+Vector((32*en+1.5*(1-ch),14*en+3.8*math.sin(math.pi*min(1.,en*2.2))+1.2*(1-ch),46*en+3.2*(1-ch))); U.R.piega_braccio=tuple(dB(Vector((.72,.28,.62)))); U.R.presa(v3(*q),dB(a_),dB(v_),2.05,stretta=.12+.88*ch); allunga10(U.R)
        M=terra(f); T.metti(M); B.metti(f,M)
    return dict(n=90*1.25,anim=anim,camp=8,lastra=56,mobili=U.O+[T.o,B.o],mar=.02,ricalco=False,fuori_no=('mano','mazzetta','scalpello','massetto','calcinacci'))
# ---------- si toglie quello che si è staccato ----------
SEC10=(40.5,-1.5,8.); KS10=.66
def quat10(a,v,destra=True):
    a=Vector(a).normalized(); v=Vector(v); v=(v-a*v.dot(a)).normalized(); return Matrix((a,v,a.cross(v))).transposed().to_quaternion()
def secchio10(T,pieni):
    c=secchio('#26282b'); c.scale=(KS10,)*3; c.location=v3(*SEC10); c.rotation_euler=(0,0,.5); O=[c]+list(c.children_recursive); [o.__setitem__('nome','secchio') for o in O]; su=T.I-T.prof
    for j,an,r,h,rx,rz in pieni: o,V,_=scaglia10(T,T.P==j,su,T.H1); o.matrix_world=Matrix.Translation(v3(SEC10[0]+r*math.cos(an),SEC10[1]+h,SEC10[2]+r*math.sin(an)))@RB(Matrix.Rotation(math.radians(rx),3,'X')@Matrix.Rotation(math.radians(rz),3,'Z')@Matrix.Rotation(an*2,3,'Y')).to_4x4()@Matrix.Scale(.68,4)
    return O
@ripresa
def e10_toglie():
    O,T=scena10(); spacca10(T); M=aperta10(T); T.metti(M); Q=T.ostacoli(M); su=T.I-T.prof; secchio10(T,[(0,.3,1.6,3.2,10,-8),(8,3.4,1.6,3.8,-12,8),(1,1.9,2.2,6.0,-14,-10),(10,5.0,2.2,6.6,12,10)]); PZ=[]
    for j,dx,dz,g in ((3,-3.2,1.1,-24),(9,-2.0,-.9,20)):
        o,V,c=scaglia10(T,T.P==j,su,T.H1); p,R_=posa10(T,V,c,dx,dz,g,0,Q); W=V@np.array(R_).T; e=(R_@Vector((1,0,0))); e.y=0; e.normalize(); w=W@np.array(e); m=np.abs(W[:,1])<1.2; PZ.append((o,p,R_,float(np.percentile(np.abs(w[m]),88)),Vector((-e.z,0,e.x)))); print('pezzo',j,'mezzo largo',round(PZ[-1][3],2),'posto',[round(x,1) for x in p],flush=True)
    R_=Mano('right',k=K); rg=np.random.default_rng(21); L=[]
    for _ in range(80): x,z=3.2+10.3*rg.uniform()**.9,rg.uniform(3.7,8.4); L.append((-60.,(x,-6.,z),1,(.14,.62),(0,8,0),1.5,M))
    B=Briciole10(T,L,22); B.metti(0,M); A1=[(q[4],Vector((.10,1,.12))) for q in PZ]; SC_=((.407,.10,-.914),(.345,-.91,.209)); CU_=((1,.05,-.25),(.05,-1,.12)); GI_=((-.62,.78,-.1),(.78,.60,.1)); BS=Vector((SEC10[0]-1.,SEC10[1]+23.,SEC10[2]+.5)); rr=[min(4.1,max(2.9,q[3]-.10)) for q in PZ]; su_=Vector((0,1.0,0))

    KE=[(1.5,Vector((38,20,60)),A1[0],rr[0],.30,0),(8,PZ[0][1]+su_,A1[0],rr[0],.30,3),(11,PZ[0][1]+su_,A1[0],rr[0],1.,0),(19,BS,A1[0],rr[0],1.,5),(21,BS+Vector((0,.6,0)),A1[0],rr[0],.25,0),(27,PZ[1][1]+su_,A1[1],rr[1],.30,4),(30,PZ[1][1]+su_,A1[1],rr[1],1.,0),(38,BS,A1[1],rr[1],1.,5),(40,BS+Vector((0,.6,0)),A1[1],rr[1],.25,0),
        (46,Vector((24.,4.2,6.6)),SC_,2.6,.20,5),(48.5,Vector((20.6,.6,6.4)),SC_,2.6,.20,0),(55,Vector((11.8,-1.2,6.2)),SC_,2.6,.30,0),(57,Vector((12.2,.2,6.2)),SC_,2.6,.62,0),(64,BS+Vector((0,.5,2.)),CU_,2.6,.62,4),(67,BS+Vector((.5,1.5,1.)),GI_,2.6,.22,0),(73,Vector((50,20,46)),GI_,2.6,.30,1)]
    def stato(i):
        if i<=KE[0][0]: k=KE[0]; return k[1],quat10(*k[2]),k[3],k[4]
        if i>=KE[-1][0]: k=KE[-1]; return k[1],quat10(*k[2]),k[3],k[4]
        for a,b in zip(KE,KE[1:]):
            if a[0]<=i<=b[0]: u=(i-a[0])/(b[0]-a[0]); e=u if a[0]==48.5 else sm(u); return a[1].lerp(b[1],e)+Vector((0,b[5]*math.sin(math.pi*e),0)),quat10(*a[2]).slerp(quat10(*b[2]),e),a[3]+(b[3]-a[3])*e,a[4]+(b[4]-a[4])*e
    def mano(i):
        p,q,r,st=stato(i); a=q@Vector((1,0,0)); v=q@Vector((0,1,0)); k=sm(fra(i,40,46))*(1-sm(fra(i,57,63))); go=Vector((p.x*.35+16,27,74)).lerp(Vector((p.x+25,25,46)),k); R_.piega_braccio=tuple(dB((go-p).normalized())); R_.presa(v3(*p),dB(a),dB(v),r,stretta=st); allunga10(R_); return p
    def pelle(): n=len(R_.S.V); V=np.empty(len(R_.mo.data.vertices)*3,np.float32); R_.mo.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)[:n]/K; return np.c_[V[:,0],V[:,2],-V[:,1]]
    V0=R_.S.V*100; ok=np.where((R_.N0@R_.P>.45)&(V0[:,1]>-9.5)&(V0[:,1]<.5)&(np.abs(V0[:,2]-R_.zc)<3.3))[0]; N_=len(B.D); sul=ok[rg.integers(0,len(ok),N_)]; alto=rg.uniform(.5,1.2,N_); P0=B.P.copy(); mano(48.5); punta=float(np.percentile(pelle()[:,0],1.5))-20.6; ii=np.linspace(48.5,55,161); xt=np.array([stato(i)[0].x for i in ii])+punta; prende=np.array([ii[np.argmax(xt<=x-.2)] if (xt<=x-.2).any() else 55. for x in P0[:,0]]); tr=65.2; mano(tr); PR=pelle()[sul]; ra,an=4.6*np.sqrt(rg.uniform(0,1,N_)),rg.uniform(0,6.283,N_); vai=np.c_[SEC10[0]+ra*np.cos(an),np.full(N_,SEC10[1]+12.6)+rg.uniform(-.8,.8,N_),SEC10[2]+ra*np.sin(an)]; cade_=[(19.8,PZ[0],Vector((SEC10[0]-.5,SEC10[1]+9.4,SEC10[2]+.5)),(30,-20)),(38.8,PZ[1],Vector((SEC10[0]+.4,SEC10[1]+12.6,SEC10[2]-.3)),(-16,16))]
    def anim(f):
        i=f/1.25; mano(i); Y=pelle()
        for (t0,(o,p,Rz,_,_),arrivo,(rx,rz)),i1 in zip(cade_,(9.5,28.5)):
            w=stato(min(i,t0))[0]-(p+su_) if i>i1 else Vector((0,0,0)); u=min(1.,max(0.,(i-t0)/3.)); q=(p+w).lerp(arrivo,u); q.y=(p+w).y+(arrivo.y-(p+w).y)*u*u; o.matrix_world=Matrix.Translation(v3(*q))@RB(Quaternion().slerp((Matrix.Rotation(math.radians(rx),3,'X')@Matrix.Rotation(math.radians(rz),3,'Z')).to_quaternion(),u).to_matrix()@Rz).to_4x4()
        def dopo(P):
            k=np.clip((i-prende)/2.4,0,1)[:,None]; k=k*k*(3-2*k); m=Y[sul].copy(); m[:,1]+=B.D[:,8]*alto
            P=P*(1-k)+m*k
            if i>tr: t=(i-tr)/12.; b=PR.copy(); b[:,1]=np.maximum(vai[:,1],b[:,1]-300*t*t); e=min(1.,t*4); b[:,0]=b[:,0]*(1-e)+vai[:,0]*e; b[:,2]=b[:,2]*(1-e)+vai[:,2]*e; P=b
            return P
        B.metti(f,M,dopo=dopo)
    return dict(n=78*1.25,anim=anim,camp=8,lastra=56,mobili=R_.O+[B.o]+[q[0] for q in PZ],mar=.02,ricalco=False,fuori_no=('mano','calcinacci'))
