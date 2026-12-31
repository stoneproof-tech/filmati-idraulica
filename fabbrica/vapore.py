


import sys,os,glob,cv2,numpy as np,shutil,json
F='/home/claude/corso/blender_prova/fot/'; O_='/home/claude/corso/blender_prova/fot_palline/'; PR=os.environ.get('PROVA')
ASS={'e05_riempie','e05_entra'}
COL={'odore':((122,178,172),(78,142,136)),'aria':((236,220,200),(218,186,150))}
def verde(I): I=I.astype(np.int16); return np.minimum(I[...,2],I[...,1])-I[...,0]-(np.maximum(0,I[...,2]-I[...,1]-18)*3)//2
def rumore(h,w,c,seme): r=np.random.default_rng(seme); return cv2.resize(r.random((max(3,int(h/c)+2),max(3,int(w/c)+2))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def frattale(h,w,seme): q=sum(rumore(h,w,c,seme+i)*k for i,(c,k) in enumerate(((130,.5),(60,.27),(28,.15),(13,.08)))); return cv2.normalize(q,None,0,1,cv2.NORM_MINMAX)
sm=lambda x,a,b: (lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class Velo:
    def __init__(s,A,seme=0,forte=.60,bordo=3.5):
        s.A=A; h,w=A[0].shape; s.h,s.w,s.forte=h,w,forte; T=np.max(np.stack(A),0); s.M=cv2.GaussianBlur(cv2.dilate((T>.10).astype(np.float32),np.ones((7,7),np.uint8)),(0,0),bordo); s.GU=np.clip(.41/(cv2.GaussianBlur(np.mean(np.stack(A),0),(0,0),26)+.13),.9,3.3); s.ST=cv2.GaussianBlur((T>.10).astype(np.float32),(0,0),12)
        s.n1,s.n2=frattale(h+800,w,5+seme),frattale(h+800,w,37+seme); s.w1,s.w2=[rumore(h+800,w,46,61+j+seme)-.5 for j in (0,1)]; s.w3,s.w4=[rumore(h+800,w,19,71+j+seme)-.5 for j in (0,1)]; s.yy,s.xx=np.mgrid[0:h,0:w].astype(np.float32)
    def quanto(s,a0,a1,a2,t):
        h=s.h; q=cv2.GaussianBlur(.5*a1+.25*a0+.25*a2,(0,0),15)*.95+cv2.GaussianBlur(a1,(0,0),34)*1.55+.05*s.ST; q=np.clip(q*s.GU+.06*s.ST,0,1.2); u=int(t*2.6)%700; v=int(t*1.5)%700; dx=s.w1[u:u+h]*50+s.w3[v:v+h]*18; dy=s.w2[u:u+h]*44+s.w4[v:v+h]*18; q=cv2.remap(q,s.xx+dx,s.yy+dy,cv2.INTER_LINEAR); k=.45*s.n1[u:u+h]+.55*s.n2[v:v+h]; return cv2.GaussianBlur(sm(q*(.45+1.05*k),.03,1.05),(0,0),5)*s.M*s.forte
    def su(s,R,a0,a1,a2,t,tipo='odore'):
        a=s.quanto(a0,a1,a2,t)[...,None]; l=cv2.GaussianBlur(R.mean(2).astype(np.float32),(0,0),9); q=sm(l,95,185)[...,None]; b,c=COL[tipo]; C=(1-q)*np.array(b,np.float32)+q*np.array(c,np.float32); return np.clip(R*(1-a)+C*a,0,255).astype(np.uint8)
def copia(n):
    D=F+n+'/'; S=O_+n+'/'
    if os.path.exists(S+'fatto'):
        q=lambda c: int(os.path.getmtime(c+'lastra.png')) if os.path.exists(c+'lastra.png') else 0
        if PR or not q(D) or q(D)==q(S): return D,S
        shutil.rmtree(S); print('vapore: ripresa rigirata, originali nuovi',n,flush=True)
    if PR: return D,D
    shutil.copytree(D,S,dirs_exist_ok=True); return D,S
def fai(n):
    D=F+n+'/'
    if os.path.exists(D+'odore.json'): return nuova(n)
    D,src=copia(n); P=sorted(glob.glob(src+'[0-9][0-9][0-9][0-9].jpg')); Pm=sorted(glob.glob(src+'[0-9][0-9][0-9][0-9]m.jpg')); I=[cv2.imread(p) for p in P]; h,w=I[0].shape[:2]; N=len(I)
    if n in ASS: alfa=lambda i: np.clip((verde(i)-30)/70,0,1).astype(np.float32)
    else:
        G=np.stack([verde(i) for i in I]); k=max(1,N//5); idx=np.argpartition(G,k-1,axis=0)[:k]; g0=np.take_along_axis(G,idx,0).mean(0); g0=np.where(g0>42,12.,g0); del G
        alfa=lambda i: np.clip((verde(i)-g0-4)/np.maximum(40,112-g0),0,1).astype(np.float32)
    coperto=lambda a: cv2.dilate(cv2.medianBlur((a>.022).astype(np.uint8),5),np.ones((17,17),np.uint8)); A=[alfa(i) for i in I]; B=[coperto(a) for a in A]; V=Velo(A)
    PU=cv2.imread(src+'pulita.png') if os.path.exists(src+'pulita.png') else None
    def fondo(i,b,f):
        if PU is not None: return PU
        R=i.copy(); manca=b.astype(bool)
        for d in range(1,N):
            for g in (f-d,f+d):
                if 0<=g<N: q=manca&(B[g]==0); R[q]=I[g][q]; manca&=~q
            if not manca.any(): break
        if manca.any(): R=cv2.inpaint(R,manca.astype(np.uint8),5,cv2.INPAINT_TELEA)
        m=cv2.GaussianBlur(b.astype(np.float32),(0,0),2.2)[...,None]; return (R*m+i*(1-m)).astype(np.uint8)
    pm={int(os.path.basename(p)[:4]):p for p in Pm}; w_=lambda i,b,f,a1,t: V.su(fondo(i,b,f),A[max(0,f-1)],a1,A[min(N-1,f+1)],t)
    if PR: fs=[int(N*x) for x in (.15,.5,.85)]; cv2.imwrite(f'/tmp/vap_{n}.jpg',np.hstack([cv2.resize(w_(I[f],B[f],f,A[f],f),(800,450),interpolation=cv2.INTER_AREA) for f in fs]),[1,90]); print('prova',n); return
    for f in range(N):
        cv2.imwrite(D+os.path.basename(P[f]),w_(I[f],B[f],f,A[f],f),[1,92])
        if f in pm: i=cv2.imread(pm[f]); a=alfa(i); cv2.imwrite(D+os.path.basename(pm[f]),w_(i,coperto(a),f,a,f+.5),[1,92])
    open(D+'vapore','w').write('1'); print('vapore',n,N,'fotogrammi',flush=True)
def nuova(n):
    J=json.load(open(F+n+'/odore.json')); D,src=copia(n); P=sorted(glob.glob(src+'[0-9][0-9][0-9][0-9].jpg')); Pm={int(os.path.basename(p)[:4]):p for p in glob.glob(src+'[0-9][0-9][0-9][0-9]m.jpg')}; h,w=cv2.imread(P[0]).shape[:2]; N=len(P); tipi=sorted({q[3] for L in J for q in L}); Q={}
    def carta(L,t):
        a=np.zeros((h,w),np.float32)
        for x,y,r,k in L:
            if k!=t: continue
            X,Y,q=x*w,y*h,max(2.,r*w*1.25); x0,x1,y0,y1=int(max(0,X-q)),int(min(w,X+q+1)),int(max(0,Y-q)),int(min(h,Y+q+1))
            if x1<=x0 or y1<=y0: continue
            xx,yy=np.meshgrid(np.arange(x0,x1)-X,np.arange(y0,y1)-Y); a[y0:y1,x0:x1]+=.42*np.clip(1-(xx**2+yy**2)/q**2,0,1)**1.5
        return np.minimum(a,1.)
    for t in tipi: A=[carta(L,t) for L in J]; Q[t]=(A,Velo(A[::2],seme=11*tipi.index(t),forte=.56 if t=='odore' else .62,bordo=9))
    def vesti(R,j,f):
        for t in tipi: A,V=Q[t]; g=lambda k:A[max(0,min(len(A)-1,k))]; R=V.su(R,g(j-2),g(j),g(j+2),f,t)
        return R
    if PR: fs=[int(N*x) for x in (.15,.5,.85)]; cv2.imwrite(f'/tmp/vap_{n}.jpg',np.hstack([cv2.resize(vesti(cv2.imread(P[f]),2*f,f),(800,450),interpolation=cv2.INTER_AREA) for f in fs]),[1,90]); print('prova',n); return
    for f in range(N):
        cv2.imwrite(D+f'{f:04d}.jpg',vesti(cv2.imread(P[f]),2*f,f),[1,92])
        if f<N-1: b=cv2.imread(Pm[f]) if f in Pm else cv2.addWeighted(cv2.imread(P[f]),.5,cv2.imread(P[f+1]),.5,0); cv2.imwrite(D+f'{f:04d}m.jpg',vesti(b,2*f+1,f+.5),[1,92])
    open(D+'vapore','w').write('1'); print('vapore',n,N,'fotogrammi',tipi,flush=True)
AZZ={'e08_valvola':dict(quieti=11,zona=[(0,0,.7875,.50),(.40,.50,.7875,.74)])}
def azzurra(n):
    D,src=copia(n); c=AZZ[n]; P=sorted(glob.glob(src+'[0-9][0-9][0-9][0-9].jpg')); Pm={int(os.path.basename(p)[:4]):p for p in glob.glob(src+'[0-9][0-9][0-9][0-9]m.jpg')}; I=[cv2.imread(p) for p in P]; h,w=I[0].shape[:2]; N=len(I); PL=np.mean(np.stack([i.astype(np.float32) for i in I[:c['quieti']]]),0); Z=np.zeros((h,w),np.float32)
    for x0,y0,x1,y1 in c['zona']: Z[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]=1
    Z=cv2.GaussianBlur(cv2.erode(Z,np.ones((5,5),np.uint8)),(0,0),1.5); rp=(PL[...,2]-PL[...,0])>40
    def alfa(i): r=((i[...,2].astype(int)-i[...,0])>40)|rp; a=np.clip((np.abs(i.astype(np.float32)-PL).max(2)-7)/30,0,1); a=cv2.medianBlur((a*255).astype(np.uint8),5).astype(np.float32)/255; return a*(1-cv2.dilate(r.astype(np.uint8),np.ones((3,3),np.uint8)))*Z
    A=[alfa(i) for i in I]; V=Velo(A,seme=11,forte=.46,bordo=5)
    def w_(i,a,f,t): m=cv2.GaussianBlur(cv2.dilate((a>.03).astype(np.float32),np.ones((11,11),np.uint8)),(0,0),2)[...,None]*Z[...,None]; R=(PL*m+i*(1-m)).astype(np.uint8); return V.su(R,A[max(0,f-1)],a,A[min(N-1,f+1)],t,'aria')
    if PR: fs=[int(N*x) for x in (.3,.5,.75)]; cv2.imwrite(f'/tmp/vap_{n}.jpg',np.hstack([cv2.resize(w_(I[f],A[f],f,f),(800,450),interpolation=cv2.INTER_AREA) for f in fs]),[1,90]); print('prova',n); return
    for f in range(N):
        cv2.imwrite(D+f'{f:04d}.jpg',w_(I[f],A[f],f,f),[1,92])
        if f in Pm: i=cv2.imread(Pm[f]); cv2.imwrite(D+f'{f:04d}m.jpg',w_(i,alfa(i),f,f+.5),[1,92])
    open(D+'vapore','w').write('1'); print('vapore',n,N,'fotogrammi, aria pulita',flush=True)
if __name__=='__main__': [azzurra(n) if n in AZZ and not os.path.exists(F+n+'/odore.json') else fai(n) for n in sys.argv[1:]]
