
import cv2,sys,glob,os,numpy as np; from cuci import zona,erosa,W,H
LARGA={'entra':(round(.14*W),W,0,round(.90*H))}
for c in sys.argv[1:]:
    z=LARGA.get(c) or zona(c); pieno=z==(0,W,0,H); e=np.ones((H,W,1),np.float32) if pieno else cv2.blur(cv2.copyMakeBorder(erosa(z,26).astype(np.float32),26,26,26,26,cv2.BORDER_REPLICATE),(14,14))[26:-26,26:-26,None]; n=0
    for m in sorted(glob.glob(f'fot/{c}/*m.jpg')):
        i=int(os.path.basename(m)[:4]); a,b,h=[cv2.imread(p).astype(np.float32) for p in (f'fot/{c}/{i:04d}.jpg',f'fot/{c}/{i+1:04d}.jpg',m)]; M=(a+b)/2; h=h*e+M*(1-e); d=h-M; f=((np.abs(cv2.blur(a-b,(9,9))).max(2)<4)&(np.abs(cv2.blur(d,(9,9))).max(2)<14)).astype(np.float32); f=cv2.erode(f,np.ones((7,7),np.uint8)); q=lambda x:cv2.GaussianBlur(cv2.resize(x,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),8,borderType=cv2.BORDER_REFLECT); w=q(f); k=q(d*f[...,None])/np.maximum(w,.02)[...,None]*np.clip(w/.2,0,1)[...,None]; h=h-cv2.resize(k,(W,H),interpolation=cv2.INTER_CUBIC); cv2.imwrite(m,np.clip(h+.5,0,255).astype(np.uint8),[1,95]); n+=1
    print('pareggiato',c,n,flush=True)
