
import numpy as np, math
from scena import *
class Vasca:
    def __init__(s,cx,mat,nx=104,ny=122,c=4.2,smorza=1.5,nome='acqua'):
        s.cx=cx; s.nx,s.ny=nx,ny; s.x=np.linspace(-1.70,1.70,nx); s.y=np.linspace(-2.02,2.02,ny); s.X,s.Y=np.meshgrid(s.x,s.y); s.h=np.zeros((ny,nx)); s.v=np.zeros((ny,nx)); s.c=c; s.k=smorza; s.dx=s.x[1]-s.x[0]
        F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; V=np.c_[s.X.ravel()+cx,s.Y.ravel(),np.zeros(nx*ny)]; s.o=oggetto(nome,V,F,mat); s.o['nome']='acqua'; s.P=V.copy()
    def passo(s,dt,forze=()):
        n=max(1,int(math.ceil(dt*s.c/(s.dx*.55)))); d=dt/n
        for _ in range(n):
            H=np.pad(s.h,1,mode='edge'); L=(H[:-2,1:-1]+H[2:,1:-1]+H[1:-1,:-2]+H[1:-1,2:]-4*s.h)/s.dx**2; s.v+=d*(s.c**2*L-s.k*s.v)
            for x,y,r,f in forze: s.v+=d*f*np.exp(-((s.X-x)**2+(s.Y-y)**2)/r**2)
            s.v-=s.v.mean(); s.h+=d*s.v
        s.h*=.999
    def posa(s,liv,extra=None):
        z=liv+s.h+(extra if extra is not None else 0); s.P[:,2]=z.ravel(); s.o.data.vertices.foreach_set('co',s.P.ravel().astype(np.float32)); s.o.data.update()
    def mulinello(s,prof,raggio,ang,bracci=.02):
        r=np.hypot(s.X,s.Y); t=np.arctan2(s.Y,s.X); f=-prof/(1+(r/raggio)**2)**1.25; b=bracci*np.cos(3*t-9*np.log(r+.15)+ang)*np.exp(-(r/.85)**1.5)*np.clip(r/.22,0,1); return f+b

def schiuma(vasche,semi=7,n=150,liv=0):
    rg=np.random.default_rng(semi); O=[]; m,k=mat('schiuma',c=(.93,.93,.90),r=.3,sss=.3,spec=.6); b,_=mat('briciola',c=(.40,.25,.10),r=.8); me=bpy.data.meshes.new('bolla'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=14,v_segments=8,radius=1); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); mb=me.copy(); mb.materials.clear(); mb.materials.append(b)
    for cx in vasche:
        G=[(rg.uniform(-1.4,1.4),rg.uniform(-1.75,1.75)) for _ in range(7)]
        for i in range(n):
            if i<n*.82: g=G[rg.integers(len(G))]; x,y=g[0]+rg.normal()*.13,g[1]+rg.normal()*.09; r=abs(rg.normal())*.013+.007; mm=me
            else: x,y=rg.uniform(-1.4,1.4),rg.uniform(-1.7,1.7); r=rg.uniform(.012,.030); mm=mb
            x=float(np.clip(x,-1.5,1.5)); y=float(np.clip(y,-1.8,1.8)); o=bpy.data.objects.new('schiuma',mm); o.scale=(r,r*rg.uniform(.7,1),r*(.75 if mm is me else .5)); o.rotation_euler=(0,0,rg.uniform(0,3)); o.location=(cx+x,y,liv); bpy.context.scene.collection.objects.link(o); O.append((o,cx,x,y))
    return O
def galleggia(O,V,liv):
    for o,cx,x,y in O:
        w=V.get(cx)
        if w is None: continue
        i=int(np.clip((x-w.x[0])/w.dx,0,w.nx-1)); j=int(np.clip((y-w.y[0])/(w.y[1]-w.y[0]),0,w.ny-1)); o.location=(cx+x,y,liv+float(w.h[j,i])+o.scale[2]*.25)
