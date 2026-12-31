
import sys; LZ,RIP,*AA=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals())
rq=[float(x) for x in AA[:4]]; D=f'/home/claude/corso/blender_prova/fot/{RIP}/'; pulisci(); d=R[RIP](); S=bpy.context.scene; motore_clip(W,H,int(__import__('os').environ.get('CAMP',max(14,d['camp'])))); n=math.ceil(d['n']/PASSO); da,a=(int(AA[4]),int(AA[5])) if len(AA)>5 else (0,n-1)
if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
x0,x1,y0,y1=max(0,int(rq[0]*W)),min(W,math.ceil(rq[1]*W)),max(0,int((1-rq[3])*H)),min(H,math.ceil((1-rq[2])*H)); r=S.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H
g=sfuma(y1-y0,x1-x0,(x0>0,x1<W,y0>0,y1<H),24)[...,None]; pst=None; z=None; t0=time.time(); fatti=0; MOB=[o for o in S.objects if o.type=='MESH']
for f in range(da,a+1):
    d['anim'](f*PASSO); bpy.context.view_layer.update(); st=[tuple(round(v,4) for v in (C for row in o.matrix_world for C in row))+(o.hide_render,) for o in MOB if o.name.split('.')[0] not in ('acqua','acqua_dietro','faccia')]
    if st!=pst or z is None: r.filepath=D+'toppa.png'; bpy.ops.render.render(write_still=True); z=cv2.imread(D+'toppa.png'); fatti+=1
    pst=st; p=D+f'{f:04d}.jpg'; I=cv2.imread(p); I[y0:y1,x0:x1]=np.clip(I[y0:y1,x0:x1]*(1-g)+z*g+.5,0,255).astype(np.uint8); cv2.imwrite(p,I,[1,95])
    if f%10==0: print(RIP,f,'/',n,'veri',fatti,round(time.time()-t0),'s',flush=True)
os.path.exists(D+'toppa.png') and os.remove(D+'toppa.png'); print('FATTO',RIP,fatti,'pezzi veri',round(time.time()-t0),'s',flush=True)
