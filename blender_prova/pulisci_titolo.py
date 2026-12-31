
import sys,glob,cv2,numpy as np,os,shutil
n=sys.argv[1]; x0,y0,x1,y1=map(int,sys.argv[2].split(',')); d='fot/'+n+'/'; os.makedirs('/tmp/prima_'+n,exist_ok=True)
for p in sorted(glob.glob(d+'[0-9][0-9][0-9][0-9]*.jpg')):
    q='/tmp/prima_'+n+'/'+os.path.basename(p)
    if not os.path.exists(q): shutil.copy(p,q)
    I=cv2.imread(q).astype(np.float32); R=I[y0:y1,x0:x1]; L=R.mean(2); H,W=L.shape
    b=np.median(R.reshape(-1,3)[L.reshape(-1)<np.percentile(L,45)],0); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    M=np.abs(L-b.mean())<7; A=np.stack([np.ones(M.sum()),xx[M]/W,yy[M]/H],1); F=np.stack([(np.stack([np.ones(H*W),xx.ravel()/W,yy.ravel()/H],1)@np.linalg.lstsq(A,R[...,c][M],rcond=None)[0]).reshape(H,W) for c in range(3)],2)
    t=np.percentile(L,99.2); a=(L-F.mean(2))/(t-F.mean(2)); S=(a>.62).astype(np.uint8); S=cv2.dilate(S,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3))).astype(np.float32); S=cv2.GaussianBlur(S,(3,3),.5)
    O=F+(R-F)*S[...,None]; I[y0:y1,x0:x1]=O; cv2.imwrite(p,np.clip(I+.5,0,255).astype(np.uint8),[1,95])
