

import os,random,math
from mathutils import Vector
ROTT=dict(bianca=(.86,.86,.84),grigia=(.62,.63,.64),verde=(.35,.62,.42),ottone=(.78,.62,.33),ceramica=(.80,.74,.66),nera=(.05,.05,.05),azzurra=(.40,.55,.78))
def _mesh_vero(o):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e); me.transform(o.matrix_world); return me
def _unisci_mesh(O,nome):
    bpy.context.view_layer.update(); bm=bmesh.new(); M=[]
    for o in O:
        me=_mesh_vero(o); b=len(M); S=[s.material for s in o.material_slots] or [None]; M+=S; bm2=bmesh.new(); bm2.from_mesh(me)
        for f in bm2.faces: f.material_index+=b
        bm2.to_mesh(me); bm2.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); me=bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in M]; q=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(q); q['nome']=O[0].get('nome',nome); [setattr(o,'hide_render',True) for o in O]; return q
def _telaio(me,asse=None):
    P=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3).astype(float); c=(P.min(0)+P.max(0))/2
    if asse is None:
        w,V=np.linalg.eigh(np.cov((P-P.mean(0)).T)); k=0 if (w[1]-w[0])>(w[2]-w[1]) else 2; a=V[:,k]
    else: a=np.array(asse,float)
    a/=np.linalg.norm(a); h=(P-c)@a; c=c+a*(h.min()+h.max())/2; h=(P-c)@a; R=P-c-np.outer(h,a); return P,c,a,np.linalg.norm(R,axis=1),h
def _taglia(o,lame):
    me0=_mesh_vero(o); S=[s.material for s in o.material_slots]; q=bpy.data.objects.new('rotto_',me0); bpy.context.scene.collection.objects.link(q); q['nome']=o.get('nome','')
    veste=lambda m_: [m_.materials.__setitem__(i,m) if i<len(m_.materials) else m_.materials.append(m) for i,m in enumerate(S)]
    veste(me0)
    n0=len(me0.polygons)
    for sol in ('EXACT','FLOAT','MANIFOLD'):
        q.modifiers.clear()
        for l in lame:
            b=q.modifiers.new('crepa','BOOLEAN'); b.object=l; b.operation='DIFFERENCE'
            try: b.solver=sol
            except TypeError: continue
            if sol=='EXACT': b.use_hole_tolerant=True
            try: b.material_mode='TRANSFER'
            except Exception: pass
        bpy.context.view_layer.update(); n=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        if len(n.polygons)>.55*n0: q.modifiers.clear(); q.data=n; veste(n); o.hide_render=True; return q,len(n.polygons)-n0,sol
    bpy.data.objects.remove(q); return None,0,''
def _lama(V,F,m):
    m2=bpy.data.meshes.new('lama_'); m2.from_pydata([tuple(v) for v in V],[],F); m2.materials.append(m); bm=bmesh.new(); bm.from_mesh(m2); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(m2); bm.free(); l=bpy.data.objects.new('lama_',m2); bpy.context.scene.collection.objects.link(l); l.hide_render=True; return l
