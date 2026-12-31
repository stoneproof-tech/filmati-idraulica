

import sys; from clip import *; from bpy_extras.object_utils import world_to_camera_view as wcv
REG=[]; FERMA=[False]; _i=Vasca.__init__; _p=Vasca.passo
def _ini(s,*a,**k): _i(s,*a,**k); REG.append(s)
def _pas(s,*a,**k):
    if not FERMA[0]: _p(s,*a,**k)
Vasca.__init__=_ini; Vasca.passo=_pas
def riquadro(S,L,mar,omb):
    bpy.context.view_layer.update(); X=[];Y=[]
    for o in L:
        if o.hide_render or o.type!='MESH': continue
        C=[wcv(S,S.camera,o.matrix_world@Vector(c)) for c in o.bound_box]
        if all(q.z>.05 for q in C): X+=[q.x for q in C]; Y+=[q.y for q in C]; continue
        if not hasattr(o,'data') or not getattr(o.data,'vertices',None): return [0,1,0,1]
        V=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V); M=np.array(S.camera.matrix_world.inverted()@o.matrix_world); P=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; P=P[-P[:,2]>.15]
        if len(P): k=S.camera.data.lens/S.camera.data.sensor_width; X+=list(np.clip(.5+np.percentile(P[:,0]/-P[:,2]*k,(0,100)),-.2,1.2)); Y+=list(np.clip(.5+np.percentile(P[:,1]/-P[:,2]*k,(0,100))*S.render.resolution_x/S.render.resolution_y,-.2,1.2))
    if not X: return None
    return [max(0,min(X)-mar-omb[0]),min(1,max(X)+mar+omb[1]),max(0,min(Y)-mar*1.6-omb[2]),min(1,max(Y)+mar*1.6+omb[3])]
