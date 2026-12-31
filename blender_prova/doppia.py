
import sys,re; from clip import *
nome=sys.argv[1]; da,al=float(sys.argv[2]),float(sys.argv[3]); D=OUT+nome+'/'; pulisci(); d=R[nome](); n=math.ceil(d['n']/PASSO); S=bpy.context.scene; motore_clip(W,H,d['camp']); C=S.cycles; b=d['bordo']; x0,x1,y0,y1=round(b[0]*W),round(b[1]*W),round((1-b[3])*H),round((1-b[2])*H); t=time.time()
if not os.path.exists(D+'lastra2.png'):
    for f in range(n): d['anim'](f*PASSO)
    C.samples=24; C.adaptive_threshold=.02; S.render.use_border=False; S.render.filepath=D+'lastra2.png'; bpy.ops.render.render(write_still=True)
A,B_=cv2.imread(D+'lastra.png').astype(np.float32),cv2.imread(D+'lastra2.png').astype(np.float32); k=14; p=k+12; m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=1; e=np.zeros((H+2*p,W+2*p),np.float32); e[p:-p,p:-p]=m
if x0<=0: e[p+y0:p+y1,:p]=1
if x1>=W: e[p+y0:p+y1,-p:]=1
if y0<=0: e[:p,p+x0:p+x1]=1
if y1>=H: e[-p:,p+x0:p+x1]=1
e=cv2.erode(e,np.ones((2*p-3,2*p-3),np.uint8)); e=cv2.blur(e,(k,k))[p:-p,p:-p,None]
for f in range(n): w=sm((f-da)/(al-da)); L=A*(1-w)+B_*w; q=D+f'{f:04d}.jpg'; I=cv2.imread(q); cv2.imwrite(q,np.clip(I*e+L*(1-e)+.5,0,255).astype(np.uint8),[1,95])
print('doppia',nome,n,round(time.time()-t),'s')
