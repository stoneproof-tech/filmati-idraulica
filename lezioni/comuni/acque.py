
from mathutils.bvhtree import BVHTree as _BVH
def bvh_mondo(O):
    bpy.context.view_layer.update(); V=[];F=[]
    for o in O:
        if o.type!='MESH': continue
        b=len(V); M=np.array(o.matrix_world); q=np.array([v.co[:] for v in o.data.vertices])@M[:3,:3].T+M[:3,3]; V+=[tuple(p) for p in q]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    return _BVH.FromPolygons(V,F)
class Specchio:
    def __init__(s,O,cx,cz,y0,y1,m,na=144,nr=54,passo=.35,fuori=.10,nome='acqua',rmax=80.):
        T=bvh_mondo(O); s.cx,s.cz,s.y0,s.y1=cx,cz,y0,y1; s.na,s.nr=na,nr; s.th=np.linspace(0,2*np.pi,na,endpoint=False); s.Y=np.arange(y0,y1+passo,passo); s.R=np.zeros((len(s.Y),na))
        for j,y in enumerate(s.Y):
            p=v3(cx,float(y),cz)
            for i,a in enumerate(s.th): h=T.ray_cast(p,Vector((math.cos(a),-math.sin(a),0)),rmax*K)[0]; s.R[j,i]=((h-p).length/K+fuori) if h else np.nan
            r=s.R[j]; ok=~np.isnan(r); s.R[j]=np.interp(np.arange(na),np.where(ok)[0],r[ok],period=na) if ok.any() else 0
        s.u=(np.arange(nr)/(nr-1))**1.55; F=[(0,1+i,1+(i+1)%na) for i in range(na)]+[(1+k*na+i,1+(k+1)*na+i,1+(k+1)*na+(i+1)%na,1+k*na+(i+1)%na) for k in range(nr-2) for i in range(na)]; F=[f[::-1] for f in F]; me=bpy.data.meshes.new(nome); me.from_pydata([(0,0,0)]*(1+(nr-1)*na),[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); s.o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']=nome; s.o.visible_shadow=False
    def raggio(s,y): y=min(s.Y[-1],max(s.Y[0],y)); j=min(len(s.Y)-2,int((y-s.Y[0])/(s.Y[1]-s.Y[0]))); t=(y-s.Y[j])/(s.Y[1]-s.Y[0]); return s.R[j]*(1-t)+s.R[j+1]*t
    def posa(s,y,f=0.,vort=0.,fondo=None,r0=1.5,getto=None,forza=1.,mare=.0,scarico=None):
        s.o.hide_render=y<=s.y0+.02
        if s.o.hide_render: return
        R=s.raggio(y); r=np.outer(s.u[1:],R); th=s.th[None,:]; X=r*np.cos(th); Z=r*np.sin(th); H=np.full(r.shape,float(y))
        if vort>0:
            sx,sz=(scarico[0]-s.cx,scarico[1]-s.cz) if scarico else (0.,0.); q=np.hypot(X-sx,Z-sz); a=np.arctan2(Z-sz,X-sx); fo=s.y0-.6 if fondo is None else fondo; A=(y-fo)*vort; H-=A/(1+(q/r0)**2)**.92; sp=vort*np.exp(-q/8.)*(1-np.exp(-(q/1.6)**2)); H+=sp*(.34*np.sin(2*a+6.5*np.log1p(q)-f*.55)+.13*np.sin(5*a+9.0*np.log1p(q)-f*.95)); y_c=float(fo) if not scarico else None
        if getto: q=np.hypot(X-(getto[0]-s.cx),Z-(getto[1]-s.cz)); H+=forza*(.13*np.exp(-q/5.5)*np.sin(2*np.pi*q/1.7-f*1.15)*(1-np.exp(-(q/1.1)**2))-.30*np.exp(-(q/.75)**2)+.12*np.exp(-((q-1.3)/.5)**2))
        if mare: H+=mare*(np.sin(X*.42+f*.31)*np.cos(Z*.37-f*.27)+.5*np.sin(X*.9-Z*.7+f*.52))*(1-.75*(r/np.maximum(R,1e-3))**4)
        s.fun=(float(y),A if vort>0 else 0.,r0); H=np.maximum(H,s.y0-.7); c=float(H[0].mean()) if vort<=0 else float(H[0].min()); V=np.empty((1+r.size,3)); V[0]=(s.cx*K,-s.cz*K,c*K); V[1:,0]=(X.ravel()+s.cx)*K; V[1:,1]=-(Z.ravel()+s.cz)*K; V[1:,2]=H.ravel()*K; s.o.data.vertices.foreach_set('co',V.ravel().astype(np.float32)); s.o.data.update(); s.H=H
class Bolle:
    def __init__(s,w,n=70,seme=4,da=13,passi=140,nome='acqua',sx=1.0,sz=.62,rmax=17.,giri=95.):
        rg=np.random.default_rng(seme); s.w=w; m,_=mat('bol_w',c=(.16,.17,.17),r=.35); m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.85; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=1.); me=bpy.data.meshes.new('bolla'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); s.o=[]; s.T=[]; s.da=da; s.sx,s.sz=sx,sz
        for i in range(n):
            o=bpy.data.objects.new('bolla',me); bpy.context.scene.collection.objects.link(o); o['nome']=nome; d=rg.uniform(.035,.085)*K; o.scale=(d*rg.uniform(1,2.4),d,d*.7); o.rotation_euler=(0,0,rg.uniform(0,3)); s.o.append(o); r=rmax*math.sqrt(rg.uniform(.02,1)); a=rg.uniform(0,2*math.pi); L=[]
            for f in range(passi):
                L.append((r,a)); k=min(1,max(0,(f-da)/14.)); a+=k*giri/24./(r*r*.16+r*.9+3.2)*(1.) ; r-=k*(.055+.42/(r*.5+.8)); 
                if r<.7: r=.0
            s.T.append(L)
    def posa(s,f):
        y,A,r0=s.w.fun; R=s.w.raggio(y)
        for o,L in zip(s.o,s.T):
            r,a=L[min(len(L)-1,int(f))]; x,z=r*math.cos(a)*s.sx,r*math.sin(a)*s.sz; q=math.hypot(x,z); lim=float(np.interp(math.atan2(z,x)%(2*math.pi),s.w.th,R,period=2*math.pi)); o.hide_render=r<=0 or q>lim-.35 or s.w.o.hide_render; o.location=v3(s.w.cx+x,y-A/(1+(q/r0)**2)**.92+.04,s.w.cz+z)
