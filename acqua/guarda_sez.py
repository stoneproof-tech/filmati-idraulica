import sys,numpy as np,cv2
K=[int(k) for k in sys.argv[1].split(',')]; R=[]; s=95
for k in K:
    P=np.fromfile(f'part/sez/{k:04d}.bin',np.float32).reshape(-1,3); im=np.full((340,540,3),255,np.uint8); q=P[P[:,1]<.03]; a=((q[:,0]+1.15)*s).astype(int); b=((-1.85-q[:,2])*s).astype(int); m=(a>=0)&(a<540)&(b>=0)&(b<340); im[b[m],a[m]]=(200,90,20)
    Z=np.fromfile(f'part/sez/{k:04d}.pez',np.float32); t=Z[:570].reshape(-1,3); g=Z[570:756].reshape(-1,3); rr=Z[756:]
    for p in t: cv2.circle(im,(int((p[0]+1.15)*s),int((-1.85-p[2])*s)),1,(0,140,0),-1)
    for p,r in zip(g,rr): cv2.circle(im,(int((p[0]+1.15)*s),int((-1.85-p[2])*s)),int(r*s),(0,60,160),-1)
    cv2.putText(im,f'{k} n={len(P)//1000}k',(300,20),0,.5,(0,0,0),1); R.append(im)
while len(R)%3: R.append(R[-1]*0+255)
cv2.imwrite('/tmp/sez.png',np.vstack([np.hstack(R[i:i+3]) for i in range(0,len(R),3)]))
