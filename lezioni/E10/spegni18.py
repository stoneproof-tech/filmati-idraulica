

import sys,os,glob,shutil,cv2,numpy as np
F='/home/claude/corso/blender_prova/fot/'; D=F+'e10_matita/'; S=cv2.imread(F+'e10_spenta/0000.jpg').astype(np.float32); B=F+'e10_matita_accesa/'
if not os.path.exists(B): shutil.copytree(D,B)
arrivo=(sys.argv[1].rstrip('/')+'/') if len(sys.argv)>1 else D; os.makedirs(arrivo,exist_ok=True); H,W=S.shape[:2]; X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H)
A=cv2.imread(B+'0000.jpg').astype(np.float32); d=cv2.GaussianBlur(np.abs(A-S).max(2),(0,0),6.); print('differenza fuori dalla lampada',round(float(d[(X>.30)].mean()),2),'dentro',round(float(d[(X<.24)&(Y>.35)].mean()),2))
m=np.clip((.262-X)/.03,0,1)*np.clip((Y-.12)/.06,0,1); m=(m*m*(3-2*m))[...,None]
for p in sorted(glob.glob(B+'[0-9][0-9][0-9][0-9].jpg')): I=cv2.imread(p).astype(np.float32); cv2.imwrite(arrivo+os.path.basename(p),np.clip(I*(1-m)+S*m,0,255).astype(np.uint8),[1,95])
print('fatti',len(glob.glob(B+'[0-9][0-9][0-9][0-9].jpg')))