class Spirali:
    def __init__(s,w,n=5,sx=1.0,sz=.62,nome='acqua',seme=2):
        s.w=w; s.sx,s.sz=sx,sz; s.B=[]; s.n=54; rg=np.random.default_rng(seme)
        for i in range(n):
            for j,(nm_,c,al) in enumerate((('sp_l',(.97,.99,1.),.62),('sp_s',(.13,.21,.25),.34))):
                m,q=mat(nm_,c=c,r=.25); q.b.inputs['Alpha'].default_value=al; o=oggetto('spirale',[(0,0,-9)]*(s.n*2),[(2*k,2*k+1,2*k+3,2*k+2) for k in range(s.n-1)],m); o['nome']=nome; o.visible_shadow=False; s.B.append((o,2*math.pi*i/n+rg.uniform(-.25,.25)+j*.16,rg.uniform(.75,1.15),rg.uniform(10.5,16.5)))
        s.o=[b[0] for b in s.B]
    def posa(s,f,vort,y=None):
        yy,A,r0=s.w.fun; R=s.w.raggio(yy)
        for o,a0,g,rm in s.B:
            o.hide_render=vort<.08 or s.w.o.hide_render
            if o.hide_render: continue
            V=[]; r=np.geomspace(rm,1.15,s.n)
            for k in range(s.n):
                a=a0+3.6*math.log(rm/r[k])+f*.115*(1+.0*g)*1.6; x,z=r[k]*math.cos(a)*s.sx,r[k]*math.sin(a)*s.sz; q=math.hypot(x,z); lim=float(np.interp(math.atan2(z,x)%(2*math.pi),s.w.th,R,period=2*math.pi)); t=k/(s.n-1); wd=.15*g*vort*math.sin(math.pi*min(1,t*1.15+.02))**.8*(1 if q<lim-.4 else 0)*(.35+.65*min(1,r[k]/6)); h=yy-A/(1+(q/r0)**2)**.92+.05; u=Vector((math.cos(a)*s.sx,math.sin(a)*s.sz)); u.normalize(); V+=[v3(s.w.cx+x-u.x*wd,h,s.w.cz+z-u.y*wd),v3(s.w.cx+x+u.x*wd,h,s.w.cz+z+u.y*wd)]
            o.data.vertices.foreach_set('co',np.array([tuple(v) for v in V],np.float32).ravel()); o.data.update()
def m_acqua_ch(nome='acqua_ch',k=.10,tinta=(.55,.76,.84)): return acqua(sporca=k,nome=nome,tinta=tinta)
class Spruzzi:
    def __init__(s,n=60,seme=2,r=(.05,.15),nome='acqua'): rg=np.random.default_rng(seme); s.D=[(rg.uniform(0,1),rg.uniform(0,2*math.pi),rg.uniform(12,42),rg.uniform(45,95),rg.uniform(*r)) for _ in range(n)]; s.o=[goccia_mesh(nome) for _ in range(n)]; [o.__setitem__('nome',nome) for o in s.o]
    def posa(s,f,c,forza=1.,vita=8.):
        for o,(t,a,vo,vy,r) in zip(s.o,s.D): u=((f/vita+t)%1)*vita/24.; y=c[1]+vy*forza*u-490*u*u; o.hide_render=not(forza>.05 and y>c[1]-.2 and t<forza); q=r*K; o.location=v3(c[0]+vo*u*math.cos(a),y,c[2]+vo*u*math.sin(a)); o.scale=(q,q,q)
