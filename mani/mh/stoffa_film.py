# LA MANICA DI UN BRACCIO PER TUTTO IL FILMATO: una simulazione sola, così le pieghe si muovono davvero.   python3 stoffa_film.py right|left ESCE.npz [passi massimi]
# prima la manica viene tirata su (fuori dal quadro), poi il braccio fa tutti i suoi movimenti e la stoffa lo segue
import sys,time,struct,os; sys.path.insert(0,'/home/claude/corso/mani/mh'); from tappi import *; import bpy
LATO,ESCE=sys.argv[1],sys.argv[2]; MAXP=int(sys.argv[3]) if len(sys.argv)>3 else 10**6
SU,LUNG,NT,PAS,GIU,PRE,MUOVI=15.4,50.,100,.36,9.5,40,26; seme=7 if LATO=='right' else 11
def strada(W,E,S,su,lung,passo):
    f=nz(E-W); g=nz(S-E); L=np.linalg.norm(E-W); Q=np.arange(0,lung,passo); an=math.acos(np.clip(f@g,-1,1)); ax=nz(np.cross(f,g)) if an>1e-3 else nz(np.cross(f,[.3,.5,.8])); e=np.array([ss((su+q-L+5.)/10.) for q in Q]); fr=[rot(ax,math.degrees(an)*x) for x in e]; ce=[W+f*su]
    for k in range(1,len(Q)): ce.append(ce[-1]+(fr[k]@f+fr[k-1]@f)/2*passo)
    return f,Q,np.array(ce),fr
rb=lambda s: np.interp(s,[0,6,10,14,18,22,26.5,31,40,60],[2.3,2.75,3.05,3.40,3.65,3.78,3.8,3.95,4.3,5.0]); rr=lambda s: np.interp(s,[6,10,14,17,22,26,30,40,60],[4.2,4.35,4.6,4.95,5.4,5.55,5.55,5.7,6.1])
M=Mano(1); TT=[t for t in tempi() if t<T['via']+RIT[LATO]+.10]; x0=(0,0); D=[]
for t in TT: d=braccio(M,LATO,t,x0); x0=d['polso']; D.append((d['W'],d['E'],d['S'],d['do']))
np.savez(ESCE+'.pose.npz',t=np.array(TT),W=np.array([a[0] for a in D]),E=np.array([a[1] for a in D]),S=np.array([a[2] for a in D]),do=np.array([a[3] for a in D]))
th=np.linspace(0,2*math.pi,NT,endpoint=False); t2=np.linspace(0,2*math.pi,44,endpoint=False); n=int(round((LUNG+GIU)/PAS)); rg=np.random.default_rng(seme)
def tubo(ce,fr,ra,f,do,th): z0=nz(do-f*(do@f)); y0=np.cross(z0,f); return np.array([ce[k]+np.outer(np.cos(th)*ra[k],fr[k]@y0)+np.outer(np.sin(th)*ra[k],fr[k]@z0) for k in range(len(ce))])
def braccio_t(W,E,S,do): f,Q,c,fr=strada(W,E,S,0.,SU+LUNG+6,.7); ra=rb(Q); z0=nz(do-f*(do@f)); y0=np.cross(z0,f); return np.array([c[k]+np.outer(np.cos(t2)*ra[k]*1.02,fr[k]@y0)+np.outer(np.sin(t2)*ra[k]*.98,fr[k]@z0) for k in range(len(c))])
def sta(W,E,S,do,g):                                       # la manica come base: g = di quanto è ancora giù. Contano solo l'orlo e la cima
    f,Q,ce,fr=strada(W,E,S,SU-g,LUNG+g,PAS); s=SU-g+Q; qf=np.linspace(0,len(Q)-1,n); kf=np.round(qf).astype(int)
    if g>GIU-.01: kf=np.minimum(np.arange(n),len(Q)-1); 
    else: kf[:7]=np.minimum(np.arange(7),len(Q)-1); kf[-5:]=len(Q)-1-np.arange(4,-1,-1)
    return tubo(ce[kf],[fr[k] for k in kf],rr(np.maximum(s[kf],SU-1)*.5+s[kf]*.5),f,do,th)
N=min(len(D),MAXP); A=[];B=[]
for k in range(PRE): g=GIU*(1-ss((k-1)/(MUOVI-1))); B.append(sta(*D[0],g)); A.append(braccio_t(*D[0]))
for k in range(N): B.append(sta(*D[k],0.)); A.append(braccio_t(*D[k]))
B[0]=B[0]+rg.normal(0,.03,B[0].shape)
if os.environ.get('SOLO_BASE'):                          # senza simulazione: serve solo per guardare in fretta dove stanno le braccia
    OUT=np.array([b.reshape(-1,3) for b in B[PRE:]],np.float32); m_=n; ix=np.arange(m_*NT).reshape(m_,NT); j2=np.roll(np.arange(NT),-1); F=np.stack([ix[:-1],ix[1:],ix[1:][:,j2],ix[:-1][:,j2]],-1).reshape(-1,4); x=np.arange(n)*PAS; rip=np.stack([np.repeat((5*np.cos(th))[None],n,0),np.repeat(x[:,None],NT,1),np.repeat((5*np.sin(th))[None],n,0)],-1).reshape(-1,3)
    mi=OUT.min((0,1)); ma=OUT.max((0,1)); I=np.round((OUT-mi)/(ma-mi)*65535).astype(np.uint16); dI=I.copy(); dI[1:]=I[1:]-I[:-1]; np.savez_compressed(ESCE,I=dI,mi=mi,ma=ma,F=F,rip=rip,n=n,nt=NT,t=np.array(TT[:N]),W=np.array([a[0] for a in D[:N]])); print('base fatta'); sys.exit()
