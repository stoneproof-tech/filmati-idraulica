
import sys,time; sys.path.insert(0,'/home/claude/corso/blender_prova'); from scena import *
def prova(L=4.7,n=58,F=60,seme=3):
    pulisci(); S=bpy.context.scene; m,_=mat('x',c=(.5,.5,.5)); o,b,zf=vasca(0,m); 
    V,Fc=tornio([(.60,zf+.02),(.47,zf+.0),(.43,zf-.06),(.41,zf-.42),(.30,zf-.5),(.001,zf-.5)],48); p=oggetto('buco',V,Fc,m)
    for q in (o,p):
        c=q.modifiers.new('c','COLLISION'); q.collision.thickness_outer=.02; q.collision.cloth_friction=12; q.collision.damping=.6
    g=np.linspace(-L/2,L/2,n); rg=np.random.default_rng(seme); X,Y=np.meshgrid(g,g); a=.35; R=np.hypot(X,Y); Z=1.35-.50*R+.13*np.sin(4*np.arctan2(Y,X)+.6)*R+rg.normal(0,.004,X.shape); k=.62; XX=(X*math.cos(a)-Y*math.sin(a))*k; YY=(X*math.sin(a)+Y*math.cos(a))*k
    V=np.c_[XX.ravel(),YY.ravel(),Z.ravel()+zf+.4]; Q=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; t=oggetto('panno',V,Q,m); vg=t.vertex_groups.new(name='presa'); idx=[i for i in range(n*n) if R.ravel()[i]<.36]; vg.add(idx,1,'REPLACE')
    pr=bpy.data.objects.new('presa',None); S.collection.objects.link(pr); hk=t.modifiers.new('gancio','HOOK'); hk.object=pr; hk.vertex_group='presa'; hk.strength=1
    c=t.modifiers.new('stoffa','CLOTH'); s=c.settings; s.quality=8; s.mass=.45; s.air_damping=3; s.tension_stiffness=18; s.compression_stiffness=18; s.shear_stiffness=8; s.bending_stiffness=.35; s.tension_damping=8; s.compression_damping=8; s.vertex_group_mass='presa'; c.collision_settings.use_collision=True; c.collision_settings.collision_quality=4; c.collision_settings.distance_min=.018; c.collision_settings.use_self_collision=True; c.collision_settings.self_distance_min=.022; c.collision_settings.self_friction=8
    S.gravity=(0,0,-22); S.frame_start=1; S.frame_end=F
    for f,z in ((1,0.),(6,0.),(32,-1.05),(50,-1.70),(F,-1.70)): pr.location=(0,0,z); pr.keyframe_insert('location',frame=f)
    c.point_cache.frame_start=1; c.point_cache.frame_end=F; O=[]; t0=time.time()
    for f in range(1,F+1):
        S.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); e=t.evaluated_get(dg).to_mesh(); A=np.empty(len(e.vertices)*3,np.float32); e.vertices.foreach_get('co',A); O.append(A.reshape(-1,3).copy()); 
        if time.time()-t0>600: print('fermo a',f); break
    O=np.array(O); np.savez_compressed(QUI+'panno.npz',P=O,n=n,zf=zf); print('panno',O.shape,round(time.time()-t0,1),'s', 'z',O[-1][:,2].min(),O[-1][:,2].max(),'zf',zf); return O
if __name__=='__main__': prova()
