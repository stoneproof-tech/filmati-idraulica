


_CP=(352,198)
def _cp_scatta(S,w,h,camp,soglia,file,forte=False):
    C=S.cycles; r=S.render; r.use_border=False; r.use_crop_to_border=False; r.resolution_x,r.resolution_y=w,h; C.samples=camp; C.adaptive_threshold=soglia; C.denoising_quality,C.denoising_prefilter=('BALANCED','ACCURATE') if forte else ('FAST','FAST'); r.filepath=file; bpy.ops.render.render(write_still=True); return cv2.imread(file)
def _cp_diversi(A,B):
    a=cv2.GaussianBlur(cv2.resize(A,_CP,interpolation=cv2.INTER_AREA),(0,0),.9).astype(np.int16); b=cv2.GaussianBlur(B,(0,0),.9).astype(np.int16); k=np.ones((5,5),np.uint8); hi=cv2.dilate(a.astype(np.uint8),k).astype(np.int16); lo=cv2.erode(a.astype(np.uint8),k).astype(np.int16); d=np.maximum(b-hi,lo-b).max(2)
    hb=cv2.dilate(b.astype(np.uint8),k).astype(np.int16); lb=cv2.erode(b.astype(np.uint8),k).astype(np.int16); d=np.maximum(d,np.maximum(a-hb,lb-a).max(2)); m=cv2.morphologyEx((d>17).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,_,s,_c=cv2.connectedComponentsWithStats(m,connectivity=8); g=int(s[1:,4].max()) if n>1 else 0; return int(m.sum()),g,d
def controprova(nome,prova=False,solo=None):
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
        if g>=300 or tot>=650:
            rif.append(q[:-4])
            if prova: continue
            Z=_cp_scatta(S,W,H,max(8,d['camp']),.05,t_,True); cv2.imwrite(D+'cp.jpg',Z,[1,95]); os.replace(D+'cp.jpg',D+q)
        if len(R_)%20==0: print(nome,'controprova',len(R_),'/',len(F),'rifatti',len(rif),round((time.time()-t0)/len(R_),1),'s l\'uno',flush=True)
    json.dump(dict(rifatti=rif,misure=R_),open(D+'controprova.json','w')); os.path.exists(t_) and os.remove(t_); print(nome,'CONTROPROVA:',len(F),'fotogrammi, rifatti',len(rif),'in',round(time.time()-t0),'s; uno piccolo costa',round(tp/max(1,len(F)),1),'s',flush=True); return rif