uni=lambda a,b: b if a is None else a if b is None else [min(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),max(a[3],b[3])]
mor=lambda d,a,b:(lambda u:u*u*(3-2*u))(np.clip((d-a)/(b-a),0,1))
def sfuma(h,w,L,k=12):
    g=np.ones((h,w),np.float32)
    for i in range(min(k,h//2,w//2)):
        a=(i+1)/(k+1)
        if L[0]: g[:,i]=np.minimum(g[:,i],a)
        if L[1]: g[:,-1-i]=np.minimum(g[:,-1-i],a)
        if L[2]: g[i]=np.minimum(g[i],a)
        if L[3]: g[-1-i]=np.minimum(g[-1-i],a)
    return g
def prepara_mappe(nome,D,n):
    S=bpy.context.scene; C=S.cycles; ids=sorted({o['nome'] for o in bpy.data.objects if 'nome' in o}); json.dump({'nomi':ids,'n':n,'v2':1},open(D+'nomi.json','w')); mid=bpy.data.materials.new('id'); q=N(mid); q.n.remove(q.b); oi=q('ShaderNodeObjectInfo'); em=q('ShaderNodeEmission',{'Color':oi.outputs['Color']}); q.t.links.new(em.outputs[0],q.o.inputs[0]); return ids,mid
def firma(fn,visti=None):
    import hashlib,types; visti=visti if visti is not None else {}; g=globals()
    def cod(c):
        if id(c) in visti: return
        visti[id(c)]=1; P.append(repr((c.co_code,c.co_names,[k for k in c.co_consts if not isinstance(k,types.CodeType)])))
        for k in c.co_consts: isinstance(k,types.CodeType) and cod(k)
        for n_ in c.co_names:
            v=g.get(n_)
            if isinstance(v,types.FunctionType) and '/lezioni/' in v.__code__.co_filename or isinstance(v,types.FunctionType) and v.__code__.co_filename in('base.py','taglio.py'): cod(v.__code__)
            elif isinstance(v,(int,float,str,tuple,list)) and len(repr(v))<4000: P.append(n_+repr(v))
    P=[]; cod(fn.__code__); return hashlib.md5('|'.join(P).encode()).hexdigest()
def fermi_di(nome,C_={}):
    import re,glob
    if not C_: C_['t']=''.join(open(q).read() for q in glob.glob('/home/claude/corso/lezioni/*/scaletta.py')+['/home/claude/corso/ventosa/scaletta.py'] if os.path.exists(q))
    r=set()
    for m in re.finditer(r"'"+nome+r"',(?:i=|im=)?(\d+)(?:,(\d+))?",C_['t']): r.update(int(x) for x in m.groups() if x)
    return r
def gira(nome,solo=None):
    REG.clear(); pulisci(); D=OUT+nome+'/'; os.makedirs(D,exist_ok=True); fi=firma(R[nome]); riprendi=False
    if os.path.exists(D+'firma.txt') and open(D+'firma.txt').read()==fi:
        if os.path.exists(D+'fatto'): print(nome,'già fatta'); return
        riprendi=True
    else: [os.remove(D+q) for q in os.listdir(D) if os.path.isfile(D+q)]; open(D+'firma.txt','w').write(fi)
    d=R[nome](); n=math.ceil(d['n']/PASSO); S=bpy.context.scene; motore_clip(W,H,d['camp']); C=S.cycles; t0=time.time(); ids,mid=prepara_mappe(nome,D,n)
    if not d.get('cycles'):
        try:
            L0=d.get('mobili'); L0=(L0(0) if callable(L0) else L0) or []
            if all(piatto1(o) for o in L0) and set(analisi(d)[1])<={'muro'} and tutta_piatta(d,n): gira_piatta(nome,d,n,D,ids); return
        except Exception as e: print(nome,'disegno svelto non riuscito:',repr(e)[:200],flush=True); pulisci(); d=R[nome](); motore_clip(W,H,d['camp']); S=bpy.context.scene; C=S.cycles; ids,mid=prepara_mappe(nome,D,n)
    via=d.get('via_mappa',('schiuma','schiuma_getto','bolla_aria','getto','getto_b','goccia'))
    def maschera(f):
        r=S.render; vl=bpy.context.view_layer; ve=[(o,o.hide_render) for o in bpy.data.objects if o.name.split('.')[0] in via]; [setattr(o,'hide_render',True) for o,_ in ve]; st=(r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof)
        for o in bpy.data.objects: v=ids.index(o['nome'])+1 if o.get('nome') in ids else 0; o.color=(v%32*8/255,v//32*8/255,0,1)
        r.resolution_x,r.resolution_y=320,180; r.use_border=False; C.samples=1; C.use_denoising=False; S.view_settings.look='None'; S.view_settings.view_transform='Raw'; r.dither_intensity=0; C.pixel_filter_type='BOX'; C.filter_width=.01; S.camera.data.dof.use_dof=False; vl.material_override=mid; r.filepath=D+'id.png'; bpy.ops.render.render(write_still=True); vl.material_override=None; zz=cv2.imread(D+'id.png').astype(np.float32); cv2.imwrite(D+f'm{f:04d}.png',(np.round(zz[...,2]/8)+32*np.round(zz[...,1]/8)).astype(np.uint8))
        r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof=st; r.dither_intensity=1; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; [setattr(o,'hide_render',h) for o,h in ve]
    mob=d.get('mobili'); sv=d.get('svelti',[]); prima=None; pia=None; rq0=None; area=0; m=0
    if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    def scatta(nomef,rq):
        nonlocal prima,area,m
        x0,x1,y0,y1=max(0,int(rq[0]*W)),min(W,math.ceil(rq[1]*W)),max(0,int((1-rq[3])*H)),min(H,math.ceil((1-rq[2])*H)); a=(x1-x0)*(y1-y0)/(W*H); area+=a; m+=1; piena=int(nomef[:4]) in fermi and 'm' not in nomef; rx,ry=(W,H) if piena else (960,540); S.render.resolution_x,S.render.resolution_y=rx,ry; C.samples=d['camp']+(4 if piena else 0); C.adaptive_threshold=.05
        S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H; S.render.filepath=D+'pezzo.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(D+'pezzo.png')
        if z.shape[:2]!=(y1-y0,x1-x0): z=cv2.resize(z,(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4)
        if not piena: z=cv2.addWeighted(z,1.45,cv2.GaussianBlur(z,(0,0),1.2),-.45,0)
        g=sfuma(y1-y0,x1-x0,(x0>0,x1<W,y0>0,y1<H)); A=prima[y0:y1,x0:x1]; B=pia[y0:y1,x0:x1]; zf=z.astype(np.float32); Af=A.astype(np.float32); s=d.get('soglia',3.0)
        d1=cv2.blur(cv2.absdiff(z,A).max(2),(5,5)).astype(np.float32); m1=mor(d1,s,s+6)[...,None]; o=Af+(zf-Af)*m1; d2=cv2.blur(cv2.absdiff(z,B).max(2),(5,5)).astype(np.float32); m2=(1-mor(d2,s,s+6))[...,None]; o=o+(B.astype(np.float32)-o)*m2; g=g[...,None]; prima[y0:y1,x0:x1]=np.clip(Af*(1-g)+o*g+.5,0,255).astype(np.uint8); cv2.imwrite(D+'tmp.jpg',prima,[1,95]); os.replace(D+'tmp.jpg',D+nomef)
    fermi=fermi_di(nome)|{0,n-1}
    for f in range(n):
        h0=[v.h.copy() for v in REG]; d['anim'](f*PASSO); L=mob(f*PASSO) if callable(mob) else mob
        if f==0:
            S.render.resolution_x,S.render.resolution_y=W,H; C.samples=min(24,d.get('lastra',20)); C.adaptive_threshold=.02; S.render.use_border=False; S.render.filepath=D+'lastra.png'
            if not os.path.exists(D+'lastra.png'): bpy.ops.render.render(write_still=True)
            pia=cv2.imread(D+'lastra.png'); prima=pia.copy(); os.path.exists(D+'0000.jpg') or cv2.imwrite(D+'0000.jpg',pia,[1,95]); print(nome,'lastra',round(time.time()-t0,1),'s',flush=True); t0=time.time(); rq0=riquadro(S,L,d.get('mar',.03),d.get('ombra',(0,0,0,0))) if L else None; maschera(0); continue
        rq=riquadro(S,L,d.get('mar',.03),d.get('ombra',(0,0,0,0))) if L else [d['bordo'][i] for i in range(4)]; u=uni(rq0,rq)
        if riprendi and os.path.exists(D+f'{f:04d}.jpg'):
            q=cv2.imread(D+f'{f:04d}.jpg')
            if q is not None and q.shape==(H,W,3) and (f%6 or os.path.exists(D+f'm{f:04d}.png')) and not (sv and any(a<=f-1<b for a,b in sv) and not os.path.exists(D+f'{f-1:04d}m.jpg')): prima=q; rq0=rq; continue
        if d.get('bordo') and u: b=d['bordo']; u=[max(u[0],b[0]),min(u[1],b[1]),max(u[2],b[2]),min(u[3],b[3])]
        if any(a<=f-1<b for a,b in sv):
            h1=[(v.h.copy(),v.v.copy()) for v in REG]; FERMA[0]=True
            for v,a,(c,_) in zip(REG,h0,h1): v.h=(a+c)/2
            if os.path.exists(D+f'{f-1:04d}m.jpg'): pass
            else: d['anim']((f-.5)*PASSO); scatta(f'{f-1:04d}m.jpg',u) if u else None
            for v,(c,x) in zip(REG,h1): v.h=c; v.v=x
            d['anim'](f*PASSO); FERMA[0]=False
        if u and u[1]>u[0]+.01 and u[3]>u[2]+.01: scatta(f'{f:04d}.jpg',u)
        else: cv2.imwrite(D+f'{f:04d}.jpg',prima,[1,95])
        rq0=rq
        if f%6==0: maschera(f)
        if f%10==9: print(nome,f+1,'/',n,round((time.time()-t0)/max(1,m),1),'s a fotogramma, riquadro medio',round(area/max(1,m)*100),'%',flush=True)
    open(D+'fatto','w').write(str(round(time.time()-t0))); print(nome,'FATTO',n,'fotogrammi in',round(time.time()-t0),'s',flush=True)
exec(compile(open('/home/claude/corso/blender_prova/piatto.py').read(),'piatto.py','exec'),globals())
def carica(lez):
    sys.path.insert(0,'/home/claude/corso/fabbrica'); g=globals(); exec(open('/home/claude/corso/lezioni/comuni/base.py').read(),g); q=f'/home/claude/corso/lezioni/{lez}/riprese.py'; exec(compile(open(q).read(),q,'exec'),g)
def prova(nome,fs,w=640,camp=8):
    pulisci(); d=R[nome](); S=bpy.context.scene; motore_clip(w,w*9//16,camp); I=[]; t=time.time(); h=w*9//16
    if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    mob=d.get('mobili'); q0=None
    for f in range(max(fs)+1):
        d['anim'](f*PASSO); L=mob(f*PASSO) if callable(mob) else mob; r=riquadro(S,L,d.get('mar',.03),d.get('ombra',(0,0,0,0))) if L else d.get('bordo')
        if f in fs:
            S.render.filepath=TMP+'pr_'+nome+'.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(TMP+'pr_'+nome+'.png'); u=uni(q0,r)
            if u: cv2.rectangle(z,(int(u[0]*w),int((1-u[3])*h)),(int(u[1]*w)-1,int((1-u[2])*h)-1),(0,0,255),1)
            cv2.putText(z,f'{nome} {f}',(6,16),0,.5,(0,255,255),1); I.append(z)
        q0=r
    while len(I)%2: I.append(I[-1]*0)
    cv2.imwrite(TMP+f'prova_{nome}.jpg',np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]),[1,90]); print(nome,'prova',round(time.time()-t,1),'s; fotogrammi in tutto',math.ceil(d['n']/PASSO))
if __name__=='__main__':
    A=sys.argv[1:]; pr=A[0]=='prova'; A=A[1:] if pr else A
    if ':' in A[0]: lez,nn=A[0].split(':'); carica(lez); A=nn.split(',')+A[1:]
    if pr: prova(A[0],[int(x) for x in A[1].split(',')] if len(A)>1 else [0]); sys.exit()
    for x in A: gira(x)
