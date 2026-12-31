

def _pix(P,S): q=[wcv(S,S.camera,Vector(p)) for p in P]; return np.array([[a.x*W,(1-a.y)*H] for a in q],np.float64),min(a.z for a in q)
def _sagoma(S,G,D,k=2):
    C=S.cycles; r=S.render; vl=bpy.context.view_layer; im=r.image_settings; V=S.view_settings; st=(r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof,V.look,V.view_transform,V.exposure,r.dither_intensity,im.color_depth,C.use_adaptive_sampling); col={q:tuple(q.color) for q in bpy.data.objects}; G=set(G)
    m=bpy.data.materials.get('sagoma9')
    if not m: m=bpy.data.materials.new('sagoma9'); q=N(m); q.n.remove(q.b); e=q('ShaderNodeEmission',{'Color':q('ShaderNodeObjectInfo').outputs['Color']}); q.t.links.new(e.outputs[0],q.o.inputs[0])
    for q in bpy.data.objects: q.color=(1,1,1,1) if q in G else (0,0,0,1)
    r.resolution_x,r.resolution_y=W*k,H*k; r.use_border=False; C.samples=1; C.use_adaptive_sampling=False; C.use_denoising=False; C.pixel_filter_type='BOX'; C.filter_width=.01; S.camera.data.dof.use_dof=False; V.look='None'; V.view_transform='Raw'; V.exposure=0; r.dither_intensity=0; vl.material_override=m; r.filepath=D+'sagoma.png'; bpy.ops.render.render(write_still=True); vl.material_override=None
    V.view_transform=st[9]; r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof,V.look,V.view_transform,V.exposure,r.dither_intensity,im.color_depth,C.use_adaptive_sampling=st
    for q,c in col.items(): q.color=c
    z=cv2.imread(D+'sagoma.png',0).astype(np.float32)/255.; os.remove(D+'sagoma.png'); return cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA)
