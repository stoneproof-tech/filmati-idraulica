# IL TAPPO DEL LAVABO (click-clack) VISTO DA CHI STA IN PIEDI DAVANTI. cm: x destra, y alto, z verso chi guarda; l'origine è il centro del tappo aperto (fra -0,4 e +0,5). Il lavabo vero è in lavabo_alt.npz (altezza della ceramica).
import sys,pickle,math,os; sys.path.insert(0,'/home/claude/corso/mani/mh'); from sifone13 import *; from tappi import slerpR
np.set_printoptions(precision=1,suppress=True)
T4=lambda p: np.block([[np.eye(3),np.array(p,float)[:,None]],[np.zeros((1,3)),np.ones((1,1))]]); R4=lambda w,g: (lambda M: (M.__setitem__((slice(0,3),slice(0,3)),rot(w,g)),M)[1])(np.eye(4))
_A=np.load('/home/claude/corso/mani/mh/lavabo_alt.npz'); _H=np.nan_to_num(_A['H'],nan=-1.3); 
_i,_j=np.meshgrid(_A['X'],_A['Z'],indexing='ij'); _fuori=(np.abs(_i)>29)|(_j>19.5)|(_j<-26); _H[_fuori]=np.where(np.hypot(_i[_fuori]*0+_i[_fuori],_j[_fuori])>15,-40.,_H[_fuori]); _H[(np.hypot(_i,_j)<2.5)]=-1.1
from scipy.interpolate import RegularGridInterpolator as _RG
_f=_RG((_A['X'],_A['Z']),_H,bounds_error=False,fill_value=-40.)
def ceramica(P): P=np.asarray(P,float); h=_f(np.stack([P[...,0],P[...,2]],-1)); return (P[...,1]-h)*.80      # distanza (quasi) dalla ceramica, positiva sopra
TAP=giri([(0,-.40),(2.75,-.40),(3.0,-.22),(3.0,.22),(2.8,.42),(0,.50),(0,-.40)])      # il tappo tornito
KFA=2.2
RS=([0,4,8,13,18,26],[3.2,4.6,6.0,6.8,5.6,5.6])              # quanto è largo il braccio (guanto, polsino largo, manica) a tanti cm dal polso
def luce_bordo(W,f,lim=26.):                               # quanto passa sopra la ceramica l'avambraccio, tolto il suo raggio (cm)
    s=np.arange(3.,lim,1.); P=W+nz(f)*s[:,None]; return float((ceramica(P)/.8*np.cos(np.arctan(.0))-np.interp(s,*RS)).min())
def presa_tappo(M,pitch,roll,yaw,fa,dita='pimag'):
    zh=np.array([0,1.,0]); xh=np.array([0,0,-1.]); R=np.c_[xh,np.cross(zh,xh),zh]; R=rot((0,1,0),yaw)@rot((1,0,0),pitch)@R@rot((1,0,0),roll)
    NU=dict(i=(10,34,44,20),m=(0,36,46,22),a=(-9,34,44,20),g=(-17,30,40,18),p=(34,-14,8,12,16)) if dita=='pimag' else dict(i=(7,46,34,14),m=(-3,48,36,16),a=(-6,62,58,30),g=(-9,64,60,32),p=(36,-10,6,10,14)); p=dict(NU); p['conca']=(4,8); p['polso']=(0.,0.,0.); c=np.array([0,0.,0])+R@np.array([0,0,1.])*6.2; T=c-R@np.array([8.6,.2,0.])
    return M.risolvi_g(TAP,R,T,vettore(p),NU,dita=dita,giri=70,fa=fa,kfa=KFA,opp=.6,evita=ceramica,kn=.9,gu=.17)
if __name__=='__main__':
    M=PresaG(1); M.prepara(); O=[]; par=sys.argv[1].split(';') if len(sys.argv)>1 else []
    for q_ in par:
        di=q_.split(',')[5] if q_.count(',')>4 else 'pimag'; pitch,roll,el,yaw,lat=map(float,q_.split(',')[:5]); fa=nz(np.array([lat,math.sin(math.radians(el)),math.cos(math.radians(el))]))
        try: co,R,T,p,x=presa_tappo(M,pitch,roll,yaw,fa,di)
        except Exception as e: print('no',q_,repr(e)[:90],flush=True); continue
        q=M.controlla(TAP,R,T,p); RT=M.matrici(p); f=R@RT[0][M.oss.index('lowerarm01')]@M.fa; P=M.S[M.pelle_]@(M.base(p)@R.T+T); O.append((co,(pitch,roll,el,yaw,lat,di),R,T,p,q)); print(q_,round(co,2),{k:round(float(v),1) for k,v in q.items()},'cer',round(float(ceramica(P).min()),2),'W',T,'dita',R[:,0],'alto',round(math.degrees(math.asin(f[1]))),'f',f,'bordo',round(luce_bordo(T,f),1),'polso',np.array(p['polso'])[:2],flush=True)
    pickle.dump(O,open(f'/tmp/tappo01_{os.getpid()}.pkl','wb'))
