
import cv2,numpy as np,os
_d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _X,_Y=np.meshgrid(np.arange(640,dtype=np.float32),np.arange(360,dtype=np.float32))
def male(A,B):
    if A is None or B is None: return 0
    q=cv2.absdiff(A,B).max(2)
    if int((q>12).sum())<30: return 0
    g=[cv2.cvtColor(z,cv2.COLOR_BGR2GRAY) for z in (A,B)]; f1=_d.calc(g[0],g[1],None); f2=_d.calc(g[1],g[0],None); P=cv2.remap(A,_X-f1[...,0]*.5,_Y-f1[...,1]*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); Q=cv2.remap(B,_X-f2[...,0]*.5,_Y-f2[...,1]*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    d=(cv2.absdiff(P,Q).max(2)>30).astype(np.uint8); d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); return int(d.sum())
def coppie(D,n,soglia=45,da=0,al=None):
    L=[]; p=None; q_=[int(x[:4]) for x in os.listdir(D) if len(x)==8 and x[:4].isdigit()]; n=min(n,max(q_)+1 if q_ else 0); al=n-1 if al is None else min(al,n-1)
    for i in range(da,al+1):
        z=cv2.imread(f'{D}/{i:04d}.jpg'); z=None if z is None else cv2.resize(z,(640,360),interpolation=cv2.INTER_AREA)
        if i>da and p is not None and z is not None and not os.path.exists(f'{D}/{i-1:04d}m.jpg'):
            k=male(p,z)
            if k>=soglia: L.append((i-1,k))
        p=z
    return L
if __name__=='__main__':
    import sys,json; T=0
    for L in sys.argv[1:]:
        P=json.load(open(f'/home/claude/corso/lezioni/{L}/uscita/dati.json'))['pezzi']; U={}
        for p in P:
            if p['t']=='A' or p.get('anima'):
                a,b=(p['da'],p['al']) if p['t']=='A' else p['anima']; a,b=min(a,b),max(a,b); q=U.setdefault(p['img'],[a,b]); q[0]=min(q[0],a); q[1]=max(q[1],b)
        for c,(a,b) in U.items():
            r=coppie(f'/home/claude/corso/blender_prova/fot/{c}',10**6,da=int(a),al=int(b)); T+=len(r); print(L,c,f'{a}-{b}',len(r),' '.join(f'{x}:{k}' for x,k in r),flush=True)
    print('in tutto',T)
