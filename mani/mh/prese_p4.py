# LE PRESE DELLA PROVA (F04): l'indice sul tasto dello sciacquone; una pallina di carta fra tre dita.   python3 prese_p4.py tasto|palla
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from prese_f4 import *
TZ=np.array([-6.0,103.2,1.45])                              # il centro del tasto grande
def TASTO(P): P=np.asarray(P); q=np.abs(P-np.array([0,0,-1.]))-np.array([6.,4.5,1.]); return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)
PALLA=lambda P: np.linalg.norm(np.asarray(P)/np.array([1.,.85,1.]),axis=-1)*.93-2.3
if __name__=='__main__':
    M=PresaG(1); M.prepara(); O=[]; C=sys.argv[1]
    if C=='tasto':
        for pi in (10,28):
            for ya in (0,14):
                x0=rot((0,1,0),ya)@np.array([0,-math.sin(math.radians(pi)),-math.cos(math.radians(pi))]); zh=np.array([0,1.,0]); R=mano(x0,zh); k=(18.3,1.9,-1.2); T=-R@np.array(k); NU=dict(i=(6,10,14,8),m=(0,56,66,34),a=(-3,62,70,36),g=(-7,62,68,36),p=(30,0,10,26,26)); p=dict(NU); p['conca']=(6,10); p['polso']=(0.,0.,0.); O.append(provaf(M,f'tasto {pi} {ya}',TASTO,R,T,p,NU,'i',fa=nz(np.array([.30,-.05,.95])),kfa=3.,kn=.8,palmo=0.,opp=0.,ancora=(k,np.zeros(3)),kan=1.))
    if C=='palla':
        for pi in (30,55):
            for ya in (10,30):
                x0=rot((0,1,0),ya)@np.array([0,-math.sin(math.radians(pi)),-math.cos(math.radians(pi))]); zh=rot((0,1,0),ya)@np.array([0,1.,0]); R=mano(x0,zh); k=(13.5,1.2,-5.6); T=-R@np.array(k); NU=dict(i=(4,36,36,18),m=(0,40,38,18),a=(-4,44,40,20),g=(-9,44,40,20),p=(44,-4,10,14,18)); p=dict(NU); p['conca']=(6,10); p['polso']=(0.,0.,0.); O.append(provaf(M,f'palla {pi} {ya}',PALLA,R,T,p,NU,'pim',fa=nz(np.array([.36,.28,.89])),kfa=2.,kn=.6,palmo=0.,opp=1.,ancora=(k,np.zeros(3)),kan=.6))
    O=[o for o in O if o]; O.sort(key=lambda o:o[0]); pickle.dump(O,open(f'/tmp/presep4_{C}.pkl','wb')); print('MEGLIO',[o[1] for o in O[:3]])
