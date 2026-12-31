
import sys,numpy as np,cv2; from flusso import Solidi,D
n=sys.argv[1]; K=[int(k) for k in sys.argv[2].split(',')]; x0,x1,z0,z1=map(float,sys.argv[3:7]); y=float(sys.argv[7]) if len(sys.argv)>7 else 0.; sol=Solidi(n); s=int(min(400/(x1-x0),420/(z1-z0))); W,H=int((x1-x0)*s),int((z1-z0)*s); R=[]
X,Z=np.meshgrid(x0+(np.arange(W)+.5)/s,z1-(np.arange(H)+.5)/s); G=np.c_[X.ravel(),np.full(W*H,y),Z.ravel()]
for k in K:
    P=np.fromfile(f'{D}{n}/{k:04d}.bin',np.float32).reshape(-1,3); d=sol(G,k).reshape(H,W); im=np.full((H,W,3),255,np.uint8); im[d<0]=(190,190,190); q=P[np.abs(P[:,1]-y)<sol.dx*.8]; a=((q[:,0]-x0)*s).astype(int); b=((z1-q[:,2])*s).astype(int); m=(a>=0)&(a<W)&(b>=0)&(b<H); im[b[m],a[m]]=(200,90,20); cv2.putText(im,f'{k}  {len(P)//1000}k',(6,14),0,.45,(0,0,200),1); R.append(im)
while len(R)%4: R.append(R[0]*0+255)
cv2.imwrite('/tmp/fettaf.png',np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]))