class Fili:
    def __init__(s,P,m,nome='acqua'): s.P=P; s.G=[getto_dritto(m,nome,34,14) for _ in P]; [g[0].__setitem__('nome',nome) for g in s.G]; s.g=[[goccia_mesh(nome) for _ in range(3)] for _ in P]; [setattr(q.material_slots[0],'link','OBJECT') or setattr(q.material_slots[0],'material',m) for L in s.g for q in L]; [q.__setitem__('nome',nome) for L in s.g for q in L]; s.o=[g[0] for g in s.G]+[q for L in s.g for q in L]
    def posa(s,f,fondo):
        for G,L,(x,y,z,t0,t1,r) in zip(s.G,s.g,s.P):
            c=math.sqrt(max(0,y-fondo)/490.)*24; te=min(1,max(.02,((f-t0)/c)**2)) if f>t0 else 0; co=0 if f<t1 else min(1,((f-t1)/c)**2); k=min(1,max(0,(f-t0)/10.))*(1-.55*min(1,max(0,(f-t1+14)/14.))); getto_dritto_posa(G,tuple(v3(x,y,z)),fondo*K,r*K*k if f>t0 else 0,f*1.2+x*3,testa=te,coda=co,strozza=.45,trem=.16)
            for i,q in enumerate(L): u=(f-t1-3-i*9)/24.; yy=y-.2-490*u*u; q.hide_render=not(0<=u and yy>fondo); q.location=v3(x,yy,z); q.scale=(r*K*1.15,)*3

class VeloD:
    def __init__(s,P,V,m,fondo=0.,nu=44,nv=30,sp=.34,stringe=.34,nome='acqua',seme=1):
        P=np.array(P,float); V=np.array(V,float); u0=np.linspace(0,1,len(P)); u=np.linspace(0,1,nu); s.P=np.stack([np.interp(u,u0,P[:,k]) for k in range(3)],-1); s.V=np.stack([np.interp(u,u0,V[:,k]) for k in range(3)],-1); s.nu,s.nv,s.fo,s.sp,s.st=nu,nv,fondo,sp,stringe; s.u=u; s.c=s.P.mean(0); s.ph=np.random.default_rng(seme).uniform(0,6.28,6); N_=nu*nv; F=[]
        for j in range(nv-1):
            for i in range(nu-1): a=j*nu+i; F+=[(a,a+1,a+nu+1,a+nu),(N_+a+nu,N_+a+nu+1,N_+a+1,N_+a)]
            F+=[(j*nu,(j+1)*nu,N_+(j+1)*nu,N_+j*nu),(N_+j*nu+nu-1,N_+(j+1)*nu+nu-1,(j+1)*nu+nu-1,j*nu+nu-1)]
        F+=[(i+1,i,N_+i,N_+i+1) for i in range(nu-1)]+[((nv-1)*nu+i,(nv-1)*nu+i+1,N_+(nv-1)*nu+i+1,N_+(nv-1)*nu+i) for i in range(nu-1)]; me=bpy.data.meshes.new(nome); me.from_pydata([(0,0,-9)]*(2*N_),[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); s.o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(s.o); s.o['nome']=nome
    def posa(s,f,forza=1.,da=-1e9,fino=1e9):
        s.o.hide_render=f<=da or forza<=.03
        if s.o.hide_render: return
        V=s.V*(.35+.65*forza); h=np.maximum(.3,s.P[:,1]-s.fo); te=(V[:,1]+np.sqrt(V[:,1]**2+4*490*h))/980.; q1=min(1.,(f-da)/24./te.max()); q0=min(.98,max(0.,(f-fino)/24.)/te.max()); q=(q0+(q1-q0)*np.linspace(0,1,s.nv)**.9)[:,None]; t=q*te[None,:]; X=s.P[None,:,0]+V[None,:,0]*t; Y=s.P[None,:,1]+V[None,:,1]*t-490*t*t; Z=s.P[None,:,2]+V[None,:,2]*t; k=1-s.st*q**1.3; X=s.c[0]+(X-s.c[0])*k; T=f/24.; U=s.u[None,:]; W=(.16*np.sin(9*U+5*q-T*24+s.ph[0])+.12*np.sin(17*U-6*q-T*31+s.ph[1])+.09*np.sin(5*U+13*q-T*40+s.ph[2]))*np.clip(q*4,0,1); n=np.stack([np.zeros_like(X),np.zeros_like(X),np.ones_like(X)],-1); vh=np.stack([V[:,0],np.zeros(s.nu),V[:,2]],-1); vh/=np.maximum(1e-6,np.linalg.norm(vh,axis=1))[:,None]; n=np.broadcast_to(vh[None],(s.nv,s.nu,3)); d=s.sp*(1-.35*q)*(.4+.6*forza)*(.72+.28*np.sin(13*U+3*q-T*17+s.ph[3]))*np.minimum(1,np.minimum(U,1-U)*9+.18); C=np.stack([X,Y,Z],-1); A=C+n*(W+d/2)[...,None]; B=C+n*(W-d/2)[...,None]; M=np.concatenate([A.reshape(-1,3),B.reshape(-1,3)]); s.o.data.vertices.foreach_set('co',(np.c_[M[:,0],-M[:,2],M[:,1]]*K).astype(np.float32).ravel()); s.o.data.update()
