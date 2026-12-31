
import cv2,glob,sys,numpy as np
da,al=int(sys.argv[1]),int(sys.argv[2]); F=[f'/tmp/giro/{t:04d}.jpg' for t in range(da,al)]; k=0; c,r=4,5
for i in range(0,len(F),c*r):
    I=[]
    for f in F[i:i+c*r]:
        q=cv2.imread(f)
        if q is None: continue
        q=cv2.resize(q[50:],(640,266),interpolation=cv2.INTER_AREA); t=int(f[-8:-4]); cv2.rectangle(q,(0,0),(58,20),(0,255,255),-1); cv2.putText(q,f'{t//60}:{t%60:02d}',(5,15),0,.5,(0,0,0),1,cv2.LINE_AA); I.append(q)
    while len(I)%c: I.append(np.zeros((266,640,3),np.uint8))
    cv2.imwrite(f'/tmp/foglio_{da//(c*r)+k}.jpg',np.vstack([np.hstack(I[j:j+c]) for j in range(0,len(I),c)]),[1,82]); k+=1
print(k,'fogli')
