
import bpy, bmesh, numpy as np, json, base64, struct
from mathutils import Matrix
g=open('/home/claude/corso/mani/right.glb','rb').read(); n=struct.unpack('<I',g[12:16])[0]; J=json.loads(g[20:20+n])
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/home/claude/corso/mani/right.glb')
me=[o for o in bpy.data.objects if o.type=='MESH' and o.vertex_groups][0]; me.parent=None
for m in list(me.modifiers): me.modifiers.remove(m)
bm=bmesh.new(); bm.from_mesh(me.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5); bm.to_mesh(me.data); bm.free()
md=me.modifiers.new('s','SUBSURF'); md.levels=1; bpy.context.view_layer.objects.active=me; bpy.ops.object.modifier_apply(modifier='s')
d=me.data; nomi=[v.name for v in me.vertex_groups]; ossa=[J['nodes'][i]['name'] for i in J['skins'][0]['joints']]
P=np.array([me.matrix_world@v.co for v in d.vertices]); P=np.c_[P[:,0],P[:,2],-P[:,1]]
W0={x['name']:x for x in J['nodes'] if x.get('name') in ossa}; polso=np.array(W0['wrist']['translation'])
H=lambda p:np.c_[p[:,2],p[:,0],p[:,1]]*100
Ph=H(P-polso)
tri=[]; d.calc_loop_triangles(); tri=np.array([t.vertices for t in d.loop_triangles])
def normali(X):
    a,b,c=X[tri[:,0]],X[tri[:,1]],X[tri[:,2]]; f=np.cross(b-a,c-a); N=np.zeros_like(X); [np.add.at(N,tri[:,i],f) for i in range(3)]; return N/np.linalg.norm(N,axis=1,keepdims=True)
N=normali(Ph)
if (N*(Ph-Ph.mean(0))).sum()<0: tri=tri[:,::-1]; N=normali(Ph)
ji=np.zeros((len(P),4),int); jw=np.zeros((len(P),4))
for i,v in enumerate(d.vertices):
    gr=sorted([(x.weight,ossa.index(nomi[x.group])) for x in v.groups if nomi[x.group] in ossa],reverse=True)[:4]; s=sum(w for w,_ in gr) or 1
    for k,(w,j) in enumerate(gr): ji[i,k]=j; jw[i,k]=w/s
dita=np.array([sum(jw[i,k] for k in range(4) if 'phalanx' in ossa[ji[i,k]] or 'tip' in ossa[ji[i,k]]) for i in range(len(P))])
Ph=Ph+N*(.07+.10*dita)[:,None]

punta=np.array([sum(jw[i,k] for k in range(4) if ('distal' in ossa[ji[i,k]] or 'tip' in ossa[ji[i,k]])) for i in range(len(P))])
poll=np.array([sum(jw[i,k] for k in range(4) if 'thumb' in ossa[ji[i,k]]) for i in range(len(P))])
def asseY(nome):
    x,y,z,w=W0[nome]['rotation']; return np.array([2*(x*y-w*z),1-2*(x*x+z*z),2*(y*z+w*x)])
dorso=np.zeros_like(Ph)
for i in range(len(P)):
    for k in range(4): dorso[i]+=jw[i,k]*asseY(ossa[ji[i,k]])
dh=np.c_[dorso[:,2],dorso[:,0],dorso[:,1]]; dh/=np.linalg.norm(dh,axis=1,keepdims=True)+1e-9
q=(N*dh).sum(1); r=np.random.default_rng(2); ond=np.sin(Ph[:,2]*2.1)*.06+np.sin(Ph[:,0]*3.3+1)*.05
val=q+ond-1.15*np.clip(punta-.15,0,1)
f=val[tri].mean(1); grp=(f>.18).astype(int)
ordn=np.argsort(grp,kind='stable'); tri=tri[ordn]; nn=int((grp==0).sum())
R=[]
for o in ossa:
    x,y,z,w=W0[o]['rotation']; m=np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]]); perm=np.array([[0,0,1],[1,0,0],[0,1,0]],float); R.append((perm@m).round(5).tolist())
T=[(np.array([W0[o]['translation'][2]-polso[2],W0[o]['translation'][0]-polso[0],W0[o]['translation'][1]-polso[1]])*100).round(3).tolist() for o in ossa]
lo,hi=Ph.min(0),Ph.max(0); qp=((Ph-lo)/(hi-lo)*65535).round().astype('<u2')
b=lambda a:base64.b64encode(a.tobytes()).decode()
out={'lo':lo.round(4).tolist(),'hi':hi.round(4).tolist(),'n':len(Ph),'p':b(qp),'j':b(ji.astype('u1')),'w':b((jw*255).round().astype('u1')),'t':b(tri.astype('<u2')),'nitrile':nn*3,'ossa':ossa,'R':R,'T':T}
s=json.dumps(out,separators=(',',':')); open('/home/claude/corso/app/motore/mano.json','w').write(s); print(len(Ph),'vertici',len(tri),'triangoli',len(s)//1024,'KB, nitrile',round(nn/len(tri),2)); print('scatola',lo.round(1),hi.round(1))
for o,t in zip(ossa,T): print(o.replace('phalanx-',''),t,end=' | ')
