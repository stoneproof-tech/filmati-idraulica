
import cv2,sys,glob,os,numpy as np
n=sys.argv[1]; p=int(sys.argv[2]) if len(sys.argv)>2 else 8; c=int(sys.argv[3]) if len(sys.argv)>3 else 4; w=int(sys.argv[4]) if len(sys.argv)>4 else 480
F=sorted(f for f in glob.glob(f'fot/{n}/0*.jpg') if len(os.path.basename(f))==8); I=[]
for f in F[::p]+([F[-1]] if (len(F)-1)%p else []): a=cv2.resize(cv2.imread(f),(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(a,os.path.basename(f)[:4],(6,18),0,.55,(0,255,255),1,cv2.LINE_AA); I.append(a)
while len(I)%c: I.append(np.zeros_like(I[0]))
cv2.imwrite('/tmp/ripresa.jpg',np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,86]); print(len(F),'fotogrammi',len(glob.glob(f'fot/{n}/*m.jpg')),'mezzi')
