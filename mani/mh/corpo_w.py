# IL CORPO CHE VERSA LA BACINELLA NEL WATER: un busto solo, due spalle, gomiti trovati nel tempo. Cerca insieme: come è girata la bacinella, da dove parte, e il busto.   python3 corpo_w.py N_PRESA [giri]
import sys,time; sys.path.insert(0,'/home/claude/corso/mani/mh'); from water13 import *; from gesti13 import *; from busto13 import ang; from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
P=[o for o in pickle.load(open('/home/claude/corso/mani/mh/water13.pkl','rb')) if o[0]<5]; O=pickle.load(open('/home/claude/corso/mani/mh/water13b.pkl','rb'))+[q for q in pickle.load(open('/home/claude/corso/mani/mh/water13c.pkl','rb')) if q[1] in (('davanti',7.,0),('davanti',2.,18),('davanti',7.,18),('davanti',12.,18),('destra',-4.,0),('destra',-4.,18))]; CASSA=sdf_bacinella()[0]; SX=P[0]
PW=np.array([11.5,60.7,49.5]); TI=np.arange(0,SEC+1,6.); n=len(TI)
def dove3(i,yaw,su,av):                                    # la bacinella arriva sopra il water, poi scende mentre si inclina: così il braccio sotto il fondo ha posto
    d=np.array([-math.cos(math.radians(36.1-yaw)),0,-math.sin(math.radians(36.1-yaw))]); ax=np.cross(d,[0,1.,0]); e=va(i,0,15); ey=va(i,3,36); u=va(i,(SEC-22)/1.25,(SEC-2)/1.25); uy=u; a=(2+8*e+79*va(i,8,58))*(1-.93*u); q=PW+np.array([14.*(1-e)+14.*u,su*(1-ey)+su*uy,av*(1-e)+av*u]); return T4(q)@R4(ax,-a)@R4((0,1,0),yaw)@T4(-LAB),a
def mani(i,g3,o,dz):
    X=dove3(i,*g3)[0]@BAC; d=(X[:3,:3]@o[2],X[:3,:3]@(o[3]+(np.array([dz[0],0,0]) if o[1][0]=='davanti' else np.array([0,0,dz[0]])))+X[:3,3],o[4]); Xs=SPEC@X@SPEC; s=(Xs[:3,:3]@SX[2],Xs[:3,:3]@(SX[3]+np.array([0,0,dz[1]]))+Xs[:3,3],SX[4]); return d,s
G0=np.array([0.,40.,50.]); GS=np.array([8.,8.,8.]); SC=np.array([6.,6.,6.,10.,20.,20.]); SM=np.array([2.,2.,2.,5.,12.,12.])
def spalle(x):
    y,z,cx,ro=x[:4]; r=math.radians(ro); return np.array([cx+SPALLE/2*math.cos(r),y,z-SPALLE/2*math.sin(r)]),np.array([-(cx-SPALLE/2*math.cos(r)),y,z+SPALLE/2*math.sin(r)])
def fuori(W,E,Sp): c=(W+Sp)/2; q=E-c; l=np.linalg.norm(q); return (max(0,q[1]/max(l,1e-6)+.25)*3+max(0,-q[0]/max(l,1e-6)-.35)*3)*min(1,l/8)     # il gomito sta in basso e in fuori, mai verso l'alto o dentro il petto
_S5=np.array([5.,8.,12.,17.,22.])
def libero(i,g,h,W,E):                                    # l'avambraccio (con polsino e manica) non attraversa la bacinella
    X=dove3(i,*g)[0]@BAC; X=X if h==0 else SPEC@X@SPEC; Xi=np.linalg.inv(X); f=nz(E-W); P=(W+f*_S5[:,None])@Xi[:3,:3].T+Xi[:3,3]; P=P if h==0 else P*np.array([-1.,1,1]); P=P if h==0 else P; return float(np.maximum(0,np.array([3.2,3.9,4.3,4.3,4.3])-CASSA(P)).sum())*.25
