import cv2,numpy as np
D='fot/entra/'; W,H=1280,720; b=(.14,.93,.10,1.0); x0,x1,y0,y1=round(b[0]*W),round(b[1]*W),round((1-b[3])*H),round((1-b[2])*H); k=14; L=cv2.imread('fot/colpo/lastra.png')
m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=1; e=np.zeros((H+2*k,W+2*k),np.float32); e[k:-k,k:-k]=m; e[:k,k+x0:k+x1]=1; e=cv2.erode(e,np.ones((2*k+1,2*k+1),np.uint8)); e=cv2.blur(e,(k,k))[k:-k,k:-k,None]
for f in range(74): q=D+f'{f:04d}.jpg'; I=cv2.imread(q); cv2.imwrite(q,np.clip(I*e+L*(1-e)+.5,0,255).astype(np.uint8),[1,95])
open(D+'rifatti','w').write('1'); print('rifuso')
