
import sys; LZ,RIP,*AA=sys.argv[1:]; sys.argv=['giri.py',LZ,'niente']; exec(compile(open('/home/claude/corso/blender_prova/giri.py').read(),'giri.py','exec'),globals())
rq=[float(x) for x in AA[:4]]; pulisci(); d=R[RIP](); S=bpy.context.scene; motore_clip(W,H,max(14,d['camp'])); FF=[int(x) for x in AA[4].split(',')]; Z_=float(AA[5]) if len(AA)>5 else 2.
if d.get('esposizione'): S.view_settings.exposure=d['esposizione']
r=S.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=rq; I=[]
for f in FF:
    t=time.time(); d['anim'](f*PASSO); r.filepath='/tmp/tp_.png'; bpy.ops.render.render(write_still=True); z=cv2.imread('/tmp/tp_.png'); I.append(cv2.resize(z,None,fx=Z_,fy=Z_,interpolation=cv2.INTER_CUBIC)); print(RIP,f,z.shape,round(time.time()-t,1),'s',flush=True)
cv2.imwrite('/tmp/tp.jpg',np.hstack(I),[1,92])
