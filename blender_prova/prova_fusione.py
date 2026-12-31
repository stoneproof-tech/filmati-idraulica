
import sys,glob,cv2,numpy as np,re,os
G=open('/home/claude/corso/blender_prova/gira.py').read(); mor=lambda d,a,b:(lambda u:u*u*(3-2*u))(np.clip((d-a)/(b-a),0,1)); W,H=1280,720
i=G.index('def uguale'); j=G.index("for i in range(min(k,h//2,w//2)):"); k=G.index("    return g",j); exec(G[i:G.index('\n',k)])
def degrada(X): h,w=X.shape[:2]; y=cv2.resize(cv2.resize(X,(max(1,round(w*.75)),max(1,round(h*.75))),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(y,1.45,cv2.GaussianBlur(y,(0,0),1.2),-.45,0)
r=sys.argv[1]; q=[int(v) for v in sys.argv[2:6]]; D=f'/home/claude/corso/blender_prova/fot/{r}/'; pia=cv2.imread(D+'lastra.png'); prima=pia.copy(); O={}
for p in sorted(glob.glob('/tmp/sal/*.npz')):
    d=np.load(p); z=d['z']; x0,x1,y0,y1=d['q']; piena=bool(d['piena']); A,B=prima[y0:y1,x0:x1].copy(),pia[y0:y1,x0:x1]; Ad,Bd=(A,B) if piena else (degrada(A),degrada(B)); zf,Af=z.astype(np.float32),A.astype(np.float32)
    m1=1-uguale(z,Ad)[...,None]; o=Af+(zf-Af)*m1; m2=uguale(z,Bd)[...,None]; o=o+(B.astype(np.float32)-o)*m2; g=sfuma(y1-y0,x1-x0,(x0>0,x1<W,y0>0,y1<H))[...,None]; prima[y0:y1,x0:x1]=np.clip(Af*(1-g)+o*g+.5,0,255).astype(np.uint8); O[os.path.basename(p)[:4]]=(prima.copy(),z,(x0,x1,y0,y1))
K=sorted(O); L=[K[len(K)//3],K[2*len(K)//3],K[-1]]; R=[]
for k in L:
    I,z,(x0,x1,y0,y1)=O[k]; J=pia*0; J[y0:y1,x0:x1]=z; R.append(np.hstack([I[q[2]:q[3],q[0]:q[1]],J[q[2]:q[3],q[0]:q[1]]]))
cv2.imwrite('/tmp/fus.jpg',np.vstack(R)); print(L)
if len(sys.argv)>6 and sys.argv[6]=='scrivi':
    n=len([f for f in os.listdir(D) if re.fullmatch(r'\d{4}\.jpg',f)]); T={int(k):v[0] for k,v in O.items()}; T[0]=cv2.imread(D+'0000.jpg')
    for f in range(1,n):
        if f in T: cv2.imwrite(D+f'{f:04d}.jpg',T[f],[1,95])
    for f in range(1,n):
        if f not in T: a=max(x for x in T if x<f); b=min((x for x in T if x>f),default=a); cv2.imwrite(D+f'{f:04d}.jpg',cv2.addWeighted(T[a],.5,T[b],.5,0),[1,95]); print('ricavato',f)
