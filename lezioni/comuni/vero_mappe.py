



import numpy as np, cv2, math, os
D='/home/claude/corso/lezioni/comuni/vero_tex/'; N=2048
def rumore(r,t,lo,hi,ax=1.,ay=1.,pend=1.):
    f=np.fft.fftfreq(N,1./N)/t; X,Y=np.meshgrid(f*ax,f*ay); q=np.hypot(X,Y); q[0,0]=1e-9; A=np.exp(-(q*lo*1.2)**2)*(1-np.exp(-(q*hi*1.2)**2))/q**pend; A[0,0]=0; Z=np.fft.ifft2(np.fft.fft2(r.normal(0,1,(N,N)))*A).real; return (Z/Z.std()).astype(np.float32)
def gira9(I,f): [f(I,dx*N,dy*N) for dx in (-1,0,1) for dy in (-1,0,1)]
def riga(I,P,c,s=1): P=np.array(P,float); gira9(I,lambda J,dx,dy: cv2.polylines(J,[np.round((P+[dx,dy])*8).astype(np.int32)],False,float(c),s,cv2.LINE_AA,3))
def punto(I,x,y,a,b,g,c): gira9(I,lambda J,dx,dy: cv2.ellipse(J,(int(x+dx),int(y+dy)),(max(1,int(a)),max(1,int(b))),g,0,360,float(c),-1,cv2.LINE_AA))
def storta(r,x,y,g,l,k,p):
    P=[(x,y)]
    for _ in range(max(2,int(l/p))): P.append((P[-1][0]+math.cos(g)*p,P[-1][1]+math.sin(g)*p)); g+=r.normal(0,k)
    return P
