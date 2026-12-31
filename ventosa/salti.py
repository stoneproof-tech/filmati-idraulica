
import cv2,json,numpy as np
D=json.load(open('uscita/dati.json')); P=D['pezzi']; c=cv2.VideoCapture('uscita/film.mp4'); fps=c.get(5); pr=None; d=[]; lu=[]; blo=[]
while True:
    ok,f=c.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(f,(320,180),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32); lu.append(g.mean())
    if pr is None: d.append(0); blo.append(0)
    else: q=np.abs(g-pr); d.append(float(q.mean())); blo.append(float(cv2.blur(q,(20,20)).max()))
    pr=g
d=np.array(d); lu=np.array(lu); blo=np.array(blo); n=len(d); print('fotogrammi',n,'secondi',round(n/fps,1),'luce minima',round(lu.min(),1),'massima',round(lu.max(),1)); m=0; pez=lambda t: next((p for p in P if p['a']<=t<p['b']),P[-1])
print('schermi quasi neri:',int((lu<25).sum()))
for i in range(2,n-2):
    t=i/fps; p=pez(t)
    if t-p['a']<.45 and p.get('nu') or t-p['a']<.2: continue
    v=np.median(np.r_[blo[max(0,i-6):i],blo[i+1:i+7]])
    if blo[i]>14 and blo[i]>3.2*max(v,1.5): m+=1; print(f"scatto {int(t//60)}:{t%60:05.2f} {p['img']} {p['t']} salto {blo[i]:.0f} intorno {v:.0f}")
    if abs(lu[i]-lu[i-1])>2.2: m+=1; print(f"lampo {int(t//60)}:{t%60:05.2f} {p['img']} luce {lu[i-1]:.1f} -> {lu[i]:.1f}")
for p in P:
    if p['t']=='A':
        a,b=int(p['a']*fps)+10,int(p['b']*fps)-2; mv=d[a:b]; print(f"{int(p['a']//60)}:{p['a']%60:04.1f} {p['img']:16s} dura {p['b']-p['a']:.1f} s, si muove {np.mean(mv>.12)*100:.0f}% del tempo") if len(mv) else 0
print('problemi',m)
