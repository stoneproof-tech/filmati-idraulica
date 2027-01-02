# LA DESTRA SUL BORDO DI SOTTO della bacinella: il palmo appoggiato alla parete, le quattro dita piegate sotto il fondo, il pollice sulla parete. Il braccio viene dall'alto senza attraversare niente. -> water13c.pkl
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from water13 import *; import time
CASSA=sdf_bacinella()[0]; M=PresaG(1); M.prepara(); O=[]
NU=dict(i=(5,58,30,14),m=(1,60,30,14),a=(-4,60,30,14),g=(-9,58,28,14),p=(22,4,4,8,8))
for par,pos in [('davanti',x) for x in (2.,7.,12.)]+[('destra',z) for z in (-4.,2.,7.)]:
    for t in (-18,0,18):
        a=math.radians(t); zh=np.array([0,0,1.]) if par=='davanti' else np.array([.995,-.10,0]); lat=np.array([1.,0,0]) if par=='davanti' else np.array([0,0,-1.]); su=np.cross(lat,zh) if False else np.array([0,1.,0]); xh=nz(-su*math.cos(a)+lat*math.sin(a)); xh=nz(xh-zh*(xh@zh)); R=np.c_[xh,np.cross(zh,xh),zh]
        c=np.array([pos,-71.,15.0]) if par=='davanti' else np.array([16.7,-71.,pos]); T=c+zh*1.6-R@np.array([9.,0,0]); p=dict(NU); p['conca']=(4,8); p['polso']=(0.,0.,0.)
        try: co,R1,T1,p1,x=M.risolvi_g(CASSA,R,T,vettore(p),NU,dita='pimag',palmo=1.,giri=50,fa=-xh,kfa=.2)
        except Exception as e: print('no',par,pos,t,repr(e)[:80]); continue
        q=M.controlla(CASSA,R1,T1,p1); O.append((co,(par,pos,t),R1,T1,p1,q)); print(par,pos,t,round(co,2),{k:round(float(v),2) for k,v in q.items()},'W',T1,'dita',R1[:,0],flush=True)
pickle.dump(O,open('/home/claude/corso/mani/mh/water13c.pkl','wb'))
