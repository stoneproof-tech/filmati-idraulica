
import cv2,numpy as np
from scipy.optimize import least_squares
a=cv2.imread('ref/ventosa.png')[:900,:470]; g=a.min(2); M=(g<238).astype(np.uint8); M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(M); M=(l==1+s[1:,4].argmax()).astype(np.uint8)
hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); R=((hsv[...,1]>120)&((hsv[...,0]<9)|(hsv[...,0]>172))&(M>0)).astype(np.uint8); R=cv2.morphologyEx(R,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))

ys,xs=np.nonzero(M); print('riquadro',xs.min(),ys.min(),xs.max(),ys.max())
W,H=470,900
def orlo(maschera,y): x=np.nonzero(maschera[y])[0]; return x.min(),x.max()

righe=[60,140,220,300,380,460,540,600]; ob=[]
for y in righe: ob.append((y,*orlo(M,y)))
print(ob)
K=.5; Mh=cv2.resize(M,None,fx=K,fy=K,interpolation=cv2.INTER_AREA); Rh=cv2.resize(R,None,fx=K,fy=K,interpolation=cv2.INTER_AREA); h_,w_=Mh.shape
def bordo(I): c,_=cv2.findContours(I,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); return max(c,key=len)[:,0] if c else np.zeros((1,2),int)
def campo(I): z=np.ones_like(I); q=bordo(I); z[q[:,1],q[:,0]]=0; return cv2.distanceTransform(z,cv2.DIST_L2,3)
DM,DR=campo(Mh),campo(Rh); BM,BR=bordo(Mh),bordo(Rh)
D=1.2; t=np.linspace(0,2*np.pi,72,endpoint=False); CS=np.c_[np.cos(t),np.sin(t)]
def Rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def profili(v):
    r0,r1,L,rb,zb,rt,zt,ks,k=v; R=D/2; c=[(R*.96,0),(R,.02),(R*.985,.036),(R*ks,.055)]
    for i in range(1,12): u=np.radians(90*i/11); c.append((rb+(R*ks-rb)*np.cos(u)**k,.055+(zb-.055)*np.sin(u)))
    return c+[(rt,zt)],[(r0,zt-.05),(r1,L-.04),(r1*.8,L-.01),(r1*.3,L)]
def disegna(x):
    rx,ry,d,k,cx,cy,px,py=x[:8]; c,m=profili(x[8:]); G=Ry(ry)@Rx(rx); P=Ry(py)@Rx(px); z0=x[8+4]; I=np.zeros((h_,w_),np.uint8); J=np.zeros((h_,w_),np.uint8)
    def giu(pr,I,piega):
        q=[]
        for r,z in pr:
            A=np.c_[CS*r,np.full(len(t),z)]
            if piega: A=(A-[0,0,z0])@P.T+[0,0,z0]
            Q=A@G.T; y=Q[:,1]+d; q.append(np.c_[cx+k*d*Q[:,0]/y,cy-k*d*Q[:,2]/y].astype(np.float32)*K)
        for a_,b_ in zip(q[:-1],q[1:]): cv2.fillConvexPoly(I,np.round(cv2.convexHull(np.r_[a_,b_])).astype(np.int32),1)
    giu(c,J,True); giu(m,I,False); return I|J,J
def tutto(x):
    I,J=disegna(x); f=0
    for A,DX,BX in ((I,DM,BM),(J,DR,BR)):
        b=bordo(A); f+=np.minimum(DX[b[:,1],b[:,0]],40).mean()+np.minimum(campo(A)[BX[:,1],BX[:,0]],40).mean()
    return f/4/K
from scipy.optimize import differential_evolution,minimize
lim=[(-1.0,-.12),(-.45,-.15),(3,16),(235,320),(255,310),(780,850),(-.2,.2),(-.2,.2),(.10,.14),(.085,.14),(2.2,3.9),(.14,.19),(.38,.52),(.12,.16),(.62,.85),(.82,.95),(.45,1.1)]
r=differential_evolution(tutto,lim,seed=3,maxiter=260,popsize=9,tol=1e-7,polish=False); q=minimize(tutto,r.x,method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-4,fatol=1e-5)); x=q.x if q.fun<r.fun else r.x
I,J=disegna(x); print('errore medio del bordo (pixel della foto)',round(tutto(x),2),'sovrapposizione',round((I&Mh).sum()/(I|Mh).sum(),4)); N='rx ry d ingr cx cy piega_x piega_y r0 r1 L rb zb rt zt ks k'.split(); print({n:round(float(v),3) for n,v in zip(N,x)}); np.save('ventosa_adatta.npy',x)
o=a.copy()
for A,c in ((I,(255,0,0)),(J,(0,200,0))): e,_=cv2.findContours(cv2.resize(A,(W,H),interpolation=cv2.INTER_NEAREST),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(o,e,-1,c,1)
cv2.imwrite('/tmp/adatta.jpg',o)