def _punti_di(O): bpy.context.view_layer.update(); L=[]; [L.append(np.array([v.co for v in _mesh_vero(o).vertices])) for o in O]; return np.concatenate(L)
def crepa(O,colore='bianca',lato=.35,largo=.40,seme=3,apri=.18,salto=.060,da=0.,fino=1.,verso=1):
    P=_punti_di(O).astype(float); c=(P.min(0)+P.max(0))/2; w,V_=np.linalg.eigh(np.cov((P-P.mean(0)).T)); a=V_[:,0 if (w[1]-w[0])>(w[2]-w[1]) else 2]; h=(P-c)@a; c=c+a*(h.min()+h.max())/2; h=(P-c)@a; Rr=np.linalg.norm(P-c-np.outer(h,a),axis=1); rm,h0,h1=Rr.max(),h.min(),h.max(); cam=np.array(bpy.context.scene.camera.matrix_world.translation); d=cam-c; d-=a*(d@a); d/=np.linalg.norm(d); e=np.cross(a,d); g=random.Random(seme); N=14; L=[]; U_=[0]+sorted(g.uniform(.05,.95) for _ in range(N-2))+[1]; of=0.
    for i in range(N):
        u=U_[i]; z=h0+(h1-h0)*(da+(fino-da)*u); w_=(largo*(.14+.86*(u if verso>0 else 1-u)))*K; of=of*.55+g.choice((-1,1))*salto*(g.random()**1.6)*1.35 if 0<i<N-1 else of*.5; L.append((z,lato+of+.09*math.sin(u*3.4+seme),w_))
    L[0]=(L[0][0]-(.02*(h1-h0) if da<=0 else 0),*L[0][1:]); L[-1]=(L[-1][0]+(.02*(h1-h0) if fino>=1 else 0),*L[-1][1:]); V=[]; F=[]
    for z,t,w_ in L:
        for rr in (.30*rm,1.12*rm):
            for s in (-1,1): V.append(c+a*z+rr*(math.cos(t)*d+math.sin(t)*e)+s*w_/2*(-math.sin(t)*d+math.cos(t)*e))
    for i in range(N-1): b=4*i; F+=[(b,b+4,b+6,b+2),(b+1,b+3,b+7,b+5),(b,b+1,b+5,b+4),(b+2,b+6,b+7,b+3)]
    F+=[(0,2,3,1),(4*N-4,4*N-3,4*N-1,4*N-2)]; l=_lama(V,F,mat('rottura_'+colore,c=ROTT[colore],r=.85)[0]); fatti=[]
    for o in O:
        q,k,sol=_taglia(o,[l]); fatti.append((k,sol))
        if q and apri and k:
            for v in q.data.vertices:
                p=np.array(v.co)-c; z=p@a; R=p-a*z; nr=np.linalg.norm(R)
                if nr<1e-6: continue
                t=math.atan2(R@e,R@d)-lato; t=(t+math.pi)%(2*math.pi)-math.pi; u=(z-h0)/(h1-h0); u=min(1,max(0,(u-da)/max(.05,fino-da))); u=u if verso>0 else 1-u
                if 0<t<1.3 and da-.05<=(z-h0)/(h1-h0)<=fino+.05: v.co=Vector(tuple(np.array(v.co)+(R/nr)*apri*K*(1-t/1.3)**2*u))
    print('crepa:',fatti,'raggio',round(rm/K,2),'alto',round((h1-h0)/K,2),'asse',np.round(a,2),flush=True)
    bocca=lambda u,s=0.: c+a*(h0+(h1-h0)*(da+(fino-da)*u))+rm*1.01*(math.cos(lato+s)*d+math.sin(lato+s)*e); return None,bocca,a
def _centro(nome,vicino=True):
    ca=bpy.context.scene.camera.matrix_world.translation; L=[]
    for o in bpy.data.objects:
        if o.type=='MESH' and not o.hide_render and (o.get('nome') or '')==nome: P=[o.matrix_world@Vector(q) for q in o.bound_box]; L.append(sum(P,Vector((0,0,0)))/8)
    L.sort(key=lambda p:(p-ca).length); return L[0]
