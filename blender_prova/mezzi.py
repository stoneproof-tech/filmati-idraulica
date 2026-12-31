
import sys; from clip import *
nome=sys.argv[1]; Z=[int(x) for x in sys.argv[2:]]; seg=set(); [seg.update(range(a,b)) for a,b in zip(Z[::2],Z[1::2])]; REG=[]; FERMA=[False]; _i=Vasca.__init__; _p=Vasca.passo
def ini(s,*a,**k): _i(s,*a,**k); REG.append(s)
def pas(s,*a,**k):
    if not FERMA[0]: _p(s,*a,**k)
Vasca.__init__=ini; Vasca.passo=pas; pulisci(); d=R[nome](); n=math.ceil(d['n']/PASSO); S=bpy.context.scene; motore_clip(W,H,d['camp']); C=S.cycles; b=[float(x) for x in os.environ['BORDO'].split(',')] if 'BORDO' in os.environ else d['bordo']; x0,x1,y0,y1=round(b[0]*W),round(b[1]*W),round((1-b[3])*H),round((1-b[2])*H); D=OUT+nome+'/'; P=QUI+'fot_prima/'+nome+'/'; import glob
DEST=P if glob.glob(P+'[0-9]*.jpg') else D; k=14; ftr=np.ones((y1-y0,x1-x0),np.float32); t0=time.time(); C.adaptive_threshold=.05; S.render.resolution_x,S.render.resolution_y=960,540
for i in range(k):
    a=(i+1)/(k+1)
    if x0>0: ftr[:,i]=np.minimum(ftr[:,i],a)
    if x1<W: ftr[:,-1-i]=np.minimum(ftr[:,-1-i],a)
    if y0>0: ftr[i]=np.minimum(ftr[i],a)
    if y1<H: ftr[-1-i]=np.minimum(ftr[-1-i],a)
def dentro():
    p=k+12; m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=1; e=np.zeros((H+2*p,W+2*p),np.float32); e[p:-p,p:-p]=m
    if x0<=0: e[p+y0:p+y1,:p]=1
    if x1>=W: e[p+y0:p+y1,-p:]=1
    if y0<=0: e[:p,p+x0:p+x1]=1
    if y1>=H: e[-p:,p+x0:p+x1]=1
    return cv2.blur(cv2.erode(e,np.ones((2*p-3,2*p-3),np.uint8)),(k,k))[p:-p,p:-p,None]
A=cv2.imread(D+'lastra.png') if not d.get('fine') else None; B2=cv2.imread(D+'lastra2.png') if os.path.exists(D+'lastra2.png') else None; e=dentro(); q=0
for f in range(n-1):
    if f==0: d['anim'](0)
    h0=[v.h.copy() for v in REG]; d['anim']((f+1)*PASSO); u=DEST+f'{f:04d}m.jpg'
    if f not in seg or os.path.exists(u): continue
    h1=[(v.h.copy(),v.v.copy()) for v in REG]; FERMA[0]=True
    for v,a,(c,_) in zip(REG,h0,h1): v.h=(a+c)/2
    d['anim']((f+.5)*PASSO); FERMA[0]=False; S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H; S.render.filepath=D+'mezzo.png'; bpy.ops.render.render(write_still=True); z=cv2.resize(cv2.imread(D+'mezzo.png'),(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4); z=cv2.addWeighted(z,1.45,cv2.GaussianBlur(z,(0,0),1.2),-.45,0); g=ftr[:,:,None]
    I=(A if A is not None else B2).copy(); I[y0:y1,x0:x1]=np.clip(z*g+I[y0:y1,x0:x1]*(1-g)+.5,0,255).astype(np.uint8)
    if d.get('fine') or nome=='via': w=1. if d.get('fine') else sm((f+.5-10)/72); L=B2.astype(np.float32) if A is None else A.astype(np.float32)*(1-w)+B2.astype(np.float32)*w; I=np.clip(I*e+L*(1-e)+.5,0,255).astype(np.uint8)
    cv2.imwrite(u+'.tmp.jpg',I,[1,96]); os.replace(u+'.tmp.jpg',u); q+=1
    for v,(c,x) in zip(REG,h1): v.h=c; v.v=x
print('mezzi',nome,q,'in',round(time.time()-t0),'s',flush=True)
