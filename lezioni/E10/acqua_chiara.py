
import cv2,numpy as np,glob,os,sys
D='/home/claude/corso/blender_prova/fot/e10_prova1_base/'
if os.path.exists(D+'chiara'): sys.exit('già fatto')
Y,X=np.mgrid[0:720,0:1280].astype(np.float32)
for p in sorted(glob.glob(D+'[0-9]*.jpg')):
    g=cv2.imread(p).astype(np.float32); t=374+(X-560)*.1165; k=((X>481)&(Y>t-4)&(Y<t+13)).astype(np.float32); m=np.clip((g[...,0]-g[...,2]-6)/14,0,1)*k; m=np.maximum(m,np.clip((g[...,2]-g[...,0]-10)/14,0,1)*((Y>t+7)&(Y<t+14)&(X>481)))
    m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),.7)*k; L=cv2.cvtColor(g.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)/62.; u=np.clip((Y-t)/10,0,1); c=np.stack([214-26*u,204-34*u,178-52*u],-1)*(.80+.17*np.clip(L,.4,2.2))[...,None]; g=g*(1-m[...,None])+np.clip(c,0,250)*m[...,None]; cv2.imwrite(p,g.astype(np.uint8),[1,95])
open(D+'chiara','w').write('1'); print('fatto')
