
import cv2,os
for q_ in os.environ['DIS'].split(','):
    n_,f_=(q_.split(':')+['0'])[:2]; pulisci(); d=prendi(n_); motore_clip(W,H,8); d['anim'](float(f_)*PASSO); bpy.context.view_layer.update(); G_=Rilievo(W,H); z=G_.quadro(); os.makedirs(OUT+n_,exist_ok=True); cv2.imwrite(OUT+n_+'/intero.jpg',z,[1,94]); print('DISEGNO',n_,z.shape,flush=True)
