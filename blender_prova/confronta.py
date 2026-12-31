


import json as _j
NN=os.environ.get('NOMI','').split() or [k for k in R if k.startswith(LEZ.lower()+'_') and os.path.exists(OUT+k+'/fatto')]; w_,h_=480,270; RIS={}
for nome in NN:
    D=OUT+nome+'/'
    if not os.path.exists(D+'id.png') and not os.path.exists(D+'veri.json') and not os.environ.get('TUTTE'): print(nome,'disegno: non serve',flush=True); continue
    try:
        REG.clear(); pulisci(); t=time.time(); d=R[nome](); n=math.ceil(d['n']/PASSO); S=bpy.context.scene; motore_clip(w_,h_,12); C=S.cycles; C.samples=14; C.denoising_quality='HIGH'; C.denoising_prefilter='ACCURATE'; S.render.use_border=False
        if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
        F_=sorted(x for x in fermi_di(nome)|{n-1} if 0<x<n); I=[]; peg=0
        for f in range(n):
            if f not in F_ and not REG: continue
            d['anim'](f*PASSO)
            if f not in F_: continue
            S.render.filepath=TMP+'cf.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(TMP+'cf.png'); g=cv2.resize(cv2.imread(D+f'{f:04d}.jpg'),(w_,h_),interpolation=cv2.INTER_AREA)
            df=cv2.absdiff(cv2.GaussianBlur(z,(0,0),3),cv2.GaussianBlur(g,(0,0),3)).max(2); a=float((df>9).mean()*1000); peg=max(peg,a); RIS[f'{nome} {f}']=round(a,1); cv2.putText(g,f'{nome} {f}: {a:.0f}',(6,16),0,.5,(0,255,255),1); I.append(np.hstack([g,z,cv2.applyColorMap(np.clip(df*8,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO)]))
        if I: cv2.imwrite(f'/tmp/cf_{nome}.jpg',np.vstack(I),[1,88])
        print(nome,'peggio',round(peg),{k.split()[1]:v for k,v in RIS.items() if k.startswith(nome+' ')},round(time.time()-t),'s',flush=True)
    except Exception as e: import traceback; print('!!',nome,traceback.format_exc()[-300:],flush=True)
_j.dump(RIS,open(f'/tmp/cf_{LEZ}.json','w'))