u8=lambda A,m=0.,s=1.: np.clip((A-m)/s*127+128,0,255).astype(np.uint8); Z0=lambda: np.zeros((N,N),np.float32); sf=lambda A,s: cv2.GaussianBlur(A,(0,0),s,borderType=cv2.BORDER_WRAP) if False else cv2.GaussianBlur(np.pad(A,64,mode='wrap'),(0,0),s)[64:-64,64:-64]; sm=lambda x,a,b: (lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def salva(n,R,G,B): cv2.imwrite(D+n+'.png',np.dstack([B,G,R]),[cv2.IMWRITE_PNG_COMPRESSION,7])
def muro():
    r=np.random.default_rng(7); t=120.; c=N/t; H=.30*rumore(r,t,9,40)+.15*rumore(r,t,4,9)+.05*rumore(r,t,1.6,4)+.012*rumore(r,t,.4,1.4)+.018*rumore(r,t,.10,.35); z=Z0()
    for i in range(7): a=[0,45,90,135,0,90,45][i]; q=rumore(r,t,.5,2.2,.16,1.); q=np.rot90(q) if a==90 else q; ma=np.clip(rumore(r,t,6,22)*1.2-.35,0,1); z+=(np.exp(-(q/.07)**2)+.3*np.clip(q*2,0,1))*ma
    L=Z0(); C=Z0(); S=Z0(); [riga(C,storta(r,r.uniform(0,N),r.uniform(0,N),math.pi/2*r.choice([-1,1])+r.normal(0,.5),r.uniform(4,26)*c,.24,.5*c),r.uniform(.3,.9)) for _ in range(20)]; [riga(L,storta(r,r.uniform(0,N),r.uniform(0,N),r.uniform(0,6.28),r.uniform(1,9)*c,.05,.6*c),r.uniform(.3,1.)) for _ in range(60)]
    [punto(S,r.uniform(0,N),r.uniform(0,N),1,1,0,r.uniform(.3,.9)) for _ in range(500)]
    for _ in range(9):
        x,y,s=r.uniform(0,N),r.uniform(0,N),r.uniform(.6,2.2)*c
        for _ in range(int(r.integers(5,14))): punto(S,x+r.normal(0,s),y+r.normal(0,s*.8),r.uniform(.05,.28)*c,r.uniform(.04,.14)*c,r.uniform(0,180),r.uniform(.4,1.))
    H=H+.035*z+.10*sf(L,.8)-.12*sf(C,.7)-.05*sf(S,.8); G=.55*rumore(r,t,10,60)+.35*rumore(r,t,3,10)+.15*rumore(r,t,.6,3)+.16*np.clip(z,-1,1.5); B=np.clip(.62*sf(C,.7)+.95*sf(S,.8)*(.7+.3*np.clip(rumore(r,t,.15,.5)+.5,0,1)),0,1); salva('muro',u8(H,0,1.0),u8(G,0,2.2),(B*255).astype(np.uint8))
def usura():
    r=np.random.default_rng(11); t=40.; c=N/t; A=.6*rumore(r,t,2.,12.)+.45*rumore(r,t,.6,2.5)+.18*rumore(r,t,.15,.6); L=Z0(); P=Z0()
    for _ in range(620): g=r.normal(0,.5) if r.random()<.5 else r.uniform(0,3.15); riga(L,storta(r,r.uniform(0,N),r.uniform(0,N),g,r.uniform(.4,7.)*c,.012,.5*c),r.uniform(.12,.9)**1.5)
    for _ in range(1500): a=r.uniform(.012,.05)*c; punto(P,r.uniform(0,N),r.uniform(0,N),a,a*r.uniform(.5,1),r.uniform(0,180),r.uniform(.25,.9))
    for _ in range(170):
        x,y,a=r.uniform(0,N),r.uniform(0,N),r.uniform(.06,.30)*c; k=r.uniform(.35,.9); Q=Z0() if False else None; gira9(P,lambda J,dx,dy: cv2.circle(J,(int(x+dx),int(y+dy)),max(2,int(a)),float(k),max(1,int(a*.22)),cv2.LINE_AA)); 
    for _ in range(10):
        x,y,g=r.uniform(0,N),r.uniform(0,N),r.uniform(0,180); w=.8*c; Q=Z0(); punto(Q,x,y,w*.95,w*.62,g,1.); X,Y=np.meshgrid(np.arange(N)-x,np.arange(N)-y); A+=sf(Q,3)*(.7+.5*np.sin(np.hypot(X*1.3,Y)/c*2*math.pi/.055)*.4)
    salva('usura',u8(A,0,2.4),(np.clip(sf(L,.6)*1.5,0,1)*255).astype(np.uint8),(np.clip(sf(P,.8)*1.1,0,1)*255).astype(np.uint8))
def colate():
    r=np.random.default_rng(5); t=90.; c=N/t; K=Z0(); A=rumore(r,t,.12,2.5,1.,15.); M=sm(rumore(r,t,5,25,1.,2.4),.1,1.4); R=sm(A,.5,1.9)*M*(.75+.25*np.clip(rumore(r,t,.15,.8)+.4,0,1))
    for _ in range(46):
        x,y=r.uniform(0,N),r.uniform(0,N); l=r.uniform(4,34)*c; w=r.uniform(.05,.30)*c; P=[(x+.10*c*math.sin(q*.7+x)*q/8,y+l*q/12) for q in range(13)]; riga(K,P,r.uniform(.25,.8),max(1,int(w)))
    G=.65*rumore(r,t,9,45)+.4*rumore(r,t,2,9)+.15*rumore(r,t,.4,2); B=Z0()
    for _ in range(26):
        x,y,s=r.uniform(0,N),r.uniform(0,N),r.uniform(1.,5.)*c
        for _ in range(int(r.integers(6,26))): a=r.uniform(.03,.22)*c*(r.random()**1.5+.25); punto(B,x+r.normal(0,s),y+r.normal(0,s),a,a*r.uniform(.6,1),r.uniform(0,180),r.uniform(.3,.9))
    salva('colate',(np.clip(R*.8+sf(K,2.0)*.7,0,1)*255).astype(np.uint8),u8(G,0,2.2),(np.clip(sf(B,.9),0,1)*255).astype(np.uint8))
if __name__=='__main__': muro(); usura(); colate(); print({f:os.path.getsize(D+f)//1024 for f in os.listdir(D)},'KB')
