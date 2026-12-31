
import cv2,sys,glob,os,numpy as np
for c in sys.argv[1:]:
    M=sorted(glob.glob(f'fot/{c}/*m.jpg')); R=[]; mappa=np.zeros((9,16)); n=0
    for m in M:
        i=int(os.path.basename(m)[:4]); a,b,h=[cv2.imread(p).astype(np.float32) for p in (f'fot/{c}/{i:04d}.jpg',f'fot/{c}/{i+1:04d}.jpg',m)]
        fermo=np.abs(cv2.blur(a-b,(9,9))).max(2)<4; d=(h-(a+b)/2).mean(2); d[~fermo]=0
        g=cv2.resize(d,(16,9),interpolation=cv2.INTER_AREA)/np.maximum(cv2.resize(fermo.astype(np.float32),(16,9),interpolation=cv2.INTER_AREA),.15); R.append(float(np.abs(g).max())); mappa+=np.abs(g); n+=1
    if n: k=np.unravel_index(mappa.argmax(),mappa.shape); print(f'{c:16s} mezzi {n}  differenza massima {max(R):.1f}  media {np.mean(R):.1f}  zona peggiore riga {k[0]} colonna {k[1]} (media {mappa[k]/n:.1f})')
