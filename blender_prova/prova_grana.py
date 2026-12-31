
import time
nome=os.environ.get('RIP','e07_pieno'); f0=int(os.environ.get('FOT','6')); pulisci(); d=prendi(nome); S=bpy.context.scene; motore_clip(1280,720,d['camp']); C=S.cycles; d['anim'](0); d['anim'](f0*PASSO); r=S.render; r.use_border=True; r.use_crop_to_border=True; b=[float(x) for x in os.environ.get('BORDO','.10,.42,.18,.62').split(',')]; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=b; I=[]
print('PARTE',C.samples,C.denoising_quality,C.denoising_prefilter)
for (cp,q,pf) in ((d['camp'],'BALANCED','FAST'),(d['camp'],'BALANCED','ACCURATE'),(d['camp'],'HIGH','ACCURATE'),(d['camp'],'BALANCED','NONE')):
    C.samples=cp; C.denoising_quality=q; C.denoising_prefilter=pf; r.filepath='/tmp/grana.png'; t=time.time(); bpy.ops.render.render(write_still=True); z=cv2.imread('/tmp/grana.png'); cv2.putText(z,f'{cp} {q} {pf} {time.time()-t:.1f}s',(6,16),0,.45,(0,255,255),1); I.append(z); print('GRANA',cp,q,pf,round(time.time()-t,1))
cv2.imwrite('/tmp/grana.jpg',np.vstack([np.hstack(I[:2]),np.hstack(I[2:4])]),[1,92])
