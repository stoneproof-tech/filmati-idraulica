
import cv2,glob,numpy as np,sys,json
D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); R={}
for d in sorted(glob.glob('fot/*/')):
    c=d.split('/')[1]; F=sorted(glob.glob(d+'[0-9]*.jpg'))
    if len(F)<2: continue
    g=[cv2.cvtColor(cv2.resize(cv2.imread(f),(640,360),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for f in F]; L=[]
    for i in range(len(F)-1):
        e=cv2.absdiff(cv2.blur(g[i],(5,5)),cv2.blur(g[i+1],(5,5)))>9
        if e.sum()<40: L.append(0); continue
        a=D.calc(g[i],g[i+1],None); m=np.hypot(a[...,0],a[...,1])*2; L.append(round(float(np.percentile(m[e],90)),0))
    R[c]=L; print(f'{c:16s}',' '.join(f'{int(x)}' for x in L))
json.dump(R,open('tmp/veloci.json','w'))