def crepa_piana(O,vite,colore='ceramica',largo=.30,seme=4,lungo=7.,fondo=2.6,giu=1.,rami=3,pt=None):
    p=np.array(v3(*map(float,pt.split('/')))) if pt else np.array(_centro(vite)); P=_punti_di(O)
    P=_punti_di(O).astype(float); g=random.Random(seme); m=mat('rottura_'+colore,c=ROTT[colore],r=.9)[0]; ca=np.array(bpy.context.scene.camera.matrix_world.translation); Q=P[np.linalg.norm(P-p,axis=1)<3.2*K]; Q=Q if len(Q)>12 else P[np.argsort(np.linalg.norm(P-p,axis=1))[:60]]; w,V_=np.linalg.eigh(np.cov((Q-Q.mean(0)).T)); n=V_[:,0]; n=n if n@(ca-p)>0 else -n; s=p+n*(((Q-p)@n).mean()); su=np.array([0,0,1.]); su=su-n*(su@n)
    su=su/np.linalg.norm(su) if np.linalg.norm(su)>.3 else np.cross(n,[1,0,0]); dx=np.cross(su,n); lame=[]
    for k,(an,L_,w0,w1) in enumerate([(-90-8*giu,lungo,.55,1.),(62,lungo*.85,.9,.10),(148,lungo*.6,.7,.08)][:int(rami)]):
        a_=math.radians(an); d=dx*math.cos(a_)+su*math.sin(a_); e=np.cross(n,d); N=11; V=[]; F=[]; of=0.; U_=[0]+sorted(g.uniform(.06,.95) for _ in range(N-2))+[1]
        for i,u in enumerate(U_):
            of=of*.6+(g.choice((-1,1))*(g.random()**1.4)*.62*K if i else 0); w_=largo*(w0+(w1-w0)*u)*K; x=s+d*L_*u*K+e*(of+.35*K*math.sin(u*3+k))
            for q in (-1,1):
                for z in (-fondo,fondo): V.append(x+e*q*w_/2+n*z*K)
        for i in range(N-1): b=4*i; F+=[(b,b+4,b+5,b+1),(b+2,b+3,b+7,b+6),(b,b+2,b+6,b+4),(b+1,b+5,b+7,b+3)]
        F+=[(0,1,3,2),(4*N-4,4*N-2,4*N-1,4*N-3)]; lame.append(_lama(V,F,m))
    r=[]
    for o in O:
        for l in lame: q,k,sol=_taglia(o,[l]); r.append((k,sol)); o=q or o
    print('ceramica spaccata',r,'verso',np.round(n,2),'vite',np.round(p/K,1),flush=True); return None,(lambda u,s_=0.: s-su*2.5*K+n*.2*K),su
def gocce_da(p,n=3,r=.20,giu=(0,1.7,4.2)):
    G=[]
    for k in range(n): o=goccia_mesh('goccia'); s=(r*(1.0,.82,.72)[k%3])*K; o.matrix_world=Matrix.Translation(Vector((p[0],p[1],p[2]-giu[k%3]*K)))@Matrix.Diagonal((s,s,s*(1.0,1.25,1.4)[k%3],1)); G.append(o)
    return G
def colata(p,q,r=.11):
    m=lucida_acqua(); c=bpy.data.curves.new('rivolo_','CURVE'); c.dimensions='3D'; c.bevel_depth=r*K; c.bevel_resolution=4; s=c.splines.new('NURBS'); L=[p+(q-p)*u for u in np.linspace(0,1,6)]; s.points.add(len(L)-1); g=random.Random(5)
    for i,x in enumerate(L): s.points[i].co=(x[0]+g.uniform(-1,1)*.03*K,x[1]+g.uniform(-1,1)*.03*K,x[2],1); s.points[i].radius=(.7,1,.85,1.1,.9,1.25)[i]
    s.use_endpoint_u=True; o=bpy.data.objects.new('rivolo_',c); c.materials.append(m if not isinstance(m,tuple) else m[0]); o['nome']='acqua'; bpy.context.scene.collection.objects.link(o); return o
