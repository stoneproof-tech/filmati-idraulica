import sys,numpy as np,cv2; from pelle import leggi
n=sys.argv[1]; K=[int(k) for k in sys.argv[2].split(',')]; R=[]
for k in K:
    P=leggi(f'part/{n}/{k:04d}.bin'); s=100; im=np.full((330,400,3),255,np.uint8); q=P[np.abs(P[:,1])<.03]; a=((q[:,0]+2)*s).astype(int); b=((.5-q[:,2])*s).astype(int); m=(a>=0)&(a<400)&(b>=0)&(b<330); im[b[m],a[m]]=(200,90,20); cv2.putText(im,f'{k} n={len(P)//1000}k zmed={P[:,2].mean():.3f} max={P[:,2].max():.2f}',(6,14),0,.38,(0,0,0),1); R.append(im)
cv2.imwrite('/tmp/fette.png',np.vstack([np.hstack(R[i:i+4]+[np.full_like(R[0],255)]*(4-len(R[i:i+4]))) for i in range(0,len(R),4)]))
