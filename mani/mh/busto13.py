# IL CORPO NEL FILMATO DEL SIFONE: un busto solo per tutta la ripresa. Trova come si china e dove vanno i gomiti; poi scrive ogni fotogramma (24 al secondo) in pose13.npz.   python3 busto13.py [giri]
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from gesti13 import *; from scipy.optimize import least_squares; from scipy.sparse import lil_matrix; from scipy.interpolate import PchipInterpolator,CubicSpline; import time
PASSO=4.; TK=np.arange(0,TFIN+.1,PASSO); n=len(TK); M=PresaG(1); M.prepara(); G=Gesti13(M); L=[[f(i) for i in TK] for f in (G.D,G.S)]
def ang(fh,x):
    x=np.array(x,float); f=lambda x: (rot((0,0,1),-x[1])@rot((0,1,0),x[0])).T@M.fa-fh
    for _ in range(4): r=f(x); J=np.c_[(f(x+[.5,0])-r)/.5,(f(x+[0,.5])-r)/.5]; x=x-np.linalg.lstsq(J,r,rcond=None)[0]
    return x
BORDO=lambda z: -10.5-(89.5-z)*.857-7.5                     # più in alto di così le spalle entrerebbero nel quadro
def vede(W,E,Sp):                                         # di quanto il braccio entra nel quadro (cm) quando la mano è fuori
    v=0.
    for A,B,r in ((W,E,4.6),(E,Sp,5.6)):
        for q in (.3,.65,1.): P=A+(B-A)*q; v+=max(0,P[1]+r-(BORDO(min(P[2],84.))+7.5)+.5) if P[2]<84 else 0.
    return v*.5
def uno(h,k,g,y,z,gg,x0=(0,0),sposta=0.):
    R,W,_=g; Sp=np.array([SPALLE/2+(sposta if h==0 else -sposta),y,z]); E,di=gomito3(W,Sp,gg); a=ang(R.T@nz(E-W),x0); te=di/(OMERO+AVAMB); i=tempo(TK[k])[0] if k is not None else 500; li=0.
    for A,B,r0,r1 in ((W,E,4.2,5.0),(E,Sp,5.0,5.6)):
        for q in (.35,.6,.85,1.):
            P=A+(B-A)*q; r=r0+(r1-r0)*q; fo=-72.6 if P[2]<27 else -92.; li+=max(0,fo+r+.4-P[1])
            if P[2]<76 and h==0: li+=max(0,P[0]+r-26.2)*1.5
            if abs(P[0])<19 and P[2]<17 and BAC1<i<VB2: li+=max(0,-61.+r-P[1])
    return a,te,li,E,Sp
def res(x,tutto=False):
    X=x.reshape(n,5)*SC; e=np.zeros((n,2,7)); I=[]
    for k in range(n):
        y,z,gr,gl,dx=X[k]
        for h in (0,1): a,te,li,E,Sp=uno(h,k,L[h][k],y,z,(gr,gl)[h],sposta=dx); fuori=1. if L[h][k][1][2]<58 else .3; e[k,h]=[max(0,te-.95)*60+max(0,(.62 if fuori==1. else .74)-te)*14,a[0]/40*.5*fuori,(a[1]-1)/22*.6*fuori,(max(0,abs(a[0])-32)/5+max(0,abs(a[1]-1)-13)/3.5)*fuori,li*2.2,max(0,y-BORDO(z))*.5+(.35*vede(L[h][k][1],E,Sp) if fuori<1 else 0.),0]; I.append((h,TK[k],a,te,li,E,Sp)) if tutto else None
        e[k,0,6]=(y+46)/14*.2+((gr-85)/40*1.2 if LAT+4<tempo(TK[k])[0]<SCO+4 else 0);       # mentre versa il gomito sta in fuori: il braccio non copre il bicchiere
        e[k,1,6]=dx/8*.4
    D=(X[2:]-2*X[1:-1]+X[:-2])/SM; V=np.maximum(0,np.abs(np.diff(X[:,2:4],axis=0))-36)/12; r=np.r_[e.ravel(),D.ravel(),V.ravel()]; return (r,I) if tutto else r
SC=np.array([5.,5.,20.,20.,3.]); SM=np.array([2.2,2.6,13.,13.,1.5])
def sparso():
    m=n*14+(n-2)*5+(n-1)*2; S=lil_matrix((m,n*5),dtype=int)
    for k in range(n): S[k*14:(k+1)*14,k*5:(k+1)*5]=1
    for k in range(n-2):
        for j in range(5): S[n*14+k*5+j,[k*5+j,(k+1)*5+j,(k+2)*5+j]]=1
    for k in range(n-1):
        for j in range(2): S[n*14+(n-2)*5+k*2+j,[k*5+2+j,(k+1)*5+2+j]]=1
    return S
