# UN CORPO SOLO per i gesti del water (F04): busto, spalle e gomiti trovati nel tempo, poi ogni fotogramma a 24 al secondo.   python3 corpo_f4.py V [secondi] -> posef4_V.npz
import sys,time; sys.path.insert(0,'/home/claude/corso/mani/mh'); from gesti_f4 import *; CHE=__import__('sys').argv[1]; exec('from gesti_a4 import *' if CHE=='A' else 'from gesti_s4 import *' if CHE=='S' else 'from gesti_p4 import *' if CHE=='P' else 'pass'); from lavello4 import *; from busto13 import ang; from sifone13 import gomito3; from scipy.optimize import least_squares; from scipy.sparse import lil_matrix; from scipy.interpolate import CubicSpline
CHE=sys.argv[1]; SECO=float(sys.argv[2]) if len(sys.argv)>2 else 120; TF=TEMPI[CHE]['fine']; TI=np.arange(0,TF+.26,.25); n=len(TI); SC=np.array([6.,6.,6.,10.,20.,20.]); SM=np.array([1.5,1.5,1.5,4.,10.,10.])
ME=[[None if fuori_(CHE,h,t) else mano_(CHE,h,t) for t in TI] for h in (0,1)]; SS_=np.arange(3.,25.,2.); RR=np.interp(SS_,*RS)
def spalle(x): y,z,cx,ro=x[:4]; r=math.radians(ro); return np.array([cx+SPALLE/2*math.cos(r),y,z-SPALLE/2*math.sin(r)]),np.array([-(cx-SPALLE/2*math.cos(r)),y,z+SPALLE/2*math.sin(r)])
def fuori_g(W,E,Sp): c=(W+Sp)/2; q=E-c; l=np.linalg.norm(q); return (max(0,q[1]/max(l,1e-6)+.25)*3+max(0,-q[0]/max(l,1e-6)-.35)*3)*min(1,l/8)
import importlib; ACC=[lambda P: np.full(len(P),99.)]*2; PO_=(lambda t: np.array([np.interp(t,[0,1.4,2.7,3.7,5.6],[88.,86.,62.,62.,94.]),np.interp(t,[0,3.7,5.6],[108.,114.,87.]),np.interp(t,[0,3.9,5.6],[0.,0.,-7.])])) if CHE=='A' else (lambda t: np.array([np.interp(t,[0,3,10.5,13.5],[124.,112.,108.,128.]),np.interp(t,[0,3,13,16],[92.,84.,86.,94.]),np.interp(t,[0,3,14,16],[6.,0.,0.,-22.])])) if CHE=='S' else (lambda t: np.array([95.,86.,0.])); POSTO=np.array([PO_(t) for t in TI])      # dove sta il petto: alto, avanti, di lato
def libero(W,E,h): P=W+nz(E-W)*SS_[:,None]; return float(np.maximum(0,RR-ACC[h](P)).sum())*.50
def res(v,tutto=False):
    X=v.reshape(n,6)*SC; e=np.zeros((n,2,6)); I=[]
    for k in range(n):
        S=spalle(X[k])
        for h in (0,1):
            m=ME[h][k]
            if m is None: e[k,h,0]=(X[k][4+h]-110)/60*.25; continue
            R,W=m[0],m[1]; E,di=gomito3(W,S[h],X[k][4+h]); a=ang(R.T@nz(E-W),(0,0)); te=di/(OMERO+AVAMB); e[k,h]=[max(0,te-.95)*70+max(0,.60-te)*25,a[0]/35*.7,(a[1]-3)/20*.7,max(0,abs(a[0])-32)/4+max(0,abs(a[1]-3)-15)/3.,fuori_g(W,E,S[h]),libero(W,E,h)]
            if tutto: I.append((h,TI[k],a.round(0),round(te,2),E.round(0),round(libero(W,E,h)/.50,1)))
        y,z,cx,ro=X[k][:4]; q=POSTO[k]; e[k,0,5]+=(y-q[0])/9*.4+max(0,abs(y-q[0])-14)/3; e[k,1,5]+=max(0,abs(z-q[1])-12)/3+max(0,abs(ro)-22)/6+(cx-q[2])/8*.5+max(0,abs(cx-q[2])-12)/3
    D=(X[2:]-2*X[1:-1]+X[:-2])/SM; r=np.r_[e.ravel(),D.ravel()]; return (r,I) if tutto else r
def sparso():
    S=lil_matrix((n*12+(n-2)*6,n*6),dtype=int)
    for k in range(n): S[k*12:(k+1)*12,k*6:k*6+6]=1
    for k in range(n-2):
        for j in range(6): S[n*12+k*6+j,[(k+q)*6+j for q in (0,1,2)]]=1
    return S
rng=np.random.default_rng(3); L=[]; t0=time.time()
while time.time()-t0<SECO or not L:
    x0=np.tile(np.array([rng.uniform(80,104)+(18 if CHE=='S' else 0),rng.uniform(78,104),rng.uniform(-8,8),rng.uniform(-12,12),rng.uniform(70,170),rng.uniform(70,170)])/SC,n)
    try: s=least_squares(res,x0,jac_sparsity=sparso(),tr_solver='lsmr',max_nfev=25)
    except Exception as ex: print(repr(ex)[:80]); sys.exit(1)
    L.append((s.cost,s.x)); print('prova',len(L),round(s.cost,2),flush=True)
L.sort(key=lambda q:q[0]); s=least_squares(res,L[0][1],jac_sparsity=sparso(),tr_solver='lsmr',max_nfev=40); r,I=res(s.x,True); X=s.x.reshape(n,6)*SC; print(CHE,'costo',round(s.cost,2))
for h in (0,1): print('ds'[h],' '.join(f'{q[1]:.1f}:{int(q[2][0])},{int(q[2][1])},{q[3]},{q[5]}' for q in I if q[0]==h))
print('busto',X[::8,:4].round(0).tolist())
M=PresaG(1); cs=CubicSpline(TI,X,axis=0); NF=int(TF*24); A={k:[[],[]] for k in ('R','W','v','po','E','Sp','do','te','fuori')}; CP=[]; CI=[]
for k in range(NF):
    t=k/24.; q=cs(t); S=spalle(q)
    for h in (0,1):
        R,W,v,_=mano_(CHE,h,t); E,di=gomito3(W,S[h],q[4+h]); a=ang(R.T@nz(E-W),(0,0)); p=dict(i=v[:4],m=v[4:8],a=v[8:12],g=v[12:16],p=v[16:21],conca=v[21:23],polso=(a[0],a[1],0.)); RT=M.matrici(p); do=R@(RT[0][M.oss.index('lowerarm02')]@np.array([0,0,1.]))
        for nm,w in zip(('R','W','v','po','E','Sp','do','te','fuori'),(R,W,v,a,E,S[h],do,di/(OMERO+AVAMB),fuori_(CHE,h,t))): A[nm][h].append(w)
    K,b_,dz,g_=asta(t) if CHE=='V' else (np.eye(3),np.zeros(3),0.,0.); CP.append(np.r_[K.ravel(),b_,dz,g_]); CI.append([0,0,0])
A={k:np.array(w) for k,w in A.items()}; np.savez(f'/home/claude/corso/mani/mh/posef4_{CHE}.npz',t=np.arange(NF)/24.,cap=np.array(CP),ciuffo=np.array(CI),busto=cs(np.arange(NF)/24.)[:,:4],**A); print('scritto',NF,'fotogrammi')
