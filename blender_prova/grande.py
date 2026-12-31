

import cv2,os,time,numpy as np
FOT='/home/claude/corso/blender_prova/fot/'
for n_ in os.environ['GRANDE'].split(','):
    pulisci(); d=prendi(n_,True); d['anim'](0); bpy.context.view_layer.update(); S=bpy.context.scene; q_=float(os.environ.get('SCALA','2')); RX,RY=int(W*q_),int(H*q_); motore_clip(RX,RY,int(os.environ.get('CAMP','12'))); S.render.image_settings.file_format='PNG'; S.render.use_border=True; S.render.use_crop_to_border=True; t_=time.time(); G_=np.zeros((RY,RX,3),np.uint8); nq=max(1,math.ceil(q_)); B_=20
    for j in range(nq):
        for i in range(nq):
            x0,x1,y0,y1=RX*i//nq,RX*(i+1)//nq,RY*j//nq,RY*(j+1)//nq; a0,a1,b0,b1=max(0,x0-B_),min(RX,x1+B_),max(0,y0-B_),min(RY,y1+B_); S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=a0/RX,a1/RX,1-b1/RY,1-b0/RY; f_=f'/tmp/grande_{n_}.png'; S.render.filepath=f_; bpy.ops.render.render(write_still=True); Q=cv2.imread(f_); Q=cv2.resize(Q,(a1-a0,b1-b0)) if Q.shape[:2]!=(b1-b0,a1-a0) else Q; G_[y0:y1,x0:x1]=Q[y0-b0:y1-b0,x0-a0:x1-a0]; os.remove(f_); print('quadro',i,j,round(time.time()-t_),'s',flush=True)
    cv2.imwrite(FOT+n_+'/grande.jpg',G_,[1,91]); cv2.imwrite(FOT+n_+'/0000.jpg',cv2.resize(G_,(W,H),interpolation=cv2.INTER_AREA),[1,94]); print('GRANDE',n_,round(time.time()-t_),'s',flush=True)
