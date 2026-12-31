


_CP=(352,198)
def _cp_scatta(S,w,h,camp,soglia,file,forte=False):
    C=S.cycles; r=S.render; r.use_border=False; r.use_crop_to_border=False; r.resolution_x,r.resolution_y=w,h; C.samples=camp; C.adaptive_threshold=soglia; C.denoising_quality,C.denoising_prefilter=('BALANCED','ACCURATE') if forte else ('FAST','FAST'); r.filepath=file; bpy.ops.render.render(write_still=True); return cv2.imread(file)
def _cp_diversi(A,B):
    a=cv2.GaussianBlur(cv2.resize(A,_CP,interpolation=cv2.INTER_AREA),(0,0),.9).astype(np.int16); b=cv2.GaussianBlur(B,(0,0),.9).astype(np.int16); k=np.ones((5,5),np.uint8); hi=cv2.dilate(a.astype(np.uint8),k).astype(np.int16); lo=cv2.erode(a.astype(np.uint8),k).astype(np.int16); d=np.maximum(b-hi,lo-b).max(2)
    hb=cv2.dilate(b.astype(np.uint8),k).astype(np.int16); lb=cv2.erode(b.astype(np.uint8),k).astype(np.int16); d=np.maximum(d,np.maximum(a-hb,lb-a).max(2)); m=cv2.morphologyEx((d>17).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,_,s,_c=cv2.connectedComponentsWithStats(m,connectivity=8); g=int(s[1:,4].max()) if n>1 else 0; return int(m.sum()),g,d
def controprova_1(nome,prova=False,solo=None):
    import re as re_
    D=OUT+nome+'/'; t0=time.time()
    if os.path.exists(D+'piatta') or not os.path.exists(D+'fatto'): return
    REG.clear(); pulisci(); d=prendi(nome); S=bpy.context.scene
    if d.get('schermo') or REG or d.get('cycles') is False: print(nome,'controprova: non serve (scritte o acqua mossa a mano)',flush=True); return
    motore_clip(W,H,d['camp'])
    if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    if os.path.exists(D+'odore.json') and not os.environ.get('CP_ODORE'): print(nome,'controprova: c\'è il vapore disegnato sopra, si lascia',flush=True); return
    F=sorted((int(q[:4])+(.5 if 'm' in q else 0),q) for q in os.listdir(D) if re_.fullmatch(r'\d{4}m?\.jpg',q)); solo=solo or ([float(x) for x in os.environ['CP_SOLO'].split(',')] if os.environ.get('CP_SOLO') else None); F=[x for x in F if solo is None or x[0] in solo]; t_=TMP+f'cp_{os.getpid()}.png'; R_={}; rif=[]; tp=0.
    for f,q in F:
        A=cv2.imread(D+q); d['anim'](f*PASSO); t1=time.time(); B=_cp_scatta(S,*_CP,6,.10,t_); tp+=time.time()-t1; tot,g,_=_cp_diversi(A,B); R_[q[:-4]]=(tot,g)
        if g>=300 or tot>=650 or os.environ.get('CP_FORZA'):
            rif.append(q[:-4])
            if prova: continue
            Z=_cp_scatta(S,W,H,max(8,d['camp']),.05,t_,True); cv2.imwrite(D+'cp.jpg',Z,[1,95]); os.replace(D+'cp.jpg',D+q)
        if len(R_)%20==0: print(nome,'controprova',len(R_),'/',len(F),'rifatti',len(rif),round((time.time()-t0)/len(R_),1),'s l\'uno',flush=True)
    json.dump(dict(rifatti=rif,misure=R_),open(D+'controprova.json','w')); os.path.exists(t_) and os.remove(t_); print(nome,'CONTROPROVA:',len(F),'fotogrammi, rifatti',len(rif),'in',round(time.time()-t0),'s; uno piccolo costa',round(tp/max(1,len(F)),1),'s',flush=True); return rif

# ---------------------------------------------------------------- LA CONTROPROVA CON LE DUE LASTRE (31/12, sera)



exec(compile(open('/home/claude/corso/blender_prova/duelastre.py').read(),'duelastre.py','exec'),globals())
def _cp_riempi(D,V,s=(1.4,3.,8.,20.,50.)):
    v=V.astype(np.float32); o=None
    for q in s:
        n=cv2.GaussianBlur(v,(0,0),q); m=cv2.GaussianBlur(D*v[...,None],(0,0),q)/np.maximum(n,1e-4)[...,None]
        o=m if o is None else np.where((n0>.35)[...,None],o,m); n0=n if q==s[0] else np.maximum(n0,n)
    return o
def _cp_tratti(d,n):
    S=bpy.context.scene; G=[]; prima=None
    for f in range(n):
        d['anim'](f*PASSO); bpy.context.view_layer.update(); c=S.camera; q=(c.name,)+tuple(round(float(v),5) for v in np.array(c.matrix_world).ravel())+(round(c.data.lens,4),)
        if q!=prima: G.append([f,f]); prima=q
        G[-1][1]=f
    return [(a,b) for a,b in G if b-a>=2]
def _cp_sfoca(s,cam):
    ds=cam.data.dof
    if not ds.use_dof: return lambda z: np.zeros_like(z)
    fo=ds.focus_distance if ds.focus_object is None else float(-(np.linalg.inv(np.array(cam.matrix_world))@np.array(ds.focus_object.matrix_world))[2,3]); r=cam.data.lens*.001/(2*ds.aperture_fstop); return lambda z: r*np.abs(z-fo)/np.maximum(z,.05)/max(fo,.05)*W*s.k
def controprova(nome,prova=False,solo=None):
    import re as re_
    D=OUT+nome+'/'; t0=time.time()
    if os.environ.get('CP_FORZA') or os.environ.get('CP_PRIMA'): return controprova_1(nome,prova,solo)
    if os.path.exists(D+'piatta') or not os.path.exists(D+'fatto'): return
    REG.clear(); pulisci(); d=prendi(nome); S=bpy.context.scene
    if d.get('schermo') or REG or d.get('cycles') is False: print(nome,'controprova: non serve (scritte o acqua mossa a mano)',flush=True); return
    if os.path.exists(D+'odore.json') and not os.environ.get('CP_ODORE'): print(nome,'controprova: c\'è il vapore disegnato sopra, si lascia',flush=True); return
    if S.objects.get('torcia_vera') is None or S.objects['torcia_vera'].data.energy<=0: return controprova_1(nome,prova,solo)
    motore_clip(W,H,d['camp'])
    if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
    n=math.ceil(d['n']/PASSO); F={int(q[:4])*2+(1 if 'm' in q else 0):q for q in os.listdir(D) if re_.fullmatch(r'\d{4}m?\.jpg',q)}; solo=solo or ([float(x) for x in os.environ['CP_SOLO'].split(',')] if os.environ.get('CP_SOLO') else None); t_=TMP+f'cp_{os.getpid()}.png'; G=_cp_tratti(d,n); fuori=sorted(g/2 for g in F if not any(2*a<=g<=2*b for a,b in G)); R_={}; rif=[]; tolti=[0.,0]; conto=dict(piccoli=0.,pezze=0,interi=0)
    for a,b in G:
        FF=[g for g in sorted(F) if 2*a<=g<=2*b and (solo is None or g/2 in solo)]
        if not FF: continue
        a0,m0=d['anim'],d.get('mobili'); d2=dict(d); d2['anim']=lambda t,a=a: a0(a*PASSO+t/2)
        if callable(m0): d2['mobili']=lambda t,a=a: m0(a*PASSO+t/2)
        d2['anim'](0); S=bpy.context.scene; RC=Ricalco(d2,2*(b-a)+1,TMP,d2.get('mobili'))
        if not RC.ok: print(nome,a,b,'senza lastre:',RC.no,flush=True); fuori+=[g/2 for g in FF]; continue
        if not RC.mossi and not RC.forma and not RC.nati: continue
        d2['anim'](0); RC.mappa(0)
        if getattr(RC,'to',None) is None: fuori+=[g/2 for g in FF]; continue
        due_lastre(d2,S,RC,t_); sfo=_cp_sfoca(RC,S.camera); cs=np.where(RC.zf<900,sfo(np.minimum(RC.zf,900)),0.).astype(np.float32); LIV=[0.,1.2,2.5,5.,10.]; coda=[]; K3=np.ones((3,3),np.uint8); w_,h_=_CP
        gi=lambda X: cv2.resize(X.astype(np.float32),(w_,h_),interpolation=cv2.INTER_AREA)
        def torcia(g):
            k=np.where(RC.OM0>.03,np.clip(RC.OM[g]/np.maximum(RC.OM0,.03),0,1),1.).astype(np.float32)
            if cs.max()<1.: return k
            o=k.copy()
            for l0,l1 in zip(LIV,LIV[1:]):
                m=(cs>l0)&(cs<=l1) if l1<LIV[-1] else cs>l0
                if m.any(): x=k if l0==0 else cv2.GaussianBlur(k,(0,0),l0*.55); y=cv2.GaussianBlur(k,(0,0),l1*.55); t=np.clip((cs-l0)/(l1-l0),0,1); o[m]=(x*(1-t)+y*t)[m]
            return o
        gL=_li(RC.GIU); dL=_li(RC.SU)-gL
        def peli(e):
            L=[o for o in bpy.data.objects if o.name.startswith('peli') and not o.hide_render and o.type in TIPI_R]
            if not L: return None
            dg=bpy.context.evaluated_depsgraph_get(); q=RC.zb,RC.ib,RC.pb; RC.zb=RC.zf.copy(); RC.ib=np.zeros((H,W),np.uint16); RC.pb=np.zeros((H,W,3),np.float32); [RC._passa(RC._rete(o,dg),RC.PM@np.array(o.matrix_world),1) for o in L]; m=cv2.dilate((RC.ib>0).astype(np.uint8),np.ones((7,7),np.uint8))>0; RC.zb,RC.ib,RC.pb=q; return m
        def chiudi(i):
            g,A,B,w,P,Dp,Vp=coda[i]; pe=[(x,.5 if j==i else .25) for j,x in enumerate(coda) if abs(j-i)<=1 and abs(x[0]-g)<=2]; sv=sum(p*x[6] for x,p in pe); sd=sum(p*x[6][...,None]*x[5] for x,p in pe); D_=sd/np.maximum(sv,1e-3)[...,None]; N=B+cv2.resize(_cp_riempi(D_,np.clip(sv*2,0,1)),(W,H),interpolation=cv2.INTER_LINEAR)
            sc=lambda X: cv2.GaussianBlur(np.abs(gi(X)-P).max(2),(0,0),1.); peg=(sc(N)>sc(A)+4.)&(gi(w)>.3); fr=cv2.resize(cv2.GaussianBlur(cv2.dilate(peg.astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.5),(W,H),interpolation=cv2.INTER_LINEAR); w2=(w*(1-np.clip(fr*1.4,0,1)))[...,None]; tolti[0]+=float(peg.mean()); tolti[1]+=1
            o=np.clip(A*(1-w2)+N*w2+.5,0,255).astype(np.uint8); tot,gr,dd=_cp_diversi(o,P.astype(np.uint8)); m=cv2.morphologyEx((dd>17).astype(np.uint8),cv2.MORPH_OPEN,K3); nc,lb,st,_c=cv2.connectedComponentsWithStats(m,connectivity=8); te=[j for j in range(1,nc) if st[j,4]>=40]; R_[F[g][:-4]]=(tot,gr)
            if te and not prova:
                q=cv2.dilate(np.isin(lb,te).astype(np.uint8),np.ones((5,5),np.uint8)); inc=cv2.resize(q,(W,H),interpolation=cv2.INTER_NEAREST)>0; rif.append(F[g][:-4]); d2['anim']((g-2*a)*PASSO)
                if inc.mean()>.40: o=_cp_scatta(S,W,H,max(8,d['camp']),.05,t_,True); conto['interi']+=1
                else: o,_q=calcola_incerti(d2,S,RC,o,inc,t_); conto['pezze']+=1
            if not prova: cv2.imwrite(D+'cp.jpg',o,[1,95]); os.replace(D+'cp.jpg',D+F[g])
            if len(R_)%20==0: print(nome,'controprova',len(R_),'/',len(F),'pezze',conto['pezze'],'interi',conto['interi'],round((time.time()-t0)/len(R_),1),'s l\'uno',flush=True)
        for g in FF:
            e=g-2*a; d2['anim'](e*PASSO); RC.mappa(e); idx,_,z,di,lab=RC.X[e]; mo=idx>0; A=cv2.imread(D+F[g]).astype(np.float32); B=_sr(gL+dL*torcia(e)[...,None]).astype(np.float32); t1=time.time(); P=_cp_scatta(S,w_,h_,12,.08,t_).astype(np.float32); conto['piccoli']+=time.time()-t1
            if mo.any():
                n_=np.zeros(int(lab.max())+1,np.float32); n_[lab[mo]]=sfo(z[mo]); de=di-n_[lab]*1.15
            else: de=np.full((H,W),99.,np.float32)
            pe_=peli(e); de=np.where(pe_,0.,de) if pe_ is not None else de; w=np.clip((de-2.5)/3.,0,1)*(~RC.LUCI); w=cv2.blur(w.astype(np.float32),(3,3))*(de>1.5); V=(gi((de>5)&~RC.LUCI)>.92).astype(np.float32); coda.append((g,A,B,w.astype(np.float32),P,(P-gi(B))*V[...,None],V))
            if len(coda)==2 and g==FF[1]: chiudi(0)
            if len(coda)==3: chiudi(1); coda.pop(0)
            [Q.pop(e-k,None) for Q in (RC.X,RC.OM,getattr(RC,'VF',{}),RC.T if isinstance(getattr(RC,'T',None),dict) else {}) for k in (1,2,3,4) if e-k>0]
        if coda: chiudi(len(coda)-1)
        if getattr(RC,'telo',None) is not None: bpy.data.objects.remove(RC.telo.o)
        d['anim']=a0
    json.dump(dict(rifatti=rif,misure=R_,lastre=1),open(D+'controprova.json','w')); os.path.exists(t_) and os.remove(t_); print(nome,'CONTROPROVA con le due lastre:',len(R_),'fotogrammi, pezze',conto['pezze'],'interi',conto['interi'],'· lasciato com\'era',round(100*tolti[0]/max(1,tolti[1]),2),'% · in',round(time.time()-t0),'s; uno piccolo costa',round(conto['piccoli']/max(1,len(R_)),1),'s',flush=True)
    if fuori and not prova: print(nome,'senza lastre',len(fuori),'fotogrammi: controprova semplice',flush=True); m1=json.load(open(D+'controprova.json')); r1=controprova_1(nome,False,fuori) or []; json.dump(dict(rifatti=rif+r1,misure=R_,lastre=1),open(D+'controprova.json','w'))
    return rif
