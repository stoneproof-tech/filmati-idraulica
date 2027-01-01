import cv2,sys,os,numpy as np
d,q,c=sys.argv[1],sys.argv[2],int(sys.argv[3]); ks=sorted(int(f[:4]) for f in os.listdir(d) if f.endswith('.jpg')) if len(sys.argv)<5 else [int(x) for x in sys.argv[4].split(',')]; w=int(os.environ.get('W','640')); L=[]
for k in ks: a=cv2.imread(f'{d}/{k:04d}.jpg'); a=cv2.resize(a,(w,w*a.shape[0]//a.shape[1]),interpolation=cv2.INTER_AREA); cv2.putText(a,str(k),(8,28),0,.9,(0,0,255),2); L.append(a)
while len(L)%c: L.append(np.zeros_like(L[0]))
cv2.imwrite(q,cv2.vconcat([cv2.hconcat(L[i:i+c]) for i in range(0,len(L),c)])); print(ks)
