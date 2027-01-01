# DOVE STA IL BUSTO: trova da solo come si china e si raddrizza il corpo (uno solo per le due braccia) e dove vanno i gomiti, perché le braccia ci arrivino senza stirarsi, i polsi stiano comodi e niente tocchi il lavello.   python3 busto.py
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); import tappi as TP; from tappi import *; from scipy.optimize import least_squares; _P=TP._P
M=Mano(1); TK=np.array([0,.6,1.0,1.25,1.5,1.75,2.0,2.25,3.1,3.45,3.8,4.15,4.5,5.0,5.4,6.0,6.6,7.2,7.8,8.2,8.6,9.1]); TS=np.r_[np.arange(.9,8.95,.16)]
def ang(fh,x):                                             # polso, in fretta
    x=np.array(x,float)
    f=lambda x: (rot((0,0,1),-x[1])@rot((0,1,0),x[0])).T@M.fa-fh
    for _ in range(4): r=f(x); J=np.c_[(f(x+[.5,0])-r)/.5,(f(x+[0,.5])-r)/.5]; x=x-np.linalg.lstsq(J,r,rcond=None)[0]
    return x
PRE=[]
for lato in ('right','left'):
    for t in TS: d=dove(lato,t); R=d['K']@RG; PRE.append((lato,t,R,d['K']@TG+d['pom']))
old=np.array([[*TP._B(min(t,TP.BUSTO[-1][0]))] for t in TK]); x0=np.r_[old[:,0],old[:,1]/2,old[:,2]/5,old[:,3]/5]; n=len(TK)
def curve(x): y,z,a,b=x[:n],x[n:2*n]*2,x[2*n:3*n]*5,x[3*n:]*5; return _P(TK,np.c_[y,z]),dict(right=_P(TK,a),left=_P(TK,b))
def clear(W,E,S):
    li=9.
    for A,B,ra in ((W,W+(E-W)*.40,(3.3,2.0)),(W+(E-W)*.40,E,(4.9,0)),(E,S,(5.4,0))):
        for q in np.linspace(0,1,9):
            P=A+(B-A)*q; r=ra[0]+ra[1]*q
            if P[2]>20.2: li=min(li,P[1]-.3-r) if P[2]<32 else min(li,np.hypot(P[2]-31,max(0,P[1]))-r)
            elif P[1]<9: li=min(li,np.hypot(P[2]-20.2,P[1]-.3)-r)
    return li
def conto(x,parla=False):
    yz,g=curve(x); e=[]; L=[]
    for lato,t,R,W in PRE:
        y,z=yz(t); Sp=np.array([MEZZO+SPALLE/2 if lato=='right' else -(MEZZO-SPALLE/2),y,z]); gg=float(g[lato](t)); E,di=gomito(W,Sp,gg); te=di/(OMERO+AVAMB); a=ang(R.T@nz(E-W),(0,0)); li=clear(W,E,Sp); fx=E[0]-Sp[0]; bo=(z-(84-(80-y)/1.71)-7.5)      # quanto la spalla sta fuori dal quadro
        e+=[max(0,te-.955)*60,max(0,.80-te)*12,(a[0]-0)/40*.5,(a[1]+3)/25*.6,max(0,abs(a[0]+2)-22)/4,max(0,abs(a[1]+3)-11)/3,max(0,3.2-li)*1.6,max(0,fx-9)*.8,max(0,3-fx)*.2,max(0,-bo)*.5]; L.append((lato,t,te,a,li,fx,bo,W,E,Sp,gg))
    D=lambda v,s: np.diff(np.diff(v)/np.diff(TK))*.10/s
    e+=list(D(x[:n],6)); e+=list(D(x[n:2*n]*2,10)); e+=list(D(x[2*n:3*n]*5,40)*.6); e+=list(D(x[3*n:]*5,40)*.6); e+=list((x[2*n:3*n]-x[3*n:])*5/60*.3)
    for k in (2,3): v=np.diff(x[k*n:(k+1)*n]*5)/np.diff(TK); e+=list(np.maximum(0,np.abs(v)-150)/25)      # il gomito non scatta: al massimo 150 gradi al secondo
    e+=list(np.maximum(0,x[:n]-np.interp(TK,[0,1.2,2.,3.8,5.4,6.6,9.1],[38,36,24,24,27,36,40]))*.5)
    e+=list(np.maximum(0,x[:n]-44)*.3)+list(np.maximum(0,12-x[:n])*.5); return (np.array(e),L) if parla else np.array(e)
if __name__=='__main__':
    import time; t0=time.time(); z=least_squares(conto,x0,max_nfev=int(sys.argv[1]) if len(sys.argv)>1 else 25,x_scale=1.,verbose=0); e,L=conto(z.x,True); np.set_printoptions(precision=1,suppress=True); print('costo',round(z.cost,2),'da',round((conto(x0)**2).sum()/2,2),round(time.time()-t0),'s')
    for l in L[::3]: print(l[0],f'{l[1]:.2f}','teso',round(l[2],3),'polso',l[3],'bordo',round(l[4],1),'gomito in fuori',round(l[5],1),'spalla fuori quadro',round(l[6],1),'W',l[7],'E',l[8],'Sp',l[9],'g',round(l[10]))
    A=np.array([l[3] for l in L]); print('polso da',A.min(0),'a',A.max(0),'teso max',round(max(l[2] for l in L),3),'bordo min',round(min(l[4] for l in L),2),'gomito fuori max',round(max(l[5] for l in L),1)); print('BUSTO=',[tuple(round(float(v),2) for v in (TK[i],z.x[i],z.x[n+i]*2,z.x[2*n+i]*5,z.x[3*n+i]*5)) for i in range(n)])
