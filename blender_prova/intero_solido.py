


import cv2,os,numpy as np
GW,GH=960,540
RESTA9=('manometro','termometro','orolog','contat','display','quadrante','pressostato_m')
VIA9=('condensa','goccia','perdita','vapor','bolla','sporco','calcare','fango','aria','freccia','tempo','gradi','occhio','curva9','asse9','onda','spruzz','getto','spia','numero','cartello','minuto','fiamma','scossa','suono','segno')
def _riemp(M): c,_=cv2.findContours(M.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); o=np.zeros(M.shape,np.uint8); cv2.drawContours(o,c,-1,1,-1); return o>0
def _disegna_p(g,px,py):
    m=np.zeros((GH*4,GW*4),np.uint8)
    for p in _parti(g):
        q=lambda r: np.round(np.stack([px(np.array(r.coords)[:,0]),py(np.array(r.coords)[:,1])],1)*4).astype(np.int32); cv2.fillPoly(m,[q(p.exterior)],255)
        for b in p.interiors: cv2.fillPoly(m,[q(b)],0)
    return cv2.resize(m,(GW,GH),interpolation=cv2.INTER_AREA)>127
COL9={}; CL9={}
def guscio(nome,f0=0.,camp=48,larg=1280):
    pulisci(); LIN.clear(); d=_prendi0(nome); motore_clip(larg,larg*9//16,camp); S=bpy.context.scene; d['anim'](f0*PASSO); bpy.context.view_layer.update(); cam=S.camera; D_=-cam.matrix_world.translation.y; cx,cz=cam.matrix_world.translation.x,cam.matrix_world.translation.z; Wp=D_*36./cam.data.lens; k=Wp/5.04
    fig=[o for o in bpy.data.objects if o.type=='MESH' and piatto1(o) and o.get('nome')!='muro']; px=lambda x: (x-cx)/Wp*GW+GW/2.; py=lambda z: GH/2.-(z-cz)/Wp*GW; I=[]
    for o in fig:
        if o.hide_render or abs(o.matrix_world.determinant())<1e-7: continue
        cl=_cl(o); CL9[o.name]=cl
        if str(o.get('nome')).startswith('aria') and cl in('gas','buio','acqua','plastica','vernice'): cl='buio'
        elif cl in('gas','segno','carta') or str(o.get('nome')).startswith(VIA9): continue
        g,y=_poli(o,np.array(o.matrix_world,float))
        if g is None or g.is_empty: continue
        if str(o.get('nome')).startswith(RESTA9): continue
        I.append(dict(g=g,y=y,cl=cl,c=_col(o),n=str(o.get('nome')),o=o.name))
    I.sort(key=lambda q:-q['y']); lab=np.zeros((GH,GW),np.int32); cav=np.zeros((GH,GW),bool); acq=np.zeros((GH,GW),bool)
    for i,q in enumerate(I,1):
        m=_disegna_p(q['g'],px,py); q['a']=int(m.sum())
        if q['cl'] in('acqua','buio'): cav|=m; acq|=m
        else: lab[m]=i; cav&=~m
    pieni=(lab>0)&~cav; edil=sum(int(((lab==i)&pieni).sum()) for i,q in enumerate(I,1) if q['cl'] in('cemento','mattone','legno'))
    if pieni.sum()<400: print('INTERO',nome,'NIENTE DA CHIUDERE',flush=True); return None
    if edil>.45*pieni.sum() and not os.environ.get('MURI'): print('INTERO',nome,'è un muro o un terreno: ci vuole una vista vera (VERO)',round(edil/pieni.sum(),2),flush=True); return None

    n,z,st,_=cv2.connectedComponentsWithStats((cav&~pieni).astype(np.uint8),connectivity=4); gr=cv2.dilate(pieni.astype(np.uint8),np.ones((5,5),np.uint8))>0; dentro=pieni.copy()
    for j in range(1,n):
        m=z==j; e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8))>0); bordo=(np.where(e)[1]<2)|(np.where(e)[1]>GW-3)|(np.where(e)[0]<2)|(np.where(e)[0]>GH-3)
        if e.sum() and (gr[e]|bordo).mean()>.42: dentro|=m
    dentro=cv2.morphologyEx(dentro.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))>0; bu=_riemp(dentro)&~dentro; fi0=cv2.dilate((~_riemp(dentro)).astype(np.uint8),np.ones((5,5),np.uint8))>0; fu0=[i for i in range(1,len(I)+1) if ((lab==i)&pieni&fi0).sum()>=7]; n,z,st,_=cv2.connectedComponentsWithStats(bu.astype(np.uint8),connectivity=4); sil=dentro.copy()
    for j in range(1,n):
        m=z==j
        if st[j,4]<260: sil|=m; continue
        an=(cv2.dilate(m.astype(np.uint8),np.ones((7,7),np.uint8))>0)&~m&pieni; tot=max(1,int(an.sum())); a_=np.bincount(lab[an&np.isin(lab,fu0)]) if (an&np.isin(lab,fu0)).any() else np.zeros(1); ch=[(I[i-1]['n'],I[i-1]['c']) for i in range(1,len(a_))]; T={}
        for i,c_ in enumerate(ch,1): T[c_]=T.get(c_,0)+a_[i]
        if T and max(T.values())>.86*sum(T.values()) and sum(T.values())>.33*tot or acq[m].any() or st[j,4]>.10*GW*GH: sil|=m
    vuoti=sil&~pieni; n,z,st,_=cv2.connectedComponentsWithStats(sil.astype(np.uint8),connectivity=4); tieni=np.zeros_like(sil)
    for j in range(1,n):
        m=z==j
        if (vuoti&m).sum()>.035*st[j,4] and (vuoti&m).sum()>250: tieni|=m
    if not tieni.any(): print('INTERO',nome,'non è un taglio: è già la cosa intera',flush=True); return None
    sil=tieni; pieni&=sil; chiusi={q['o'] for i,q in enumerate(I,1) if (_disegna_p(q['g'],px,py)&sil).sum()>.5*max(1,q['a'])}
    fuori=cv2.dilate((~sil).astype(np.uint8),np.ones((5,5),np.uint8))>0; est=set()
    for i,q in enumerate(I,1):
        m=(lab==i)&pieni
        if not m.any(): continue
        c=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8))>0); t=int((c&fuori).sum())
        if t>=max(7,.04*c.sum()): est.add(i)
    if not est: print('INTERO',nome,'non si capisce che cosa sta fuori',flush=True); return None
    d0=cv2.distanceTransform(sil.astype(np.uint8),cv2.DIST_L2,5); seme=np.isin(lab,list(est))&pieni&(d0<13.); _,vo=cv2.distanceTransformWithLabels((~seme).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); v=np.zeros(int(vo.max())+1,np.int32); v[vo[seme]]=lab[seme]; L2=np.where(sil,v[vo],0); H_=sil&~seme; nu=cv2.erode(np.pad(H_,1).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))[1:-1,1:-1]; n,z,st,_=cv2.connectedComponentsWithStats(nu,connectivity=8)
    for j in range(1,n):
        m=(cv2.dilate((z==j).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(49,49)))>0)&H_; an=(cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8))>0)&seme
        if an.any(): L2[m]=int(np.bincount(lab[an]).argmax())
    bo=sil&~(cv2.erode(sil.astype(np.uint8),np.ones((3,3),np.uint8))>0); boc=bo&cav; lungo=np.zeros((GH+240,GW+240),np.uint8); lungo[120:-120,120:-120]=sil; n,z,st,ce=cv2.connectedComponentsWithStats(cv2.dilate(boc.astype(np.uint8),np.ones((3,3),np.uint8)),connectivity=8); BY,BX=np.where(bo)
    for j in range(1,n):
        yy_,xx_=np.where((z==j)&boc)
        if len(yy_)<5: continue
        P=np.stack([xx_,yy_],1).astype(np.float64); c0=P.mean(0); _,s_,vt=np.linalg.svd(P-c0,full_matrices=False)
        if len(P)>2 and s_[1]>.20*s_[0]: continue
        t_=vt[0]; nn=np.array([-t_[1],t_[0]]); Q=np.stack([BX,BY],1)-c0; l_=Q@t_; e_=np.abs(Q@nn); w_=(l_.min(),l_.max()); vic=(e_<1.8)&(np.abs(l_)<len(P)/2+34); a1,a2=(l_[vic].min(),l_[vic].max()) if vic.any() else (-len(P)/2,len(P)/2); pr=c0+nn*6; dentro_=0<=int(pr[1])<GH and 0<=int(pr[0])<GW and sil[int(pr[1]),int(pr[0])]; nn=-nn if dentro_ else nn; q_=np.array([c0+t_*a1-nn*2,c0+t_*a2-nn*2,c0+t_*a2+nn*95,c0+t_*a1+nn*95])+120; cv2.fillPoly(lungo,[np.round(q_).astype(np.int32)],1)

    lb=np.pad(sil,120,mode='edge').astype(np.uint8); lb[120:-120,120:-120]=0; di_=cv2.distanceTransform(np.maximum(lungo,lb),cv2.DIST_L2,cv2.DIST_MASK_PRECISE); do=cv2.distanceTransform((~sil).astype(np.uint8),cv2.DIST_L2,cv2.DIST_MASK_PRECISE); la_=cv2.Laplacian(cv2.GaussianBlur(di_.astype(np.float32),(0,0),.8),cv2.CV_32F,ksize=1); mx=(la_<-.16)&(di_>1.5); Y,X=np.where(mx); r=di_[Y,X]; od=np.argsort(r)
    if len(od)>60000: od=od[np.linspace(0,len(od)-1,60000).astype(int)]
    R=np.zeros(di_.shape,np.float32); [cv2.circle(R,(int(X[j]),int(Y[j])),int(math.ceil(r[j]))+1,float(r[j]),-1) for j in od]; R=np.maximum(R,di_)[120:-120,120:-120]; di=di_[120:-120,120:-120]*sil; cap=.062*GW; Rc=np.minimum(cv2.GaussianBlur(R,(0,0),1.2),cap); s=np.clip(di-.5,0,Rc); h=np.sqrt(np.maximum(0,Rc**2-(Rc-s)**2)); giu=np.zeros_like(sil)
    for a,b in ((L2[:,1:]!=L2[:,:-1],1),(L2[1:]!=L2[:-1],0)): (giu[:,1:].__ior__(a) if b else giu[1:].__ior__(a))
    giu&=di>2.; so=cv2.GaussianBlur((cv2.dilate(giu.astype(np.uint8),np.ones((3,3),np.uint8))).astype(np.float32),(0,0),.9); h=cv2.GaussianBlur(h.astype(np.float32),(0,0),.8)-1.6*so; h=np.where(sil,np.maximum(h,0),-3.*do); ok=do<2.2; idx=np.full((GH,GW),-1,np.int64); idx[ok]=np.arange(ok.sum()); yy,xx=np.where(ok); u=Wp/GW; V=np.stack([cx+(xx+.5-GW/2.)*u,-h[ok]*u,cz-(yy+.5-GH/2.)*u],1).astype(np.float32)
    a,b,c,e=idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]; q=(a>=0)&(b>=0)&(c>=0)&(e>=0); F=np.stack([a[q],e[q],c[q],b[q]],1); La=cv2.dilate(L2.astype(np.float32),np.ones((5,5),np.float32)).astype(int); La=np.where(L2>0,L2,La)[:-1,:-1][q]; us=sorted(set(La.tolist())); me=bpy.data.meshes.new('intero9'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(len(F),4,np.int32)); ms=[]
    for i in us: c_=(I[i-1]['cl'],I[i-1]['c']) if i>0 else ('plastica',(.6,.6,.6)); m=_mat3(*c_); COL9[m.name]=c_; ms.append(m)
    [me.materials.append(m) for m in ms]; mi={i:j for j,i in enumerate(us)}; me.polygons.foreach_set('material_index',np.array([mi[i] for i in La.tolist()],np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True); ob=bpy.data.objects.new('intero9',me); S.collection.objects.link(ob); ob['nome']='intero9'
    return ob,us,chiusi,[I[i-1]['n'] for i in sorted(est)]
def intero_da(nome,f0=0.,camp=48,larg=1280,uscita=None):
    q=guscio(nome,f0,camp,larg)
    if not q: return None
    ob,us,chiusi,fu=q; chiusi=set(chiusi); n_=len(ob.data.vertices); V=np.empty(n_*3,np.float32); ob.data.vertices.foreach_get('co',V); m_=len(ob.data.loops); Lo=np.empty(m_,np.int32); ob.data.loops.foreach_get('vertex_index',Lo); Mi=np.empty(len(ob.data.polygons),np.int32); ob.data.polygons.foreach_get('material_index',Mi); MT=[(m.name.split('.')[0]) for m in ob.data.materials]; CM=[COL9[m.name] for m in ob.data.materials]
    pulisci(); d=prendi(nome); motore_clip(larg,larg*9//16,camp); S=bpy.context.scene; d['anim'](f0*PASSO); bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.type not in('MESH','CURVE','FONT','SURFACE') or o.name.startswith('fondo3'): continue
        nm=str(o.get('nome')); cl=None
        try: cl=CL9.get(o.name)
        except Exception: pass
        if o.name in chiusi or cl in('acqua','gas') or cl=='segno' and not nm.startswith(RESTA9) or nm.startswith(VIA9): o.hide_render=True
    me=bpy.data.meshes.new('intero9'); me.vertices.add(n_); me.vertices.foreach_set('co',V); me.loops.add(m_); me.loops.foreach_set('vertex_index',Lo); me.polygons.add(m_//4); me.polygons.foreach_set('loop_start',np.arange(0,m_,4,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(m_//4,4,np.int32)); [me.materials.append(_mat3(*c)) for c in CM]; me.polygons.foreach_set('material_index',Mi); me.polygons.foreach_set('use_smooth',np.ones(m_//4,bool)); me.update(calc_edges=True); ob=bpy.data.objects.new('intero9',me); S.collection.objects.link(ob); ob['nome']='intero9'
    r_=S.render; C=S.cycles; r_.resolution_x,r_.resolution_y=larg,larg*9//16; C.samples=camp; C.use_denoising=True; r_.use_border=False; os.makedirs(OUT+nome,exist_ok=True); p=uscita or OUT+nome+'/intero.jpg'; r_.filepath=TMP+'intero9.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(TMP+'intero9.png'); cv2.imwrite(p,z,[1,94]); print('INTERO',nome,'fatto',p,'parti fuori',fu[:12],flush=True); return p
if os.environ.get('INT'):
    pr=os.environ.get('PROVA','').split(',')
    for q_ in os.environ['INT'].split(','):
        n_,f_=(q_.split(':')+['0'])[:2]
        try: intero_da(n_,float(f_),int(pr[1]) if len(pr)>1 else 48,int(pr[0]) if len(pr)>1 else 1280,pr[2]+n_+'.jpg' if len(pr)>2 else None)
        except Exception as ex_: import traceback; print('INTERO',n_,'ERRORE',repr(ex_)[:300]); traceback.print_exc(limit=3)
