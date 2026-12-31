


from scipy.ndimage import map_coordinates
exec(compile(open('/home/claude/corso/blender_prova/ritagli.py').read(),'ritagli.py','exec'),globals())
def _mat_uv():
    m=bpy.data.materials.get('uv_schermo')
    if m: return m
    m=bpy.data.materials.new('uv_schermo'); q=N(m); q.n.remove(q.b); s=q('ShaderNodeSeparateXYZ',{0:q('ShaderNodeTexCoord').outputs['UV']}); c=q('ShaderNodeSeparateColor',{0:q('ShaderNodeObjectInfo').outputs['Color']}); a=q('ShaderNodeMath',{0:s.outputs[0],1:c.outputs[2]},operation='MULTIPLY'); b=q('ShaderNodeMath',{0:s.outputs[1],1:c.outputs[2]},operation='MULTIPLY'); k=q('ShaderNodeCombineColor',{0:a.outputs[0],1:b.outputs[0],2:c.outputs[2]}); e=q('ShaderNodeEmission',{'Color':k.outputs[0]}); q.t.links.new(e.outputs[0],q.o.inputs[0]); return m
def _posti(S,o,D,k=2):
    C=S.cycles; r=S.render; vl=bpy.context.view_layer; im=r.image_settings; st=(r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof,S.view_settings.look,S.view_settings.view_transform,S.view_settings.exposure,r.dither_intensity,im.color_depth,C.use_adaptive_sampling); col={q:tuple(q.color) for q in bpy.data.objects}
    for q in bpy.data.objects: q.color=(0,0,1 if q is o else 0,1)
    r.resolution_x,r.resolution_y=W*k,H*k; r.use_border=False; C.samples=1; C.use_adaptive_sampling=False; C.use_denoising=False; C.pixel_filter_type='BOX'; C.filter_width=.01; S.camera.data.dof.use_dof=False; S.view_settings.look='None'; S.view_settings.view_transform='Raw'; S.view_settings.exposure=0; r.dither_intensity=0; im.color_depth='16'; vl.material_override=_mat_uv(); r.filepath=D+'uv.png'; bpy.ops.render.render(write_still=True); vl.material_override=None
    S.view_settings.view_transform=st[9]; r.resolution_x,r.resolution_y,r.use_border,C.samples,C.use_denoising,C.pixel_filter_type,C.filter_width,S.camera.data.dof.use_dof,S.view_settings.look,S.view_settings.view_transform,S.view_settings.exposure,r.dither_intensity,im.color_depth,C.use_adaptive_sampling=st
    for q,c in col.items(): q.color=c
    z=cv2.imread(D+'uv.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/65535.; return z[...,2],z[...,1],z[...,0]>.5
def gira_schermo(nome,d,n,D,ids,prova=None):
    t0=time.time(); S=bpy.context.scene; C=S.cycles; r=S.render; s=d['schermo']; o,F_,img,luce=s['o'],s['f'],s['img'],s.get('modo','luce')=='luce'; L=d.get('mobili'); L=(L(0) if callable(L) else L) or []; mob=[q for q in L if q is not o]; fermi=fermi_di(nome)
    def rendi(camp,piena=True,b=None):
        r.resolution_x,r.resolution_y=(W,H) if piena else (960,540); C.samples=camp; C.adaptive_threshold=.03 if piena else .05; C.denoising_quality,C.denoising_prefilter=('HIGH','ACCURATE') if piena else ('BALANCED','ACCURATE'); r.use_border=bool(b); r.use_crop_to_border=bool(b)
        if b: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=b
        r.filepath=D+'pezzo.png'; bpy.ops.render.render(write_still=True); return cv2.imread(D+'pezzo.png')
    CA=(OUT+'.stanza_'+s['cassa']+'.npz') if s.get('cassa') else None; Kc=json.dumps([list(map(lambda x: round(x,4),q)) for q in S.camera.matrix_world]) ; gia=None
    if CA and os.path.exists(CA):
        gia=np.load(CA,allow_pickle=False); gia=gia if str(gia['chiave'])==Kc else None
    d['anim'](0); visti={q:q.hide_render for q in mob}; [setattr(q,'hide_render',True) for q in mob]; bpy.context.view_layer.update()
    if gia is None:
        u,v,ok=_posti(S,o,D); a0=np.asarray(img(0).convert('RGB')); assert ok.sum()>4000,'lo schermo non si vede'; F_.metti(img(0),'pia'); pia=rendi(d.get('lastra',30)).astype(np.float32)
    else: u,v,ok,a0,pia=gia['u'],gia['v'],gia['ok'],gia['a0'],gia['pia'].astype(np.float32)
    h,w=a0.shape[:2]; cv2.imwrite(D+'lastra.png',pia.astype(np.uint8))
    TI=(OUT+'.tinta_'+s['tinta']+'.npy') if s.get('tinta') else None; tinta=np.load(TI) if TI and gia is None and os.path.exists(TI) else None
    if gia is not None: LU=gia['LU']
    elif tinta is not None: LU=tinta
    else:

        X0,X1=np.percentile(u[ok],[.5,99.5])*w; Y0,Y1=(1-np.percentile(v[ok],[99.5,.5]))*h; nc,nr=14,25; cw,ch=(X1-X0)/nc,(Y1-Y0)/nr; bi=(255,255,255) if luce else tuple(int(x) for x in np.median(a0.reshape(-1,3),0)); T=Image.new('RGB',(w,h),bi); dr=ImageDraw.Draw(T); lv=np.linspace(0,255,7); CO=[(i,j,k) for i in range(7) for j in range(7) for k in range(7)]; pe=np.random.default_rng(1).permutation(nc*nr); dove={}
        for q,(i,j,k) in enumerate(CO): p=int(pe[q]); x,y=X0+(p%nc)*cw,Y0+(p//nc)*ch; dr.rectangle((x+cw*.5,y,x+cw,y+ch),fill=tuple(int(round(lv[t])) for t in (i,j,k))); dove[p]=q
        F_.metti(T,'colori'); chi=rendi(max(14,d.get('lastra',30)//2)).astype(np.float32); u1,v1,ok1=u[::2,::2],v[::2,::2],ok[::2,::2]; x_=(u1*w-X0)/cw; y_=((1-v1)*h-Y0)/ch; ce=(np.floor(y_)*nc+np.floor(x_)).astype(int); fx,fy=x_-np.floor(x_),y_-np.floor(y_); den=ok1&(x_>=0)&(x_<nc)&(y_>=0)&(y_<nr)&(fy>.22)&(fy<.78); A_=den&(fx>.60)&(fx<.90); B_=den&(fx>.10)&(fx<.40)
        me=lambda M: np.stack([np.bincount(ce[M],chi[...,c][M],nc*nr) for c in range(3)],1)/np.maximum(1,np.bincount(ce[M],minlength=nc*nr))[:,None]; mA,mB=me(A_),me(B_); nA=np.bincount(ce[A_],minlength=nc*nr); nB=np.bincount(ce[B_],minlength=nc*nr); LU=np.full((7,7,7,3),np.nan,np.float32)
        for p,q in dove.items():
            if nA[p]>=3 and (luce or nB[p]>=3): LU[CO[q]]=mA[p] if luce else mA[p]/np.maximum(1,mB[p])
        man=np.isnan(LU[...,0]); assert man.sum()<60,('troppi colori non letti',int(man.sum()))
        if man.any(): from scipy.ndimage import distance_transform_edt as _dt; ix=_dt(man,return_distances=False,return_indices=True); LU=LU[tuple(ix)]
    def colori(a): e=np.moveaxis(a.astype(np.float32)/255.*6,2,0).reshape(3,-1); return np.stack([map_coordinates(LU[...,c],e,order=1,mode='nearest') for c in range(3)],1).reshape(a.shape[0],a.shape[1],3).astype(np.float32)
    MX=(u*w-.5).astype(np.float32); MY=((1-v)*h-.5).astype(np.float32); base=colori(a0); giu=lambda z: cv2.resize(z,(W,H),interpolation=cv2.INTER_AREA)
    def componi(f):
        a=np.asarray(img(f).convert('RGB')); di=(np.abs(a.astype(np.int16)-a0).max(2)>2)
        if not di.any(): return pia.copy()
        yy,xx=np.where(di); y0,y1,x0,x1=max(0,yy.min()-3),yy.max()+4,max(0,xx.min()-3),xx.max()+4; c=np.zeros_like(base) if luce else np.ones_like(base); q=colori(a[y0:y1,x0:x1])
        if luce: c[y0:y1,x0:x1]=q; m=di.astype(np.float32); k=giu(cv2.remap(m,MX,MY,cv2.INTER_LINEAR,borderValue=0)*ok); z=giu(cv2.remap(c*m[...,None],MX,MY,cv2.INTER_LINEAR,borderValue=0)*ok[...,None]); return pia*(1-k[...,None])+z
        c[y0:y1,x0:x1]=q/np.maximum(.02,base[y0:y1,x0:x1]); z=cv2.remap(c,MX,MY,cv2.INTER_LINEAR,borderValue=(1,1,1)); z[~ok]=1; return pia*cv2.GaussianBlur(giu(z),(0,0),.45)

    if gia is None and tinta is None:
        fz=prova if prova is not None else (n-1)*PASSO; F_.metti(img(fz),'prova'); ve=rendi(max(14,d.get('lastra',30)//2)).astype(np.float32); co=componi(fz); dz=np.abs(cv2.GaussianBlur(ve,(0,0),1.)-cv2.GaussianBlur(co,(0,0),1.)).mean(2)[ok[::2,::2]]; print(nome,'scritta composta: differenza media',round(float(dz.mean()),2),'peggio (99%)',round(float(np.percentile(dz,99)),1),flush=True); cv2.imwrite(D+'prova_vero.jpg',ve.astype(np.uint8)); cv2.imwrite(D+'prova_composto.jpg',np.clip(co,0,255).astype(np.uint8)); assert dz.mean()<4.5 and np.percentile(dz,99)<42,'la scritta composta non somiglia a quella vera'
        if TI: np.save(TI,LU)
        if CA: np.savez_compressed(CA,chiave=Kc,u=u,v=v,ok=ok,a0=a0,pia=pia.astype(np.uint8),LU=LU)

    F_.metti(img(0),'pia'); [setattr(q,'hide_render',v) for q,v in visti.items()]; di=lambda x: [q for q in mob if q.get('nome')==x]; pen,cop=di('penna9'),di('copre9'); altri=[q for q in mob if q not in pen and q not in cop]; RC=RP=None; visto={}
    ca=cv2.erode(cv2.resize(ok.astype(np.uint8)*255,(W,H),interpolation=cv2.INTER_AREA),np.ones((13,13),np.uint8)); ca=(ca>250).astype(np.float32)
    if cop: d['anim'](0); bpy.context.view_layer.update(); RC=Ritaglio(S,cop,'piano',D,rendi,pia,pen+altri,d.get('mar',.02),d.get('ombra',(.05,.03,.05,.02)),max(24,d.get('lastra',30)),lambda: F_.metti(img(0),'pia'),ca); RC.gira(RC.radice.matrix_world.copy())
    if pen: RP=fai_penna(S,pen,d,n,D,rendi,pia,cop+altri,base=lambda: F_.metti(img(0),'pia'),carta=ca)
    def impronta(L):
        r_=[]
        for q in L:
            r_+=[round(x,4) for v in q.matrix_world for x in v]
            for m_ in q.data.materials:
                for e in (m_.node_tree.nodes if m_ and m_.node_tree else ()):
                    if e.type=='TEX_IMAGE' and e.image: a_=np.empty(len(e.image.pixels),np.float32); e.image.pixels.foreach_get(a_); r_.append(hash(a_[::37].tobytes()))
        return hash(tuple(r_))
    def quadro(f,piena):
        d['anim'](f); bpy.context.view_layer.update(); z=componi(f); vi=[q for q in altri if not q.hide_render]; im_=impronta(vi) if vi else None
        if im_ in visto: y0,y1,x0,x1,p,q=visto[im_]; z[y0:y1,x0:x1]=z[y0:y1,x0:x1]*(1-q)+p*q
        elif vi:
            rq=riquadro(S,vi,d.get('mar',.03),d.get('ombra',(0,0,0,0)))
            if rq is not None and rq[1]-rq[0]>.004 and rq[3]-rq[2]>.004:
                x0,x1,y0,y1=max(0,int(rq[0]*W)//4*4),min(W,-(-math.ceil(rq[1]*W)//4)*4),max(0,int((1-rq[3])*H)//4*4),min(H,-(-math.ceil((1-rq[2])*H)//4)*4)
                if x1-x0>8 and y1-y0>8:
                    [setattr(o_,'hide_render',True) for o_ in pen+cop]; p=rendi(max(24,d.get('lastra',30)),True,((x0+.2)/W,min(1,(x1+.2)/W),(H-y1+.2)/H,min(1,(H-y0+.2)/H))); p=cv2.resize(p,(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4 if not piena else cv2.INTER_AREA).astype(np.float32); m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=1; b=10; q=np.ones((y1-y0,x1-x0),np.float32); ra=lambda L_: np.minimum(1,np.minimum(np.arange(L_)+1,np.arange(L_)[::-1]+1)/b); gx=ra(x1-x0); gy=ra(y1-y0)
                    if x0==0: gx[:(x1-x0)//2]=1
                    if x1==W: gx[(x1-x0)//2:]=1
                    if y0==0: gy[:(y1-y0)//2]=1
                    if y1==H: gy[(y1-y0)//2:]=1
                    q=(gy[:,None]*gx[None])[...,None]; z[y0:y1,x0:x1]=z[y0:y1,x0:x1]*(1-q)+p*q; visto[im_]=(y0,y1,x0,x1,p,q); [setattr(o_,'hide_render',False) for o_ in pen+cop]
        if RC: z=RC.metti(z)
        if RP:
            rq=riquadro(S,pen,max(.03,d.get('mar',.02)),(.05,.15,.17,.03)) if coperta(S,pen) else None
            if rq is None: z=RP.metti(z,f)
            else:
                F_.metti(img(f),'vera%g'%f); vv=[(o_,o_.hide_render) for o_ in pen]; [setattr(o_,'hide_render',False) for o_ in pen]; x0,x1,y0,y1=max(0,int(rq[0]*W)//4*4),min(W,-(-math.ceil(rq[1]*W)//4)*4),max(0,int((1-rq[3])*H)//4*4),min(H,-(-math.ceil((1-rq[2])*H)//4)*4)
                if x1-x0>8 and y1-y0>8:
                    p=rendi(max(20,d.get('lastra',30)*2//3),True,((x0+.2)/W,min(1,(x1+.2)/W),(H-y1+.2)/H,min(1,(H-y0+.2)/H))); p=(cv2.resize(p,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA) if p.shape[:2]!=(y1-y0,x1-x0) else p).astype(np.float32); ra=lambda L_,a_,b_: np.maximum(np.minimum(1,(np.arange(L_)+1)/14.),0 if a_ else 1)*np.maximum(np.minimum(1,(np.arange(L_)[::-1]+1)/14.),0 if b_ else 1); q=(ra(y1-y0,y0>0,y1<H)[:,None]*ra(x1-x0,x0>0,x1<W)[None])[...,None]; z[y0:y1,x0:x1]=z[y0:y1,x0:x1]*(1-q)+p*q
                [setattr(o_,'hide_render',h_) for o_,h_ in vv]; F_.metti(img(0),'pia')
        return np.clip(z+.5,0,255).astype(np.uint8)
    via=d.get('via_mappa',('schiuma','schiuma_getto','bolla_aria','getto','getto_b','goccia')); ul=None
    for f in range(n):
        if os.path.exists(D+f'{f:04d}.jpg') and (f%6 or os.path.exists(D+f'm{f:04d}.png')): continue
        cv2.imwrite(D+f'{f:04d}.jpg',quadro(f*PASSO,f in fermi or f in(0,n-1)),[1,95])
        if f%6==0: maschera_di(ids,D,f,via)
        if f and f%10==0: print(nome,f,'/',n,round((time.time()-t0)/f,1),'s a fotogramma (scritta composta)',flush=True)
    a,b=usati_di(nome); b=n-1 if b is None else min(b,n-1)
    for f in range(a,b):
        if not os.path.exists(D+f'{f:04d}m.jpg'): cv2.imwrite(D+f'{f:04d}m.jpg',quadro((f+.5)*PASSO,False),[1,93])
    [os.path.exists(D+q) and os.remove(D+q) for q in('uv.png','pezzo.png')]; open(D+'mezzi','w').write('1'); open(D+'fatto','w').write(str(round(time.time()-t0))); print(nome,'FATTO (scritta composta)',n,'fotogrammi in',round(time.time()-t0),'s',flush=True)