if __name__=='__main__':
    np.set_printoptions(precision=1,suppress=True); t=time.time(); x0=np.zeros((n,5))
    for k in range(n):                                     # partenza: per ogni momento il posto migliore fra pochi, poi si rende morbido
        O=[]
        for y in (-40,-46,-52):
            for z in (54,62,70,80,92,104):
                c=[min((lambda q: (q[0][0]/38)**2+((q[0][1]-1)/16)**2+max(0,q[1]-.95)*40+q[2]*1.5+.2*((gg-135)/60)**2)(uno(h,k,L[h][k],y,z,gg))+0 for gg in (70,100,130,160)) for h in (0,1)]; O.append((sum(c)+.3*max(0,y-BORDO(z))+.002*abs(z-66),y,z))
        O.sort(); y,z=O[0][1:]; g=[min(((lambda q: (q[0][0]/38)**2+((q[0][1]-1)/16)**2+max(0,q[1]-.95)*40+q[2]*1.5+.2*((gg-135)/60)**2)(uno(h,k,L[h][k],y,z,gg)),gg) for gg in range(60,181,15))[1] for h in (0,1)]; x0[k]=[y,z,*g,0]
    from scipy.ndimage import gaussian_filter1d as gf
    x0=gf(x0,1.5,axis=0,mode='nearest')/SC; print('partenza',round(float((res(x0.ravel())**2).sum()/2),1),round(time.time()-t),'s',flush=True)
    z=least_squares(res,x0.ravel(),jac_sparsity=sparso(),tr_solver='lsmr',max_nfev=int(sys.argv[1]) if len(sys.argv)>1 else 14); r,I=res(z.x,True); print('fine',round(z.cost,1),round(time.time()-t),'s',flush=True); X=z.x.reshape(n,5)*SC; np.save('/home/claude/corso/mani/mh/busto13.npy',np.c_[TK,X])
    for h,nn in ((0,'destra'),(1,'sinistra')):
        vd=[(round(vede(L[h][int(round(q[1]/PASSO))][1],q[5],q[6])*2,1),q[1]) for q in I if q[0]==h]; vd.sort(reverse=True); print('entra nel quadro (cm)',vd[:14])
        J=[q for q in I if q[0]==h]; A=np.array([q[2] for q in J]); print(nn,'polso da',A.min(0),'a',A.max(0),'teso max',round(max(q[3] for q in J),3),'tocca max',round(max(q[4] for q in J),2)); J.sort(key=lambda q:-((q[2][0]/35)**2+((q[2][1]-1)/15)**2+max(0,q[3]-.95)*60+q[4]*2)); [print('   ',q[1],'polso',q[2],'teso',round(q[3],2),'tocca',round(q[4],1),'E',q[5],'Sp',q[6]) for q in J[:10]]
def scrivi(FILE='/home/claude/corso/mani/mh/pose13.npz'):  # ogni fotogramma a 24 al secondo: mano, polso, gomito, spalla
    Q=np.load('/home/claude/corso/mani/mh/busto13.npy'); cs=CubicSpline(Q[:,0],Q[:,1:],axis=0); T=np.arange(0,TFIN+.01,.5); O={k:[] for k in ('R','W','v','po','E','Sp','do','te')}
    for h,f in ((0,G.D),(1,G.S)):
        A={k:[] for k in O}; x0=(0,0)
        for t in T:
            y,z,gr,gl,dx=cs(t); g=f(t); Sp=np.array([SPALLE/2+(dx if h==0 else -dx),y,z]); E,di=gomito3(g[1],Sp,(gr,gl)[h]); fh=g[0].T@nz(E-g[1]); a=ang(fh,x0)
            if abs(a[0])>68 or abs(a[1])>34 or np.abs(a-x0).max()>14: a=least_squares(lambda x: (rot((0,0,1),-x[1])@rot((0,1,0),x[0])).T@M.fa-fh,np.clip(x0,(-66,-33),(66,33)),bounds=((-70,-36),(70,36)),x_scale=[10,10]).x
            x0=a; RT=M.matrici(ang_(g[2],a)); do=g[0]@(RT[0][M.oss.index('lowerarm02')]@np.array([0,0,1.]))
            for k,w in zip(('R','W','v','po','E','Sp','do','te'),(g[0],g[1],g[2],a,E,Sp,do,di/(OMERO+AVAMB))): A[k].append(w)
        for k in O: O[k].append(np.array(A[k]))
    O={k:np.array(w) for k,w in O.items()}; np.savez(FILE,t=T,**O); v=np.linalg.norm(np.diff(O['E'],axis=1),axis=-1)*24; p=np.abs(np.diff(O['po'],axis=1)).max(-1)*24
    for h in (0,1): i=v[h].argmax(); j=p[h].argmax(); print('mano',h,'gomito più veloce',round(v[h][i]),'cm/s a',T[i],'| polso più svelto',round(p[h][j]),'gradi/s a',T[j],'| polso',O['po'][h].min(0),O['po'][h].max(0),'teso',O['te'][h].max().round(3))
if __name__=='__main__': scrivi()
