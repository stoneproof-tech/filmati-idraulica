# cerca la presa da tanti punti di partenza.  python3 cerca.py SEME QUANTI '(verso avambraccio)' '(verso chi guarda)' FORZA POLSO
from presa import *
import time,pickle
M=Presa(2); rg=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); fa=nz(eval(sys.argv[3])); CAM=eval(sys.argv[4]) if len(sys.argv)>4 else None; FO=float(sys.argv[5]) if len(sys.argv)>5 else 2.; OUT=[]; t0=time.time(); PP[0]=float(sys.argv[6]) if len(sys.argv)>6 else .55
for q in range(N):
    m,ro,ya=rg.uniform(5,75),rg.uniform(-10,85),rg.uniform(-60,60); R0=orient(m,ro,ya); x0=np.r_[np.zeros(6),NAT['i'],NAT['m'],NAT['a'],NAT['g'],NAT['p'],0,4]; p=dict(i=NAT['i'],m=NAT['m'],a=NAT['a'],g=NAT['g'],p=NAT['p'],conca=(4,8)); RT=M.matrici(p); c=np.mean([M.co[M.i[k][2]]@RT[0][M.i[k][2]].T+RT[1][M.i[k][2]] for k in 'pim'],0); t=np.array([0,-.5,0])-R0@c
    try: z=M.risolvi(R0,t,x0,FO,NAT,cam=CAM,fa=fa,giri=45)
    except Exception as e: print('!!',e); continue
    OUT.append((z[0],(m,ro,ya))+z[1:])
OUT.sort(key=lambda a:a[0]); pickle.dump(OUT[:12],open(f'/tmp/presa_{sys.argv[1]}.pkl','wb')); print('secondi',round(time.time()-t0)); [print(round(o[0],3),np.round(o[1]).tolist(),{k:np.round(v).tolist() for k,v in o[4].items()}) for o in OUT[:6]]
