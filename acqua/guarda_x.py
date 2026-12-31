
import sys,numpy as np,cv2; from flusso import Solidi,D
n=sys.argv[1]; K=[int(k) for k in sys.argv[2].split(',')]; y0,y1,z0,z1=map(float,sys.argv[3:7]); x=float(sys.argv[7]) if len(sys.argv)>7 else -.05; sol=Solidi(n); s=int(min(470/(y1-y0),420/(z1-z0))); W,H=int((y1-y0)*s),int((z1-z0)*s); R=[]
Y,Z=np.meshgrid(y0+(np.arange(W)+.5)/s,z1-(np.arange(H)+.5)/s); G=np.c_[np.full(W*H,x),Y.ravel(),Z.ravel()]
for k in K:
    P=np.fromfile(f'{D}{n}/{k:04d}.bin',np.float32).reshape(-1,3); d=sol(G,k).reshape(H,W); im=np.full((H,W,3),255,np.uint8); im[d<0]=(190,190,190); q=P[np.abs(P[:,0]-x)<sol.dx*1.2]; a=((q[:,1]-y0)*s).astype(int); b=((z1-q[:,2])*s).astype(int); m=(a>=0)&(a<W)&(b>=0)&(b<H); im[b[m],a[m]]=(200,90,20); cv2.putText(im,str(k),(4,14),0,.5,(0,0,255),1); R.append(im)
while len(R)%3: R.append(R[0]*0+255)
cv2.imwrite('/tmp/fettax.png',np.vstack([np.hstack(R[i:i+3]) for i in range(0,len(R),3)]))
