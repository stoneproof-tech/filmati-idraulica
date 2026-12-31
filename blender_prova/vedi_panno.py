import sys,time; sys.path.insert(0,'/home/claude/corso/blender_prova'); from scena import *; from acque import *
D=np.load(QUI+'panno.npz'); P=D['P']; n=int(D['n']); print(P.shape)
pulisci(); motore(640,360,8); C=bpy.context.scene.cycles; C.max_bounces=5; C.diffuse_bounces=1; C.adaptive_threshold=.05; C.adaptive_min_samples=4
ino,zf,scuro,tp=lavello(); rubinetto((-.75,.35),cromo()); cucina(); luce()
Q=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; t=oggetto('panno',P[0]+np.array([-3.9,0,0]),Q,tela('#3f7fb5',30)); s=t.modifiers.new('s','SOLIDIFY'); s.thickness=.022; u=t.modifiers.new('u','SUBSURF'); u.levels=1; u.render_levels=1
uv=t.data.uv_layers.new(name='UV'); g=np.linspace(0,1,n); 
for l in t.data.loops: i=l.vertex_index; uv.data[l.index].uv=(g[i%n],g[i//n])
camera((-2.9,-5.2,5.6),(-3.9,.0,-1.0),50,5)
for k,f in enumerate((6,20,32,42,50,59)):
    t.data.vertices.foreach_set('co',(P[f]+np.array([-3.9,0,0])).ravel().astype(np.float32)); t.data.update(); bpy.context.scene.render.filepath=TMP+f'p_{k}.png'; bpy.ops.render.render(write_still=True)
import cv2
I=[cv2.imread(TMP+f'p_{k}.png') for k in range(6)]; cv2.imwrite(TMP+'conf.jpg',np.vstack([np.hstack(I[:3]),np.hstack(I[3:])]),[1,90])