bb=lambda P: np.c_[P.reshape(-1,3)[:,0],-P.reshape(-1,3)[:,2],P.reshape(-1,3)[:,1]]*.1
def pc2(file,L):
    with open(file,'wb') as f:
        f.write(struct.pack('<12siiffi',b'POINTCACHE2\0',1,L[0].size//3,1.,1.,len(L)))
        for P in L: f.write(bb(P).astype('<f4').tobytes())
FA,FB=ESCE+'.a.pc2',ESCE+'.b.pc2'; pc2(FA,A); pc2(FB,B)
bpy.ops.wm.read_factory_settings(use_empty=True); C=bpy.context.scene; C.render.fps=24; C.gravity=(0,0,-98.); C.frame_start=1; C.frame_end=PRE+N
def ob(nome,V,nt):
    m=V.size//3//nt; ix=np.arange(m*nt).reshape(m,nt); j2=np.roll(np.arange(nt),-1); F=np.stack([ix[:-1],ix[1:],ix[1:][:,j2],ix[:-1][:,j2]],-1).reshape(-1,4); me=bpy.data.meshes.new(nome); me.from_pydata(bb(V).tolist(),[],F.tolist()); me.update(); o=bpy.data.objects.new(nome,me); C.collection.objects.link(o); return o,ix,F
def segue(o,file): m=o.modifiers.new('p','MESH_CACHE'); m.cache_format='PC2'; m.filepath=file; m.frame_start=1.; m.play_mode='SCENE'; m.deform_mode='OVERWRITE'; m.forward_axis='POS_Y'; m.up_axis='POS_Z'; m.interpolation='LINEAR'
br,_,_=ob('braccio',A[0],44); segue(br,FA); br.modifiers.new('c','COLLISION'); br.collision.thickness_outer=.010; br.collision.cloth_friction=2.; br.collision.use_culling=False; br.collision.damping=.4
o,ix,F=ob('manica',B[0],NT); segue(o,FB); vg=o.vertex_groups.new(name='fermi'); vg.add(ix[-3:].ravel().tolist(),1.,'REPLACE'); vg.add(ix[0].tolist(),1.,'REPLACE'); vg.add(ix[1].tolist(),.6,'REPLACE')
m=o.modifiers.new('s','CLOTH'); q=m.settings; q.quality=14; q.mass=.12; q.air_damping=1.5; q.tension_stiffness=q.compression_stiffness=36.; q.shear_stiffness=9.; q.bending_stiffness=.35; q.tension_damping=q.compression_damping=5.; q.shear_damping=4.; q.bending_damping=.5; q.vertex_group_mass='fermi'; q.pin_stiffness=1.
c=m.collision_settings; c.use_collision=True; c.distance_min=.011; c.collision_quality=5; c.use_self_collision=True; c.self_distance_min=.012; m.point_cache.frame_start=1; m.point_cache.frame_end=PRE+N
t=time.time(); OUT=[]
for k in range(1,PRE+N+1):
    C.frame_set(k)
    if k>PRE: dg=bpy.context.evaluated_depsgraph_get(); ev=o.evaluated_get(dg); me=ev.to_mesh(); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); OUT.append(np.c_[V[:,0],V[:,2],-V[:,1]]*10.); ev.to_mesh_clear()
    if k%20==0: print(LATO,k,'/',PRE+N,round(time.time()-t),'s',flush=True)
OUT=np.array(OUT,np.float32)
for k in range(0,len(OUT),3):                              # la stoffa è ancora tutta fuori dal braccio?
    f,Q_,ce,fr=strada(D[k][0],D[k][1],D[k][2],0.,SU+LUNG+6,.7); b=rb(Q_); dd=np.linalg.norm(OUT[k][::7,None]-ce[None],axis=-1); j=dd.argmin(1); m=(dd[np.arange(len(j)),j]-b[j]); dentro=int((m<-.35).sum())
    if dentro>3: print(LATO,'DENTRO IL BRACCIO al fotogramma',k,dentro,'punti, il peggiore',round(float(m.min()),2),'cm',flush=True)
x=np.arange(n)*PAS; rm=5.; rip=np.stack([np.repeat((rm*np.cos(th))[None],n,0),np.repeat(x[:,None],NT,1),np.repeat((rm*np.sin(th))[None],n,0)],-1).reshape(-1,3)
mi=OUT.min((0,1)); ma=OUT.max((0,1)); I=np.round((OUT-mi)/(ma-mi)*65535).astype(np.uint16); dI=I.copy(); dI[1:]=I[1:]-I[:-1]; np.savez_compressed(ESCE,I=dI,mi=mi,ma=ma,F=F,rip=rip,n=n,nt=NT,t=np.array(TT[:N]),W=np.array([a[0] for a in D[:N]])); [os.remove(x) for x in (FA,FB)]; print(LATO,'fatto',round(time.time()-t),'s',I.shape,round(os.path.getsize(ESCE)/1e6,1),'MB')