def gomma_fuori(O,lato=.0,fuori=.34,spess=.15,arco_=1.7,giu_=1.0,su=0.):
    q=_unisci_mesh(O,'g_'); P,c,a,r,h=_telaio(q.data); a=a if a[2]>0 else -a; rm=r.max(); c=c+a*su*K; cam=np.array(bpy.context.scene.camera.matrix_world.translation); d=cam-c; d-=a*(d@a); d/=np.linalg.norm(d); e=np.cross(a,d); L=[]; m,_=mat('gomma_rotta',c=(.022,.022,.024),r=.46); N=30
    for i in range(N+1):
        u=i/N; t=lato-arco_/2+arco_*u; o_=rm-.10*K+(fuori+.10)*K*math.sin(math.pi*min(1.,.16+u*.62))**1.2+(.35*K*max(0,u-.72)/.28); g_=-a*(giu_*K*max(0,(u-.60)/.40)**1.7); L.append(tuple(c+o_*(math.cos(t)*d+math.sin(t)*e)+g_))
    [setattr(o,'hide_render',False) for o in O]; q.hide_render=True
    s=tubo(L,spess*K,18,m,'gomma_r'); s['nome']='guarnizione'; f=L[-1]; k_=scatola('strappo',Vector(f),(spess*1.5*K,spess*1.1*K,spess*1.9*K),m,.02) if False else None; return s,np.array(L[N//2]),np.array(f)
VITE_={}
def fai_crepa(riga,prova=False):
    n_,f_,og,tipo,*al=riga.split(':'); A={k:(v[1:] if v[0]=='!' else float(v)) for k,v in (x.split('=') for x in (al[0].split(',') if al and al[0] else []))}; pulisci(); d=prendi(n_); w=640 if prova else W; motore_clip(w,w*9//16,10 if prova else 40); d['anim'](float(f_)*PASSO); bpy.context.view_layer.update(); O=[o for o in bpy.data.objects if o.type=='MESH' and not o.hide_render and (o.get('nome') or '')==og]; assert O,(og,sorted({o.get('nome') for o in bpy.data.objects if o.type=='MESH' and not o.hide_render and o.get('nome')}))
    zoom=A.pop('zoom',1.); goc=A.pop('gocce',2.); fuori_=tipo=='gomma'
    if tipo=='ceramica': vi_=A.pop('vite',None) or VITE_.get(n_); q,bocca,a=crepa_piana(O,vi_,**A); goc=0
    elif fuori_: s_,p0_,p1_=gomma_fuori(O,**{k:v for k,v in A.items() if k in ('lato','fuori','spess','arco_','giu_','su')}); bocca=lambda u,s=0.: p0_; a=np.array([0,0,1.]); [gocce_da(x-np.array([0,0,.16*K]),2) for x in (p0_,p1_)]; goc=0
    else: A['seme']=int(A.get('seme',3)); A['verso']=int(A.get('verso',1)); q,bocca,a=crepa(O,tipo,**A)
    if goc: g0=bocca(0.02 if a[2]>0 else .98); gocce_da(g0-np.array([0,0,.10*K]),3 if goc>1 else 2)
    ca=bpy.context.scene.camera
    if zoom!=1.: C=Vector(tuple(bocca(.5))); S=ca.data; from bpy_extras.object_utils import world_to_camera_view as wv; u=wv(bpy.context.scene,ca,C); S.lens*=zoom; S.shift_x=S.shift_x*1.+(0); D_=(C-ca.matrix_world.translation).normalized(); ca.rotation_mode='QUATERNION'; qv=ca.matrix_world.to_quaternion(); az=qv@Vector((0,0,-1)); r_=az.rotation_difference(D_); k_=r_.slerp(r_.__class__(),1/zoom*.85); ca.matrix_world=Matrix.Translation(ca.matrix_world.translation)@(k_@qv).to_matrix().to_4x4()
    if ca.data.dof.use_dof: ca.data.dof.focus_object=None; ca.data.dof.focus_distance=(Vector(tuple(bocca(.5)))-ca.matrix_world.translation).length
    p=f'/tmp/crepa_{n_}.jpg' if prova else f'/home/claude/corso/rotti/r_{n_}.jpg'; t=time.time(); bpy.context.scene.render.filepath=TMP+f'cr_{n_}.png'; bpy.ops.render.render(write_still=True); cv2.imwrite(p,cv2.imread(TMP+f'cr_{n_}.png'),[1,92]); print('ROTTO',p,round(time.time()-t),'s',flush=True)
for r_ in os.environ.get('CREPE','').split(';'):
    if r_.strip():
        try: fai_crepa(r_.strip(),bool(os.environ.get('PROVA')))
        except Exception as e_: import traceback; print('!!',r_,traceback.format_exc()[-900:],flush=True)