class Ritaglio:
    def __init__(s,S,G,tipo,D,rendi,pia,altri,mar=.02,ombra=(.05,.03,.05,.02),camp=30,base=None,carta=None):
        s.S,s.G,s.tipo,s.D,s.rendi,s.pia,s.altri,s.mar,s.om,s.camp,s.base=S,G,tipo,D,rendi,pia,altri,mar,ombra,camp,base; s.K=[]; s.scelta=None; s.carta=carta; s.radice=G[0].parent or G[0]
        if tipo=='piano': V=np.array([v.co[:] for v in G[0].data.vertices]); a,b=V.min(0),V.max(0); z=b[2]; s.loc=[Vector((x,y,z)) for x,y in ((a[0],b[1]),(b[0],b[1]),(b[0],(a[1]+b[1])/2),(a[0],(a[1]+b[1])/2))]
    def posto(s,M=None):
        M=M or s.radice.matrix_world
        if s.tipo=='piano': return _pix([M@p for p in s.loc],s.S)[0]
        a,e=M@Vector((0,0,0)),M@Vector((0,0,1.387)); c=s.S.camera.matrix_world.translation; n=((e-a).cross((a+e)/2-c)).normalized()*.043; return _pix([a-n,a+n,e+n,e-n],s.S)[0]
    def terra(s,M=None):
        if s.tipo=='piano': return s.posto(M)
        t=(M or s.radice.matrix_world).translation; return _pix([(t.x+x,t.y+y,s.y0) for x,y in ((-.6,-.6),(.6,-.6),(.6,.6),(-.6,.6))],s.S)[0]
    def bianca(s):
        L=cv2.cvtColor(np.clip(s.pia,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32); ca=np.ones(L.shape[:2],bool) if s.carta is None else s.carta>.5
        if not ca.any(): return np.ones(L.shape[:2],np.float32)
        z=cv2.resize(L[...,0],(W//4,H//4),interpolation=cv2.INTER_AREA); z=cv2.GaussianBlur(cv2.dilate(z,np.ones((13,13),np.uint8)),(0,0),6.); z=cv2.resize(z,(W,H)); a,b=np.median(L[...,1][ca]),np.median(L[...,2][ca]); k=((z-L[...,0]>16)|(np.abs(L[...,1]-a)>9)|(np.abs(L[...,2]-b)>9)).astype(np.uint8); return 1.-cv2.dilate(k,np.ones((7,7),np.uint8)).astype(np.float32)
    def gira(s,M):
        S=s.S; s.base and s.base(); s.radice.matrix_world=M; via={q:q.hide_render for q in s.altri+s.G}; [setattr(q,'hide_render',True) for q in s.altri]; [setattr(q,'hide_render',False) for q in s.G]; bpy.context.view_layer.update()
        rq=riquadro(S,s.G,s.mar,s.om); x0,x1,y0,y1=max(0,int(rq[0]*W)//4*4),min(W,-(-math.ceil(rq[1]*W)//4)*4),max(0,int((1-rq[3])*H)//4*4),min(H,-(-math.ceil((1-rq[2])*H)//4)*4)
        p=s.rendi(s.camp,True,((x0+.2)/W,min(1,(x1+.2)/W),(H-y1+.2)/H,min(1,(H-y0+.2)/H))); p=cv2.resize(p,(x1-x0,y1-y0)) if p.shape[:2]!=(y1-y0,x1-x0) else p; al=_sagoma(S,s.G,s.D); A=s.pia.copy(); A[y0:y1,x0:x1]=p; [setattr(q,'hide_render',v) for q,v in via.items()]
        f=np.zeros((H,W),np.float32); f[y0:y1,x0:x1]=1; f=np.minimum(1,cv2.blur(f,(25,25))*2-1).clip(0,1) if False else f; ra=A/np.maximum(6.,s.pia); g=lambda q,k: cv2.GaussianBlur(q,(0,0),k); w=((al<.01)*f*(1 if s.carta is None else s.carta)*s.bianca()).astype(np.float32); n1,n2=g(w,1.7),g(w,9.); o1,o2=g(ra*w[...,None],1.7)/np.maximum(1e-4,n1)[...,None],g(ra*w[...,None],9.)/np.maximum(1e-4,n2)[...,None]; t=np.clip(n1*2.5-.25,0,1)[...,None]; om=o1*t+o2*(1-t); n3=cv2.resize(cv2.GaussianBlur(cv2.resize(w,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),11.),(W,H)); o3=cv2.resize(cv2.GaussianBlur(cv2.resize(ra*w[...,None],(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),11.),(W,H))/np.maximum(1e-4,n3)[...,None]; t2=np.clip(n2*8-.4,0,1)[...,None]; om=om*t2+np.where((n3<1e-3)[...,None],1.,o3)*(1-t2);
        om=1+(om-1)*(1 if s.carta is None else g(s.carta,3.)[...,None])
        b=np.zeros((H,W),np.float32); q=34; b[y0+(q if y0>0 else 0):y1-(q if y1<H else 0),x0+(q if x0>0 else 0):x1-(q if x1<W else 0)]=1; b=g(b,13.)[...,None]; om=1+(om-1)*b*f[...,None]; P=(A-(1-al)[...,None]*s.pia*om)*(al>.004)[...,None]; s.K.append(dict(p=s.posto(M),t=s.terra(M),al=al.astype(np.float32),P=P.astype(np.float32),om=(om-1).astype(np.float32)))
    def _mat(s,a,b): return cv2.getPerspectiveTransform(a.astype(np.float32),b.astype(np.float32))
    def metti(s,z,f=None):
        t=s.posto(); o=s.terra()
        if s.tipo=='asta' and (max(t[:,0])<-60 or min(t[:,0])>W+60 or min(t[:,1])>H+60 or max(t[:,1])<-60): return z
        c=t[:2].mean(0); d=np.array([np.hypot(*(k['p'][:2].mean(0)-c)) for k in s.K]); w=1/((d*d+(.05*W)**2)/W/W)**8; w/=w.sum(); w[w<.04]=0; w/=w.sum(); w=w if s.scelta is None or f is None else s.scelta[int(np.clip(round(f/PASSO*2),0,len(s.scelta)-1))]; al=np.zeros((H,W),np.float32); P=np.zeros((H,W,3),np.float32); om=np.zeros((H,W,3),np.float32)
        for k,q in zip(s.K,w):
            if q<=0: continue
            M=s._mat(k['p'],t); Mo=s._mat(k['t'],o); u=lambda x,M_,i_=cv2.INTER_CUBIC: cv2.warpPerspective(x,M_,(W,H),flags=i_,borderMode=cv2.BORDER_CONSTANT,borderValue=0); al+=q*u(k['al'],M); P+=q*u(k['P'],M); om+=q*u(k['om'],Mo,cv2.INTER_LINEAR)
        al=np.clip(al,0,1); return np.clip(z*np.clip(1+om,0,1.6)*(1-al)[...,None]+P,0,255)
def coperta(S,G):
    dg=bpy.context.evaluated_depsgraph_get(); c=S.camera.matrix_world.translation.copy(); M=(G[0].parent or G[0]).matrix_world; g={q.name for q in G}; k=0
    for z in np.linspace(.03,1.36,16):
        p=M@Vector((0,0,z)); d=p-c; L=d.length; d=d.normalized(); o=c.copy(); fa=0.
        for _ in range(12):
            h=S.ray_cast(dg,o,d,distance=L-fa)
            if not h[0]: break
            if h[4].name in g: break
            if not h[4].hide_render: k+=1; break
            fa+=(h[1]-o).length+1e-3; o=h[1]+d*1e-3
            if fa>=L: break
    return k
def fai_penna(S,G,d,n,D,rendi,pia,altri,K=4,base=None,carta=None):
    R=Ritaglio(S,G,'asta',D,rendi,pia,altri,max(.03,d.get('mar',.02)),(.05,.15,.17,.03),max(24,d.get('lastra',30)),base,carta); L=[]
    for f in range(n): d['anim'](f*PASSO); bpy.context.view_layer.update(); M=R.radice.matrix_world.copy(); p=R.posto(M); L.append((M,p))
    R.y0=min(M.translation.z for M,_ in L); dentro=lambda p,m=.012: all(m*W<x<(1-m)*W and m*H<y<(1-m)*H for x,y in p); su=lambda M: M.translation.z-R.y0
    B=[(M,p) for M,p in L if su(M)<.012 and dentro(p)]; radice=R.radice; libera=[]
    for M,p in B[::max(1,len(B)//40)]: radice.matrix_world=M; bpy.context.view_layer.update(); coperta(S,G) or libera.append((M,p))
    B=libera or B
    if not B:
        for M,p in L[::3]:
            if su(M)>.012 or not (0<p[0][0]<W and 0<p[0][1]<H): continue
            for t in np.linspace(0,1.,21):
                Q=M.copy(); Q.translation=M.translation+Vector((-t*1.2,t*.9,0)); q=R.posto(Q)
                if dentro(q): B.append((Q,q)); break
    assert B,'la penna non sta mai nel quadro'; X=[B[len(B)//2]]
    while len(X)<K:
        e=[min(np.hypot(*(p[0]-q[1][0])) for q in X) for M,p in B]; j=int(np.argmax(e))
        if e[j]<.13*W: break
        X.append(B[j])
    [R.gira(M) for M,_ in X]; I=np.zeros((2*n,len(X)))
    for t in range(2*n): d['anim'](t/2*PASSO); bpy.context.view_layer.update(); c=R.posto()[:2].mean(0); I[t,int(np.argmin([np.hypot(*(k['p'][:2].mean(0)-c)) for k in R.K]))]=1
    E=np.pad(I,((1,1),(0,0)),mode='edge'); R.scelta=(E[:-2]+2*E[1:-1]+E[2:])/4; return R
