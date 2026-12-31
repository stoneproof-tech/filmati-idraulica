

sys.path.insert(0,'/home/claude/corso/fabbrica'); import coppie as CP, re as _re
def _vero_mezzo(d,S,u,A_,B_,pia,nudo=False):
    C=S.cycles; x0,x1,y0,y1=max(0,int(u[0]*W)//4*4),min(W,-(-math.ceil(u[1]*W)//4)*4),max(0,int((1-u[3])*H)//4*4),min(H,-(-math.ceil((1-u[2])*H)//4)*4); S.render.resolution_x,S.render.resolution_y=960,540; C.samples=max(5,round(d['camp']*.75)); C.adaptive_threshold=.05; C.denoising_quality,C.denoising_prefilter='BALANCED','ACCURATE'
    S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=(x0+.2)/W,min(1,(x1+.2)/W),(H-y1+.2)/H,min(1,(H-y0+.2)/H); S.render.filepath=TMP+f'mz_{os.getpid()}.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(S.render.filepath); os.remove(S.render.filepath)
    if z.shape[:2]!=(y1-y0,x1-x0): z=cv2.resize(z,(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4)
    z=cv2.addWeighted(z,1.45,cv2.GaussianBlur(z,(0,0),1.2),-.45,0); q=lambda X: (lambda h,w: (lambda y: cv2.addWeighted(y,1.45,cv2.GaussianBlur(y,(0,0),1.2),-.45,0))(cv2.resize(cv2.resize(X,(max(1,round(w*.75)),max(1,round(h*.75))),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_LANCZOS4)))(*X.shape[:2])
    if nudo: O=A_.copy(); O[y0:y1,x0:x1]=z; return O
    O=cv2.addWeighted(A_,.5,B_,.5,0); g=sfuma(y1-y0,x1-x0,(x0>0,x1<W,y0>0,y1<H))[...,None]; a,b,c=(X[y0:y1,x0:x1] for X in (A_,B_,pia)); s_=d.get('soglia',3.); o=z.astype(np.float32)
    for X in (a,b,c): w=uguale(z,q(X),s_)[...,None]; o=o+(X.astype(np.float32)-o)*w
    O[y0:y1,x0:x1]=np.clip(O[y0:y1,x0:x1].astype(np.float32)*(1-g)+o*g+.5,0,255).astype(np.uint8); return O
def usati_di(nome,C_={}):
    import glob
    if not C_: C_['t']=''.join(open(q).read() for q in glob.glob('/home/claude/corso/lezioni/*/scaletta.py')+['/home/claude/corso/ventosa/scaletta.py'] if os.path.exists(q))
    r=[int(x) for m in _re.finditer(r"'"+nome+r"',(\d+),(\d+)",C_['t']) for x in m.groups()]; return (min(r),max(r)) if r else (0,None)
def stessa_scena(d,S,RC,a,A_,pia):
    d['anim'](2*a*PASSO); u=RC.RQ.get(2*a)
    if not u: return True
    u=[max(0,u[0]-.10),min(1,u[1]+.10),max(0,u[2]-.16),min(1,u[3]+.16)]; Z=_vero_mezzo(d,S,u,A_,A_,A_,nudo=True); x0,x1,y0,y1=int(u[0]*W)+40,int(u[1]*W)-40,int((1-u[3])*H)+40,int((1-u[2])*H)-40
    if x1-x0<20 or y1-y0<20: return True
    q=cv2.absdiff(cv2.GaussianBlur(Z,(0,0),3),cv2.GaussianBlur(A_,(0,0),3)).max(2)[y0:y1,x0:x1]; k=float((q>16).mean()); return k<.012
def in_mezzo(nome,da=0,al=None,soglia=45,dove=None,forte=600,massimo=14,subito=False):
    global PASSO
    D=OUT+(dove or nome)+'/'; n=len([q for q in os.listdir(D) if _re.fullmatch(r'\d{4}\.jpg',q)]); L_=CP.coppie(D,n,min(45,soglia),da,al) if n>1 else []; L=[a for a,_ in L_]; L3=[a for a,k in L_ if k>=soglia]; FO={a for a,k in sorted(L_,key=lambda q:-q[1])[:massimo] if k>=forte}
    if not L: print(nome,'in mezzo: non serve',flush=True); return 0
    P0=PASSO; t0=time.time(); ric=ver=0; stessa=None; no=0; lasc=0
    try:
        REG.clear(); pulisci(); PASSO=P0/2; d=prendi(nome); S=bpy.context.scene; motore_clip(W,H,d['camp']); mob=d.get('mobili')
        if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
        try: L0=(mob(0) if callable(mob) else mob) or []; pt=not d.get('cycles') and all(piatto1(o) for o in L0) and set(analisi(d)[1])<={'muro'} and tutta_piatta(d,2*n-1)
        except Exception as e: pt=False; pulisci(); d=prendi(nome); S=bpy.context.scene; motore_clip(W,H,d['camp']); mob=d.get('mobili')
        if pt: open(D+'piatta','w').write('1')
        else:
            L=L3
            if not L: print(nome,'in mezzo: non serve',flush=True); return 0
        if pt:
            G=Rilievo(W,H)
            for a in L:
                d['anim']((2*a+1)*PASSO); cv2.imwrite(D+f'{a:04d}m.jpg',G.quadro(),[1,95]); ver+=1
        elif REG: print(nome,'in mezzo: acqua mossa a mano, si lascia',flush=True); return 0
        else:
            F=sorted({2*a+k for a in L for k in (0,1,2)}); RC=Ricalco(d,2*n-1,D,mob,solo=F); pia=cv2.imread(D+'lastra.png'); pia=cv2.imread(D+'0000.jpg') if pia is None else pia; ok=RC.ok and bool(RC.mossi or RC.forma or RC.nati)
            if not RC.ok: print(nome,'in mezzo senza ricalco:',RC.no,flush=True)
            for a in L:
                if subito and os.path.exists(D+f'{a:04d}m.jpg'): continue
                A_,B_=(cv2.imread(D+f'{x:04d}.jpg') for x in (a,a+1)); g=2*a+1; im=None
                if ok:
                    for x in (g-1,g,g+1,0):
                        if x not in RC.X: d['anim'](x*PASSO); RC.mappa(x)
                    if os.environ.get('PEZZE','1')!='0' and (subito or stessa is not False):
                        if not subito and stessa is None: stessa=stessa_scena(d,S,RC,a,A_,pia)
                        if stessa is not False:
                            im=RC.ricava_p(g,g-1,g+1,A_,B_,pia); inc=RC.fuori
                            if inc.any() and inc.mean()<.45: d['anim'](g*PASSO); im,_q=calcola_incerti(d,S,RC,im,inc,TMP+f'mz_{os.getpid()}.png'); ver+=1
                            elif inc.any(): lasc+=1; [RC.X.pop(x) for x in list(RC.X) if x<g and x!=0]; continue
                            ric+=1; cv2.imwrite(D+'mz.jpg',im,[1,95]); os.replace(D+'mz.jpg',D+f'{a:04d}m.jpg'); [RC.X.pop(x) for x in list(RC.X) if x<g and x!=0]; continue
                    im,ma,bu=RC.ricava(g,g-1,g+1,A_,B_,pia)
                    if ma>AREA_B*2.5 or bu>AREA_H*2.5: im=None if (stessa is not False and a in FO) or ma>AREA_B*7 or bu>AREA_H*6 else im
                    ric+=im is not None
                if im is None:
                    if a not in FO: lasc+=1; continue
                    if stessa is None: stessa=stessa_scena(d,S,RC,a,A_,pia) if RC.ok else True
                    if not stessa: no+=1; continue
                    d['anim'](g*PASSO); q=[RC.RQ.get(x) for x in (g-1,g,g+1)] if RC.ok else [riquadro(S,(mob(x*PASSO) if callable(mob) else mob) or [],d.get('mar',.03),d.get('ombra',(0,0,0,0))) for x in (g,)]; u=None
                    for x in q: u=uni(u,x)
                    if d.get('bordo') and u: b=d['bordo']; u=[max(u[0],b[0]),min(u[1],b[1]),max(u[2],b[2]),min(u[3],b[3])]
                    if not u or u[1]<=u[0]+.01 or u[3]<=u[2]+.01: continue
                    u=[max(0,u[0]-.02),min(1,u[1]+.02),max(0,u[2]-.04),min(1,u[3]+.02)]; im=_vero_mezzo(d,S,u,A_,B_,pia); ver+=1
                cv2.imwrite(D+'mz.jpg',im,[1,95]); os.replace(D+'mz.jpg',D+f'{a:04d}m.jpg'); [RC.X.pop(x) for x in list(RC.X) if x<g and x!=0] if RC.ok else None
            os.path.exists(D+'mappa.exr') and os.remove(D+'mappa.exr')
    finally: PASSO=P0
    print(nome,'in mezzo',len(L),'ricavati',ric,'calcolati',ver,'lasciati',lasc,*(['LASCIATI (la scena è cambiata)',no] if no else []),'in',round(time.time()-t0),'s',flush=True); return len(L)