def res(v,o,dz,tutto=False):
    g=G0+v[:3]*GS; X=v[3:].reshape(n,6)*SC; e=np.zeros((n,2,6)); I=[]
    for k in range(n):
        H=mani(TI[k],g,o,dz); S=spalle(X[k])
        for h in (0,1):
            R,W,_=H[h]; E,di=gomito3(W,S[h],X[k][4+h]); a=ang(R.T@nz(E-W),(0,0)); te=di/(OMERO+AVAMB)
            e[k,h]=[max(0,te-.95)*70+max(0,.64-te)*25,a[0]/35*.6,(a[1]-5)/22*.6,max(0,abs(a[0])-28)/5+max(0,abs(a[1]-5)-15)/3.5,max(0,44-E[1])/2+max(0,72-E[2])/3*(W[2]>60),0]; e[k,h,4]+=fuori(W,E,S[h])+libero(TI[k],g,h,W,E)
            if tutto: I.append((h,TI[k],a.round(0),round(te,2),E.round(0)))
        y,z,cx,ro=X[k][:4]; e[k,0,5]=(y-116)/12*.5+max(0,z-96)/6; e[k,1,5]=max(0,74-z)/3+max(0,abs(ro)-30)/8+(cx-25)/20*.2
    D=(X[2:]-2*X[1:-1]+X[:-2])/SM; r=np.r_[e.ravel(),D.ravel(),(g[0]-14)/10*.6,max(0,g[1]-42)/5,(g[2]-50)/15*.4,max(0,8-g[1])/3]; return (r,I) if tutto else r
def sparso():
    m=n*12+(n-2)*6+4; S=lil_matrix((m,3+n*6),dtype=int); S[:,:3]=1
    for k in range(n): S[k*12:(k+1)*12,3+k*6:9+k*6]=1
    for k in range(n-2):
        for j in range(6): S[n*12+k*6+j,[3+(k+q)*6+j for q in (0,1,2)]]=1
    return S
if __name__=='__main__':
    np.set_printoptions(precision=1,suppress=True); rng=np.random.default_rng(int(sys.argv[1])); L=[]; t=time.time()
    while time.time()-t<float(sys.argv[2]):
        N=int(rng.integers(0,len(O))); dz=(float(rng.choice([-4,0,4])),float(rng.choice([0,-6,-3,4]))); x0=np.r_[rng.normal(0,1,3)*1.2+np.array([2.,-1.5,-3.]),np.tile(np.array([rng.uniform(98,128),rng.uniform(78,94),rng.uniform(10,36),rng.uniform(-25,25),rng.uniform(70,190),rng.uniform(70,190)])/SC,n)]
        try: s=least_squares(res,x0,jac_sparsity=sparso(),tr_solver='lsmr',max_nfev=14,args=(O[N],dz))
        except Exception as e: continue
        L.append((s.cost,N,dz,s.x))
    L.sort(key=lambda q:q[0]); print('provate',len(L),[round(q[0],1) for q in L[:8]]); F_=[]
    vis=set(); L_=[q for q in L if not ((q[1],q[2]) in vis or vis.add((q[1],q[2])))]
    for c,N,dz,x in L_[:5]:
        s=least_squares(res,x,jac_sparsity=sparso(),tr_solver='lsmr',max_nfev=30,args=(O[N],dz)); r,I=res(s.x,O[N],dz,True); F_.append((s.cost,N,dz,s.x)); print(N,O[N][1],dz,'costo',round(s.cost,2),'bacinella',(G0+s.x[:3]*GS))
        for h in (0,1): print('   ','ds'[h],' '.join(f'{int(q[2][0])},{int(q[2][1])},{q[3]}' for q in I if q[0]==h)); print('       E',[tuple(int(w) for w in q[4]) for q in I if q[0]==h][::3])
        print('   busto',(s.x[3:].reshape(n,6)*SC).round(0)[::4].tolist(),flush=True)
    F_.sort(key=lambda q:q[0]); pickle.dump(F_,open(f'/tmp/corpo_w_{sys.argv[1]}.pkl','wb'))
