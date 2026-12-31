
import sys; from clip import *
nome=sys.argv[1]; bx=[float(x) for x in sys.argv[2:6]]; da,al=int(sys.argv[6]),int(sys.argv[7]); pulisci(); d=R[nome](); motore_clip(960,540,d['camp']); S=bpy.context.scene; D=OUT+nome+'/'; x0,x1,y0,y1=round(bx[0]*W),round(bx[1]*W),round((1-bx[3])*H),round((1-bx[2])*H); k=12; ftr=np.ones((y1-y0,x1-x0),np.float32); t=time.time()
for i in range(k):
    a=(i+1)/(k+1)
    if x0>0: ftr[:,i]=np.minimum(ftr[:,i],a)
    if x1<W: ftr[:,-1-i]=np.minimum(ftr[:,-1-i],a)
    if y0>0: ftr[i]=np.minimum(ftr[i],a)
    if y1<H: ftr[-1-i]=np.minimum(ftr[-1-i],a)
for f in range(al+1):
    d['anim'](f*PASSO)
    if f<da: continue
    S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H; S.render.filepath=D+'agg.png'; bpy.ops.render.render(write_still=True); z=cv2.resize(cv2.imread(D+'agg.png'),(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4); q=D+f'{f:04d}.jpg'; I=cv2.imread(q); g=ftr[:,:,None]; I[y0:y1,x0:x1]=np.clip(z*g+I[y0:y1,x0:x1]*(1-g)+.5,0,255).astype(np.uint8); cv2.imwrite(q,I,[1,95])
print('aggiunta',nome,al-da+1,round(time.time()-t,1),'s')
