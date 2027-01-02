# LA SONDA PER GABINETTO (F04), tutta di seguito: la sinistra tiene fermo il manico nero, la destra gira la manovella verso destra e la spinge giù; poi le due mani tirano su tutta la sonda col giocattolo e lo portano sul secchio.
# cm, secondi; x destra, y alto dal pavimento, z verso chi lavora; la sinistra è allo specchio.
import sys; sys.path.insert(0,'/home/claude/corso/mani/mh'); from gesti_a4 import *
PS=pickle.load(open('/home/claude/corso/mani/mh/prese_s4.pkl','rb')); GI,GK=[(o[2],np.array(o[3],float),vet(o[4])) for o in (PS['impu'],PS['pomo'])]
FIN=np.array([21.6,33.4]); PUN,LEAN,RB=math.radians(-16.),math.radians(-80.),5.4; LU=47.
def forma():                                               # il tubo della sonda, dalla cima alla punta: (y,z)
    n=26; h=RB*abs(PUN-LEAN)/n; X=[FIN[::-1].copy()]
    for k in range(n): f=PUN+(LEAN-PUN)*(k+.5)/n; X.append(X[-1]-h*np.array((-math.cos(f),math.sin(f))))
    for k in range(12): X.append(X[-1]-LU/12*np.array((-math.cos(LEAN),math.sin(LEAN))))
    X=np.array(X[::-1]); return np.c_[0*X[:,0],X[:,1],X[:,0]]
TUBO=forma(); CIMA=TUBO[0]; DS=nz(TUBO[0]-TUBO[1]); RAG=10.5; CORSA=19.5; GIRI=4.0
TS=dict(ent=.2,sopra=1.5,giu=2.9,d_ok=3.3, gi0=3.9,gi1=10.5, tira=11.6,fuori_acqua=12.9,su=14.1, sposta=15.9,posa=17.0,fine=17.9)
LIVS=30.0
def attrezzo_s(t):                                         # -> spostamento dell'attrezzo intero, di quanto si piega (attorno a x, attorno a z, in gradi, perno = la punta)
    T=TS; L=[(T['ent'],(26.,62.,34.,14.,-16.)),(T['sopra'],(6.,34.,15.,10.,-5.)),(T['giu']-.45,(.6,7.,2.6,3.,-1.)),(T['giu'],(0,0,0,0,0))]; U=[(T['tira'],(0,0,0,0,0)),(T['tira']+.5,(0,3.,.4,0,0)),(T['fuori_acqua'],(0,27.,7.,2.,0)),(T['su'],(-3.,46.,11.,4.,2.)),(T['sposta'],(-34.,46.,26.,4.,-13.)),(T['posa'],(-35.,31.,27.,4.,-16.)),(T['fine'],(-35.,31.,27.,4.,-16.))]
    Q=L if t<T['giu'] else U
    if t<=Q[0][0]: q=np.array(Q[0][1],float)
    elif t>=Q[-1][0]: q=np.array(Q[-1][1],float)
    else: q=PchipInterpolator([a for a,_ in Q],np.array([b for _,b in Q],float))(t)
    return q[:3],q[3],q[4]
def M_s(t): s,a,b=attrezzo_s(t); R=RZ(b)@RX(a); return R,TUBO[-1]+s-R@TUBO[-1]      # x -> R x + p
def manov(t):                                              # -> quanto è scesa la manovella (cm), a che angolo sta (gradi; cresce verso destra, visto dall'alto)
    T=TS; u=fr_(t,T['gi0'],T['gi1']); u=min(1.,max(0.,u)); e=.10; w=(u*u/(2*e) if u<e else u-e/2 if u<1-e else 1-e-((1-u)**2)/(2*e))/(1-e); return CORSA*w,20.+360.*GIRI*w
E1=np.array([1.,0,0]); E2=nz(np.array([0,0,1.])-DS*DS[2])
def pomolo(t): k,an=manov(t); a=math.radians(an); return CIMA+DS*(20.5-k+11.1)+(E1*math.cos(a)+E2*math.sin(a))*RAG,an
def _asse(d):                                              # porta l'asse y sull'asse d
    y=np.array([0,1.,0]); v=np.cross(y,d); c=float(y@d); s=np.linalg.norm(v); return np.eye(3) if s<1e-6 else rot(nz(v),math.degrees(math.atan2(s,c)))
def destraS(t):
    R,p=M_s(t); q,an=pomolo(t); Q=R@_asse(DS)@RY(8.*math.cos(math.radians(an))); return Q@GK[0],R@q+p+Q@GK[1],GK[2],0.
SP_=np.diag([-1.,1,1])
def sinistraS(t):
    R,p=M_s(t); R=SP_@R@SP_; p=p*np.array([-1.,1,1]); Q=R@_asse(DS)@RY(12.); c=CIMA-DS*4.4; return Q@GI[0],R@c+p+Q@GI[1],GI[2],0.
TEMPI['S']=TS
_m2,_f2=mano_,fuori_
def mano_(che,h,t): return (destraS(t) if h==0 else sinistraS(t)) if che=='S' else _m2(che,h,t)
def fuori_(che,h,t): return t<TS['ent']-.02 if che=='S' else _f2(che,h,t)
if __name__=='__main__':
    print('cima',CIMA.round(1),'asse',DS.round(2)); [print(t,destraS(t)[1].round(0),sinistraS(t)[1].round(0),manov(t)) for t in (.2,1.5,3,4,7,10.5,13,14,16,17)]
