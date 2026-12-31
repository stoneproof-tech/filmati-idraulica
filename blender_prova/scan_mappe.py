
import json,cv2,glob,os
B=[]
for p in sorted(glob.glob('fot/*/nomi.json')):
    c=p.split('/')[1]
    try: N=json.load(open(p))
    except Exception: continue
    if not isinstance(N,dict) or not N.get('v2'): continue
    n=len(N['nomi']); F=sorted(glob.glob('fot/%s/m[0-9]*.png'%c)); q=max([float((cv2.imread(f,0)>n).mean()) for f in (F[:1]+F[len(F)//2:len(F)//2+1]+F[-1:])] or [0])
    if q>.0005: B.append((c,round(q,3)))
print(len(B),' '.join(f'{c}' for c,q in B))
