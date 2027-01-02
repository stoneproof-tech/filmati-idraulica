# LA PROVA (F04): la destra lascia cadere un po' di carta nel water, poi preme il tasto grande dello sciacquone.   cm, secondi; x destra, y alto, z verso chi lavora.
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from gesti_a4 import *; from prese_p4 import TZ
PP=pickle.load(open('/home/claude/corso/mani/mh/prese_p4.pkl','rb')); GT,GC=[(o[2],np.array(o[3],float),vet(o[4])) for o in (PP['tasto'],PP['palla'])]
TP=dict(ent=.2,sopra=1.7,lascia=2.2,apre=2.55, vic=4.0,tocca=4.35,preme=4.65,molla=5.05,via=6.5, acqua=4.6,fine=10.2)
CAR=np.array([2.0,50.,40.]); TASTO_GIU=.22                  # dove la mano lascia la carta; quanto affonda il tasto
def tasto(t): return TASTO_GIU*(s5(fr_(t,TP['tocca'],TP['preme']))-s5(fr_(t,TP['molla'],TP['molla']+.25)))
def carta(t):                                              # dove sta la carta finché è in mano o cade
    T=TP; A=CAR+np.array([22.,6.,52.])
    if t<T['lascia']: q=s5(fr_(t,T['ent'],T['sopra'])); return A*(1-q)+CAR*q+np.array([0,5.*math.sin(math.pi*q),0])
    u=max(0.,t-T['lascia']-.12); return CAR-np.array([0,490.*u*u,0])
def destraP(t):
    T=TP; C=lambda p: (GC[0],p+GC[1],GC[2]); ap=LARGA*.55+GC[2]*.45
    if t<T['lascia']: return C(carta(t))+(0.,)
    L=C(CAR); D=(L[0],L[1]+np.array([.3,1.2,.8]),ap)
    if t<T['apre']: return via_(L,D,fr_(t,T['lascia'],T['apre']))+(0.,)
    V=(GT[0],TZ+GT[1]+np.array([.8,.6,6.5]),GT[2]); K=(GT[0],TZ+GT[1],GT[2])
    if t<T['vic']: return via_(D,V,fr_(t,T['apre']-.05,T['vic']),3.,5.)+(0.,)
    if t<T['tocca']: return via_(V,K,fr_(t,T['vic'],T['tocca']))+(0.,)
    if t<T['molla']+.1: return K[0],K[1]-np.array([0,0,tasto(t)]),K[2],0.
    W=(K[0],K[1]-np.array([0,0,tasto(T['molla']+.1)]),K[2]); F=(RX(-12)@GT[0],TZ+GT[1]+np.array([20.,-8.,64.]),RIL_*.6+GT[2]*.4); m=(GT[0],TZ+GT[1]+np.array([2.,-.5,9.]),GT[2]); u=fr_(t,T['molla']+.1,T['via']); X=misto(W,m,s5(u/.5)); return misto(X,F,s5((u-.28)/.72))+(0.,)
TEMPI['P']=TP
_m3,_f3=mano_,fuori_
def mano_(che,h,t): return destraP(t) if che=='P' and h==0 else (GC[0],CAR+np.array([0,0,60.]),RIL_,0.) if che=='P' else _m3(che,h,t)
def fuori_(che,h,t): return (h==1 or t<TP['ent']-.02 or t>TP['via']+.02) if che=='P' else _f3(che,h,t)
if __name__=='__main__': [print(t,destraP(t)[1].round(0),carta(t).round(0)) for t in (.3,1,2,2.5,3,3.5,4,4.5,5.5,6.4)]
